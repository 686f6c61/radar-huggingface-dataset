# ggufvault/VGR-Searcher-9B-GGUF

## Resumen

VGR-Searcher-9B-GGUF es la reedición cuantizada en formato GGUF del modelo multimodal meituan-longcat/VGR-Searcher-9B, publicada por el usuario ggufvault. El modelo original pertenece a la familia VGR-Searcher de Meituan LongCat, un modelo de 9.41B parámetros orientado a tareas de búsqueda y razonamiento sobre información visual y textual (pipeline image-text-to-text), con arquitectura Qwen3_5ForConditionalGeneration.

La relevancia de esta reedición radica en que permite ejecutar el modelo en local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de infraestructura de GPU de centro de datos. El repositorio incluye ficheros Q6_K, Q5_K_M y Q4_K_M (más Q8_0 según la documentación de cuantización), además de un fichero mmproj para el codificador visual, lo que habilita el procesamiento de imágenes y vídeos en entornos de consumo.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos. La plantilla de chat es ChatML con soporte de etiquetas think, lo que indica capacidad de modo razonamiento, y el repositorio declara compatibilidad con tool calling/function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 9.41B (8.953.803.264 según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes IQ4_NL, IQ4_XS, IQ3_M en el repo ggufvault/VGR-Searcher-9B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para visión); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de texto e imagen (y vídeo, según la plantilla Jinja con marcadores `vision_start`, `image_pad`, `video_pad`). El repositorio GGUF incluye un fichero mmproj, que contiene el proyector multimodal necesario para alinear las representaciones visuales con el espacio del modelo de lenguaje.

Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La reedición GGUF documenta únicamente el corpus de calibración empleado para la cuantización: "bartowski_v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este corpus estratifica multi-turno, tool calling, matemáticas y código para preservar esas capacidades tras la cuantización. La cuantización se realizó con llama.cpp mediante K-Quants estáticos.

## Capacidades

- Generación de texto conversacional en formato ChatML, con plantilla Jinja embebida en el GGUF.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text), con soporte declarado de imágenes y vídeos a través del fichero mmproj.
- Modo razonamiento mediante plantilla "Thinking-Ready" (etiquetas think), según la documentación de la plantilla.
- Tool calling / function calling con formato `tool_call` y `function=` / `parameter=`, según la plantilla incluida.
- Capacidad de búsqueda y razonamiento orientada a tareas de search, inferida del nombre VGR-Searcher y de la línea de modelos de Meituan LongCat.
- Capacidades multilingües: no disponibles en la información proporcionada (el campo idiomas no está populate).
- Compatibilidad con motores locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints tipo OpenAI (tag endpoints_compatible).

## Casos de uso

- Asistente multimodal local: el modelo puede responder preguntas sobre capturas de pantalla, documentos escaneados o fotografías gracias al fichero mmproj, ejecutándose en un portátil con GPU consumer mediante Q4_K_M.
- Búsqueda visual aumentada: combinando la capacidad de procesar imágenes con el razonamiento del modelo, se puede usar para consultas sobre productos, herramientas o mapas, devolviendo respuestas en lenguaje natural.
- Automatización de atención al cliente con imagen: el modelo puede gestionar conversaciones multi-turno donde el cliente adjunta una foto de un error, un recibo o un producto; el contexto conversacional lo gestiona la plantilla ChatML con etiquetas im_start/im_end.
- Agentes con tool calling en local: la plantilla incluye el formato `tool_call` con parámetros, lo que permite integrar el modelo en flujos de agente que invocan APIs externas (búsqueda, bases de datos) sin exfiltrar datos a la nube.
- Generación y revisión de código asistida con contexto visual: el corpus de calibración incluye python_code_instructions y el modelo soporta tool calling, útil para pipelines de CI/CD que analizan logs o capturas de errores.
- Documentación técnica y extracción de información: dado el pipeline image-text-to-text, se puede usar para transcribir y resumir documentación técnica fotografiada o escaneada, con salida estructurada.
- Despliegue en entornos sin GPU dedicada: la disponibilidad de Q4_K_M y Q5_K_M permite ejecutar el modelo en CPU con llama.cpp u Ollama, útil para prototipado y pruebas de concepto.
- Formación y evaluación de modelos: investigadores que necesitan una línea base multimodal cuantizada para comparar técnicas de cuantización (K-Quants frente a iQuants) en tareas de visión y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La documentación del repositorio solo describe el corpus de calibración (bartowski_v6 Hybrid) empleado durante la cuantización, sin mencionar métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica de forma explícita en la información; el tamaño del repo es de 22.0 GB, incluyendo todos los ficheros de cuantización (Q8_0, Q6_K, Q5_K_M, Q4_K_M y mmproj). Cada fichero individual de cuantización pesa una fracción del total, pero los tamaños por fichero no se detallan.
- GPU recomendadas: no disponible. La compatibilidad declarada es con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite tanto GPU consumer (RTX 30/40) como CPU.
- Cabe en GPU consumer: la existencia de Q4_K_M y Q5_K_M y la compatibilidad con LM Studio/Ollama sugieren que sí, pero no se proporcionan requisitos mínimos de VRAM por cuantización.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; motor iQuants disponible en ggufvault/VGR-Searcher-9B-i1-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con sus fichas técnicas para enfrentar cara a cara (parámetros, contexto, rendimiento, licencia). Se puede señalar únicamente la existencia de la variante iQuants del propio autor (ggufvault/VGR-Searcher-9B-i1-GGUF) como alternativa de cuantización de la misma familia.

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| VGR-Searcher-9B-GGUF (K-Quants estáticos) | 9.41B | no disponible | Apache 2.0 | Este repositorio |
| VGR-Searcher-9B-i1-GGUF (iQuants) | 9.41B | no disponible | Apache 2.0 | Disponible en Hugging Face |
| Modelo base meituan-longcat/VGR-Searcher-9B | 9.41B | no disponible | Apache 2.0 | Disponible en Hugging Face |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información disponible; al ser una reedición cuantizada, hereda los sesgos del modelo base, pero no se describe ninguno.
- Riesgo de alucinación: aplicable a cualquier modelo de lenguaje; no se especifica tasa ni evaluación, y las cuantizaciones agresivas (Q4_K_M) pueden degradar puntualmente capacidades de razonamiento y precisión en comparación con el modelo original en safetensors.
- Contexto máximo: no documentado; no se debe asumir una ventana mayor que la del modelo base sin verificación.
- Idiomas: no se enumeran; no hay garantía de cobertura multilingüe más allá de lo que el modelo base soporte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; sin embargo, conviene revisar las condiciones del modelo base (meituan-longcat/VGR-Searcher-9B) por si impone restricciones adicionales.
- Fichero mmproj obligatorio para visión: sin él, el modelo solo opera como lenguaje; conviene verificar la compatibilidad entre cuantización y mmproj en los motores de inferencia.
- Calibración: la cuantización se calibró con un corpus concreto (bartowski_v6 Hybrid) que incluye chat, tool calling, código y CoT; capacidades fuera de esas áreas podrían degradarse más de lo esperado.
- Etiquetas think: la plantilla está marcada como "Thinking-Ready"; si no se parametriza correctamente el modo razonamiento, la salida puede contener razonamiento no deseado.
- Repo recién creado (diciembre de 2026) con pocas descargas (759) y sin likes; madurez y validación comunitaria limitadas.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/VGR-Searcher-9B-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B
- Variante SFT del modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Variante iQuants: https://huggingface.co/ggufvault/VGR-Searcher-9B-i1-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
