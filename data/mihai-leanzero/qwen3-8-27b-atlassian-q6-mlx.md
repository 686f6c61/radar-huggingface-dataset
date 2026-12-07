# Mihai-LeanZero/Qwen3.8-27B-Atlassian-Q6-mlx

## Resumen

Qwen3.8-27B-Atlassian-Q6-mlx es la variante cuantizada a 6 bits del modelo Qwen3.8-27B-Atlassian, un ajuste fino con LoRA del Qwen3.8-27B de Alibaba orientado al ecosistema Atlassian (Forge, Jira, Jira Service Management, Confluence y Assets). Lo desarrolla LeanZero, un estudio especializado en herramientas y servicios para la plataforma Atlassian, y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema muy concreto: la generacion y validacion de aplicaciones Forge, manifiestos de modulos y consultas sobre APIs de Atlassian con conocimiento factual actualizado, algo que los modelos generalistas fallan de forma sistematica.

Tecnicamente es un transformer denso de 26.900 millones de parametros, derivado de un adaptador LoRA fusionado a precision completa (bf16) sobre el modelo base y posteriormente cuantizado con mlx-lm a 6 bits con grupo de 64, lo que reduce el peso a unos 21 GB. Incluye una cabeza MTP (multi-token prediction) empaquetada aparte en `mtp.safetensors`. El identificador del modelo sugiere una ventana de contexto de 128k tokens, coherente con los resultados de recuperacion tipo needle que reporta el autor.

