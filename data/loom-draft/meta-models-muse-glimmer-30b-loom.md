# loom-draft/meta-models-Muse-Glimmer-30B-loom

## Resumen

Muse-Glimmer-30B (Q4_K_XL) para AMD Loom es un paquete de inferencia en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `meta-models/Muse-Glimmer-30B-GGUF`, en concreto del fichero `Muse-Glimmer-30B-KQuant-Dynamic-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y su objetivo es servir el modelo sobre GPUs AMD mediante el runtime `hrx-loom` / `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`).

El paquete no incluye pesos nuevos ni un ajuste fino: es una traducción del GGUF a programas Loom generados automáticamente (sin LLM en el bucle) y una tarjeta de configuración. Su relevancia es de nicho: permite ejecutar un modelo de 30B cuantizado en Q4_K_XL sobre hardware AMD (el autor menciona Strix Halo, gfx1151) fuera del ecosistema llama.cpp, aunque el propio autor advierte de que se trata de un runtime en borrador y de que las mediciones de rendimiento y las puertas de corrección todavía no se han vuelto a medir.

La información disponible sobre el modelo subyacente (arquitectura, datos de entrenamiento, benchmarks) es muy limitada: la model card solo describe el empaquetado Loom, no las características del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (según el nombre del modelo; no se detalla en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (según la card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_XL (KQuant Dynamic), según el fichero GGUF de origen |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas Loom (`.loom`) + `model.json` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base en la documentación disponible. El paquete Loom no aporta detalles sobre el transformer subyacente, el número de capas, la atención, ni si emplea mezcla de expertos. Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí describe la card es el proceso de empaquetado: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` y `weights.loom` a partir del GGUF `Muse-Glimmer-30B-KQuant-Dynamic-Q4_K_XL.gguf`, compilados contra `ROCm/hrx-system` (commit `4804a0259e`). El runtime incluye backports propios y requiere compilar `loom-serve` desde ese mismo commit, ya que la versión publicada `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo. El paquete expone una API estilo OpenAI, con un límite de 1 petición concurrente y 4.096 tokens máximos de salida por defecto (preset `max_tokens`).

## Capacidades

- Generación de texto conversacional mediante `/v1/chat/completions` con formato compatible con OpenAI.
- Contexto de hasta 40.960 tokens por petición.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling: estado "no determinado" en la card (no hay evidencia de que funcione).
- Razonamiento / modo thinking: no aplicable según la card.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada en Loom, aunque el modelo original sí la admite (según la propia card).
- Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".

## Casos de uso

- Asistente conversacional local sobre GPU AMD: el paquete permite servir un modelo de 30B cuantizado en Q4_K_XL con una API compatible con OpenAI, útil para prototipos de chat en máquinas con Strix Halo (gfx1151) sin depender de CUDA.
- Evaluación del runtime Loom frente a llama.cpp: la card define puertas de corrección (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`) pensadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; el paquete sirve como banco de pruebas para desarrolladores del ecosistema.
- Procesamiento de documentos largos de hasta 40k tokens: el límite de contexto por petición permite resumir o analizar documentos extensos en una sola llamada, siempre que el rendimiento del runtime sea aceptable.
- Integración en pipelines con interfaz OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores que ya hablan el protocolo de OpenAI sin cambiar el código de integración.
- Desarrollo de herramientas para el ecosistema Loom/Lemonade: el paquete incluye `model.json`, `tokenizer.json`, `llm_config.json` e `info.json`, lo que facilita construir y validar utilidades de empaquetado y despliegue.
- Experimentación con cuantización Q4_K_XL en hardware de consumo AMD: permite medir el impacto de la cuantización dinámica KQuant en calidad y velocidad sobre una GPU integrada de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card indica explícitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 30B en Q4_K_XL ocupa aproximadamente 17-19 GB de pesos, pero la card no confirma la cifra ni el overhead del runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según las referencias de la card.
- GPU recomendadas: no se listan A100, H100 ni RTX 4090; el paquete está orientado a AMD vía `amdgpu://` y ROCm/hrx-system.
- Compatibilidad con GPU de consumo: el autor apunta a Strix Halo (GPU integrada de gama alta con memoria unificada); no hay datos para otras GPU de consumo.
- Despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port`) o Lemonade mediante `lemonade pull`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de ejecución: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de rendimiento) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles (no re-medidos).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan compararlo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revisión concreta de `hrx-system` con backports; `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlos todavía. Es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; no hay garantía de que la salida coincida con llama.cpp.
- Tool calling y muestreo sin determinar: no hay confirmación de que funcionen ni de que respeten temperature, top_k, seed o penalizaciones.
- Sin soporte de imagen en Loom, aunque el modelo original sí lo admite; la funcionalidad de visión queda fuera del paquete.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en producción con carga concurrente.
- Sin datos de idiomas ni de sesgos del modelo base; no se puede evaluar su comportamiento multilingüe ni su alineación.
- Riesgo de alucinación: no evaluado en la información disponible; al no haber benchmarks ni puertas de corrección medidas, no hay evidencia de calidad.
- Licencia MIT en el paquete, pero conviene verificar la licencia del checkpoint base `meta-models/Muse-Glimmer-30B-GGUF` antes de uso comercial.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-15): paquete recién publicado y sin validación comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/meta-models-Muse-Glimmer-30B-loom
- Checkpoint base: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Repositorio loom-port (commit referenciado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
