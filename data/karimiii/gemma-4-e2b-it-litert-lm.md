# karimiii/gemma-4-E2B-it-litert-lm

## Resumen

Gemma 4 E2B es un modelo de lenguaje de Google, miembro de la familia Gemma, construido con la misma investigacion y tecnologia que los modelos Gemini. En esta ficha se documenta la variante publicada por el usuario karimiii bajo el identificador `karimiii/gemma-4-E2B-it-litert-lm`, que es una cuantizacion del modelo base `google/gemma-4-E2B-it` empaquetada en formato `.litertlm` para su despliegue mediante el framework LiteRT-LM de Google.

El modelo esta disenado especificamente para inferencia en dispositivo (on-device): Android, iOS, escritorio, IoT y web. Su interes principal radica en que permite acceso privado a IA generativa sin conexion a internet, gracias a un esquema de cuantizacion mixta (2, 4 y 8 bits) que reduce la huella de pesos a tan solo 0,8 GB en casos de uso solo texto, con 1,12 GB de parametros de embedding mapeados en memoria. La variante incluye ademas modulos de vision y audio que se cargan bajo demanda.

LiteRT-LM es una capa de orquestacion construida sobre LiteRT, el runtime multiplataforma de Google, que aporta aceleracion por hardware via XNNPack (CPU) y ML Drift (GPU), junto con gestion de KV-cache, plantillas de prompt y soporte de function calling. El repositorio ocupa 26,8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Gemma 4 de Google; detalles de capas y atencion no publicados en la informacion disponible) |
| Parametros totales | no disponible (la nomenclatura E2B sugiere un modelo efectivo de aproximadamente 2 mil millones de parametros, pero no se confirma en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible con precision; la model card menciona benchmarks con contexto de 2048 tokens y afirma que el modelo soporta "hasta" un valor que queda truncado en la informacion proporcionada |
| Tipos de cuantizacion | mixta: 2 bits, 4 bits y 8 bits (esquema de cuantizacion movil Gemma-4 con quantization-aware training) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del transformer (numero de capas, dimensiones, mecanismo de atencion ni si emplea variantes como MoE o attention lineal). Lo que si se documenta es el proceso de cuantizacion: LiteRT-LM aplica un esquema de cuantizacion movil especifico de Gemma 4 basado en quantization-aware training, que combina pesos de 2, 4 y 8 bits. Este esquema reduce la huella de memoria de pesos a 0,8 GB para uso solo texto, mientras que los 1,12 GB de parametros de embedding se gestionan mediante memory mapping del runtime.

Los modulos de vision y audio no se cargan de forma permanente, sino bajo demanda, lo que reduce el consumo de memoria en plataformas con recursos limitados. El stack LiteRT-LM aporta aceleracion via XNNPack en CPU y ML Drift en GPU, ademas de gestion de KV-cache, plantillas de prompt y function calling. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (la variante `-it` indica ajuste por instrucciones).
- Procesamiento de vision: el modelo incluye un modulo de vision que se carga bajo demanda.
- Procesamiento de audio: incluye un modulo de audio cargado bajo demanda.
- Function calling / tool calling: soportado de forma nativa por el stack LiteRT-LM.
- Gestion de KV-cache y plantillas de prompt integradas en el runtime.
- Ejecucion en dispositivo sin conexion a internet, lo que habilita casos de uso con privacidad por diseno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en movil sin conexion: el modelo puede gestionar conversaciones multi-turno directamente en Android o iOS mediante la app Google AI Edge Gallery o integrarse via LiteRT-LM, garantizando privacidad total al no enviar datos a la nube.
- Procesamiento de documentos y OCR en dispositivo: con el modulo de vision cargado bajo demanda, el modelo puede describir imagenes o extraer informacion de capturas y documentos escaneados sin salir del dispositivo.
- Transcripcion y comprension de audio local: el modulo de audio permite tareas de comprension de voz en dispositivos IoT o moviles sin depender de servicios externos.
- Automatizacion de flujos con tool calling en apps moviles: la integracion de function calling en LiteRT-LM permite que el modelo invoque APIs locales (calendario, contactos, ajustes del sistema) en pipelines de agentes de un solo paso o multi-paso.
- Despliegue en navegador web: la demo en Hugging Face Spaces demuestra que el modelo puede ejecutarse en web, habilitando asistentes integrados en paginas sin backend de inferencia.
- Prototipado rapido en escritorio e IoT: la CLI de LiteRT-LM permite lanzar el modelo en Linux, macOS o Windows, y en dispositivos embebidos, para validar casos de uso antes de portar a produccion.
- Aplicaciones de accesibilidad: descripcion de imagenes y lectura de texto en voz alta en tiempo real en dispositivos de gama media, gracias a la baja huella de memoria (0,8 GB de pesos en texto).

## Benchmarks y rendimiento

La model card menciona que se realizaron benchmarks con 1024 tokens de prefill y 256 tokens de decodificacion, con una longitud de contexto de 2048 tokens, ejecutados via LiteRT-LM. Sin embargo, los resultados numericos concretos no estan incluidos en la informacion proporcionada (el texto queda truncado). Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,8 GB para pesos en modo solo texto, mas 1,12 GB de embeddings mapeados en memoria; los modulos de vision y audio se cargan bajo demanda y anaden consumo adicional no cuantificado en la informacion.
- GPU recomendadas: no se especifican modelos concretos; el runtime emplea ML Drift para aceleracion GPU y XNNPack para CPU. Esta pensado para GPUs integradas de moviles y SoCs de escritorio, no para GPUs de datacenter.
- Cabe en GPU de consumo: si, el objetivo del modelo es precisamente ejecutarse en hardware de consumo y movil (Android, iOS, IoT). No se detallan modelos concretos de GPU de escritorio.
- Opciones de despliegue: LiteRT-LM (CLI de escritorio, app Google AI Edge Gallery en Android/iOS, demo web en Hugging Face Spaces). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.litertlm` es especifico de LiteRT-LM.
- Latencia y throughput: no disponibles en la informacion proporcionada; los benchmarks se tomaron con 1024 tokens de prefill y 256 de decode sobre contexto de 2048, pero sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparacion se limita a aspectos estructurales conocidos:

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Gemma 4 E2B (esta variante) | no disponible (E2B) | no disponible | `.litertlm` | Apache 2.0 | LiteRT-LM (movil, IoT, web) |
| Gemma 4 E2B base (`google/gemma-4-E2B-it`) | no disponible (E2B) | no disponible | no disponible | Apache 2.0 | Multiples runtimes |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer comparaciones de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- La informacion sobre arquitectura interna, numero de parametros exactos, contexto maximo e idiomas soportados no esta disponible en la documentacion proporcionada; cualquier evaluacion de produccion deberia consultar la model card original de `google/gemma-4-E2B-it`.
- El formato `.litertlm` es propietario de LiteRT-LM: no es compatible con vLLM, llama.cpp, Ollama, TGI ni otras herramientas estandar de inferencia, lo que limita la portabilidad del despliegue.
- La cuantizacion agresiva (pesos de 2 bits en parte del modelo) puede degradar la calidad respecto al modelo base sin cuantizar; no se han publicado metricas de degradacion en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas de alucinacion ni evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base de Google (`google/gemma-4-E2B-it`), ya que la licencia del derivado podria estar sujeta a condiciones adicionales del modelo original.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-06; se trata de una publicacion reciente y sin validacion comunitaria, por lo que no hay evidencia de robustez en produccion.
- El autor del repositorio (karimiii) no es Google; la model card citada parece provenir de `litert-community`, lo que sugiere una republicacion. Conviene verificar la procedencia y la integridad de los pesos antes de usarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karimiii/gemma-4-E2B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Blog de Google sobre cuantizacion de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentacion de LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- CLI de LiteRT-LM: https://ai.google.dev/edge/litert-lm/cli
- App Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- App Google AI Edge Gallery (iOS): https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Demo web en Hugging Face Spaces: https://huggingface.co/spaces/tylermullen/Gemma4
