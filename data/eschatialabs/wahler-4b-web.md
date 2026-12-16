# eschatialabs/Wahler-4B-web

## Resumen

Wahler-4B-web es una distribucion cuantizada en GGUF del modelo Wahler-4B (base `mertkayacs/Wahler-4B`), publicada por eschatialabs con el objetivo de ejecutarlo dentro del navegador mediante wllama 4.0.0 y WebGPU a traves del runtime Emberwick. Se trata de un modelo de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) empaquetado en siete shards Q4_K_M que suman 2.708.805.024 bytes, disenado como modelo de decision ("decision-model") en aleman.

La relevancia de esta ficha radica en su enfoque de despliegue: no es un modelo nuevo, sino una adaptacion de inferencia en cliente que verifica integridad por SHA-256, almacena los shards en OPFS y aplica un fichero de calibracion incluido. El autor reporta una concordancia argmax del 97,50 % frente al BF16 nativo en 40 decisiones retenidas y una degradacion de ECE por el troceado de 0,0000, lo que permite evaluar la fidelidad de la cuantizacion para tareas de clasificacion o seleccion de acciones.

La licencia es Apache 2.0 y el unico idioma declarado es el aleman. El contexto maximo, el esquema de atencion y los datos de entrenamiento no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona plantilla de chat Qwen3.5) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (siete shards, con fichero de calibracion imatrix) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (siete shards, maximo 521.472.192 bytes cada uno) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `mertkayacs/Wahler-4B` ni sobre su proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, o innovaciones tecnicas como decodificacion especulativa. El unico dato estructural inferible es que el GGUF embebe el tokenizador y la plantilla de chat de Qwen3.5, lo que sugiere una familia derivada de Qwen, sin que pueda confirmarse el esquema exacto.

Lo que si documenta el autor es el proceso de cuantizacion y troceado: la build Q4_K_M se divide en siete ficheros, todos los 426 tensores y los 39 campos de metadatos no de cabecera coinciden con la fuente sin trocear, y el fichero de calibracion no se modifica. El autor reporta una prueba en GPU (NVIDIA RTX Pro 6000 Blackwell Server Edition con offload) en la que la build troceada reproduce la accion `socialize` registrada para una peticion concreta. La concordancia argmax Q4_K_M frente a BF16 es del 97,50 % en 40 decisiones retenidas, con una brecha maxima de probabilidad de 0,3419.

## Capacidades

- Modelo de decision: orientado a seleccionar acciones o respuestas a partir de un conjunto cerrado de 62 tokens de respuesta y un token marcador de decision, definidos en `symbols.json`.
- Generacion de texto conversacional en aleman, con plantilla de chat Qwen3.5 embebida en el GGUF.
- Inferencia en navegador mediante wllama 4.0.0 y WebGPU, con verificacion de integridad SHA-256 y almacenamiento de shards en OPFS.
- Compatible con endpoints (`endpoints_compatible` segun los tags del Hub).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Clasificacion de decisiones en cliente: el modelo puede ejecutarse integramente en el navegador para elegir entre un conjunto cerrado de 62 acciones, sin enviar datos a un servidor, gracias al empaquetado GGUF con `symbols.json` y al runtime wllama.
- Asistentes conversacionales en aleman con privacidad por diseno: al cargar los shards en OPFS y verificar SHA-256, la conversacion permanece en el dispositivo, adecuado para entornos con requisitos de residencia de datos.
- Moderacion o enrutado de intenciones en aplicaciones web: el modelo puede actuar como clasificador de intencion previo a llamadas a servicios, aprovechando el formato de decision y su tamano reducido (2,7 GB en disco).
- Demos y prototipos sin backend: permite publicar una demo interactiva en una pagina estatica con wllama, reduciendo costes de infraestructura y latencia de red.
- Evaluacion de fidelidad de cuantizacion: el par de ficheros `export-report.json` y la concordancia argmax del 97,50 % permiten auditar el impacto del troceado y de Q4_K_M en tareas de seleccion.
- Despliegue hibrido con fallback en servidor: si el dispositivo no cumple la politica de admision (8 GiB de memoria y 3,1 GiB libres), la aplicacion puede derivar la peticion a una instancia con llama.cpp y GPU, manteniendo el mismo formato de decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de fidelidad de cuantizacion y troceado:

| Metrica | Valor |
|---|---|
| Concordancia argmax Q4_K_M vs BF16 | 97,50 % (40 decisiones retenidas) |
| Brecha maxima de probabilidad | 0,3419 |
| Degradacion de ECE por el troceado | 0,0000 (umbral de refit: 0,02) |
| Integridad de tensores y metadatos | 426 tensores y 39 campos coinciden |
| Tamano total GGUF | 2.708.805.024 bytes (7 shards) |
| Shard mayor | 521.472.192 bytes |

## Requisitos de hardware

- Memoria de dispositivo: la politica de admision exige al menos 8 GiB de memoria y 3,1 GiB de almacenamiento libre; la memoria viva estimada es de 4,8 GiB.
- GPU: la prueba nativa se realizo en una NVIDIA RTX Pro 6000 Blackwell Server Edition con offload; no se especifican requisitos minimos de GPU para el navegador.
- GPU de consumo: no disponible; el modelo de 4,2 B en Q4_K_M (2,7 GB) es compatible en teoria con GPU de consumo de 8 GB o mas mediante llama.cpp, pero no hay datos publicados que lo confirmen.
- Despliegue: wllama 4.0.0 con WebGPU en navegador (via Emberwick) y llama.cpp con soporte de GPU para la ruta nativa.
- Latencia y throughput: no disponibles; el autor indica que la velocidad WebGPU y el pico de memoria en navegador se reportan en el carril de runtime de Emberwick.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wahler-4B-web | 4,2 B | no disponible | Apache 2.0 | GGUF (7 shards) | Cuantizacion Q4_K_M para navegador, aleman |
| Wahler-4B (base) | no disponible | no disponible | no disponible | no disponible | Modelo fuente sin cuantizar |
| Alternativas | no disponible | no disponible | no disponible | no disponible | No se identifican comparables en la informacion |

## Limitaciones y advertencias

- Idioma: solo se declara aleman; el rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos: no se publica informacion sobre sesgos del modelo base ni sobre la composicion de sus datos de entrenamiento.
- Alucinacion: al ser un modelo de decision sobre 62 tokens cerrados, el riesgo se concentra en la seleccion incorrecta de accion; la concordancia del 97,50 % frente a BF16 implica hasta un 2,5 % de discrepancias en la muestra evaluada.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar conversaciones largas con garantias.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `mertkayacs/Wahler-4B`, cuyo regimen de licencia no se detalla en esta ficha.
- Despliegue en navegador: la politica de admision (8 GiB de memoria, 3,1 GiB libres, 4,8 GiB estimados en vivo) puede excluir dispositivos moviles y portatiles de gama media; las cifras son estimaciones pendientes de medicion real en hardware de navegador.
- Rendimiento WebGPU: no hay mediciones publicadas de latencia ni throughput en navegador, solo prueba de ejecucion en GPU de servidor.
- Dependencia de runtime: el cargador recomendado es wllama 4.0.0 con verificacion SHA-256 y OPFS; otros runtimes no estan validados en la documentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eschatialabs/Wahler-4B-web
- Modelo base: https://huggingface.co/mertkayacs/Wahler-4B
- Contacto de patrocinio: founders@eschatialabs.com
