# mertkayacs/Wahler-4B-web

## Resumen

Wahler-4B-web es una distribucion cuantizada en GGUF del modelo Wahler-4B, orientada a su ejecucion en navegador mediante WebGPU y la libreria wllama 4.0.0. El modelo original procede de eschatiaLabs y esta especializado en tareas de decision (decision-model), con capacidades conversacionales y una plantilla de chat basada en Qwen3.5. El repositorio, publicado por el usuario mertkayacs, contiene los pesos divididos en siete fragmentos Q4_K_M con verificacion de integridad SHA-256 y un manifiesto de carga para el runtime Emberwick.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) completamente en el navegador del cliente, sin depender de servidores externos. El repositorio pesa 2,7 GB y la cuantizacion Q4_K_M reduce el modelo a 2.708.805.024 bytes repartidos en siete shards, con un shard maximo de 521.472.192 bytes. El idioma soportado segun los metadatos es exclusivamente aleman (de).

La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribucion. El modelo esta disenado para ejecutarse en entornos con al menos 8 GiB de memoria de dispositivo y 3,1 GiB de almacenamiento libre, con una estimacion de memoria viva de 4,8 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (plantilla de chat Qwen3.5, modelo base Wahler-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (siete shards GGUF) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en 7 shards) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Wahler-4B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Los metadatos indican que la plantilla de chat embebida en el GGUF corresponde a Qwen3.5, lo que sugiere una arquitectura de tipo transformer con convenciones de chat heredadas de la familia Qwen, pero no se confirma explicitamente.

La innovacion tecnica destacable de esta distribucion es el proceso de cuantizacion y fragmentacion: el modelo se divide en siete shards Q4_K_M con verificacion SHA-256 por fragmento, un manifiesto de carga (`browser-manifest.json`) y un archivo de calibracion incluido. Segun la model card, la cuantizacion nativa Q4_K_M mantiene un 97,50% de acuerdo de argmax frente a BF16 en 40 decisiones retenidas, con una brecha maxima de probabilidad de 0,3419. La integridad del split se verifico con 426 payloads de tensores y 39 campos de metadatos no de cabecera coincidentes con la fuente sin dividir. La degradacion de ECE por la operacion de split es de 0,0000, por debajo del umbral de refit de 0,02.

## Capacidades

- Generacion de texto conversacional en aleman.
- Modelo especializado en decisiones (decision-model): la model card menciona 62 IDs de token de respuesta y un token marcador de decision en `symbols.json`, lo que indica un formato de salida estructurado para tareas de clasificacion o eleccion.
- Ejecucion en navegador mediante WebGPU y wllama 4.0.0, con almacenamiento de los shards en OPFS.
- Verificacion de integridad SHA-256 de cada fragmento antes de la carga.
- Aplicacion de un archivo de calibracion incluido en el repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion y toma de decisiones en el navegador: el modelo emite un token marcador de decision y 62 IDs de token de respuesta, lo que permite integrarlo en flujos de decision estructurada (por ejemplo, seleccion de opciones o enrutamiento) sin enviar datos a un servidor.
- Asistentes conversacionales en aleman con privacidad local: al ejecutarse via WebGPU en el cliente, los datos del usuario no abandonan el dispositivo, lo que resulta adecuado para aplicaciones sensibles que requieran cumplimiento de privacidad.
- Aplicaciones web sin backend de inferencia: el runtime Emberwick carga el manifiesto y los siete shards desde OPFS, eliminando la necesidad de infraestructura de servidor GPU.
- Demostraciones y prototipos de IA en navegador: util para validar flujos de inferencia WebGPU con un modelo de 4,2 mil millones de parametros y cuantizacion Q4_K_M.
- Procesamiento de texto en entornos con recursos limitados: la cuantizacion Q4_K_M reduce el peso a 2,7 GB, lo que permite ejecucion en equipos con 8 GiB de memoria de dispositivo.
- Verificacion de integridad en pipelines de despliegue: el manifiesto y los hashes SHA-256 permiten auditar que los pesos cargados coinciden con los publicados, util en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas internas de la cuantizacion:

| Metrica | Valor |
|---|---|
| Acuerdo de argmax Q4_K_M vs BF16 (40 decisiones retenidas) | 97,50% |
| Brecha maxima de probabilidad nativa | 0,3419 |
| Degradacion de ECE por split | 0,0000 (umbral de refit 0,02) |
| Payloads de tensores verificados | 426 |
| Campos de metadatos no de cabecera verificados | 39 |
| Prueba ZeroGPU | Coincidencia con la accion `socialize` registrada para la peticion `bec19ee96b7a7677d55f8590f3d328133553990e82eb1562cdaefe7aba2fc064` en NVIDIA RTX Pro 6000 Blackwell Server Edition |

## Requisitos de hardware

- Memoria de dispositivo minima segun la politica de admision: 8 GiB.
- Almacenamiento libre minimo: 3,1 GiB.
- Memoria viva estimada: 4,8 GiB.
- Tamano total de los pesos GGUF: 2.708.805.024 bytes (siete shards; el mayor de 521.472.192 bytes).
- GPU: la model card no especifica GPU recomendadas para navegador; se menciona una prueba nativa en llama.cpp con GPU y una prueba ZeroGPU en NVIDIA RTX Pro 6000 Blackwell Server Edition. No se confirma compatibilidad con GPUs de consumo concretas.
- Despliegue: wllama 4.0.0 sobre WebGPU con almacenamiento OPFS y el runtime Emberwick; tambien existe prueba nativa con llama.cpp y soporte de offload a GPU.
- Latencia y throughput: no disponibles; la model card indica que la velocidad WebGPU y la memoria pico en navegador se reportan desde el lane de runtime de Emberwick, sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wahler-4B-web (esta ficha) | 4.205.751.296 | no disponible | Q4_K_M en 7 shards GGUF | Apache 2.0 | Hugging Face, ejecucion en navegador via wllama |
| Wahler-4B (base) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face (mertkayacs/Wahler-4B) |
| eschatiaLabs/Wahler-4B (origen) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria (decision-model en aleman ejecutables en navegador).

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de aleman (de); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion; al ser un modelo de decision con salida estructurada, el riesgo se concentra en la seleccion incorrecta de opciones.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y las atribuciones correspondientes.
- Requisitos de admision: la politica exige al menos 8 GiB de memoria de dispositivo y 3,1 GiB de almacenamiento libre; estos valores son estimaciones pendientes de medicion real en hardware de navegador.
- Rendimiento en navegador: la velocidad WebGPU y la memoria pico no estan medidas ni publicadas; solo existe prueba nativa con llama.cpp y GPU.
- Dependencia de runtime: el formato de carga esta ligado a wllama 4.0.0 y al runtime Emberwick; otros motores pueden requerir adaptaciones.
- Formato de salida: el uso de 62 IDs de token de respuesta y un token marcador de decision implica que el modelo esta pensado para tareas de eleccion estructurada, no para generacion libre sin restricciones.
- Sin datos de entrenamiento: no se documenta la composicion del dataset ni si hubo alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mertkayacs/Wahler-4B-web
- Modelo base: https://huggingface.co/mertkayacs/Wahler-4B
- Modelo de origen (eschatiaLabs): https://huggingface.co/eschatialabs/Wahler-4B
- Contacto de patrocinio: founders@eschatialabs.com
- Archivos de referencia en el repositorio: `browser-manifest.json`, `export-report.json`, `symbols.json`
