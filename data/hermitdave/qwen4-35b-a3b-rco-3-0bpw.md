# hermitdave/Qwen4-35B-A3B-RCO-3.0bpw

## Resumen

Qwen4-35B-A3B-RCO-3.0bpw es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B realizada por el usuario hermitdave mediante el metodo RCO (Rate-Constrained Optimization), publicada en diciembre de 2026. Se distribuye en formato MLX y esta pensada para ejecutarse en Apple Silicon, tanto en el runtime oMLX (que la carga como modelo de vision-lenguaje) como en mlx-lm (solo ruta de texto). El checkpoint ocupa 29,6 GB en disco y declara 57.331.821.203 parametros totales en safetensors, aunque la model card describe el modelo base como 35B totales con unos 3B activos, una discrepancia que conviene tener en cuenta.

El modelo base es un transformer MoE con arquitectura `qwen4_exp` (generacion condicional `qwen4_moe`), 40 capas mas una capa MTP (multi-token prediction), tamano oculto 2048, 256 expertos enrutados con top-8 y una cabeza de decodificacion especulativa de una capa. La cuantizacion RCO combina asignacion uniforme de 2 bits para expertos con mayor precision en modulos sensibles (no expertos), refit LSQ ponderado por imatrix y proyecciones de atencion re-cuantizadas a 8 bits con grupo 64.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion mixta orientada a memoria unificada (con offload de tablas PLE y de expertos a SSD), y por otro sirve como referencia practica de hasta donde se puede comprimir un MoE grande para que quepa en equipos de consumo Apple. No es un modelo nuevo, sino un artefacto derivado del modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen4_exp` (generacion condicional `qwen4_moe`), VLM con vision tower y capa MTP |
| Parametros totales | 57.331.821.203 (safetensors); la model card declara 35B totales y ~3B activos para el base |
| Parametros activos | ~3B (256 expertos enrutados, top-8) |
| Longitud de contexto | no disponible (la model card menciona presupuesto de KV cache para hasta 32k) |
| Tipos de cuantizacion | RCO mixta afina, group_size 64 (PLE shards group 32), 3.00 bpw nominal, 2.2016 bpw en asignacion DP, atencion a 8-bit/g64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX packed affine, layout runtime oMLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 40 capas, hidden size 2048 y 256 expertos enrutados de los que se activan 8 por token, lo que da unos 3B parametros activos sobre 35B totales. Incorpora ademas una capa MTP (multi-token prediction) que actua como cabeza de borrador para decodificacion especulativa, y un tower de vision que lo convierte en modelo image-text-to-text. La model card menciona componentes de "hyper-connections" y tablas PLE (n-gram embedding) de 12,8 GB, lo que sugiere un diseno hibrido con memoria asociativa adicional.

Esta publicacion concreta no entrena el modelo: aplica una cuantizacion RCO en tres pasos. Primero asigna 2 bits uniformes a los expertos enrutados y reserva mayor precision para modulos no-expertos considerados sensibles. Despues hace un refit LSQ ponderado por imatrix. Finalmente re-cuantiza las 205 proyecciones de atencion a 8 bits con grupo 64 para corregir el fallback por defecto a 4 bits. Los pesos se convierten del layout de texto de mlx-lm al layout runtime de oMLX (renombrado de `model.layers.*` a `language_model.model.layers.*`, reubicacion de shards PLE y separacion de las downs de hyper-connection) y se almacenan las escalas en BF16 nativo. La cabeza MTP se actualizo el 2026-12-07 a la revision "Update MTP weights" del modelo base, re-cuantizada in situ; el backbone no cambio.

## Capacidades

- Generacion de texto y razonamiento en la ruta de texto de mlx-lm (requiere build con soporte Qwen4 MoE, linaje del PR #2140 de ml-explore/mlx-lm).
- Capacidades de vision-lenguaje en oMLX 0.8.5 o superior: procesa peticiones con partes `image_url` en `/v1/chat/completions` mediante el `Qwen4VLProcessor` incluido.
- Decodificacion especulativa con MTP: la model card indica profundidad fija 1 y `mtp_enabled: true` en oMLX.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: con offload de tablas PLE a SSD el checkpoint residente baja a 14,5 GB y el minimo estimado a 32 GB de RAM, lo que permite ejecutar un MoE de 35B en un Mac Studio o MacBook Pro de gama alta.
- Prototipado de asistentes multimodales en oMLX: el modelo acepta imagenes via `image_url` y responde en el mismo endpoint compatible con OpenAI, adecuado para demos de descripcion de imagenes o preguntas sobre capturas.
- Investigacion sobre cuantizacion mixta: el repo incluye `validation/` con numeros de PPL, KL y zero-shot, util para reproducir o comparar tecnicas RCO frente a otras asignaciones de bits.
- Pruebas de decodificacion especulativa: la capa MTP permite medir aceleracion por borrador en Apple Silicon sin reentrenar, comparando throughput con y sin `mtp_enabled`.
- Evaluacion de offload hibrido RAM/SSD: los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` sirven para estudiar el equilibrio entre latencia y memoria en hardware con almacenamiento NVMe rapido.
- Validacion de pipelines VLM en mlx-vlm: la model card reporta pruebas con sondas de color solido 224x224 resueltas correctamente tanto in-process como via API, util como smoke test de integracion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (corpus completo) | 9.3717 |
| PPL del teacher BF16 | 9.3727 |
| KL vs teacher BF16 | 0.6701 |
| Top-1 agreement vs teacher | 68.31% |
| ARC Challenge (zero-shot, limit 400) | 0.49 |
| ARC Easy (zero-shot, limit 400) | 0.82 |
| HellaSwag (zero-shot, limit 400) | 0.4975 |
| Winogrande (zero-shot, limit 400) | 0.545 |
| MMLU (zero-shot, limit 400) | 0.47 |

