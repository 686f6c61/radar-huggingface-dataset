# Hooshaai/llava-qwen-0.5b-flash-attention3-scienceqa

## Resumen

`llava-qwen-0.5b-flash-attention3-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor Hooshaai dentro del ecosistema NeuralOps. El modelo combina un torre de vision SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), y ha sido sometido a una "cirugia de atencion" que sustituye el mecanismo de atencion en 18 de las 24 capas por el operador `flash_attention3` (familia `fast_kernels`), dejando 6 capas ancla cuadraticas en los indices [3, 7, 11, 15, 19, 23].

El objetivo del checkpoint es doble: por un lado, servir como punto de partida experimental para evaluar el impacto de reemplazar atencion cuadratica por atencion exacta con kernels FlashAttention-3 en un VLM pequeno; por otro, demostrar un flujo de destilacion de conocimiento offline (NeuralOps Offline Representation Caching) que recupera buena parte del rendimiento del profesor tras la cirugia. El modelo se evalua sobre el subconjunto con imagenes de ScienceQA (validacion), alcanzando un 60,62 % de exactitud y una perplejidad de 2,41.

Es relevante ahora porque empaqueta los pesos modificados en un artefacto safetensors de 147,61 MB (frente a los 1,66 GB del base en FP16, una reduccion del 91,3 %), lo que facilita distribuir y reproducir experimentos de cirugia de atencion en GPUs de consumo (el entrenamiento se realizo en una RTX 3090 de 24 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA Interleave: SigLIP vision tower congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) |
| Parametros totales | no disponible (el modelo base se etiqueta como 0.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirurgico `attention_weights.safetensors`, 147,61 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA Interleave de `llava-hf/llava-interleave-qwen-0.5b-hf`: torre de vision SigLIP congelada de 27 capas, proyector multimodal MLP de dos capas y decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. Sobre esa base, NeuralOps aplica una "cirugia de atencion" en 18 de las 24 capas del decodificador, sustituyendo la atencion estandar por el operador `flash_attention3` (atencion multi-cabeza exacta con kernels FlashAttention-3) segun un esquema `hybrid_3_1`. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) se mantienen como anclas cuadraticas. Permanece congelado todo el `vision_tower.*`, el `multi_modal_projector.*`, los MLP del decodificador y los embeddings; solo se guardan las atenciones modificadas de esas 18 capas y los layernorm del decodificador.

El entrenamiento se realizo mediante destilacion de conocimiento offline con la arquitectura NeuralOps Offline Representation Caching (§21.1), sobre el dataset `derek-thomas/ScienceQA`. Se ejecutaron 237 pasos de optimizacion (90 en Stage 1 y 147 en Stage 2) en 120,3 segundos sobre una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 17.708 MB y 0 MB de VRAM del profesor en GPU gracias al cacheo offline de representaciones. El checkpoint final incluye un `surgical_manifest.json` con la topologia de la cirugia y un `training_metrics.json` con las metricas de evaluacion y telemetria.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas de tipo STEM con imagen adjunta (subconjunto con imagenes de ScienceQA).
- Respuesta a preguntas de opcion multiple con formato de letra de opcion.
- Conversacion multimodal de un solo turno orientada a QA visual; la model card menciona formato conversacional y `chat_template.json`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Capacidades especiales: ninguna adicional declarada (sin modo thinking, sin audio).

## Casos de uso

- Evaluacion de investigacion sobre cirugia de atencion: el checkpoint sirve para medir el impacto de sustituir atencion cuadratica por FlashAttention-3 en 18 de 24 capas de un VLM pequeno, comparando directamente contra el baseline del profesor (63,75 % de exactitud) y contra el estado pre-destilacion (32,50 %).
- Destilacion offline en hardware de consumo: el flujo NeuralOps con cacheo de representaciones permite reproducir el entrenamiento completo en una RTX 3090 de 24 GB con 0 MB de VRAM del profesor, util para laboratorios sin acceso a GPU de datacenter.
- Prototipado de asistentes de QA educativo STEM: con 60,62 % de exactitud en ScienceQA, es adecuado para demos y prototipos de tutoria sobre preguntas con figura, no para despliegue en produccion sin validacion adicional.
- Distribucion ligera de checkpoints quirurgicos: el artefacto de 147,61 MB (frente a 1,66 GB del base) facilita empaquetar y compartir variantes experimentales en registros internos o pipelines de CI.
- Benchmarking de kernels de atencion: el operador `flash_attention3` registrado en la familia `fast_kernels` permite comparar latencia y perplejidad frente a atencion estandar en un modelo real con torre de vision.
- Base para experimentos de compresion hibrida: el esquema `hybrid_3_1` con 6 capas ancla cuadraticas sirve como referencia para estudiar el equilibrio entre coste computacional y fidelidad de representacion en VLMs de 0,5B.
- Generacion de respuestas de opcion multiple en pipelines de evaluacion automatica: el formato de salida con letra de opcion y el `chat_template.json` incluido simplifican la integracion en scripts de evaluacion de ScienceQA.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Teacher baseline | Pre-KD / Zero-shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (Image-Bearing STEM Subset, validation) | 63,75 | 32,50 | 60,62 | +28,12 |
| Perplexity en ScienceQA (Image-Bearing STEM Subset, validation) | 2,45 | 5,12 | 2,41 | -2,71 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base se etiqueta como 0.5B y el artefacto delta ocupa 147,61 MB en FP16. El entrenamiento registro un pico de 17.708 MB en una RTX 3090 de 24 GB.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) es la GPU usada y verificada por el autor para entrenamiento. Para inferencia no se especifican GPU recomendadas.
- Cabe en consumer GPU: si, segun la evidencia del autor (RTX 3090 de 24 GB para entrenamiento); no se detallan requisitos para GPUs de gama inferior.
- Opciones de despliegue: la model card usa la libreria `neuralops` con `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Solo se reporta duracion de entrenamiento (120,3 s para 237 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-flash-attention3-scienceqa` | 0.5B (etiqueta del base) | no disponible | 60,62 % accuracy; PPL 2,41 | MIT | Hugging Face (65 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/teacher) | 0.5B | no disponible | 63,75 % accuracy; PPL 2,45 | no disponible en la informacion | Hugging Face |
| Otros VLMs de ~0.5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo en la model card.
- Riesgo de alucinacion: presente como en cualquier VLM; la exactitud de 60,62 % en ScienceQA indica que aproximadamente 4 de cada 10 respuestas son incorrectas en ese subconjunto.
- Limitaciones de contexto o idioma: el modelo solo declara ingles; la longitud de contexto no esta disponible.
- Restricciones de licencia: licencia MIT, con enlace a `https://github.com/tahamajs/NeuralOps/blob/main/LICENSE`; permite uso comercial segun los terminos MIT, aunque el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia no detallada aqui.
- Caveats para produccion: los resultados de benchmarks estan marcados como `verified: false` por el autor; el checkpoint es un delta quirurgico que requiere la libreria `neuralops` (`load_surgeried_model`) y no un `transformers` estandar; el modelo esta orientado a investigacion sobre atencion y destilacion, no a despliegue en produccion; el esquema `hybrid_3_1` deja 6 capas cuadraticas, por lo que no es un modelo completamente lineal en atencion.
- El repositorio tiene un tamano de 0,2 GB y 65 descargas, sin likes; la adopcion y validacion por terceros es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-flash-attention3-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Implementacion del operador FlashAttention-3 en NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/flash_attention3.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
