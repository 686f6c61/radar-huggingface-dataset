# muslimanim/Muse-Glimmer-1.5-30B-Uncensored-DFlash2-Tiiny-256K

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-DFlash2-Tiiny-256K es una distribucion auto-contenida de un modelo de vision-lenguaje derivado de Muse Glimmer 1.5 30B (meta-models), preparada por el usuario muslimanim para el acelerador Tiiny Pocket 48G XH2 (NPU de 48 GB). Sobre el checkpoint base se ha fusionado un adaptador "uncensored" de rango uno (AtomicChat) con fuerza 1.1 en BF16 antes de cuantizar, y se ha empaquetado con grafos compilados para TiinyOS junto con un runtime ARM64.

El aspecto diferencial es la decodificacion especulativa DFlash-2: el modelo principal se empareja con un asistente (Meta Glimmer assistant) que propone hasta siete tokens a partir de una lista corta de 49.152 tokens optimizada para ingles, y el modelo completo verifica las propuestas con sus 52 capas y su vocabulario de 202.048 tokens. En las pruebas del autor sobre el dispositivo, el decodificador DFlash-2 alcanzo una mediana de 10,71 tokens/s, un 57 % mas rapido que sin drafting.

La ventana de contexto es de 262.144 tokens (256K) compartida entre prompt, razonamiento y respuesta, lo que la situa en la gama alta de contexto para un modelo de 30B desplegable en hardware dedicado. El paquete pesa 23,4 GB y esta pensado para ejecutarse exclusivamente en Tiiny Pocket, no en GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de vision (52 capas de lenguaje y 50 capas de vision, segun la model card); decodificacion especulativa DFlash-2 con modelo asistente |
| Parametros totales | 30B (segun el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre prompt, razonamiento y respuesta |
| Tipos de cuantizacion | 4-bit SSFP para pesos de lenguaje, FP16 para embeddings de tokens, 8-bit para el codificador de vision |
| Idiomas soportados | no disponibles; la lista corta de drafting esta optimizada para ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 23,4 GB) mas grafos compilados Tiiny Craft, tokenizer y runtime ARM64 en `image.tar.zst` (343 MiB) |
| Pipeline | image-text-to-text |
| Resolucion de imagen | redimensionado y padding a 448 x 448 |
| Reserva de NPU | 34.816 MB (71 % del dispositivo de 48 GB); pico medido de 31.759 MiB |
| Biblioteca | generic |

## Arquitectura y entrenamiento

El modelo parte de Muse Glimmer 1.5 30B, un modelo multimodal texto-imagen con 52 capas de lenguaje y 50 capas de vision. Antes de la cuantizacion, el autor fusiono en el checkpoint BF16 el adaptador de rango uno de AtomicChat (Muse-Glimmer-1.5-30B-Uncensored-GGUF) con fuerza 1.1, lo que elimina o relaja los rechazos del modelo base. El paquete se genero con el exportador `tiiny-export` usando `--context-length 256K` y `--dflash2` junto con el checkpoint del asistente de Meta (Muse-Glimmer-1.5-30B-assistant). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion principal es DFlash-2. El asistente observa las ultimas 176 posiciones y propone hasta siete tokens de una lista corta de 49.152 tokens optimizada para ingles. Glimmer verifica todas las propuestas de una vez con sus 52 capas y su vocabulario completo de 202.048 tokens; ante el primer desacuerdo, Glimmer aporta la correccion y el runtime descarta el resto de conjeturas. La NPU XH2 se encarga de la verificacion y de la reparacion de cache, y el worker de inferencia usa los cuatro nucleos Cortex-A720 mas rapidos cuando estan disponibles. En las ultimas 192 posiciones antes de alcanzar el limite de 256K, el runtime vuelve a la generacion token a token para mantener disponible todo el contexto. El drafting esta activo por defecto en chat de texto y puede desactivarse con `"use_draft": false`; las peticiones de imagen y de herramientas usan el decodificador de un solo token.

## Capacidades

