# litert-community/gemma-4-12B-it-litert-lm

## Resumen

`litert-community/gemma-4-12B-it-litert-lm` es la version en formato LiteRT-LM del modelo Gemma 4 12B instruct de Google, empaquetada por la comunidad `litert-community` para su despliegue en macOS, Linux, Windows y navegador. El archivo principal, `gemma-4-12B-it.litertlm`, soporta las modalidades de texto, vision y audio, e incluye Multi-Token Prediction (MTP) para decodificacion especulativa y reduccion de latencia.

El modelo esta pensado para ejecucion en dispositivo ("on device"), de modo que el usuario obtiene acceso privado a IA generativa sin conexion a internet. LiteRT-LM es una capa de orquestacion sobre LiteRT, el runtime multiplataforma de Google, que aporta aceleracion via XNNPack en CPU y ML Drift en GPU, ademas de gestion de KV-cache, plantillas de prompt y function calling.

Su relevancia actual radica en que permite reproducir la experiencia de inferencia local de un modelo de 12B con ~6,9 GB en disco y capacidad de hasta 128k tokens de contexto en equipos con memoria suficiente, con soporte oficial para Windows, macOS, Linux y web mediante la misma pila tecnologica que alimenta la app Google AI Edge Gallery.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Multi-Token Prediction (MTP); detalles internos no disponibles |
| Parametros totales | 12B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE, no disponible) |
| Longitud de contexto | Hasta 128k tokens en dispositivos con memoria suficiente (benchmarks realizados a 4096 tokens) |
| Tipos de cuantizacion | No disponible (formato LiteRT-LM precompilado; tamano en disco 6883 MB en las pruebas publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo base. Se conoce que Gemma 4 forma parte de la familia de modelos ligeros de Google, construida sobre la misma investigacion y tecnologia que Gemini, y que esta variante es de tamano medio y esta orientada a escritorio. El paquete LiteRT-LM se entrega en un formato de ejecucion especifico que incorpora MTP (Multi-Token Prediction), lo que habilita decodificacion especulativa dentro del propio runtime para reducir latencia.

LiteRT-LM anade sobre LiteRT el manejo de KV-cache, plantillas de prompt y function calling. El archivo `gemma-4-12B-it.litertlm` incorpora ademas modalidades de vision y audio junto con el tratamiento de texto. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en instrucciones de tipo chat.
- Procesamiento de vision (entrada de imagenes) y audio.
- Multi-Token Prediction (MTP) con decodificacion especulativa integrada en el runtime.
- Soporte de function calling mediante las APIs de LiteRT-LM.
- Gestion de contexto largo: el modelo soporta hasta 128k tokens si la memoria del dispositivo lo permite.
- Ejecucion local sin conexion a internet, con privacidad de datos por diseno.
- Compatibilidad multiplataforma via LiteRT-LM: macOS, Linux, Windows y web.

## Casos de uso

- Asistentes privados en escritorio: el modelo se ejecuta integramente en local, permitiendo a un usuario procesar documentos y conversaciones sensibles sin enviar datos a la nube. Es adecuado por su tamano de 12B y el soporte de privacidad por diseno.
- Analisis de documentos con imagenes: gracias a la modalidad de vision, puede extraer informacion de capturas de pantalla, facturas o graficos en flujos de trabajo de escritorio. Encaja por el soporte multimodal dentro del mismo archivo `.litertlm`.
- Transcripcion y comprension de audio local: la modalidad de audio permite clasificar, resumir o responder preguntas sobre grabaciones sin salida a la red, ideal para notas de reunion o atencion al cliente.
- Asistentes de codigo en IDE o CLI: el soporte de function calling y MTP acelera respuestas interactivas, lo que permite integrarlo como copiloto en editores o herramientas de linea de comandos en equipos de desarrollo.
- Chat web en navegador: mediante el demo web de LiteRT-LM, el modelo puede desplegarse como chatbot interactivo en el navegador para entornos de demostracion o educacion sin servidor.
- Automatizacion de flujos con function calling: en aplicaciones de escritorio, puede orquestar llamadas a herramientas locales (lectura de ficheros, APIs internas) usando la plantilla de prompt y el mecanismo de function calling de LiteRT-LM.
- Aplicaciones en entornos sin conectividad: para escenarios de campo (sanitario, industrial, educativo), el modelo funciona offline en equipos portatiles, aprovechando la ventana de contexto extendida y la multimodalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada. La model card incluye mediciones de rendimiento de inferencia por dispositivo:

| Dispositivo | Backend | Prefill (tokens/s) | Decode (tokens/s) | TTFT (s) | Tamano (MB) | Memoria GPU (MB) |
|---|---|---|---|---|---|---|
| NVidia 4090 24GB | GPU | 3548 | 69 | 0.3 | 6883 | ~7790 |
| MacBook M4 Pro 48GB | GPU | 297 | 29 | 3.48 | 6883 | ~7870 |
| MacBook Air M4 16GB | GPU | 114 | 15 | 9.13 | 6883 | ~7900 |
| NVidia 5080 16GB | GPU | 391 | 50 | 2.5 | 6883 | ~7300 |

Estas pruebas se realizaron con 1024 tokens de prefill y 256 de decode, contexto de 4096 tokens, caches habilitadas e inicializadas, y sin incluir el tiempo de carga en el TTFT (notas de la model card).

## Requisitos de hardware

- Memoria GPU estimada: alrededor de 7,3-7,9 GB segun las pruebas oficiales (LiteRT-LM), lo que incluye el modelo y el KV-cache para 4096 tokens.
- Tamano en disco del archivo principal: 6883 MB.
- GPU recomendadas segun datos publicados: NVIDIA RTX 4090 (24 GB), NVIDIA RTX 5080 (16 GB), Apple M4 Pro (48 GB unificados), Apple M4 (16 GB unificados).
- Compatibilidad con GPU consumer: cabe en RTX 4090, RTX 5080, MacBook Air M4 16 GB y MacBook Pro M4 Pro, con margen reducido en los equipos de 16 GB.
- Opciones de despliegue: LiteRT-LM v0.17 o superior (requisito de la model card); hay una variante GPU especifica (`gemma-4-12B-it-gpu.litertlm`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: hasta 3548 tokens/s de prefill y 69 tokens/s de decode en RTX 4090; 29 tokens/s de decode en M4 Pro y 15 tokens/s en M4 (16 GB), con TTFT de 0,3 s, 3,48 s y 9,13 s respectivamente.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo referencia el modelo base `google/gemma-4-12B-it` y no incluye datos de modelos comparables ni sus rendimientos.

## Limitaciones y advertencias

- Licencia Apache 2.0 para el paquete `litert-community`, pero conviene revisar la licencia y condiciones del modelo base `google/gemma-4-12B-it`, que pueden imponer restricciones adicionales de uso comercial.
- Se requiere LiteRT-LM v0.17 o superior; versiones anteriores no pueden ejecutar el archivo `.litertlm`.
- La ejecucion con contexto largo (hasta 128k) depende de la memoria del dispositivo; la model card advierte de reducir `max_num_tokens` si aparecen problemas de memoria.
- Los benchmarks de rendimiento se realizaron con caches inicializadas; la primera ejecucion puede presentar mayor latencia y consumo de memoria.
- El tamano del repo (81,3 GB) sugiere que contiene multiples variantes; no se detalla cuales corresponden a cada arquitectura ni cuantizacion.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, cobertura de idiomas ni resultados de calidad, por lo que no se puede evaluar su robustez en produccion.
- El modelo esta orientado a ejecucion en dispositivo y escritorio; no hay informacion sobre despliegue en servidores con frameworks de alta concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/gemma-4-12B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Documentacion LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- CLI LiteRT-LM: https://ai.google.dev/edge/litert-lm/cli
- Demo web: https://github.com/google-ai-edge/LiteRT-LM/web_demos/chat/index.html
- Aplicaciones de ejemplo: https://github.com/google-ai-edge/litert-samples
- Archivo principal: https://huggingface.co/litert-community/gemma-4-12B-it-litert-lm/blob/main/gemma-4-12B-it.litertlm
