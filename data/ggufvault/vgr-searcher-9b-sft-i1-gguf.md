# ggufvault/VGR-Searcher-9B-SFT-i1-GGUF

## Resumen

VGR-Searcher-9B-SFT-i1-GGUF es una version cuantizada en formato GGUF del modelo meituan-longcat/VGR-Searcher-9B-SFT, un modelo multimodal de texto e imagen (pipeline image-text-to-text) derivado de la familia Qwen3.5, concretamente de Qwen/Qwen3.5-9B. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp, con el perfil denominado i1-GGUF basado en cuantizacion no lineal IQ* con proteccion de tensores de salida y embeddings en Q8_0. El modelo cuenta con 8.953.803.264 parametros segun los metadatos del Hub, aunque la model card indica 9,41B, y ocupa un repositorio de 6,1 GB.

El problema que resuelve es la ejecucion de un modelo multimodal de casi 9.000 millones de parametros en hardware local o de consumo, donde el peso completo en precision alta resulta costoso. Al ofrecerse en GGUF con cuantizacion IQ4_XS, es desplegable en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite integrar generacion conversacional con soporte de tool calling y procesamiento de imagenes y video en entornos con memoria limitada.

Es relevante ahora porque combina tres elementos: una arquitectura multimodal reciente de Qwen3.5, un ajuste fino especifico orientado a busqueda (VGR-Searcher) y una distribucion cuantizada que reduce la barrera de entrada para pruebas locales y prototipado en produccion con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto e imagen) |
| Parametros totales | 9,41B segun la model card; 8.953.803.264 segun los metadatos del Hub (no disponible la conciliacion entre ambas cifras) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (este repositorio); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en ggufvault/VGR-Searcher-9B-SFT-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp; el modelo base se distribuye en safetensors) |

## Arquitectura y entrenamiento

El modelo base es meituan-longcat/VGR-Searcher-9B-SFT, cuyo linaje procede de Qwen/Qwen3.5-9B y cuya arquitectura identificada en la model card es Qwen3_5ForConditionalGeneration, una arquitectura de generacion condicional que admite entradas de imagen, video y texto segun la plantilla de chat Jinja2 embebida. La plantilla incluye etiquetas de vision (`vision_start`, `image_pad`, `video_pad`, `vision_end`), lo que confirma el soporte multimodal imagen y video ademas de texto. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si el ajuste fino uso RLHF o DPO.

La cuantizacion i1-GGUF se construyo con llama.cpp aplicando cuantizacion no lineal IQ* con proteccion de tensores de salida y embeddings en Q8_0, bajo un perfil de proteccion denominado `kaggle_27b_q8`. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y cadena de pensamiento), compuesto por calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es un reparto estratificado en varios dominios: conversacion multi-turno, function calling, matematicas con razonamiento y fragmentos de codigo. La plantilla de chat es ChatML (Qwen / Thinking-Ready), lista para `--jinja`, con los tokens de parada `im_end` e `im_start`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes y video, con etiquetas de vision dedicadas en la plantilla de chat.
- Soporte de tool calling y function calling mediante el formato `tool_call` con argumentos en JSON.
- Capacidad de razonamiento en modo "thinking" segun la plantilla Thinking-Ready (etiquetas think).
- Razonamiento matematico y cadena de pensamiento, reforzado por el corpus de calibracion que incluye gsm8k.
- Generacion de codigo, con la calibracion basada en instrucciones de Python.
- Uso en agentes y razonamiento de varios pasos mediante bucle de tool calls.
- Integracion con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idiomas soportados: no disponible de forma explicita.

## Casos de uso

- Asistente de busqueda en local: el modelo se integra en un bucle agente que emite llamadas a una API de busqueda mediante tool calling, procesa los resultados y redacta una respuesta usando el formato `tool_call` y JSON.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con ChatML en un despliegue Ollama o llama.cpp, manteniendo el estado entre preguntas del usuario.
- Analisis de documentacion con imagenes: extrae informacion de capturas, diagramas o documentos escaneados gracias al soporte image-text-to-text con etiquetas de imagen.
- Analisis de video: utiliza el soporte de video de la plantilla para describir o resumir clips en tareas locales.
- Generacion de codigo asistida: produce y corrige fragmentos de Python en Hawks o editores, con la calibracion orientada a instrucciones de codigo.
- Prototipado de pipelines de razonamiento: emplea el modo thinking para problemas matematicos o de varios pasos en entornos de investigacion sin GPU de gran capacidad.
- Despliegue en estaciones de trabajo con memoria limitada: el formato IQ4_XS permite ejecutar el modelo en LM Studio o Open WebUI en equipos con 8-16 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos del modelo cuantizado en la informacion disponible. La model card incluye una imagen de referencia con puntuaciones de la familia Qwen3.5 de tamano pequeno copiada de Qwen/Qwen3.5-9B, pero no se aportan los valores numericos textuales ni resultados propios del ajuste fino VGR-Searcher.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,1 GB, por lo que IQ4_XS requiere aproximadamente 6-8 GB de VRAM o memoria unificada, incluyendo la cache KV.
- GPU recomendadas: H100, A100 o GPUs de 24 GB (RTX 4090, RTX 3090) para contextos largos y vision; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) para texto y vision con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superior con IQ4_XS, y en configuraciones de memoria unificada como Apple Silicon de 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints (endpoints_compatible). La plantilla Jinja esta embebida y requiere `--jinja` en llama.cpp.
- Latencia y throughput estimados: no disponible; dependen del hardware, la longitud de contexto y el runtime. El repositorio ha recibido 924 descargas en los tres dias transcurridos desde su creacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| VGR-Searcher-9B-SFT-i1-GGUF (este) | 9,41B (8,95B segun Hub) | no disponible | Si (imagen y video) | Apache 2.0 | GGUF IQ4_XS; repo de 6,1 GB |
| meituan-longcat/VGR-Searcher-9B-SFT | no disponible | no disponible | Si (imagen y video) | Apache 2.0 | Modelo base completo en safetensors |
| Qwen/Qwen3.5-9B | 9B | no disponible | Si | Apache 2.0 | Modelo base de Qwen3.5 |
| ggufvault/VGR-Searcher-9B-SFT-GGUF | 9,41B | no disponible | Si | Apache 2.0 | GGUF con Q8_0, Q6_K, Q5_K_M, Q4_K_M |

## Limitaciones y advertencias

- No se dispone de datos de sesgos, evaluaciones de seguridad ni resultados de benchmarks del ajuste fino especifico.
- Riesgo de alucinacion en tareas de busqueda y razonamiento: el cuantizado IQ4_XS introduce perdida adicional de precision frente al modelo base en safetensors.
- La longitud de contexto no esta documentada, por lo que no debe asumirse una ventana concreta en produccion.
- Los idiomas soportados no estan declarados; conviene verificar el rendimiento en castellano antes de desplegarlo.
- La model card declara 9,41B parametros mientras que los metadatos del Hub indican 8.953.803.264, una discrepancia sin explicar que puede afectar a estimaciones de memoria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las fuentes de calibracion deben cumplir sus propias condiciones; el calibrado usa datasets como OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca.
- La cuantizacion IQ4_XS puede degradar especialmente el modo thinking y el tool calling, que son sensibles a la precision.
- Es un modelo recien publicado (creado el 21 de diciembre de 2026) con 0 likes y 924 descargas, por lo que la validacion en produccion es limitada.

## Enlaces

- Modelo cuantizado: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-i1-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Linaje Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cuantizaciones Q-K: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca en Hugging Face (enlaces directos no incluidos en la informacion proporcionada).
