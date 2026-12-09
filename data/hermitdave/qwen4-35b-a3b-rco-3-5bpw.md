# hermitdave/Qwen4-35B-A3B-RCO-3.5bpw

## Resumen

Qwen4-35B-A3B-RCO-3.5bpw es una cuantización mixta de precisión del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave (hermitdave en Hugging Face) bajo licencia Apache 2.0. Se trata de un checkpoint en formato MLX empaquetado (affine) pensado para ejecutarse en Apple Silicon, con un ancho de bits medio de 3,5 bpw nominal (3,5053 bpw medidos) y una asignación RCO (routed experts uniformes a 3 bits, módulos no-expert con boost de sensibilidad, refit LSQ ponderado por imatrix). El modelo base es un VLM MoE de la familia Qwen4 con arquitectura `qwen4_exp` (`qwen4_moe` conditional generation), 35B parámetros totales y aproximadamente 3B activos por token (256 expertos enrutados, top-8), 40 capas más una capa MTP (multi-token prediction).

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 35B con capacidades de visión y texto en equipos Apple Silicon con memoria unificada a partir de 16 GB (con offload), o 32-48 GB en configuraciones residentes; por otro, documenta con detalle las peculiaridades de empaquetado (PLE n-gram tables, hyper-connections, MTP) que condicionan el despliegue en oMLX y mlx-lm. El checkpoint mide 31,0 GB de pesos y el repo ocupa 41,9 GB, con 239 descargas y 1 like en el momento de la consulta.

Es importante señalar que se trata de un artefacto de cuantización, no de un modelo entrenado desde cero: las capacidades heredadas son las del modelo base Qwen4-35B-A3B, y la model card del autor no documenta el proceso de entrenamiento del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con VLM (`qwen4_exp` / `qwen4_moe` conditional generation), 40 capas + 1 capa MTP |
| Parámetros totales | 57.077.541.523 (según safetensors del repo); el autor declara 35B totales y ~3B activos |
| Parámetros activos | ~3B (256 expertos enrutados, top-8 por token) |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona estimaciones de KV cache hasta 32k) |
| Tipos de cuantización | RCO mixed-precision affine, group_size 64 (PLE shards group 32), imatrix-weighted LSQ refit; 3,5 bpw nominal (3,5053 bpw medidos); atención recuantizada a 8-bit/g64 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX packed affine, safetensors, layout runtime oMLX (VLM); compatible con mlx-lm (ruta texto) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo Qwen4-35B-A3B, un MoE multimodal de la familia Qwen4 con arquitectura `qwen4_exp`. El backbone consta de 40 capas con hidden size 2048, 256 expertos enrutados con activación top-8 por token (unos 3B parámetros activos) y una capa adicional de predicción multi-token (MTP) con profundidad fija 1, medida por el autor. Incluye tablas PLE (n-gram embeddings) de 12,8 GB, expertos enrutados de 14,5 GB y 3,6 GB para atención, embeddings, hyper-connectors, visión y MTP. El total del checkpoint es de 31,0 GB.

