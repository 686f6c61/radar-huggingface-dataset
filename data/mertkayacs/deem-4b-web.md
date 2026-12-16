# mertkayacs/Deem-4B-web

## Resumen

Deem-4B-web es una distribucion cuantizada en GGUF del modelo Deem-4B de Eschatia Labs, empaquetada en siete shards para su ejecucion en navegador mediante wllama 4.0.0 y WebGPU. El modelo esta etiquetado como "decision-model", es decir, un modelo disenado para tareas de clasificacion y toma de decisiones estructuradas (seleccion de una accion entre un conjunto de opciones) en lugar de generacion libre de texto. El repositorio incluye un manifiesto (`browser-manifest.json`) con verificacion SHA-256 por shard, un archivo de calibracion y un `symbols.json` con los 62 IDs de tokens de respuesta y el token marcador de decision.

Con 4.205.751.296 parametros en pesos completos y un total de 2.708.805.024 bytes en cuantizacion Q4_K_M, el modelo esta pensado para inferencia local en cliente, sin backend de servidor. Su relevancia actual radica en que demuestra un flujo completo de despliegue de un modelo de 4B en el navegador con integridad criptografica verificable, almacenamiento en OPFS y offload a GPU via WebGPU, lo que habilita aplicaciones de decision en tiempo real con privacidad total de datos.