- Generacion de texto y conversacion multi-turno con streaming o respuesta completa.
- Vision-lenguaje: cada conversacion acepta texto y hasta una imagen fija (redimensionada a 448 x 448).
- Modo de razonamiento ("thinking") activable o desactivable desde TiinyOS o via `chat_template_kwargs.enable_thinking`; los niveles de `reasoning_effort` son `low`, `medium`, `high` y `xhigh`. La respuesta devuelve el razonamiento en `reasoning_content` y la respuesta final en `content`.
- Tool calling compatible con OpenAI function tools, con llamadas en streaming y resultados de seguimiento.
- Respuestas sin censura (adaptador uncensored fusionado), orientadas a contenido que el modelo base rechazaria.
- Contexto largo de 262.144 tokens, aprovechable en documentos extensos o conversaciones largas.
- API de chat compatible con OpenAI en TiinyOS (`/v1/chat/completions`).
- Multiidioma: no disponible; solo se indica que la lista corta del drafting esta optimizada para ingles.
- Capacidades de codigo y matematicas: no documentadas explicitamente en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos en local: con 262.144 tokens de contexto, se puede cargar un manual tecnico, un expediente o un libro completo y hacer preguntas sobre detalles distribuidos a lo largo del texto sin troceado ni RAG.
- Asistente de vision en dispositivo aislado: el modelo procesa una imagen fija junto con la pregunta (capturas de pantalla, diagramas, fotos de producto) sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Atencion a usuarios sin censura editorial: el adaptador uncensored permite responder a consultas sensibles que el modelo base rechazaria, util en investigacion, redaccion o analisis de contenido.
- Agentes locales con tool calling: la integracion con OpenAI function tools facilita construir agentes que consulten APIs internas o ejecuten acciones en un entorno controlado por el dispositivo.
- Razonamiento con esfuerzo configurable: los niveles `low`/`medium`/`high`/`xhigh` permiten ajustar el coste computacional por consulta, usando `low` para preguntas directas y `xhigh` para tareas complejas con muchos pasos.
- Procesamiento por lotes en local con aceleracion especulativa: en peticiones de texto en ingles, DFlash-2 aporta un 57 % de mejora de velocidad frente a la generacion sin drafting (10,71 tokens/s de mediana), util para tareas repetitivas en el dispositivo.
- Entorno de desarrollo con API compatible con OpenAI: al exponer `/v1/chat/completions`, se pueden reutilizar SDK de OpenAI y herramientas existentes simplemente cambiando la URL base y el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento es de velocidad de generacion:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de generacion con DFlash-2 | 10,71 tokens/s (mediana) | Tres chats en ingles, dispositivo Tiiny Pocket 48G XH2 |
| Mejora frente a generacion sin drafting | 57 % | Misma prueba, `use_draft` desactivado |
| Pico de memoria NPU | 31.759 MiB | Reserva configurada de 34.816 MB (71 % de 48 GB) |

## Requisitos de hardware

- VRAM/NPU: reserva de 34.816 MB (71 %) en la NPU XH2 de 48 GB del Tiiny Pocket; pico medido de 31.759 MiB. El paquete completo ocupa 23,4 GB en disco.
- Hardware objetivo: Tiiny Pocket con NPU XH2 de 48 GB y TiinyOS. Se usa un worker de inferencia en los cuatro nucleos Cortex-A720 mas rapidos cuando estan disponibles.
- GPU de consumo: no es compatible; el paquete incluye grafos compilados Tiiny Craft y un runtime ARM64 Linux especifico, no pesos en formato estandar listos para GPUs convencionales.
- Despliegue: unicamente mediante TiinyOS, importando el paquete desde el dashboard o la API local (`/api/v1/models/import/local`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 10,71 tokens/s de mediana con DFlash-2 en chats de texto en ingles; sin datos de latencia para imagenes o tool calling (usan el decodificador de un solo token).

## Comparativa con modelos similares

Dentro del propio repositorio del autor existe una version equivalente con ventana de 64K:

| Aspecto | DFlash2-Tiiny-256K (este) | DFlash2-Tiiny-64K | Muse-Glimmer-1.5-30B (base) |
|---|---|---|---|
| Contexto | 262.144 tokens | 65.536 tokens | no disponible |
| Parametros | 30B | 30B | 30B |
| Checkpoint de partida | Base + adaptador uncensored (fuerza 1.1) | Base + adaptador uncensored (fuerza 1.1) | Sin adaptador |
| Cuantizacion | 4-bit SSFP + FP16 + 8-bit vision | no disponible | BF16 (checkpoint) |
| Licencia | no disponible | no disponible | no disponible |
| Hardware | Tiiny Pocket 48G XH2 | Tiiny Pocket 48G XH2 (menor reserva de memoria) | GPU convencional si se usa el checkpoint sin compilar |
| Uso recomendado | Contexto muy largo | Menor reserva de memoria | Base para adaptaciones |

No se dispone de modelos comparables de la misma categoria (30B multimodal con packing NPU especifico) con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: al no constar la licencia, no se puede determinar si el uso comercial esta permitido; habria que consultar con el autor y con la licencia del modelo base y del adaptador.
- El adaptador uncensored relaja los filtros de seguridad del modelo base; en produccion esto implica riesgo de generar contenido inapropiado, ilegal o peligroso sin rechazo.
- Riesgo de alucinacion: la model card no documenta evaluaciones de fiabilidad; el contexto largo de 256K puede agravar el problema de recuperar con precision informacion en posiciones intermedias.
- La lista corta del drafting esta optimizada para ingles; el rendimiento con otros idiomas no esta caracterizado y puede degradarse.
- Una sola imagen por conversacion, sin soporte documentado de multi-imagen ni video.
- El drafting se desactiva en las ultimas 192 posiciones antes de 256K, por lo que las respuestas muy cerca del limite pierden la aceleracion especulativa.
- Los paquetes de imagen y de tool calling usan el decodificador de un solo token, sin la mejora del 57 %, por lo que son mas lentos.
- Dependencia total del ecosistema TiinyOS y del hardware XH2: no es portable a GPUs estandar ni a otros frameworks de inferencia sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de los datos de rendimiento aportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muslimanim/Muse-Glimmer-1.5-30B-Uncensored-DFlash2-Tiiny-256K
- Version 64K: https://huggingface.co/muslimanim/Muse-Glimmer-1.5-30B-Uncensored-DFlash2-Tiiny-64K
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente de Meta para drafting: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Adaptador uncensored de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Tiiny Pocket: https://tiiny.ai
- Documentacion para desarrolladores: https://dev.tiiny.ai
