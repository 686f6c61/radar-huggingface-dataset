# Hansda/karpo-decision-0.8B-GGUF

## Resumen

karpo-decision-0.8B-GGUF es la distribucion en formato GGUF del modelo karpo-decision-0.8B, desarrollado por MachinePulseAI y cuantizado por el usuario Hansda. Se trata de un modelo de 752 millones de parametros (0,8B) especializado en clasificacion de texto y toma de decisiones tipadas ("typed decisions") sobre entradas de texto, JSON e imagenes. Su proposito no es la generacion libre de texto, sino seleccionar una opcion entre un conjunto cerrado de alternativas, lo que lo situa en la categoria de modelos de decision y clasificacion multimodal.

El modelo se distribuye bajo licencia Apache 2.0 y su repo ocupa 3,0 GB, con un archivo backbone recomendado de 529 MB en cuantizacion Q4_K_M. Emplea la arquitectura qwen3_5 segun las etiquetas del repositorio, aunque la model card no detalla la configuracion interna. Esta pensado para integrarse en pipelines donde se requiere una respuesta categorica rapida y de bajo coste computacional, como la seleccion del siguiente elemento en una interfaz web o la respuesta a preguntas de opcion multiple.

La relevancia actual del modelo radica en su enfoque: un modelo pequeno (sub-1B) que mantiene una precision estable a traves de cuantizaciones agresivas, lo que permite desplegarlo en hardware modesto. La model card publica resultados de benchmarks como MMLU-Pro, GPQA Diamond, CV-Bench, Mind2Web y CharXiv para distintas cuantizaciones, lo que facilita la eleccion del build segun el compromiso entre tamano y precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun etiquetas del repo; detalles internos no disponibles) |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta qwen3_5 y la indicacion de que es un modelo multimodal capaz de procesar texto, JSON e imagenes. El modelo base es MachinePulseAI/karpo-decision-0.8B, del que esta version es una cuantizacion (base_model_relation: quantized). No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal documentada es el proceso de cuantizacion y su evaluacion sistematica: la model card publica resultados de cinco benchmarks para cinco builds GGUF distintos, con un kit de evaluacion fijado (decision-index de apolinario) y hashes SHA-256 de los archivos de casos, lo que permite reproducir la evaluacion. El modelo esta disenado para producir decisiones tipadas (seleccion de una opcion entre varias) en lugar de generacion abierta, lo que condiciona tanto su entrenamiento como su uso.

## Capacidades

- Clasificacion de texto y seleccion de opciones en preguntas de opcion multiple.
- Procesamiento de entradas JSON para decisiones estructuradas.
- Capacidades multimodales: procesa imagenes junto con texto (evaluado en CV-Bench, Mind2Web y CharXiv).
- Razonamiento sobre capturas de pantalla e interfaces web (tarea de seleccion del siguiente elemento en Mind2Web).
- Razonamiento sobre graficos y figuras (CharXiv).
- Respuesta a preguntas de conocimiento general y cientifico (MMLU-Pro, GPQA Diamond).
- No se documenta soporte de tool calling ni de agentes multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo puede recibir el texto del ticket y un conjunto de categorias predefinidas y devolver la categoria seleccionada, aprovechando su naturaleza de modelo de decision y su bajo coste de inferencia.
- Enrutamiento de consultas en atencion al cliente: dado un mensaje de usuario y una lista de departamentos o intenciones, el modelo elige la opcion adecuada, lo que permite automatizar el triaje antes de derivar a un agente humano.
- Automatizacion de pruebas de interfaz web: con la tarea de Mind2Web, el modelo puede seleccionar el siguiente elemento a interactuar en una captura de pantalla marcada, util para generar scripts de test o asistentes de navegacion.
- Moderacion de contenido categorica: clasificar un texto o imagen en categorias de riesgo o cumplimiento, usando la salida de opcion multiple como etiqueta.
- Analisis de graficos en informes: con CharXiv, el modelo puede responder preguntas de opcion multiple sobre figuras y graficos, util en herramientas de extraccion de datos de documentos.
- Filtrado de candidatos en pipelines de RR. UU.: dado un curriculum y un conjunto de criterios, seleccionar la categoria o decision correspondiente, siempre con supervision humana.
- Clasificacion de imagenes en control de calidad: usando las capacidades de CV-Bench, responder preguntas de conteo, distancia o relacion sobre imagenes de producto.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision en porcentaje, mismos 15.771 casos para todos los builds):

| Benchmark | Casos | Q8_0 | Q6_K | Q4_K_M | Q3_K_M | Q2_K |
|---|---|---|---|---|---|---|
| MMLU-Pro | 12.032 | 37,50% | 37,49% | 37,48% | 36,98% | 29,87% |
| GPQA Diamond | 196 | 33,67% | 33,16% | 33,67% | 30,61% | 32,14% |
| CV-Bench | 2.038 | 67,91% | 68,01% | 67,66% | 66,14% | 60,45% |
| Mind2Web | 973 | 52,31% | 52,00% | 52,31% | 52,62% | 40,18% |
| CharXiv | 532 | 54,70% | 55,45% | 53,38% | 54,32% | 49,44% |

Desglose por materia en MMLU-Pro (Q8_0 / Q4_K_M): Biology 63,18% / 61,65%; Business 38,91% / 39,04%; Chemistry 40,37% / 40,37%; Computer Science 34,88% / 35,85%; Economics 42,89% / 45,73%; Engineering 54,18% / 54,49%; Health 27,14% / 25,79%; History 25,20% / 25,72%; Law 28,43% / 28,88%; Math 26,20% / 26,50%; Other 26,08% / 25,00%; Philosophy 27,66% / 26,65%; Physics 39,49% / 39,11%; Psychology 48,62% / 48,25%.

## Requisitos de hardware

- VRAM estimada: el archivo backbone Q4_K_M ocupa 529 MB, por lo que la inferencia cabe en menos de 1 GB de memoria en esa cuantizacion; Q8_0 requeriria aproximadamente 800 MB-1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, GTX 1650, etc.) e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparaciones con alternativas de la misma categoria (modelos de decision sub-1B multimodales). Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- El modelo esta disenado para seleccion de opciones, no para generacion abierta de texto; usarlo fuera de ese formato puede producir resultados poco fiables.
- Precision limitada: en MMLU-Pro el mejor resultado es 37,50% (Q8_0), lo que indica un rendimiento bajo en conocimiento general frente a modelos mayores.
- GPQA Diamond se evalua sobre solo 196 casos, por lo que las diferencias entre cuantizaciones (por ejemplo, Q3_K_M con 30,61% frente a Q8_0 con 33,67%) deben interpretarse con cautela por el margen de error.
- La cuantizacion Q2_K degrada notablemente el rendimiento en todos los benchmarks (por ejemplo, MMLU-Pro cae a 29,87%).
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinacion: no aplica en el mismo sentido que en modelos generativos, pero puede seleccionar opciones incorrectas con alta confianza.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base MachinePulseAI/karpo-decision-0.8B.
- La model card indica `inference: false` en los metadatos, lo que puede referirse a que el repo no incluye un endpoint de inferencia gestionado; conviene verificar el uso previsto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hansda/karpo-decision-0.8B-GGUF
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-0.8B
- Kit de evaluacion (decision-index): https://github.com/apolinario/decision-index
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Repositorio GPQA: https://github.com/idavidrein/gpqa
- Dataset CV-Bench: https://huggingface.co/datasets/nyu-visionx/CV-Bench
- Dataset Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
- Dataset CharXiv: https://huggingface.co/datasets/princeton-nlp/CharXiv
