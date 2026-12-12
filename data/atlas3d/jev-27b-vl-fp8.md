# Atlas3D/JEV-27B-VL-FP8

## Resumen
JEV-27B-VL-FP8 es una cuantización en FP8 del modelo multimodal JEV-27B-VL, publicada por Atlas3D a partir del checkpoint en bf16 de autotrust. El modelo base es un transformer híbrido de tipo `qwen3_5` con 27.781.427.952 parámetros (unos 27,8 mil millones), orientado a tareas de decisión estructurada (System 1) y generación de texto libre (System 2) sobre entradas de imagen y texto. Esta versión concreta reduce el peso de los safetensors de 51,75 GiB (bf16) a 34,25 GiB mediante cuantización de pesos en 8 bits con activaciones dinámicas por token.

La relevancia de esta ficha radica en que el autor documenta de forma explícita y poco habitual qué ha medido y qué no. La model card incluye una tabla de "condiciones de falsación" con afirmaciones verificables sobre el esquema de cuantización, los hashes de los ficheros de origen y el tamaño indexado de los shards, además de reconocer que la paridad funcional frente al modelo bf16 solo se ha comprobado parcialmente en el endpoint de decisión `/v1/decide` (299/308 decisiones con la misma opción principal, un 97,1 %).

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para servirse con vLLM sobre GPUs con soporte FP8 nativo (Ada, Hopper o Blackwell). No se han publicado datos sobre idiomas soportados, benchmarks estándar ni rendimiento en producción, por lo que su evaluación debe hacerse con cautela y verificando la paridad en el dominio de uso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (familia `qwen3_5`), con capas de atención completa y bloques `linear_attn`; incluye torre visual y módulo MTP (multi-token prediction) |
| Parametros totales | 27.781.427.952 (unos 27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8_DYNAMIC (W8A8, `compressed-tensors`): pesos 8 bits simétricos por canal y activaciones de entrada dinámicas por token; 256 capas Linear cuantizadas (192 MLP en 64 capas + 64 de atención completa en 16 capas `full_attention`); se mantienen en bf16 `visual`, `linear_attn`, `embed_tokens`, `lm_head`, `mtp` y el adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards de modelo, 33,46 GiB, más `model_mtp.safetensors` de 0,79 GiB; índice total de 36.778.293.216 bytes, 34,25 GiB); incluye `adapter_vllm/adapter_model.safetensors` (451.501.776 bytes) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia `qwen3_5` y combina capas de atención completa con bloques de atención lineal (`linear_attn`), una torre visual para entradas de imagen y un módulo de predicción multi-token (`model_mtp.safetensors`). La cuantización se ha aplicado con `llm-compressor` 0.14.0 y `compressed-tensors` 0.19.0 sobre 256 capas Linear del modelo de lenguaje, dejando en bf16 los componentes sensibles a la precisión (visión, atención lineal, embeddings, cabeza de salida, MTP y el adaptador). El `quantization_run.json` fija los hashes SHA-256 de la configuración y del índice del checkpoint de origen en bf16, lo que permite verificar la procedencia.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo incluye un adaptador LoRA (`adapter_vllm/`) que se sirve junto con los pesos cuantizados. La calibración de temperaturas post-cuantización (`calibration.json`: `noul: 1.0143`, `choice: 1.0161`, `score: 1.0036`) se copió byte a byte del checkpoint bf16 y no se reajustó tras la cuantización, por lo que el error de calibración ECE/KL posterior es una incógnita reconocida por el autor.

## Capacidades
- Generación de texto libre (System 2) sobre entradas de texto e imagen.
- Decisión estructurada (System 1) mediante el endpoint `/v1/decide`, con tipos de consulta `noul`, `score` y `choice`.
- Procesamiento multimodal imagen-texto (`pipeline_tag: image-text-to-text`), con torre visual en bf16.
- Predicción multi-token (MTP) mediante `model_mtp.safetensors`; el autor indica que la tasa de aceptación y la ganancia de velocidad no están medidas.
- Soporte de adaptador LoRA servido con vLLM.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Clasificación y decisión automatizada con opciones acotadas: el endpoint `/v1/decide` devuelve la opción elegida y las probabilidades por opción, lo que permite integrarlo en sistemas de enrutamiento o triaje donde se necesita una decisión reproducible y auditable. El autor solo ha validado paridad con hasta 16 opciones, por lo que conviene limitar el número de alternativas.
- Verificación de paridad antes de migrar de bf16 a FP8: dado que la model card documenta 299/308 coincidencias y un desplazamiento máximo de probabilidad de 0,061, un equipo puede replicar ese conjunto de estados y comprobar si la cuantización es aceptable para su dominio antes de desplegar.
- Asistencia multimodal con imagen y texto: la torre visual se mantiene en bf16, de modo que tareas como describir una captura, responder preguntas sobre una figura o extraer información de una imagen pueden servirse con menor huella de memoria que el checkpoint original.
- Servicio de inferencia con vLLM en infraestructura con FP8: al estar empaquetado con `library_name: vllm` y pesos `compressed-tensors`, encaja en clústeres con GPUs Ada, Hopper o Blackwell donde se quiera reducir el uso de VRAM frente a los 51,75 GiB del bf16.
- Investigación sobre cuantización: la tabla de condiciones de falsación y los hashes de origen permiten reproducir el pipeline de cuantización y contrastar afirmaciones sobre el esquema W8A8, el conjunto de capas ignoradas y el tamaño de los shards.
- Prototipado de agentes de decisión con adaptador LoRA: el repositorio incluye `adapter_vllm/`, lo que facilita experimentar con ajustes específicos de dominio sin recuantizar el modelo completo.
- Evaluación comparativa de robustez post-cuantización: el desajuste del 2,9 % en la opción principal y los desplazamientos de hasta 0,061 sirven como caso de estudio para medir el impacto de FP8 en tareas de clasificación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de evaluación es la paridad del endpoint System 1 frente al modelo bf16:

