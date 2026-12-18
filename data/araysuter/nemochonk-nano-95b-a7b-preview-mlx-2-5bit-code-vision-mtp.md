# araysuter/NemoChonk-Nano-95B-A7B-Preview-MLX-2.5bit-Code-Vision-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-2.5bit-Code-Vision-MTP es una conversión experimental a MLX de 2,5 bits del modelo Mistral 5 Nano Preview (95B-A7B), publicada por el usuario araysuter para ejecución en Apple Silicon. El modelo base es un Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales con 7.000 millones activos por token, y esta variante mantiene la capacidad de visión (entrada de texto e imagen fija, salida de texto), la decodificación especulativa mediante MTP y un calibrado orientado a código.

La conversión emplea una mezcla de precisión: de los 512 expertos enrutados en cada una de las 28 capas MoE principales, 128 conservan los pesos MXFP4 originales y 384 usan una cuantización afín de 2 bits, lo que da una media de 2,5 bits por peso enrutado (2,9375 bits efectivos contando escalas). El checkpoint contiene 1.849 tensores en 11 shards, con 40,64 GiB de datos de tensor. Requiere el soporte `mistral_large5` de oMLX PR 6567 y un cargador específico (`run_mlx.py` y `mixed.py`) porque los tensores de expertos divididos no se pueden cargar con los loaders estándar de MLX.