Su relevancia actual radica en que demuestra un ciclo de entrenamiento con rejection sampling y validacion automatica (validador de manifiestos de Atlassian, allow-list de scopes y compilacion con `tsc` contra los tipos reales de `@forge/*`) ejecutado integramente en un solo Mac Studio con Apple Silicon. Es, ademas, una de las pocas fichas con metricas de calidad de cuantizacion publicadas (KLD frente al profesor de 8 bits), lo que facilita decidir entre precision y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), pesos MLX con cabeza MTP |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128k tokens (segun la nomenclatura del modelo y las pruebas de needle recall) |
| Tipos de cuantizacion | 6 bits, group size 64 (unica variante publicada en este repo) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`), mas `mtp.safetensors` |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repo | 43,0 GB |
| Descargas / likes | 59 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se entrena mediante LoRA sobre el ecosistema Atlassian. En la ronda 6 (la publicada) el adaptador se expande de 16 bloques a rango 32 hasta los 32 bloques entrenables a rango 128, pasando de 47M a 400M parametros, y se entrena durante 2600 pasos (1,07 epocas) sobre 7,5M tokens. La mezcla incluye fuentes de endpoints y respuestas de comunidad sin limite (3813 y 1748 filas), un 20% de respuestas autogeneradas por el modelo base a 2700 prompts humanos (autodestilacion) y los ficheros de codigo previos. El ajuste esta anclado: se aplica una penalizacion KL a las predicciones top-32 de la ronda 5 en filas de conocimiento y ejercicios, y a las del modelo base en filas generales, con learning rate 1e-5 y decaimiento coseno. La regla de parada se basa en un conjunto held-out limpio, que mejora de 1,231 en el paso 100 a 1,011 en el 2500.

El pipeline de datos es el elemento mas distintivo. Las rondas previas combinaron unos 3,7M tokens iniciales (doce apps Forge reales, 175 manifiestos generados del esquema `@forge/manifest` 13.4 y validados, ejemplos de UI Kit de `@forge/react` 12 que compilan, 1820 secciones de documentacion de Forge, hechos de endpoints y scopes de las especificaciones OpenAPI de Jira, JSM, Assets, Admin y Confluence, 1400 pares pregunta-respuesta y 220 hilos de la Atlassian Developer Community) con cosechas sucesivas de rejection sampling: la ronda 3 conserva 380 apps que pasan validador, allow-list y `tsc`; la ronda 5 anade 810 apps de briefs que nunca habian pasado y 439 ejercicios para tipos de modulo deficitarios (validadores de workflow, consumidores de colas, triggers programados). Un experimento con DPO sobre 743 pares pass/fail colapso el layout de ficheros (2 de 25 apps) y fue descartado.

## Capacidades

- Generacion de aplicaciones Forge completas a partir de un brief de una linea, con manifiesto, modulos y codigo TypeScript que compila contra los tipos reales de `@forge/*`.
- Generacion y correccion de manifiestos de modulos Forge validos segun el esquema 13.4 y el validador oficial de Atlassian.
- Conocimiento factual de endpoints, scopes y permisos de las APIs de Jira, Jira Software, JSM, Assets, Admin y Confluence.
- Respuesta a preguntas sobre desarrollo en la plataforma Atlassian, con respuestas ancladas a citas literales de la documentacion.
- Generacion de texto general y codigo fuera del dominio Atlassian, gracias al 20% de mezcla general autodestilada.
- Modo de razonamiento (etiquetas think) activable; el autor reporta metricas separadas con thinking on y off.
- Recuperacion en contexto largo: needle recall del 100% a 4k, 32k y 128k tokens.
- Capacidad MTP (multi-token prediction) disponible como cabeza separada para decodificacion especulativa.
- No se documenta soporte de tool calling nativo, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de esqueletos de apps Forge en un IDE o pipeline interno: dado un brief de una linea, el modelo produce manifiesto y codigo que pasan el validador y compilan, reduciendo el trabajo de andamiaje en equipos que mantienen muchas apps pequenas.
- Correccion automatica de manifiestos rotos: el modelo fue entrenado con pares "fix-this-manifest" construidos a partir de mensajes reales del validador, por lo que encaja en un bot de CI que recibe el error y propone el parche.
- Asistente de documentacion para desarrolladores de Atlassian: responde preguntas sobre scopes, endpoints y limites de la API apoyandose en hechos extraidos de las especificaciones OpenAPI y en citas literales de la documentacion, lo que reduce respuestas inventadas en ese dominio.
- Automatizacion de soporte a partners: clasificacion y respuesta a hilos de la Atlassian Developer Community, aprovechando que el corpus incluye 220 hilos con respuesta aceptada y 337 respuestas publicadas por LeanZero.
- Generacion de scripts de migracion entre instancias de Jira o Confluence: el conocimiento de endpoints y modelos de datos de Admin y Assets permite redactar llamadas correctas y encadenarlas en un script revisable.
- Auditoria de governance de adjuntos en Confluence: el modelo puede razonar sobre permisos y scopes para proponer reglas de cuarentena o retencion, integrado en herramientas tipo Sentinel Vault.
- Despliegue local en estaciones Apple Silicon para equipos que no pueden enviar codigo propietario a APIs externas: al correr en MLX sobre un solo Mac Studio, mantiene el codigo de integracion dentro del perimetro.

## Benchmarks y rendimiento

| Metrica | Este modelo (6 bits) | Modelo 8 bits | Base sin ajustar |
|---|---|---|---|
| KLD top-1024 frente al profesor (base+adaptador) | 0,0481 | 0,0339 | no disponible |
| Coincidencia top-1 frente al profesor | 98,85% | 99,56% | no disponible |
| Sonda de identificadores Atlassian, thinking on (hechos previos a 2026-04) | 69% | 85% | 15% |
| Sonda de identificadores Atlassian, thinking on (hechos posteriores) | 8% | 15% | 23% |
| Sonda de identificadores Atlassian, thinking off, servido | no disponible para 6 bits | 85% / 31% | no disponible |
| Manifiestos Forge validos (de 35, thinking off) | no disponible para 6 bits | 31,3 | 0 |
| Apps completas que compilan con tsc (de 35) | no disponible para 6 bits | 30,0 | 0 |
| Needle recall a 4k / 32k / 128k | 100% / 100% / 100% | no disponible | no disponible |

Las metricas de tareas Forge y de sonda con thinking off se reportan para el modelo de 8 bits; el autor no las reproduce para esta cuantizacion de 6 bits, solo la sonda con thinking on (69%/8%) y las metricas de fidelidad KLD. En la bateria de bucles (40 prompts x 4 patas de muestreo, 2048 tokens) el modelo base mostraba entre 1 y 4 bucles genuinos por pata y una tasa de no terminacion del 25-60%; el texto de la model card se corta antes de dar las cifras de esta variante.

## Requisitos de hardware

- Inferencia en aproximadamente 21 GB de pesos en 6 bits, mas overhead de KV cache; con contexto de 128k la cache crece de forma significativa y conviene reservar 30-40 GB de memoria unificada.
- Disenado y probado en Apple Silicon: el autor lo entreno, sirvio y evaluo en un unico Mac Studio. Requiere `mlx-lm` y, para servirlo, el fork Rapid-MLX de LeanZero.
- No es directamente utilizable en GPU NVIDIA sin conversion previa: los pesos estan en formato MLX, no en safetensors estandar de transformers ni GGUF.
- En Mac, cabe en equipos con 32 GB de memoria unificada en contextos moderados y con holgura a partir de 64 GB; no cabe en Macs de 16 GB.
- Opciones de despliegue: `mlx-lm` para generacion local, Rapid-MLX para servidor con decodificacion MTP, y conversion manual a GGUF si se quiere usar llama.cpp u Ollama (no soportado oficialmente).
- No se publican datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-Atlassian-Q6-mlx (este) | 26,9B | 128k | Atlassian / Forge, 6 bits | Apache 2.0 | MLX safetensors |
| Qwen3.8-27B-Atlassian (8 bits) | 26,9B | 128k | Atlassian / Forge, 8 bits | Apache 2.0 | MLX safetensors |
| Qwen3.8-27B (base) | 26,9B | 128k | Proposito general | Apache 2.0 | safetensors, MLX, GGUF |
| Qwen3.8-9B-Atlassian (mencionado en la card) | ~9B | no disponible | Atlassian / Forge | Apache 2.0 | no disponible |

La comparativa relevante es interna a la familia: frente al modelo de 8 bits, esta variante pierde 16 puntos en la sonda de identificadores con thinking on (69% frente a 85%) y 7 puntos en hechos posteriores a abril de 2026, a cambio de reducir el peso de aproximadamente 28 GB a unos 21 GB. Frente al Qwen3.8-27B base, la ganancia en tareas Forge es total (0 manifiestos validos en el base frente a 31,3 de 35 en el modelo ajustado de 8 bits).

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en castellano ni en otros idiomas.
- La cuantizacion a 6 bits degrada la fidelidad de forma medible: KLD 0,0481 frente a 0,0339 del 8 bits y perdida de 16 puntos en la sonda de identificadores con thinking on. Para tareas donde la precision factual sobre APIs sea critica, el 8 bits es preferible.
- El conocimiento esta anclado a hechos previos a abril de 2026; la sonda sobre hechos posteriores cae al 8% (frente al 23% del base, que acierta mas por azar que por conocimiento). No debe usarse como fuente de verdad sobre cambios recientes de la plataforma.
- Riesgo de no terminacion en generacion libre: la bateria de bucles reporta tasas de no terminacion de hasta el 38% en algunas patas de muestreo, aunque mejor que el base. En produccion conviene imponer limites de tokens y detectores de repeticion.
- El ajuste esta muy especializado; fuera del dominio Atlassian depende de la mezcla general autodestilada, con calidad inferior a la del modelo base original en tareas generales.
- Requiere tooling especifico (mlx-lm o el fork Rapid-MLX) y no es portable directamente a vLLM, TGI o llama.cpp sin conversion.
- El autor reporta que un experimento con DPO colapso el layout de ficheros; esto sugiere que variantes derivadas o ajustes adicionales sobre este modelo pueden degradar capacidades estructuradas de forma abrupta.
- Uso comercial permitido por Apache 2.0, pero sin garantias del autor y con solo 59 descargas, lo que implica poca validacion externa.
- El modelo base Qwen3.8-27B no aparece verificado en la informacion disponible; conviene confirmar su disponibilidad y condiciones antes de depender de la cadena de derivacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihai-LeanZero/Qwen3.8-27B-Atlassian-Q6-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pagina del portfolio de modelos Atlassian de LeanZero: https://leanzero.net/portfolio/atlassian-models
- LeanZero: https://leanzero.net
- CogniRunner: https://leanzero.net/portfolio/cognirunner
- Sentinel Vault: https://leanzero.net/portfolio/sentinel-vault
- LeanZero Management: https://leanzero.net/portfolio/leanzero-management
- Servicios de migraciones Atlassian: https://leanzero.net/services/atlassian-migrations
- Wheel del motor Rapid-MLX: https://downloads.leanzero.net/engine/leanzero_engine-0.14.3%2Blz.29-py3-none-any.whl
