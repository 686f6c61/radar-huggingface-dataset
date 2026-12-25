# ggufvault/VGR-Searcher-9B-GGUF

## Resumen

VGR-Searcher-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal VGR-Searcher-9B, desarrollado originalmente por Meituan LongCat y empaquetado por el usuario ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo combina comprension de imagen y texto (pipeline image-text-to-text) con un total de 9.410 millones de parametros segun la model card, y 8.953.803.264 parametros en los metadatos del Hub. Su proposito es servir como buscador visual conversacional: responde preguntas sobre imagenes y mantiene conversaciones multi-turno con herramientas.

La relevancia practica de esta publicacion radica en que ofrece cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M, Q4_K_M) del modelo original, lo que permite desplegarlo en hardware de consumo sin depender de infraestructura en la nube. El repositorio, de 22 GB, se publico el 21 de diciembre de 2026 y se actualizo el 24 del mismo mes, acumulando 641 descargas. La licencia Apache 2.0 facilita su adopcion comercial y su integracion en pipelines propios. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML compatible con modo de razonamiento y con llamadas a funciones.

Al tratarse de una conversion de un modelo base de terceros, conviene distinguir entre las capacidades del modelo original (documentadas parcialmente por Meituan LongCat) y las de esta distribucion, que anade el formato GGUF, los archivos mmproj para la torre de vision y un corpus de calibracion propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 9,41B (model card); 8.953.803.264 en metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (esta distribucion); IQ4_NL, IQ4_XS, IQ3_M en el repositorio i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj para vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y tambien admite video (`<|video_pad|>`), segun la plantilla Jinja2 embebida en el GGUF. La plantilla aplica un contaje de imagenes y videos por conversacion y prohibe imagenes o videos en mensajes de sistema. El modelo base procede de meituan-longcat/VGR-Searcher-9B, cuya linea upstream pasa por una version SFT (meituan-longcat/VGR-Searcher-9B-SFT), lo que indica que hubo un ajuste supervisado antes de esta publicacion.

Esta distribucion no entrena el modelo: aplica conversion estatica K-Quant con llama.cpp sobre el modelo original. El corpus de calibracion declarado es "bartowski_v6", una mezcla hibrida de chat, herramientas, codigo y cadena de pensamiento, compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset original ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Comprension de imagen y texto (image-text-to-text): lectura de imagenes y videos en la conversacion.
- Modo de razonamiento compatible con etiquetas think, segun la plantilla "Thinking-Ready".
- Llamada a herramientas y funciones mediante el formato `<tool_call>` con parametros estructurados.
- Razonamiento matematico y generacion de codigo, inferidos de la mezcla de calibracion y de los tags del repositorio.
- Soporte de despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Busqueda visual conversacional en atencion al cliente: el usuario envia una foto de un producto o incidencia y el modelo responde con aclaraciones multi-turno, usando los tokens de vision y la plantilla de chat con historial.
- Asistentes de accesibilidad: descripcion de imagenes y videos enviados por el usuario, con capacidad de mantener contexto entre turnos para refinar la descripcion.
- Automatizacion con herramientas: integracion en un agente que consulta APIs externas (busqueda, inventario, calendario) mediante el formato de tool calling documentado en la model card.
- Analisis de documentacion tecnica con capturas: el modelo examina diagramas o pantallas y responde preguntas combinando texto y vision.
- Prototipado local sin nube para equipos que necesitan procesar imagenes confidenciales en hardware propio con cuantizaciones Q4_K_M o Q5_K_M.
- Generacion asistida de codigo en entornos de escritorio con LM Studio u Open WebUI, aprovechando la calibracion con instrucciones de Python.
- Evaluacion academica de modelos multimodales pequenos (9B) mediante los archivos GGUF, comparando cuantizaciones frente al modelo original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la mezcla de calibracion (OpenHermes-2.5, GSM8K, python_code_instructions) pero no aporta puntuaciones de MMLU, HumanEval, GSM8K ni de tareas visuales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para 9,41B en GGUF, Q4_K_M ocupa aproximadamente 5-6 GB, Q5_K_M en torno a 6-7 GB y Q6_K alrededor de 7-8 GB, mas la torre de vision (mmproj) y el contexto KV.
- GPU recomendadas: no documentadas por el autor; modelos de 16-24 GB de VRAM (RTX 4090, A10, L4) permiten cargar Q5_K_M o Q6_K con contexto moderado.
- GPU de consumo: cabe en tarjetas de 8-12 GB con Q4_K_M y contextos reducidos; el modelo de 9B es manejable en RTX 3060 12 GB o RTX 4070.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGR-Searcher-9B-GGUF (esta ficha) | 9,41B | no disponible | Si (imagen y video) | Apache 2.0 | Hugging Face, GGUF |
| meituan-longcat/VGR-Searcher-9B | no disponible | no disponible | Si | Apache 2.0 | Hugging Face (original) |
| meituan-longcat/VGR-Searcher-9B-SFT | no disponible | no disponible | Si | no disponible | Hugging Face (linea upstream) |
| ggufvault/VGR-Searcher-9B-i1-GGUF | no disponible | no disponible | Si | Apache 2.0 | Hugging Face (cuantizaciones ponderadas) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion de un modelo de terceros, no se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.
- Riesgo de alucinacion no cuantificado; el formato GGUF no anade garantias sobre el comportamiento del modelo base.
- No se indica la longitud de contexto real ni la lista de idiomas soportados, lo que limita la planificacion de despliegues multilingues.
- La plantilla Jinja2 prohibe imagenes o videos en mensajes de sistema y exige un formato estricto de tool calling; los clientes deben usar `--jinja` en llama.cpp.
- Las cuantizaciones Q4_K_M y Q5_K_M pueden degradar tareas visuales y de razonamiento respecto al modelo en safetensors; se recomienda validar en el caso de uso concreto.
- El repositorio tiene 0 likes y 641 descargas: la adopcion es baja y la documentacion de produccion es escasa.
- La licencia Apache 2.0 se declara en esta distribucion, pero conviene verificar las condiciones del modelo base y de su version SFT antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VGR-Searcher-9B-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B
- Version SFT upstream: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Repositorio i1-GGUF (cuantizaciones ponderadas): https://huggingface.co/ggufvault/VGR-Searcher-9B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
