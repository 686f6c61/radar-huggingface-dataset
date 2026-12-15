# kroonen-ai/kai-decider-31b-gemma4

## Resumen

kai-decider-31b-gemma4 es un modelo de decisión desarrollado por kroonen-ai, construido como un fine-tune con LoRA del modelo google/gemma-4-31B-it (revisión `842da37`), fusionado posteriormente. A diferencia de un modelo generativo convencional, no escribe texto: lee un estado (en texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`), y devuelve una probabilidad para cada opción de cada pregunta, extraída de la distribución sobre el siguiente token correspondiente a las etiquetas de las opciones.

El modelo está pensado para tareas de clasificación y decisión estructurada con probabilidades calibradas: `decision.json` almacena una temperatura por tipo de pregunta (`choice` 1.02, `noul` 0.938, `score` 0.88), ajustada sobre un split de calibración reservado. Se entrenó con 117.870 filas de datos publicadas como `kroonen-ai/kai-decider-data`, con etiquetas procedentes de anotaciones gold o de construcción determinista, no de juicios de modelos. Fue creado para la White Circle Halo Competition y se distribuye bajo la licencia Muse Spark Open.

Su relevancia radica en ofrecer un modelo de decisión con salidas probabilísticas calibradas y soporte de endpoints dedicados (`POST /v1/systemone` en transformers serve, vLLM y SGLang), lo que lo diferencia de los LLM generativos usados como clasificadores mediante prompting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tipo Gemma 4, `AutoModelForImageTextToText`), fine-tune con LoRA fusionado sobre google/gemma-4-31B-it |
| Parametros totales | 31B (según el nombre del modelo y el modelo base; recuento no verificado en la información proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de vLLM y SGLang con `--max-model-len 32768` / `--context-length 32768`) |
| Tipos de cuantizacion | GGUF (repo rob-x-ai/kai-decider-31b-gemma4-GGUF), MLX 4-bit y 8-bit, NVFP4 (para NVIDIA Blackwell) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (licencia "other", enlace en el repo) |
| Formato de pesos | safetensors (repo de 62,6 GB), GGUF, MLX, NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de 31B parámetros, y se ha fine-tuneado con LoRA mediante la herramienta Halo (repositorio whitecircle/halo), con los adaptadores fusionados en el checkpoint final. La innovación principal no está en la arquitectura sino en la interfaz de decisión: el modelo no genera texto libre, sino que lee la distribución sobre el siguiente token restringida a las etiquetas de las opciones (A-Z, AA-ZZ, hasta 255 opciones por pregunta) y la convierte en probabilidades calibradas. El repo incluye `decision.json` y `decision_template.jinja`, que transformers 5.26 o posterior lee para construir el pipeline `decision`.

El entrenamiento se realizó sobre 117.870 filas en seis familias de datos, publicadas en `kroonen-ai/kai-decider-data`. Cada etiqueta proviene de anotaciones gold de datasets o de construcción determinista (el código que genera la fila fija la etiqueta), no de juicios de modelos. Un profesor (Muse Spark Open en Baseten) redacta el texto de los escenarios sintéticos a partir de una especificación, y una segunda llamada al profesor elimina (el texto de la model card se corta en ese punto). No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decisión estructurada: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Salidas probabilísticas calibradas con temperaturas ajustadas por tipo de pregunta.
- Entrada de estado en texto libre o JSON, con múltiples preguntas por petición.
- Hasta 255 opciones por pregunta (etiquetas A-Z, AA-ZZ).
- Soporte de imágenes en la entrada (pipeline `image-text-to-text` en los tags del repo).
- Sin generación de texto: el modelo no produce respuestas verbales, solo probabilidades.
- Integración con endpoints `POST /v1/systemone` en transformers serve, vLLM 0.35.0 y SGLang 1.0.0.
- No se menciona soporte de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Clasificación de facturas y alertas financieras: el modelo recibe el estado de una factura en JSON (proveedor, importe, estado de pago, fecha de vencimiento) y devuelve la probabilidad de cada estado (`paid`, `overdue`, `draft`), la probabilidad de que sea necesario alertar a finanzas y un nivel de urgencia con su valor esperado, como se muestra en el ejemplo de la model card.
- Enrutamiento de tickets de soporte: a partir del texto de un ticket, el modelo asigna probabilidades a cada equipo (`billing`, `shipping`, `tech`) y decide si se solicita un reembolso, permitiendo umbrales de confianza en el pipeline de triaje.
- Moderación y filtrado con umbral calibrado: al disponer de probabilidades calibradas, se pueden fijar umbrales por tipo de pregunta para aceptar, rechazar o escalar a revisión humana sin reentrenar.
- Evaluación de riesgo en procesos de negocio: preguntas `score` con niveles ordenados ("Can wait", "This week", "Today", "Now") permiten priorizar colas de trabajo usando el valor esperado como puntuación continua.
- Automatización de decisiones en backoffice: integrado vía `POST /v1/systemone` en vLLM o SGLang, puede procesar lotes de estados en JSON con hasta 256 secuencias concurrentes (`--max-num-seqs 256`), adecuado para pipelines batch de clasificación.
- Sistemas de decisión con abstención: la naturaleza probabilística de la salida permite construir políticas que solo actúen cuando la probabilidad supera un umbral, derivando el resto a humanos.
- Procesamiento de documentos con imagen: gracias al pipeline `image-text-to-text` heredado de Gemma 4, puede recibir imágenes junto al estado para decisiones sobre documentos escaneados (no se detalla el formato exacto en la información disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo de safetensors ocupa 62,6 GB; en bfloat16 un modelo de 31B requiere del orden de 62 GB de pesos, por lo que no cabe en GPU de consumo en precisión completa.
- GPU recomendadas: los ejemplos de la model card citan NVIDIA Blackwell para la exportación NVFP4 y una RTX PRO 6000 para las comprobaciones de paridad; vLLM y SGLang se lanzan con `--gpus all`.
- GPU de consumo: viable mediante las exportaciones GGUF (Ollama/llama.cpp) y MLX 4-bit/8-bit en Apple silicon; no se especifican GPUs concretas ni requisitos de VRAM para esas cuantizaciones.
- Opciones de despliegue: transformers 5.26+ (pipeline `decision`), `transformers serve`, Ollama (`ollama pull kroonen-ai/kai-decider-31b-gemma4`), llama.cpp (GGUF), MLX (Apple silicon), vLLM 0.35.0 y SGLang 1.0.0 (ambos con `POST /v1/systemone`).
- Latencia y throughput: no disponible. Se documenta `--max-num-seqs 256` y `--max-running-requests 256` como configuración de concurrencia, sin cifras de rendimiento.
- Nota de despliegue: en vLLM es obligatorio `--logprobs-mode raw_logprobs` para el endpoint de decisión; vLLM y SGLang construyen el prompt desde la plantilla de chat, no desde `decision_template.jinja`, y en aproximadamente una de cada diez preguntas de Typed Decisions la respuesta principal difiere de la del repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-31b-gemma4 | 31B | 32.768 | Decisión estructurada con probabilidades calibradas | muse-spark-open | HF, Ollama, GGUF, MLX, NVFP4 |
| google/gemma-4-31B-it (base) | 31B | no disponible | Generación multimodal | licencia de Gemma 4 (no detallada aquí) | HF |
| Alternativas de clasificación con LLM | no disponible | no disponible | Clasificación vía prompting | variable | variable |

No se dispone de datos de benchmarks ni de otros modelos de decisión comparables en la información proporcionada; la comparación se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve probabilidades sobre etiquetas de opciones; no sirve para tareas generativas.
- Solo soporta inglés (`language: en`); no hay soporte multilingüe declarado.
- Licencia `muse-spark-open` (categoría "other"): es necesario revisar `LICENSE-MUSE-SPARK-OPEN.md` antes de cualquier uso comercial; no se detallan aquí sus restricciones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; la calibración se ajustó sobre un split reservado de los datos de entrenamiento.
- Discrepancia conocida entre servidores: vLLM y SGLang generan el prompt desde la plantilla de chat en lugar de `decision_template.jinja`, y en aproximadamente una de cada diez preguntas de Typed Decisions la respuesta principal difiere de la del repo.
- En transformers, el pipeline `decision` no debe instanciarse directamente con el nombre del modelo: el checkpoint no incluye la cabeza de decisión y se construiría una sin entrenar; hay que cargar primero el modelo y pasarlo al pipeline.
- El recuento de parámetros de 31B no está verificado en la información proporcionada (el propio repo advierte que no se infiera el tamaño de los pesos a partir del recuento).
- La model card está truncada en la sección de datos de entrenamiento, por lo que se desconoce el detalle completo del proceso de filtrado con el segundo profesor.
- Contexto máximo de 32.768 tokens: estados o preguntas más largos requieren truncado o troceado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Writeup: https://huggingface.co/spaces/kroonen-ai/kai-decider-writeup-gemma4
- Código (rama ft-gemma de Halo): https://github.com/rob-x-ai/halo/tree/ft-gemma/kai-decider
- Halo: https://github.com/whitecircle/halo
- Ollama: https://ollama.com/kroonen-ai/kai-decider-31b-gemma4
- GGUF: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-4bit
- MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-8bit
- NVFP4: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-NVFP4