La cuantización RCO aplica una asignación mixta: expertos uniformes a 3 bits, módulos no-expert con boost de sensibilidad y refit LSQ ponderado por imatrix. Las proyecciones de atención se recuantizan a 8-bit con group size 64 (205 tensores) para corregir el fallback por defecto a 4 bits. Las escalas y sesgos se almacenan en BF16 nativo (`--scale-dtype bfloat16`), lo que habilita la elegibilidad de `hc_fused`. El repo incluye ficheros de procesador (`processing_qwen4.py`, `qwen4_detector.py`) y configuraciones para oMLX y mlx-lm. La model card no documenta el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF/DPO; esa información correspondería a la ficha del modelo original Qwen/Qwen4-35B-A3B.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con validación de probes de color sólido (rojo/azul 224×224) respondidas correctamente tanto en mlx-vlm como vía oMLX `/v1/chat/completions`.
- Predicción multi-token (MTP) con profundidad 1, que puede acelerar la decodificación en oMLX.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (depende del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo puede cargarse en oMLX 0.8.5+ o en mlx-lm con soporte Qwen4 MoE (PR #2140) para ejecutar un VLM de 35B en Macs con memoria unificada de 32-48 GB, gracias a la cuantización a 3,5 bpw y al offload de PLE y expertos.
- Análisis de imágenes con descripción textual: mediante el procesador `Qwen4VLProcessor` incluido, se pueden enviar peticiones con partes `image_url` a `/v1/chat/completions` para tareas de captioning, VQA o inspección visual simple.
- Prototipado de asistentes multimodales en local: con contexto de hasta 32k estimado para KV cache, el modelo sirve para conversaciones multi-turno con imágenes intercaladas sin depender de APIs externas.
- Evaluación de cuantizaciones: el repo incluye `validation/` con métricas de fidelidad (PPL, KL, zero-shot) que permiten comparar la pérdida de calidad frente al modelo BF16 y frente a otras cuantizaciones (oQ4e-mtp de mlx-community).
- Despliegue en entornos con RAM limitada: con `moe_expert_offload_enabled` y `moe_expert_offload_resident_fraction: 0.25`, el modelo cabe en 16 GB estimados, adecuado para Macs de gama media que necesiten ejecutar un MoE multimodal aunque sea con latencia storage-bound.
- Investigación en eficiencia de inferencia: la combinación de PLE SSD offload, expert offload y MTP permite estudiar trade-offs entre memoria, latencia y throughput en hardware Apple Silicon.
- Generación de código y texto técnico: aunque no se documentan benchmarks específicos en esta ficha, el modelo base Qwen4-35B-A3B es un MoE de propósito general; conviene validar HumanEval/GSM8K sobre el checkpoint cuantizado antes de usarlo en producción.

## Benchmarks y rendimiento

Datos medidos por el autor sobre el checkpoint cuantizado (no sobre el modelo base):

| Métrica | Valor |
|---|---|
| WikiText-2 PPL (corpus completo) | 7,7326 |
| PPL del teacher BF16 | 9,3727 |
| PPL del cuantizado (8×510 tokens) | 10,2166 |
| KL vs teacher BF16 | 0,2709 |
| Top-1 agreement vs teacher | 78,48% |
| Arc Challenge (zero-shot, limit 400) | 0,5775 |
| Arc Easy (zero-shot, limit 400) | 0,8200 |
| Hellaswag (zero-shot, limit 400) | 0,5050 |
| Winogrande (zero-shot, limit 400) | 0,5675 |
| MMLU (zero-shot, limit 400) | 0,5400 |

No se han publicado en la información disponible resultados de benchmarks del modelo base Qwen4-35B-A3B ni comparativas numéricas detalladas frente a oQ4e-mtp más allá de la mención a que se usan los mismos protocolos (PPL WikiText-2 a ctx 2048 y KL frente al teacher BF16 en 8×510 tokens).

## Requisitos de hardware

- VRAM/RAM estimada (memoria unificada Apple Silicon, según el autor; incluye ~6 GB de headroom para KV cache ≤32k y workspace):
  - Totalmente residente: 31,0 GB de pesos, mínimo estimado 48 GB.
  - PLE SSD offload: 18,2 GB residentes, mínimo estimado 32 GB.
  - PLE + expert offload (25% expertos residentes): 7,2 GB residentes, mínimo estimado 16 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (M-series); no se documentan requisitos para A100, H100 ni RTX 4090 en la información disponible.
- ¿Cabe en GPU consumer? En GPUs NVIDIA consumer no se documenta soporte; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: oMLX 0.8.5+ (ruta VLM, con `model_type_override: vlm`, `trust_remote_code: true`, `mtp_enabled: true`) y mlx-lm con soporte Qwen4 MoE (PR #2140 lineage) para la ruta texto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos de forma publicada. El autor estima una penalización de decodificación <10-20% con PLE SSD offload y page cache caliente, y throughput single-digit a low-teens tok/s con expert offload sobre NVMe interno (estimación no medida). Las cifras de throughput son anteriores a la actualización de pesos MTP del 2026-12-07.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hermitdave/Qwen4-35B-A3B-RCO-3.5bpw | 35B totales / ~3B activos (57,08B en safetensors) | No disponible | RCO 3,5 bpw, MLX | apache-2.0 | Hugging Face, 239 descargas |
| hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw | 35B totales / ~3B activos | No disponible | RCO 4,5 bpw, MLX | apache-2.0 | Hugging Face (referenciado en la model card) |
| mlx-community oQ4e-mtp (Qwen4-35B-A3B) | 35B totales / ~3B activos | No disponible | 4-bit, MLX | No disponible | Hugging Face (referenciado en la model card) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | BF16 | apache-2.0 (según el repo derivado) | Hugging Face |

La comparativa numérica frente a oQ4e-mtp queda truncada en la información disponible; el autor indica que usa los mismos protocolos (PPL WikiText-2 a ctx 2048 y KL frente al teacher BF16 en 8×510 tokens), pero los valores concretos no se recogen en el extracto proporcionado.

## Limitaciones y advertencias

- Es un artefacto de cuantización: la pérdida de fidelidad frente al teacher BF16 es medible (KL 0,2709, top-1 78,48%, PPL 10,2166 frente a 9,3727 del teacher). No debe asumirse equivalencia con el modelo original.
- El uso de expert offload degrada el throughput de forma significativa (estimación del autor: single-digit a low-teens tok/s) y lo convierte en storage-bound; no apto para producción de baja latencia.
- El PLE SSD offload introduce una penalización de decodificación estimada (<10-20% con cache caliente) que puede crecer con cache fría o almacenamiento lento.
- El soporte en mlx-lm depende de una build con Qwen4 MoE (PR #2140 lineage) e index-based shard loading; no funciona en versiones upstream sin ese parche.
- El código de procesador personalizado requiere `trust_remote_code=True` tanto en modelo como en tokenizador, lo que implica ejecutar código del autor del repo.
- La model card no documenta sesgos conocidos, riesgos de alucinación específicos, ni restricciones adicionales de la licencia Apache 2.0 más allá de las estándar; tampoco detalla los idiomas soportados.
- El pipeline declarado es `image-text-to-text`, pero la validación visual documentada se limita a probes de color sólido; no hay evidencia publicada de rendimiento en tareas visuales complejas.
- El modelo base Qwen4-35B-A3B no está documentado en esta ficha (dataset, RLHF/DPO, contexto nativo); cualquier decisión de producción debe contrastarse con la ficha oficial del modelo base.
- Las cifras de throughput y latencia son estimaciones del autor, no medidas publicadas, y son anteriores a la actualización de pesos MTP del 2026-12-07.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4.5 bpw: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
- PR de mlx-lm para soporte Qwen4 MoE: ml-explore/mlx-lm PR #2140 (referenciado en la model card)
- oMLX 0.8.5+ (runtime referenciado en la model card; sin URL directa en la información disponible)
- Carpeta `validation/` del repo (métricas en formato legible por máquina)
