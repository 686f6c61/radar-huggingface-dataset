# mertkayacs/Karar-4B-web

## Resumen

Karar-4B-web es una distribucion cuantizada en GGUF del modelo Karar-4B (desarrollado por Eschatia Labs), preparada especificamente para su ejecucion en navegador mediante wllama 4.0.0 y WebGPU. Se trata de un modelo de decision conversacional (decision-model) orientado a tareas de clasificacion y seleccion de acciones, con el turco como unico idioma declarado y una licencia Apache 2.0 permisiva.

El artefacto se distribuye dividido en siete shards Q4_K_M que suman 2.708.805.024 bytes (aproximadamente 2,7 GB), con un manifiesto `browser-manifest.json` que actua como lista autoritativa de ficheros y permite verificar los hashes SHA-256 de cada fragmento antes de cargarlo en OPFS (Origin Private File System). El modelo base cuenta con 4.205.751.296 parametros segun los metadatos del Hub, y la cuantizacion mantiene una concordancia de argmax del 96,72% frente a BF16 sobre 61 decisiones retenidas.

Su relevancia actual radica en que demuestra un flujo de despliegue completo de un modelo de ~4B en el navegador con verificacion criptografica de integridad, calibracion embebida y una politica de admision explicita de recursos (8 GiB de memoria de dispositivo y 3,1 GiB de almacenamiento libre). Es un caso practico de inferencia local en cliente sin backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el GGUF embebe tokenizer y plantilla de chat Qwen3.5) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (con fichero de calibracion incluido, generado con imatrix) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en 7 shards (2.708.805.024 bytes en total; shard mayor de 521.472.192 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Karar-4B en la documentacion proporcionada. El GGUF embebe el tokenizer y la plantilla de chat de Qwen3.5, lo que sugiere una arquitectura de la familia Qwen, pero no se confirma explicitamente. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta distribucion es el propio proceso de exportacion y particionado: los siete shards conservan la identidad de los 426 tensores y de los 39 campos de metadatos no de cabecera respecto al GGUF sin dividir, y el fichero de calibracion permanece inalterado, de modo que la degradacion de ECE atribuible a la operacion de split es de 0,0000 (por debajo del umbral de refit de 0,02). Se incluye ademas un `export-report.json` con revisiones de origen, hashes, recuentos de paridad y una prueba de ejecucion en ZeroGPU sobre una particion NVIDIA RTX Pro 6000 Blackwell Server Edition con soporte de offload a GPU.

## Capacidades

- Modelo de decision conversacional: produce una accion o etiqueta seleccionada entre un conjunto cerrado de opciones.
- Conjunto de salida restringido: `symbols.json` define 62 IDs de token de respuesta y el ID del token marcador de decision.
- Verificacion de integridad en cliente: el runtime lee `browser-manifest.json` y comprueba el SHA-256 de cada shard antes de cargarlo.
- Almacenamiento persistente en navegador mediante OPFS.
- Ejecucion con offload a GPU via WebGPU (wllama 4.0.0).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad conversacional de un solo turno orientada a la toma de decision; no se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- Soporte multilingue limitado al turco.

## Casos de uso

- Clasificacion de intenciones en asistentes web en turco: el modelo recibe el mensaje del usuario y devuelve una de las 62 acciones codificadas en `symbols.json`, lo que permite enrutar peticiones dentro de una aplicacion de navegador sin enviar datos a un servidor.
- Enrutado de decisiones en formularios y flujos guiados: dado un estado conversacional, el modelo selecciona la siguiente accion valida del flujo, aprovechando que la salida esta restringida a un vocabulario cerrado de tokens de decision.
- Procesamiento local con privacidad por diseno: al ejecutarse integramente en el navegador via wllama y OPFS, los datos del usuario no abandonan el dispositivo, lo que es adecuado para sectores con requisitos de residencia de datos.
- Triaje de solicitudes en portales de atencion ciudadana en turco: el modelo puede etiquetar y derivar consultas entrantes a la categoria correspondiente antes de que intervenga un agente humano.
- Modulos de decision embebidos en aplicaciones web progresivas (PWA): la politica de admision (8 GiB de memoria de dispositivo, 3,1 GiB de almacenamiento libre, 4,8 GiB de memoria viva estimada) permite decidir en tiempo de carga si el dispositivo puede ejecutar el modelo y degradar a un modo alternativo si no.
- Validacion de pipelines de cuantizacion: el repositorio sirve como referencia reproducible para verificar paridad entre un GGUF particionado y su origen BF16 (96,72% de concordancia de argmax, gap maximo de probabilidad de 0,1430), util en equipos que industrializan exportaciones GGUF.
- Pruebas de integracion de inferencia en cliente: el `export-report.json` y la prueba en ZeroGPU permiten auditar el comportamiento del modelo en hardware concreto antes de desplegarlo a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son metricas internas de la cuantizacion:

| Metrica | Valor |
|---|---|
| Concordancia de argmax Q4_K_M frente a BF16 | 96,72% (61 decisiones retenidas) |
| Gap maximo de probabilidad nativo | 0,1430 |
| Integridad del split | 426 tensores y 39 campos de metadatos coincidentes con el origen |
| Degradacion de ECE por el split | 0,0000 (umbral de refit: 0,02) |
| Prueba ZeroGPU | Coincidencia con la accion `socialize` registrada para la peticion `6b92b455c99535f1df4b0045f5854573730ca95fc69103eb23af813a30aa0559` |

## Requisitos de hardware

- Memoria viva estimada: 4,8 GiB (estimacion de admision, pendiente de medicion real en hardware de navegador).
- Politica de admision: minimo 8 GiB de memoria de dispositivo y 3,1 GiB de almacenamiento libre.
- Almacenamiento: 2.708.805.024 bytes para los siete shards, mas el fichero de calibracion y los metadatos del manifiesto.
- GPU: la prueba nativa se realizo sobre una NVIDIA RTX Pro 6000 Blackwell Server Edition con soporte de offload a GPU; no se documentan requisitos minimos de GPU para el modo navegador.
- GPU de consumo: no disponible; el modelo esta disenado para WebGPU en el navegador, por lo que depende de la implementacion WebGPU del dispositivo.
- Opciones de despliegue: wllama 4.0.0 en navegador (WebGPU + OPFS) y llama.cpp con soporte de GPU nativo.
- Latencia y throughput: no disponibles; la velocidad WebGPU y el pico de memoria en navegador se reportan desde la linea de runtime de Emberwick, no en esta ficha.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el propio modelo base `mertkayacs/Karar-4B` (sin cuantizar) es la alternativa directa para entornos con GPU dedicada, y la variante `eschatialabs/Karar-4B` es el origen declarado en los metadatos del Hub.

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Karar-4B-web | 4.205.751.296 | no disponible | GGUF Q4_K_M en 7 shards | Apache 2.0 | Si (wllama + WebGPU + OPFS) |
| Karar-4B (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| eschat ialabs/Karar-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: solo se declara turco (`tr`); el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- Tarea restringida: es un modelo de decision con un vocabulario de salida cerrado de 62 tokens mas el marcador de decision; no es un modelo de generacion libre de proposito general.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar conversaciones multi-turno largas.
- Estimaciones de hardware: los 4,8 GiB de memoria viva y los umbrales de admision son estimaciones pendientes de medicion en hardware de navegador real; el rendimiento WebGPU no esta verificado en este repositorio.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de error en la informacion disponible; al tratarse de un modelo de clasificacion, el riesgo se traslada a seleccionar una accion incorrecta del conjunto cerrado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime wllama por separado.
- Dependencia de runtime: el despliegue en navegador requiere wllama 4.0.0 y un navegador con WebGPU y OPFS operativos; no hay fallback documentado para navegadores sin WebGPU.
- Integridad: el manifiesto y los hashes SHA-256 son parte del contrato de carga; omitir la verificacion invalida las garantias de paridad reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mertkayacs/Karar-4B-web
- Modelo base en Hugging Face: https://huggingface.co/mertkayacs/Karar-4B
- Contacto de patrocinio del autor: founders@eschatialabs.com