No se han publicado resultados de benchmarks frente a modelos similares en la informacion disponible; las cifras anteriores son del propio checkpoint frente a su teacher BF16.

## Requisitos de hardware

- VRAM/RAM estimada (memoria unificada Apple Silicon, incluye ~6 GB de margen para KV cache hasta 32k):
  - Totalmente residente: 27,28 GB de pesos, 44 GB de RAM estimados.
  - Offload de PLE a SSD: 14,5 GB residentes, 32 GB de RAM estimados.
  - Offload de PLE + expertos (25% residentes): 7,5 GB residentes, 16 GB de RAM estimados.
- Composicion del checkpoint: 12,8 GB de tablas PLE, 13,5 GB de expertos enrutados, 1,0 GB de atencion, embeddings, hyper-connectors, vision y MTP.
- GPU recomendadas: el formato es MLX, por lo que el objetivo son chips Apple (M-series). No hay soporte indicado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada de 32 GB o mas; con 16 GB solo mediante offload agresivo a SSD.
- Opciones de despliegue: oMLX 0.8.5+ (ruta VLM con MTP), mlx-lm con linaje del PR #2140 (solo texto), mlx-vlm para validacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: con offload de expertos la decodificacion queda limitada por almacenamiento, con estimacion de un solo digito a decenas bajas de tok/s en NVMe interno (no medido). El offload de PLE anade una penalizacion estimada de menos del 10-20% con cache de paginas caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hermitdave/Qwen4-35B-A3B-RCO-3.0bpw | 57,3B safetensors (35B/~3B activos declarados) | no disponible | RCO 3.0 bpw mixta, MLX | apache-2.0 | Hugging Face |
| hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw | mismo base | no disponible | RCO 4.5 bpw mixta, MLX | apache-2.0 | Hugging Face |
| mlx-community oQ4e-mtp (citado en la model card) | mismo base | no disponible | 4 bits con MTP | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales, ~3B activos | no disponible | BF16 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Discrepancia de parametros: safetensors declara 57,3B mientras la model card habla de 35B totales y ~3B activos. Conviene verificar el conteo antes de dimensionar hardware.
- Solo Apple Silicon: el formato MLX packed affine y el layout runtime oMLX no son portables a CUDA ni a CPU generica; no hay conversion a GGUF ni a safetensors estandar indicada.
- Requiere `trust_remote_code: true` tanto en modelo como en tokenizer por el codigo de procesamiento incluido (`processing_qwen4.py`, `qwen4_detector.py`); implica ejecutar codigo del autor del repo.
- La ruta de texto en mlx-lm depende de un build no publicado en estable (linaje del PR #2140) y de carga por shards indexada; puede romperse con actualizaciones.
- Calidad degradada respecto a BF16: KL 0.6701 y top-1 agreement del 68,31% implican divergencia notable en la distribucion de salida; MMLU 0.47 y HellaSwag 0.4975 son cifras bajas en zero-shot con limite 400.
- Riesgo de alucinacion: no hay evaluacion de factualidad ni de sesgos en la informacion disponible.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue.
- El offload de expertos a SSD degrada fuertemente el throughput y depende de la velocidad del almacenamiento; no apto para produccion interactiva con RAM ajustada.
- El rendimiento reportado (PPL, throughput) precede a la actualizacion de pesos MTP del 2026-12-07; las cifras de velocidad pueden no reflejar el estado actual.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y el codigo de procesamiento deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-3.0bpw
- Variante 4.5 bpw: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 MoE en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Runtime oMLX: no disponible en la informacion proporcionada
- Paper de RCO: no disponible en la informacion proporcionada
