# ggufvault/VGR-Searcher-9B-i1-GGUF

## Resumen

VGR-Searcher-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo base meituan-longcat/VGR-Searcher-9B, un modelo multimodal de tipo image-text-to-text orientado a tareas de busqueda y generacion aumentada por recuperacion. La cuantizacion la ha realizado el usuario ggufvault utilizando llama.cpp con el metodo iMatrix (perfil IQ4_XS y proteccion de tensores de salida y embeddings con Q8_0), pensada para despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Qwen3.5 y se distribuye con arquitectura Qwen3_5ForConditionalGeneration, 9.410 millones de parametros segun la model card (8.953.803.264 parametros completos segun los metadatos del Hub) y licencia Apache 2.0. Su relevancia actual radica en que permite ejecutar un modelo de ~9B con capacidades conversacionales, tool calling y procesamiento de imagen y video en hardware de consumo, gracias a la cuantizacion agresiva IQ4_XS.

Al tratarse de una ficha sobre una cuantizacion y no sobre el modelo original, buena parte de los datos de entrenamiento, benchmarks y contexto no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto e imagen) |
| Parametros totales | 9,41B segun model card; 8.953.803.264 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix), con tensores de salida y embeddings protegidos en Q8_0; la serie estandar Q8_0, Q6_K, Q5_K_M y Q4_K_M esta en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 6,1 GB); tambien etiquetado como transformers y compatible con llama.cpp, Ollama y LM Studio |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura Qwen3_5ForConditionalGeneration, una arquitectura de transformer multimodal que acepta entradas de texto, imagen y video, segun se deduce del chat template Jinja2 incluido en el GGUF, que contempla tokens especiales de vision (vision_start, image_pad, video_pad y vision_end). El modelo upstream procede de la linea de desarrollo meituan-longcat/VGR-Searcher-9B-SFT, lo que indica que existe una fase de ajuste supervisado previa a la version final.

Esta cuantizacion GGUF se ha generado con llama.cpp mediante cuantizacion no lineal IQ* tipo iMatrix, con un perfil de proteccion de tensores denominado kaggle_27b_q8 y un corpus de calibracion bartowski_v6 (mezcla hibrida de chat, herramientas, codigo y cadena de pensamiento: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). No se dispone de datos sobre el numero de tokens de entrenamiento del modelo original, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML estilo Qwen.
- Procesamiento de imagen (image-text-to-text) y de video, segun el chat template incluido.
- Tool calling y function calling: la plantilla define un bloque de herramientas `<tools>` y el formato `<tool_call>` con nombre y argumentos en JSON.
- Plantilla "thinking-ready" con etiquetas think, lo que indica soporte de modo de razonamiento explicito.
- Capacidades de codigo y matematicas inferidas por la composicion del corpus de calibracion (GSM8K e instrucciones de codigo Python), aunque no se documentan resultados especificos.
- Multilinguismo: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede desplegarse con Ollama o LM Studio y gestionar conversaciones multi-turno con la plantilla ChatML de Qwen, ideal para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Agentes de busqueda y RAG local: el nombre VGR-Searcher y el soporte de tool calling permiten integrarlo en pipelines de recuperacion aumentada, donde el modelo decide que funcion invocar y sintetiza respuestas a partir de resultados.
- Analisis de imagenes en local: el soporte image-text-to-text con tokens de vision permite tareas de descripcion, extraccion de texto o preguntas sobre imagenes en equipos con GPU de consumo.
- Automatizacion de atencion al cliente: la combinacion de tool calling y conversacion multi-turno permite conectar el modelo con APIs internas para consultar pedidos o tickets desde un runner local.
- Generacion de codigo asistida en estaciones de trabajo: la cuantizacion IQ4_XS de ~5-6 GB permite ejecutar el modelo en portatiles o escritorios con GPU de gama media para autocompletado y generacion de fragmentos Python.
- Prototipado de agentes con razonamiento: el formato thinking-ready facilita experimentar con cadenas de pensamiento antes de producir una accion o llamada a herramienta, utiles en fase de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,1 GB; con la cuantizacion IQ4_XS, la inferencia completa con la ventana de contexto habitual deberia caber en torno a 6-8 GB de VRAM, aunque no se proporcionan cifras oficiales.
- GPU de consumo: con ese tamano es plausible ejecutarlo en GPUs de 8 GB o 12 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070), pero la compatibilidad exacta no esta confirmada en la informacion disponible.
- GPU de datacenter: A100, H100 y L40S soportan sin problemas el modelo, aunque no es necesario recurrir a ellas para inferencia individual.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; la model card indica que la plantilla Jinja2 esta lista para `--jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| VGR-Searcher-9B-i1-GGUF | 9,41B (8.95B en metadatos) | no disponible | Apache 2.0 | GGUF cuantizado IQ4_XS |
| VGR-Searcher-9B-GGUF (ggufvault) | 9,41B | no disponible | Apache 2.0 | GGUF con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| meituan-longcat/VGR-Searcher-9B | 9,41B | no disponible | Apache 2.0 | Pesos completos en transformers |

No se ha proporcionado informacion suficiente para comparar contra modelos de otros fabricantes con la misma arquitectura o categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un derivado cuantizado de un modelo de 9B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: inherente a modelos de este tamano, especialmente en tareas de busqueda y recuperacion donde puede inventar fuentes o contenido; no se han documentado mitigaciones especificas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en el repo, por lo que hay que verificar el modelo base antes de usarlo en produccion.
- Cuantizacion: la cuantizacion IQ4_XS introduce una perdida de precision no cuantificada publicamente; para tareas sensibles a precision conviene evaluar la serie Q8_0 o los pesos completos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; conviene revisar los terminos del modelo base meituan-longcat/VGR-Searcher-9B por si anaden condiciones adicionales.
- Produccion: no se proporcionan benchmarks ni evaluaciones de seguridad, por lo que el modelo deberia pasar una bateria propia de pruebas antes de desplegarse.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/ggufvault/VGR-Searcher-9B-i1-GGUF
- Repositorio de cuantizaciones estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/VGR-Searcher-9B-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B
- Version SFT del modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