Es relevante porque demuestra que es posible reducir un MoE de 95B a ~40 GiB en Apple Silicon manteniendo visión y decodificación especulativa, con mejoras medibles en tareas de código frente a una conversión pura de 2 bits (hasta +10,4 puntos porcentuales en HumanEval con instrucciones), aunque sin fine-tuning y con limitaciones importantes de licencia y de soporte experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con 28 capas MoE principales, encoder de visión, merger y adapter, y cabezas MTP para decodificación especulativa |
| Parametros totales | 95B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | 7B (A7B, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla de precisión: MXFP4 para 128 de 512 expertos enrutados por capa, afín de 2 bits para los 384 restantes (2,5 bits de media, 2,9375 bits efectivos con escalas), afín de 8 bits para proyecciones y embeddings del LLM, MXFP4 para expertos MTP, precisión de origen para encoder de imagen, merger, adapter, routing y normalización |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (MLX), 1.849 tensores en 11 shards, 40,64 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de Mistral con 28 capas MoE principales; cada token selecciona 10 expertos por capa mediante un router aprendido sobre un total de 512 expertos enrutados. Incorpora un encoder de visión con merger y adapter para procesar imágenes fijas junto a texto, y cabezas MTP (multi-token prediction) que habilitan decodificación especulativa. La conversión a MLX no incluye fine-tuning: es una recalibración de pesos orientada a código que decide qué expertos conservan MXFP4 y cuáles pasan a cuantización afín de 2 bits.

El proceso de cuantización mantiene la precisión de origen en el encoder de imagen, el merger, el adapter, los tensores de routing y las normalizaciones, y aplica 8 bits afines a las proyecciones y embeddings grandes del LLM. Los expertos MTP permanecen en MXFP4. Según el autor, la selección de expertos y la precisión de los pesos cambiaron simultáneamente, por lo que el experimento no permite aislar cuánto del beneficio proviene de la selección basada en código y cuánto de almacenar más bits; no hay un control MXFP4 aleatorio. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato image-text-to-text: acepta texto e imágenes fijas como entrada y produce texto.
- Generación y completado de código Python, evaluado en HumanEval y HumanEval+ con resultados medibles.
- Razonamiento en modo "thinking" con bloque de pensamiento vacío precargado en el prompt de instrucciones (etiquetas think).
- Razonamiento de opción múltiple zero-shot en dominios STEM (ARC-Challenge, MMLU de matemáticas, física e informática de instituto y universidad).
- Decodificación especulativa mediante cabezas MTP (depth-three en las evaluaciones del autor).
- Capacidad de visión limitada a imágenes fijas; no se documenta soporte de vídeo ni audio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor indica que la edición de repositorios y el uso de herramientas quedan sin probar.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de código local en Mac con Apple Silicon: el modelo puede generar funciones Python completas a partir de docstrings y stubs, con 148/164 tareas resueltas en HumanEval con instrucciones, lo que lo hace útil para autocompletado y generación de código en entornos de desarrollo sin conexión.
- Prototipado de agentes de visión en local: al aceptar imágenes fijas y texto, permite construir asistentes que describan capturas de pantalla, diagramas o documentos escaneados en un portátil con memoria unificada, sin depender de APIs externas.
- Evaluación de cuantizaciones en investigación: el checkpoint y los scripts de evaluación permiten reproducir comparativas de precisión (2 bits frente a mezcla de código) y estudiar el impacto de la selección de expertos en modelos MoE.
- Razonamiento STEM en entornos con privacidad: con 202/256 en ARC-Challenge y 158/256 en MMLU STEM, puede usarse para responder preguntas de opción múltiple en contextos donde los datos no pueden salir del dispositivo.
- Generación de código en pipelines de CI/CD: aunque el tool calling no está documentado, el modelo puede integrarse como paso de generación de parches o tests a partir de stubs y docstrings en un runner macOS con MLX.
- Investigación sobre decodificación especulativa: las cabezas MTP y la configuración de depth-three permiten experimentar con aceleración de inferencia en modelos MoE cuantizados.
- Educación y demostraciones: su tamaño (~40 GiB) y soporte de visión lo hacen viable para demostrar modelos de 95B en hardware de consumo de gama alta Apple, algo inviable con pesos en BF16.

## Benchmarks y rendimiento

Los datos proceden de comparaciones locales del autor entre esta conversión (Code mix) y una conversión previa de 2 bits, con prompt y grader personalizados. No se evaluó el modelo fuente ni versiones alojadas.

| Evaluación | 2 bits | Code mix | Cambio |
|---|---:|---:|---:|
| HumanEval con instrucciones | 131/164 | 148/164 | +10,4 pp |
| Tests expandidos con instrucciones | 122/163 | 139/163 | +10,4 pp |
| HumanEval completion crudo | 47/164 | 53/164 | +3,7 pp |
| Tests expandidos en completion crudo | 40/163 | 49/163 | +5,5 pp |
| Subconjunto ARC-Challenge | 193/256 | 202/256 | +3,5 pp |
| Subconjunto MMLU STEM | 141/256 | 158/256 | +6,6 pp |

En HumanEval con instrucciones, la mezcla de código resolvió 24 tareas nuevas y perdió 7 previamente resueltas; el intervalo bootstrap pareado al 95 % es +3,7 a +17,1 pp (50.000 remuestreos). En los tests expandidos, 25 nuevas y 8 perdidas, con intervalo +3,7 a +17,2 pp. Las evaluaciones de opción múltiple usaron 256 preguntas fijas de ARC-Challenge y 64 por dominio MMLU (matemáticas, física e informática de instituto y universidad), zero-shot, con hasta 256 tokens de prompt. Las pruebas de código se ejecutaron en Python 3.14 aislado con límite de 2 segundos por tarea (15 segundos para la tarea 139); la tarea 32 se excluyó de los tests expandidos porque su checker falla en la referencia. Los problemas públicos pueden aparecer en el pretraining.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 40,64 GiB de datos de tensor en 11 shards; la inferencia necesita además memoria para el contexto KV y el runtime de MLX, por lo que se recomienda al menos 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon de gama alta (M-series Pro/Max/Ultra con 64 GB o más). No está pensado para GPU NVIDIA; el formato es MLX y requiere el soporte `mistral_large5` de oMLX PR 6567.
- Cabe en GPU de consumo: solo en Apple Silicon con memoria unificada suficiente; no en GPUs de consumo con VRAM discreta estándar (24 GB o menos).
- Opciones de despliegue: MLX con el cargador incluido (`run_mlx.py` y `mixed.py`) y la revisión fijada de oMLX PR 6567. Los loaders estándar de MLX no pueden inferir el layout de los tensores de expertos divididos. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las evaluaciones usaron decodificación especulativa depth-three con tope de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-2.5bit-Code-Vision-MTP | 95B totales / 7B activos | no disponible | 148/164 HumanEval con instrucciones; 202/256 ARC-Challenge; 158/256 MMLU STEM (evaluaciones locales) | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX, 0 descargas |
| NemoChonk-Nano-95B-A7B-Preview-MLX-2bit-Vision-MTP | 95B totales / 7B activos | no disponible | 131/164 HumanEval con instrucciones; 193/256 ARC-Challenge; 141/256 MMLU STEM | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | no evaluado en esta comparativa | mistral-5-ecosystem-open-weight-license | Hugging Face |

La comparativa directa con modelos de otros proveedores del mismo tamaño no está disponible en la información proporcionada. La única comparación con datos es frente a la conversión de 2 bits del mismo autor, que esta variante supera en todas las tareas evaluadas.

## Limitaciones y advertencias

- Conversión experimental y comunitaria: no es un modelo oficial de Mistral y no incluye fine-tuning; los resultados dependen del cargador y la revisión fijada de oMLX PR 6567.
- Licencia: mistral-5-ecosystem-open-weight-license con cláusulas "other"; hay que revisar LICENSE.md antes de cualquier uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de seguridad; el autor advierte que los problemas públicos de HumanEval pueden estar en el pretraining.
- Formato de prompt sensible: en completion crudo, el modelo emitió un `pass` vacío en 75 de 164 tareas con 2 bits y 43 con la mezcla de código; el formato del prompt afecta mucho al resultado.
- Capacidades sin probar: edición de repositorios, uso de herramientas y agentes multi-paso no están evaluados.
- Idiomas y contexto: no disponibles; no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- Hardware restringido: requiere Apple Silicon con memoria unificada alta y un runtime MLX específico; no hay soporte documentado para ecosistemas CUDA.
- La mejora de rendimiento no se puede atribuir de forma aislada a la selección de expertos por código, ya que la precisión de los pesos cambió al mismo tiempo y no hay control aleatorio MXFP4.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/araysuter/NemoChonk-Nano-95B-A7B-Preview-MLX-2.5bit-Code-Vision-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversión previa de 2 bits: https://huggingface.co/araysuter/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit-Vision-MTP
- oMLX PR 6567: https://github.com/jundot/omlx/pull/6567
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Licencia: LICENSE.md en el repositorio del modelo