| Metrica | Resultado | Estado |
|---|---|---|
| Coincidencia en opción principal (`/v1/decide`) | 299/308 (97,1 %) | Reportado por el autor, no reproducible con artefactos del repo |
| Desplazamiento máximo de probabilidad por opción | 0,061 | Reportado por el autor |
| Escenarios de sanidad | 6/6 | Reportado por el autor |
| Desacuerdos observados | 9/308 (2,9 %) | Reportado por el autor |
| Calidad de generación System 2 | no medida | Reconocido por el autor |
| Paridad multimodal independiente (imagen/vídeo) | no medida | Reconocido por el autor |
| Throughput y latencia en runtime | no medidos | Reconocido por el autor |
| VRAM pico | no medida | Reconocido por el autor |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, los pesos indexados suman 34,25 GiB (36.778.293.216 bytes), a los que hay que añadir la caché KV, el adaptador LoRA (unos 0,43 GiB) y el margen de runtime; en la práctica se necesita una GPU con al menos 48 GB para servirlo con comodidad, aunque el autor no confirma cifras.
- GPU recomendadas: el autor solo establece compatibilidad con GPUs con soporte FP8 nativo, es decir, arquitecturas Ada, Hopper o Blackwell. No se ha verificado el funcionamiento en GPUs anteriores a Ada.
- Cabe en GPU de consumo: no confirmado. Una RTX 4090 (24 GB) no tiene capacidad suficiente para los 34,25 GiB de pesos; no se dispone de datos para otras GPU de consumo.
- Opciones de despliegue: vLLM, con el script `serve_decide.py` incluido (protocolo `jev27-bare-v1`, 9.599 bytes). El stack fijado en `quantization_run.json` es `vllm 0.30.1rc1.dev557+gf7999d2e4`, `torch 2.14.0`, `transformers 5.17.0`, `llmcompressor 0.14.0` y `compressed-tensors 0.19.0`. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor reconoce que el rendimiento en runtime y la ganancia de MTP no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Atlas3D/JEV-27B-VL-FP8 | 27,8 mil millones | no disponible | FP8_DYNAMIC (W8A8) | Apache 2.0 | Objeto de esta ficha; paridad System 1 del 97,1 % frente a bf16 |
| autotrust/JEV-27B-VL (bf16) | 27,8 mil millones | no disponible | bf16 | Apache 2.0 (segun el repo derivado) | Modelo base; 51,75 GiB indexados; referencia de paridad |
| autotrust/AutoTrust-Decider-Pro-Vision-27B | 27,8 mil millones (misma familia) | no disponible | bf16 | no disponible | Checkpoint de origen citado en los tags; `serve_decide.py` upstream de 23.030 bytes con parámetros adicionales |

No se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; la calidad de la generación libre (System 2) no se ha medido tras la cuantización.
- Paridad parcial: 9 de 308 decisiones de System 1 discreparon en la opción principal frente a bf16, con desplazamientos de probabilidad de hasta 0,061. El autor advierte que este comportamiento no puede extrapolarse a estados fuera de distribución ni a fronteras de decisión de mayor riesgo.
- Artefactos de evaluación no incluidos: el arnés de evaluación, los 308 estados de decisión, los 6 escenarios de sanidad, los desgloses por tipo e imagen/texto, el modelo de GPU y los logs crudos no están en el repositorio, por lo que las cifras de paridad son solo declaraciones del autor.
- Calibración no reajustada: `calibration.json` se copió del checkpoint bf16 y no se recalculó tras la cuantización; el error de calibración ECE/KL posterior es desconocido.
- Código de servidor desactualizado: el `serve_decide.py` incluido solo acepta `{kind, state, question, options}` y carece de parámetros del script upstream (`strategy`, `thinking` adaptativo, `threshold`, `chat_template_kwargs`, `reasoning_effort`, `think_budget`, `return_reasoning`, `debug`). El autor marca como falsificada la afirmación de que la API upstream "aplica sin cambios".
- Acoplamiento de versiones: el script engancha un entrypoint interno de vLLM (`vllm.entrypoints.launchers.api_server.entry`) y fija una build de desarrollo; no se ha establecido compatibilidad con otros stacks de vLLM, CUDA o drivers, ni con GPUs anteriores a Ada.
- Capacidades sin medir: generación libre, paridad multimodal independiente, comportamiento con más de 16 opciones, aceptación y velocidad de MTP, throughput, latencia y VRAM pico.
- Idiomas y contexto: no disponibles, lo que impide garantizar un rendimiento multilingüe o conversaciones de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el checkpoint de origen mantiene la misma licencia y conservar los avisos correspondientes.
- Etiquetas think: la model card menciona parámetros de razonamiento (`thinking`, `reasoning_effort`, `think_budget`) en el script upstream, pero el script incluido en este repositorio no los expone.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Atlas3D/JEV-27B-VL-FP8
- Modelo base: https://huggingface.co/autotrust/JEV-27B-VL
- Checkpoint de origen citado en los tags: https://huggingface.co/autotrust/AutoTrust-Decider-Pro-Vision-27B (commit `9e53b8a8`)
- Repositorio de `llm-compressor`: https://github.com/vllm-project/llm-compressor
- Repositorio de `compressed-tensors`: https://github.com/neuralmagic/compressed-tensors
- Documentación de vLLM: https://docs.vllm.ai
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