La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el GGUF embebe la plantilla de chat de Qwen3.5, lo que sugiere una base de la familia Qwen) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (imatrix), dividida en 7 shards |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (7 archivos, 2.708.805.024 bytes en total; shard mayor: 521.472.192 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos del Hub y la model card indican que el GGUF embebe el tokenizer y la plantilla de chat de Qwen3.5, lo que apunta a una arquitectura transformer derivada de la familia Qwen. El modelo esta marcado con la etiqueta `conversational` y `decision-model`, y el repositorio incluye un archivo `symbols.json` con 62 IDs de tokens de respuesta mas un token marcador de decision, lo que confirma que el modelo opera sobre un espacio de salida restringido a opciones discretas.

La cuantizacion se ha realizado con Q4_K_M e imatrix. Los datos de validacion publicados por el autor indican una concordancia de argmax del 95,16% entre la version nativa Q4_K_M y BF16 sobre 62 decisiones retenidas, con una brecha maxima de probabilidad de 0,1463. La integridad del split esta verificada: los 426 payloads de tensores y los 39 campos de metadatos no de cabecera coinciden con la fuente sin dividir. La calibracion no se modifica, por lo que la degradacion de ECE atribuible a la operacion de split es 0,0000, por debajo del umbral de refit de 0,02. Se incluye una prueba en ZeroGPU sobre una particion NVIDIA RTX Pro 6000 Blackwell Server Edition con soporte de offload a GPU.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Toma de decisiones estructurada: seleccion de una accion o respuesta entre un conjunto predefinido de 62 opciones, con un token marcador de decision.
- Conversacion: el modelo esta etiquetado como `conversational` y usa la plantilla de chat de Qwen3.5.
- Ejecucion en navegador: disenado para correr en cliente via wllama 4.0.0 sobre WebGPU, con almacenamiento de shards en OPFS y verificacion SHA-256.
- Integridad verificable: manifiesto con hashes por archivo y comprobacion de integridad de tensores y metadatos tras el split.
- Inferencia con offload a GPU: existe prueba de ejecucion con offload en GPU de servidor (RTX Pro 6000 Blackwell).
- No se documentan capacidades de generacion libre de texto, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Clasificacion de intenciones en el navegador: el modelo puede recibir el texto de un usuario y devolver una de las 62 acciones definidas en `symbols.json`, ejecutandose integramente en cliente sin enviar datos a un servidor, lo que es adecuado para aplicaciones con requisitos de privacidad estrictos.
- Enrutamiento de solicitudes en aplicaciones web: dado un conjunto fijo de rutas o acciones, el modelo selecciona la mas apropiada en tiempo de ejecucion en el navegador, eliminando la latencia de red de un backend de decision.
- Asistentes conversacionales con decisiones discretas: integrado en una interfaz de chat mediante la plantilla de Qwen3.5, el modelo gestiona el turno conversacional y emite una decision estructurada al final del mismo.
- Sistemas de recomendacion de accion en formularios o flujos guiados: el modelo elige el siguiente paso de un flujo predefinido a partir del contexto introducido por el usuario, con verificacion de integridad de los pesos en cada carga.
- Despliegue offline en aplicaciones de escritorio o PWA: al almacenar los siete shards en OPFS y verificar sus SHA-256, la aplicacion puede funcionar sin conexion una vez descargados los pesos, con 3,1 GiB de almacenamiento libre como requisito.
- Evaluacion y prototipado de modelos de decision en local: el repositorio incluye el informe de exportacion (`export-report.json`) con revisiones de origen, hashes y conteos de paridad, lo que facilita reproducir y auditar el proceso de cuantizacion y split.
- Control de calidad de cuantizacion: los datos de concordancia argmax (95,16%) y brecha de probabilidad (0,1463) permiten usar el modelo como referencia para validar pipelines de cuantizacion Q4_K_M con imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son metricas internas del proceso de cuantizacion y split:

| Metrica | Valor |
|---|---|
| Concordancia argmax Q4_K_M vs BF16 | 95,16% (62 decisiones retenidas) |
| Brecha maxima de probabilidad | 0,1463 |
| Integridad de tensores tras split | 426/426 payloads coincidentes |
| Integridad de metadatos tras split | 39/39 campos coincidentes |
| Degradacion de ECE por el split | 0,0000 (umbral de refit: 0,02) |
| Prueba ZeroGPU | accion `rest` coincidente en RTX Pro 6000 Blackwell |

## Requisitos de hardware

- Memoria de dispositivo minima (politica de admision): 8 GiB.
- Almacenamiento libre minimo: 3,1 GiB.
- Memoria viva estimada: 4,8 GiB.
- Tamano total de pesos: 2,7 GB (2.708.805.024 bytes en 7 shards).
- GPU recomendadas: la prueba publicada se realizo en NVIDIA RTX Pro 6000 Blackwell Server Edition con soporte de offload. No se especifican requisitos minimos de GPU para WebGPU en cliente.
- Compatibilidad con GPU de consumo: no disponible; la politica de admision se basa en memoria de dispositivo (8 GiB), no en un modelo de GPU concreto.
- Opciones de despliegue: wllama 4.0.0 en navegador (WebGPU + OPFS); llama.cpp con soporte de GPU nativo (existe prueba nativa); no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la velocidad WebGPU y la memoria pico en navegador se reportan desde el runtime de Emberwick, no en este repositorio.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es una cuantizacion especifica para navegador de Deem-4B, y no se han facilitado metricas de modelos alternativos de la misma categoria (modelos de decision de ~4B) para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Deem-4B-web (este) | 4.205.751.296 | no disponible | Apache 2.0 | GGUF Q4_K_M en 7 shards | Orientado a navegador via wllama/WebGPU |
| Deem-4B (base) | no disponible | no disponible | Apache 2.0 (segun base_model) | no disponible | Modelo fuente sin cuantizar |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y no debe asumirse.
- Espacio de salida restringido: el modelo esta disenado para elegir entre 62 opciones definidas en `symbols.json`; no es un modelo de generacion libre de texto.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; al tratarse de un modelo de decision, el riesgo se traslada a la seleccion incorrecta de accion.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar aplicaciones con conversaciones largas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor solicita contacto para patrocinio; no se indican restricciones adicionales en la model card.
- Requisitos de admision: la politica exige al menos 8 GiB de memoria de dispositivo y 3,1 GiB de almacenamiento libre; son estimaciones pendientes de medicion real en hardware de navegador.
- Rendimiento en navegador: la velocidad WebGPU y la memoria pico no estan medidas en este repositorio; la prueba publicada es en GPU de servidor via llama.cpp, no en navegador.
- Dependencia de runtime: el despliegue en navegador requiere wllama 4.0.0 y un runtime que lea `browser-manifest.json` y verifique los SHA-256; sin ese runtime, los shards no son directamente utilizables.
- Fecha de creacion y actualizacion: el repositorio figura creado el 2026-11-26 y actualizado el 2026-12-15, con 206 descargas y 0 likes; la adopcion es baja, lo que reduce la evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mertkayacs/Deem-4B-web
- Modelo base: https://huggingface.co/mertkayacs/Deem-4B
- Modelo base original (referenciado en tags): https://huggingface.co/eschatialabs/Deem-4B
- Contacto de patrocinio: founders@eschatialabs.com
- Archivos citados en la model card: `browser-manifest.json`, `export-report.json`, `symbols.json`, `Deem-4B-Q4_K_M-00001-of-00007.gguf` (disponibles en el repositorio de Hugging Face)
