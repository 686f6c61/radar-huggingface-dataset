# KlingTeam/VidEmo-3B

## Resumen

VidEmo-3B es un modelo multimodal de vision-lenguaje especializado en comprension emocional de video, desarrollado por KlingTeam (Kuaishou Technology) en colaboracion con la Universidad de Nankai y aceptado en NeurIPS 2025. Se trata de un ajuste fino (finetune) completo del modelo base Qwen2.5-VL-3B-Instruct, orientado a tareas de video-text-to-text: dado un video, el modelo razona sobre el estado emocional de los sujetos y genera texto descriptivo o analitico.

El modelo introduce una innovacion metodologica denominada "Affective-Tree Reasoning", que estructura el razonamiento emocional de forma jerarquica y guiada por arbol de decision. Se entrena sobre el dataset Emo-CFG (2,1 millones de muestras segun la documentacion del proyecto), un corpus propio de video y anotaciones emocionales. Con 3.754.622.976 parametros y un repositorio de 7,5 GB en formato safetensors, es un modelo compacto que cabe en GPUs de consumo de gama alta.

Su relevancia actual radica en cubrir un nicho poco atendido por los VLM genericos: la deteccion, clasificacion y explicacion de emociones humanas en video con razonamiento explicito. La licencia Apache 2.0 permite uso comercial, lo que facilita su adopcion en productos de moderacion de contenido, analisis de audiencia o investigacion afectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen2.5-VL (transformer multimodal con encoder visual y LLM) |
| Parametros totales | 3.754.622.976 (≈3,75B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VidEmo-3B se construye sobre Qwen2.5-VL-3B-Instruct, un modelo de vision-lenguaje que combina un encoder de vision con un transformer de lenguaje como decodificador. El ajuste fino se realiza sobre el dataset Emo-CFG, un corpus de datos de video con anotaciones emocionales denominado Emo-CFG 2.1M en la documentacion del proyecto. La innovacion tecnica central es el "Affective-Tree Reasoning", un esquema de razonamiento estructurado que descompone la inferencia emocional en un arbol afectivo, permitiendo al modelo justificar sus predicciones de forma jerarquica.

El proceso formativo no tiene datos publicos detallados sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO; no se reporta esa informacion en la model card. La informacion disponible menciona la aceptacion del trabajo en NeurIPS 2025 y la existencia de dos variantes de la familia (VidEmo-3B y VidEmo-7B).

## Capacidades

- Comprension de video multimodal: analisis de secuencias de video combinadas con texto.
- Razonamiento emocional guiado: aplicacion de Affective-Tree Reasoning para explicar estados emocionales de forma estructurada.
- Generacion de texto en ingles a partir de entradas de video.
- Tarea video-text-to-text (segun el pipeline tag del Hub).
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (interpretacion de imagenes, texto, etc.), si bien la model card no detalla cuales se preservan tras el fine-tuning.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada de forma explicita; el razonamiento en arbol afectivo es el mecanismo estructurado propio del modelo.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Moderacion de contenido audiovisual: el modelo analiza videos subidos por usuarios para detectar estados emocionales o tonos estresantes, proporcionando una capa de revision en plataformas con grandes volumenes de video gracias a su tamano compacto (3,75B).
- Analisis de audiencia y publicidad: procesar anuncios cortos y videos de marca para clasificar la carga afectiva percibida y orientar decisiones creativas.
- Investigacion en computacion afectiva: generacion de anotaciones emocionales explicables sobre datasets de video, usando el razonamiento en arbol para auditar decisiones.
- Investigacion sobre salud mental con material audiovisual: analisis de sesiones grabadas o videos espontaneos para senalar patrones emocionales relevantes, siempre con supervision clinica.
- Asistentes conversacionales multimodales: combinacion con pipelines de Qwen2.5-VL para enriquecer respuestas a partir de video subido por el usuario con una interpretacion afectiva adicional.
- Evaluacion de UX en videojuegos o interfaces grabadas en video: identificar frustracion o confusion en el comportamiento visual del usuario mediante el modulo emocional.
- Clasificacion y etiquetado de grandes corpus de video: enriquecer metadatos con etiquetas afectivas generadas por el modelo, acelerando la anotacion previa a revision humana.
- Prototipado rapido de demos de video-texto: por su peso de 3,75B y licencia Apache 2.0, sirve como modelo base para ajustes especificos de dominio en entornos academicos o de I+D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 7,5-8 GB en FP16/BF16 por los ~3,75B de parametros y pesos safetensors que ocupan 7,5 GB en el repositorio; aproximadamente 2-2,5 GB en cuantizacion de 4 bits (estimacion a partir del numero de parametros, no confirmada por documentacion del modelo).
- GPU recomendadas: al tratarse de un modelo pequeno, funciona en GPUs consumer como RTX 4090, RTX 4080, RTX 3090 o incluso GPUs con 12 GB en cuantizacion. Las data center como A100 u H100 no son necesarias salvo para alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB en la mayoria de configuraciones.
- Opciones de despliegue: por estar basado en Qwen2.5-VL, es compatible con stacks de la familia Qwen-VL (transformers); compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia |
|---|---|---|---|---|
| VidEmo-3B (este) | 3,75B | no disponible | Video-texto con enfasis emocional | Apache 2.0 |
| VidEmo-7B (KlingTeam) | 7B (aprox.) | no disponible | Video-texto con enfasis emocional | Apache 2.0 (segun model card vinculada) |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible en esta ficha | Vision-lenguaje generico | Apache 2.0 |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | Vision-lenguaje generico | Apache 2.0 |

La comparativa con otros VLM de la misma categoria (LLaVA-OneVision, InternVL2, etc.) no se detalla en la informacion proporcionada; los datos completos de esos modelos no estan disponibles en la fuente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ajustarse sobre un dataset propio (Emo-CFG), puede heredar los sesgos de anotacion humana del corpus.
- Riesgo de alucinacion: como todo VLM generativo, puede alucinar detalles visuales o atribuir emociones no presentes en el video.
- Limitaciones de contexto: la longitud de contexto efectiva no se detalla; conviene verificar en inferencia cuantos frames y cuanta transcripcion caben realmente.
- Idioma: solo declarado ingles; su uso en castellano u otros idiomas puede degradar el rendimiento.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen2.5-VL-3B-Instruct y sus terminos de uso.
- Caveat de produccion: el modelo es un ajuste especifico para emociones; no debe sustituir juicio clinico ni humano en escenarios sensibles (salud mental, seguridad, moderacion). Ademas, las predicciones afectivas son probabilidades y pueden tener alta variabilidad entre videos similares.
- Rendimiento: no se han publicado benchmarks que respalden comparaciones cuantitativas con alternativas; utilicese con evaluaciones locales antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlingTeam/VidEmo-3B
- Modelo hermano 7B: https://huggingface.co/KlingTeam/VidEmo-7B
- Dataset Emo-CFG: https://huggingface.co/datasets/KlingTeam/Emo-CFG
- Paper arXiv: https://arxiv.org/abs/2511.02712
- Web del proyecto: https://zzcheng.top/VidEmo
- Repositorio GitHub: https://github.com/KlingTeam/VidEmo
- Poster NeurIPS 2025: https://zzcheng.top/assets/pdf/2025_NeurIPS_VidEmo_poster.pdf
- Pagina NeurIPS 2025: https://neurips.cc/virtual/2025/loc/san-diego/poster/115267
- Awesome list emociones: https://github.com/nku-zhichengzhang/Awesome-emotion_llm_and_mllm
- Pagina del primer autor: https://zzcheng.top/
