# ggufvault/caption_grounding_2B-GGUF

## Resumen

caption_grounding_2B es un modelo multimodal de tipo image-text-to-text desarrollado por ostris, disponible en Hugging Face con licencia Apache 2.0. Resuelve tareas de captioning (generacion de descripciones de imagenes) y grounding (localizacion de objetos y regiones dentro de la imagen), es decir, no solo describe lo que ve, sino que vincula cada entidad textual con su posicion en la imagen. Esta pensado para pipelines de vision por computador que necesitan salidas estructuradas y alineadas con la escena, como anotacion automatica de datasets, accesibilidad o analisis de contenido.

Su arquitectura es Qwen3_5ForConditionalGeneration, con aproximadamente 2,27 mil millones de parametros segun la model card del cuantizador y 1.942.653.248 parametros en los metadatos del Hub. La variante presentada aqui es una conversion a GGUF realizada por ggufvault mediante llama.cpp, con cuantizaciones estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M, pensadas para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Es relevante ahora porque permite desplegar un modelo de captioning y grounding de 2B en hardware de consumo, sin depender de APIs externas, manteniendo un formato de chat ChatML compatible con function calling y un proyector multimodal (mmproj) incluido. El repositorio ocupa 5,1 GB y acumula 753 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 2,27B segun model card; 1.942.653.248 segun metadatos del Hub |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (variante estatica); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base ostris/caption_grounding_2B se apoya en la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que incorpora un proyector de vision para procesar imagenes junto con tokens de texto. La plantilla de chat es ChatML (Qwen / Thinking-Ready), copiada del modelo original, con etiquetas de razonamiento y soporte de `--jinja`, lo que permite el uso de modo thinking y function calling. El modelo incorpora tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), segun se refleja en la plantilla Jinja2 embebida en el GGUF.

No hay informacion publica en el material proporcionado sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La model card del cuantizador solo documenta el proceso de calibracion para la conversion a GGUF: corpus bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool, code y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se trata, por tanto, de una cuantizacion post-entrenamiento mediante K-Quants estaticos de llama.cpp, sin reentrenamiento.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML.
- Captioning de imagenes: descripcion en lenguaje natural del contenido visual.
- Grounding visual: vinculacion de entidades textuales con regiones u objetos de la imagen (etiquetado como "grounding" y "object-detection").
- Deteccion de objetos a partir de descripciones textuales.
- Entrada multimodal image-text-to-text, con soporte de imagen y video en la plantilla de chat.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` y bloque `<tools>`, compatible con `--jinja`.
- Modo thinking (plantilla "Thinking-Ready" de Qwen).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento y matematicas: el cuantizador incluye GSM8K en la calibracion, pero no se documentan capacidades especificas de razonamiento del modelo base.

## Casos de uso

- Anotacion automatica de datasets de vision: el modelo puede generar captions y bounding boxes o regiones asociadas para miles de imagenes, acelerando la creacion de datasets de entrenamiento y validacion en proyectos de deteccion de objetos.
- Accesibilidad web y de documentos: generar descripciones textuales de imagenes en articulos, correos o interfaces para lectores de pantalla, aprovechando la salida de captioning del modelo.
- Moderacion y catalogacion de contenido visual: clasificar imagenes de producto o de red social describiendo lo que aparece y localizando objetos relevantes, con despliegue local para evitar el envio de datos a terceros.
- Revision de inventario y estanterias en retail: el grounding permite localizar productos concretos dentro de una foto de estanteria y reportar su posicion, algo util en auditoria de planogramas.
- Analisis de imagenes en pipelines de CI/CD de vision: el modelo puede actuar como validador en tests visuales, comprobando si una captura o render contiene los elementos esperados y donde estan situados.
- Asistentes conversacionales con entrada de imagen: integrado en Ollama o LM Studio, el modelo gestiona conversaciones multi-turno donde el usuario adjunta fotos y pregunta por objetos concretos, gracias al soporte ChatML y de tool calling.
- Prototipado rapido en investigacion: al ser un GGUF de 2B con mmproj, se puede ejecutar en portatiles para experimentar con grounding sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador solo detalla el corpus de calibracion (bartowski_v6) y no reporta metricas comparativas de MMLU, HumanEval, GSM8K ni de tareas de captioning o grounding.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, aproximadamente 1,5-2 GB de pesos mas el proyector de vision (mmproj) y el contexto activo; en Q6_K, en torno a 2,5-3 GB; en Q8_0, alrededor de 3,5-4 GB. Cifras orientativas segun el tamano de pesos y la cuantizacion, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para Q4_K_M o Q5_K_M; RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para mayor contexto. En servidores, A100 o H100 para despliegues en lote.
- Cabe en consumer GPU: si, en tarjetas con 4 GB o mas en Q4_K_M y con 6-8 GB en Q6_K o Q8_0, siempre que se reserve memoria para el proyector de vision y el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con archivos GGUF y mmproj; no se documenta soporte para vLLM o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/caption_grounding_2B-GGUF | 2,27B | no disponible | image-text-to-text (captioning + grounding) | Apache 2.0 | GGUF para llama.cpp/Ollama |
| ostris/caption_grounding_2B | 2,27B | no disponible | image-text-to-text | Apache 2.0 | Modelo base en transformers |
| Qwen/Qwen3.5-2B | 2B | no disponible | texto multimodal de referencia | no disponible en la informacion | Upstream en transformers |

No se dispone de datos de rendimiento comparado ni de otros modelos comparables de captioning y grounding en la informacion proporcionada. El modelo base ostris/caption_grounding_2B y su linaje Qwen/Qwen3.5-2B son las unicas alternativas documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un derivado de Qwen3.5, hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no se documenta una evaluacion especifica, pero los modelos de 2B en tareas de grounding y captioning tienden a inventar objetos o coordenadas imprecisas en imagenes complejas; se recomienda validacion humana en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta publicada y los idiomas soportados figuran como "no disponibles" en el Hub, por lo que no se garantiza calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y del linaje Qwen3.5, que no se detalla en el material proporcionado.
- Caveat de produccion: la cuantizacion Q4_K_M puede degradar la precision del grounding en imagenes con muchas entidades pequenas; para tareas criticas conviene usar Q6_K o Q8_0 y validar la salida frente al modelo base en transformers.
- El modelo no es un detector de objetos clasico con clases fijas: no se documenta el formato exacto de salida de grounding ni su precision (mAP u otras metricas).
- Los archivos de peso llevan 753 descargas y 0 likes en el momento de la consulta; es una cuantizacion reciente (24 de diciembre de 2026) sin historial de validacion comunitaria extenso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/caption_grounding_2B-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante iQuants: https://huggingface.co/ggufvault/caption_grounding_2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski_v6: no disponible como enlace directo en la informacion proporcionada
- Dataset teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
