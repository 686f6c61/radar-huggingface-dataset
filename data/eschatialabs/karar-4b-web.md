# eschatialabs/Karar-4B-web

## Resumen

Karar-4B-web es una distribucion cuantizada en GGUF del modelo Karar-4B (desarrollado originalmente por mertkayacs y empaquetado por eschatia labs) disenada especificamente para ejecutarse en navegador mediante WebGPU y la libreria wllama 4.0.0. Se trata de un modelo de decision conversacional en turco, orientado a tareas de clasificacion y seleccion de acciones dentro de un runtime de navegador llamado Emberwick.

El modelo base cuenta con 4.205.751.296 parametros y se distribuye en siete shards Q4_K_M que suman 2.708.805.024 bytes. La innovacion principal de este repositorio no es arquitectonica sino de despliegue: el autor proporciona un manifiesto de navegador con verificacion SHA-256 por shard, almacenamiento en OPFS y un fichero de calibracion, con pruebas de paridad frente al modelo sin dividir.

Es relevante porque demuestra un patron de inferencia local en cliente (sin backend) para modelos de 4B en cuantizacion Q4_K_M, con requisitos de admision de 8 GiB de memoria de dispositivo y 3,1 GiB de almacenamiento libre. La licencia Apache 2.0 facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (plantilla de chat Qwen3.5 embebida en el GGUF) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (siete shards); BF16 como referencia de comparacion |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en siete shards) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Karar-4B en la documentacion proporcionada. El GGUF incluye el tokenizer y la plantilla de chat de Qwen3.5, lo que sugiere una arquitectura de la familia Qwen, pero no se confirma explicitamente. El modelo se etiqueta como "decision-model" y "conversational", lo que indica un ajuste orientado a tareas de decision y seleccion de acciones en lugar de generacion abierta de texto.

El proceso de empaquetado si esta documentado en detalle: la cuantizacion Q4_K_M se dividio en siete shards con integridad verificada (426 payloads de tensores y 39 campos de metadatos no de cabecera coinciden con la fuente sin dividir). Se reporta una concordancia de argmax del 96,72% frente a BF16 sobre 61 decisiones retenidas, con un gap maximo de probabilidad nativa de 0,1430. La degradacion de ECE por la operacion de division es 0,0000, por debajo del umbral de refit de 0,02. Se incluye un fichero de calibracion (imatrix) y un `symbols.json` con 62 IDs de tokens de respuesta y el ID del token marcador de decision. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco.
- Clasificacion y seleccion de decisiones: el modelo emite una accion a partir de un conjunto de 62 tokens de respuesta definidos en `symbols.json`.
- Modo de decision con token marcador dedicado.
- Ejecucion en navegador via WebGPU y wllama 4.0.0, con carga de shards desde OPFS y verificacion SHA-256.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes multi-paso, vision, audio, razonamiento extendido ni capacidades multilingues mas alla del turco.

## Casos de uso

- Clasificacion de intenciones en cliente: el modelo puede recibir una consulta en turco y devolver una de las 62 acciones definidas en `symbols.json`, ejecutandose integramente en el navegador sin enviar datos a un servidor.
- Enrutado de decisiones en aplicaciones web: integrado en Emberwick, permite seleccionar la accion `socialize` u otras del conjunto de simbolos a partir del contexto conversacional, con verificacion de integridad de cada shard antes de inferir.
- Asistentes conversacionales offline en turco: al ejecutarse en WebGPU con 2,7 GB de pesos, es adecuado para aplicaciones que requieren privacidad y funcionamiento sin conexion en el dispositivo del usuario.
- Prototipado de agentes de decision en navegador: el manifiesto `browser-manifest.json` y el runtime wllama permiten iterar sobre politicas de decision sin infraestructura de servidor.
- Demos interactivas de bajo coste: la distribucion en siete shards de tamano maximo 521 MB facilita la carga progresiva en entornos web con almacenamiento limitado.
- Validacion de paridad de cuantizacion: el repositorio incluye `export-report.json` con hashes y conteos de paridad, util como referencia para equipos que dividen modelos GGUF para despliegue web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento proporcionados son de paridad de cuantizacion:

| Metrica | Valor |
|---|---|
| Concordancia argmax Q4_K_M vs BF16 | 96,72% (61 decisiones retenidas) |
| Gap maximo de probabilidad nativa | 0,1430 |
| Degradacion de ECE por division | 0,0000 (umbral de refit 0,02) |
| Integridad de shards | 426 payloads de tensores y 39 campos de metadatos coincidentes |
| Prueba ZeroGPU | Coincidencia con accion `socialize` en NVIDIA RTX Pro 6000 Blackwell Server Edition |

## Requisitos de hardware

- Memoria de dispositivo minima de admision: 8 GiB.
- Almacenamiento libre minimo: 3,1 GiB.
- Memoria viva estimada: 4,8 GiB (estimacion de admision pendiente de medicion en hardware de navegador).
- Tamano total de pesos: 2.708.805.024 bytes en siete shards; shard mayor de 521.472.192 bytes.
- Ejecucion en GPU consumer: no se documenta; la prueba de GPU nativa se realizo en NVIDIA RTX Pro 6000 Blackwell Server Edition con soporte de offload.
- Opciones de despliegue: wllama 4.0.0 en navegador (WebGPU), con carga desde OPFS y verificacion SHA-256; llama.cpp como referencia nativa.
- Latencia y throughput: no disponibles; la velocidad WebGPU y el pico de memoria en navegador se reportan desde el runtime de Emberwick, no en este repositorio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. La comparativa se limita a la relacion con el modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B-web | 4.205.751.296 | no disponible | GGUF Q4_K_M (7 shards) | Apache 2.0 | Hugging Face |
| Karar-4B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (mertkayacs/Karar-4B) |

## Limitaciones y advertencias

- Solo soporta turco; no se documentan capacidades en otros idiomas.
- Modelo de decision cerrado a 62 tokens de respuesta definidos en `symbols.json`; no es un modelo de generacion abierta generalista.
- Riesgo de alucinacion no evaluado en la documentacion; al ser un modelo de seleccion de accion, el riesgo se concentra en elegir una accion incorrecta del conjunto.
- La paridad Q4_K_M vs BF16 es del 96,72%, lo que implica aproximadamente un 3,3% de discrepancias en argmax sobre las decisiones retenidas.
- Los requisitos de memoria (8 GiB de admision, 4,8 GiB vivos estimados) son estimaciones pendientes de medicion real en navegador.
- La velocidad WebGPU y el pico de memoria no estan medidos en este repositorio.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base `mertkayacs/Karar-4B`, cuya licencia no se detalla en la informacion disponible.
- El modelo depende de wllama 4.0.0 y del runtime Emberwick para el flujo de carga documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eschatialabs/Karar-4B-web
- Modelo base: https://huggingface.co/mertkayacs/Karar-4B
- Contacto de patrocinio: founders@eschatialabs.com
