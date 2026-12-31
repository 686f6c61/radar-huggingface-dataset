# hanspeterlyngsoeraaschoujensen/swarm-rl

## Resumen

swarm-rl es un conjunto de adaptadores LoRA de rango 16 publicados por hanspeterlyngsoeraaschoujensen, derivados de un estudio sobre delegación opcional en agentes que usan herramientas. El repositorio no contiene un modelo base, sino múltiples instantáneas de adaptadores entrenadas con aprendizaje por refuerzo (RL) sobre un modelo base de Tinker, con configuración de atención, MLP y unembedding activados. El adaptador raíz (`elastic-32`) actúa como política de agente elástica que puede delegar trabajo en otros agentes, y en `checkpoints/<id>/` se almacenan comparadores independientes (`solo-32`), puntos de recuperación (`warm-01`, `warm-04`) y variantes centradas en velocidad (`speed-01`, `speed-02`, `speed-q-only`, `speed-a05`, `speed-a20`).

El problema que aborda es experimental: medir si un agente con capacidad de delegación obtiene ventajas de calidad o tiempo frente a un agente solo, incorporando una preferencia explícita de velocidad (`λ`) y penalizaciones por coste computacional. La relevancia actual es limitada y de carácter de investigación: no se publican resultados de benchmarks ni garantías de mejora, y el propio autor indica que la paridad de inferencia local no está probada. El tamaño del repositorio es de 7,4 GB, con descargas y likes mínimos, y no consta licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre modelo base de Tinker; atención, MLP y unembedding activados |
| Parametros totales | No disponible (solo se publican adaptadores; el modelo base no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se indica cuantización) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (exportación externa de Tinker, layout de expertos y nombres de tensor propios de Tinker) |

## Arquitectura y entrenamiento

Los pesos son adaptadores LoRA de rango 16 exportados desde Tinker, con atención, MLP y unembedding habilitados. El entrenamiento se realizó con el arnés Pi sobre tareas Harbor: cuatro intentos por grupo, cuatro grupos por lote, presupuesto de 4.096 tokens generados y como máximo diez llamadas por intento. Se usaron ventajas leave-one-out, importance sampling y AdamW con tasa de aprendizaje 1e-5. La política elástica podía delegar trabajo y recibía una preferencia de velocidad (por ejemplo, `Speed weight λ = 4`); su recompensa combinaba calidad de tarea con un ajuste acotado por tiempo transcurrido y coste en tokens frente a intentos solo congelados.

Las variantes de velocidad (`speed-*`) parten de `elastic-32` y usan un presupuesto compartido de 32.768 tokens generados y 64 llamadas por intento, con cómputo definido como todos los tokens de salida más 0,1 veces los tokens de entrada nuevos; los aciertos de caché de prefijo tienen peso cero. La recompensa es `Q + α × [λ(1 − t) + (1 − c)] / (1 + λ)`, con tiempo `t` y cómputo `c` relativos a `solo-32`. La tasa de aprendizaje fue 5e-6 y los grupos con recompensas idénticas no recibieron gradiente. `swarm8-a-32` se entrenó con cuatro intentos entre pares por grupo, cuatro grupos por lote, cola asíncrona de dos lotes, peso de velocidad 8 y controles `solo-32`, procesando 6.115.966 tokens generados con crédito de gradiente sobre 32 lotes y 32 actualizaciones. No se especifica el número total de tokens de preentrenamiento del modelo base ni la composición de su dataset.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de agente, según el entrenamiento sobre Harbor, DeepSearchQA, SWE-rebench, Terminal-Bench 2.1 y AutoResearchExam.
- Uso de herramientas (tool calling) hasta diez llamadas por intento en la configuración original.
- Delegación opcional entre agentes: la política `elastic-32` puede repartir trabajo y se entrenó con una preferencia de velocidad explícita.
- Selección de estrategia mediante un router separado (`router/round-05.json`) con seis modelos ridge entrenados sobre recompensas de estrategia previas, cada uno excluyendo una suite de benchmark.
- Aprendizaje multi-agente con ventajas leave-one-out y supervisión por recompensa compuesta (calidad, tiempo y coste).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en RL para agentes: usar los adaptadores como puntos de comparación entre política elástica con delegación y política solo, cargando cada instantánea sobre su modelo base original.
- Estudio de presupuestos de cómputo en agentes: las variantes `speed-*` permiten comparar el efecto de α (0,00, 0,05, 0,10 y 0,20) sobre la preferencia velocidad frente a calidad con el mismo conjunto de cuatro tareas y 16 intentos muestreados.
- Evaluación de routers de estrategia: integrar `router/round-05.json` para seleccionar una de cuatro estrategias de arnés a partir de un vector de características, siempre que existan mediciones de línea base solo.
- Reproducción de experimentos de delegación: `swarm8-a-32` incorpora un pool conocido de 40 grupos de DeepSearchQA, 40 de SWE-rebench, 28 de Terminal-Bench 2.1 y 20 de AutoResearchExam, útil para replicar el régimen de entrenamiento.
- Reimportación en Tinker: mediante `RestClient.external_weights_upload_start` y `external_weights_upload_finish` del SDK 0.43 para continuar entrenamiento o validar tensores exportados y hashes de fichero.
- Análisis de dinámica de optimización: los puntos `warm-01` y `warm-04` permiten estudiar la recuperación de una ejecución y el arranque independiente de las ramas solo y elástica desde una inicialización común.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se hace ninguna afirmación de rendimiento sobre datos no vistos y que estos adaptadores experimentales no garantizan mejor calidad ni velocidad.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo base de Tinker sobre el que se carguen los adaptadores, que no se identifica en la información proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: reimportación en Tinker SDK 0.43; los cargadores PEFT genéricos pueden requerir conversión por el layout de expertos y los nombres de tensor de Tinker. La paridad de inferencia local no ha sido probada.
- Latencia y throughput: no disponibles. En los experimentos de velocidad, el tiempo se calculó mediante una réplica de los tiempos de herramientas con duraciones de llamada al modelo ajustadas, no con mediciones de despliegue.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| swarm-rl (elastic-32) | LoRA rango 16 sobre base Tinker | No disponible | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 7,4 GB |
| solo-32 | LoRA rango 16 comparador | No disponible | No disponible | Sin benchmarks publicados | No disponible | En el mismo repo |
| swarm8-a-32 | LoRA rango 16 con delegación entre pares | No disponible | No disponible | Sin benchmarks publicados | No disponible | En el mismo repo |

No se dispone de información sobre modelos comparables externos en la documentación proporcionada.

## Limitaciones y advertencias

- Los adaptadores son experimentales y el autor declara que no garantizan mejor calidad ni velocidad.
- No hay licencia declarada, por lo que el uso comercial queda sin autorización explícita.
- No se especifica el modelo base compatible; es obligatorio cargar cada adaptador sobre su base original y con el layout de expertos de Tinker.
- Los cargadores PEFT genéricos pueden fallar sin conversión previa de tensores.
- La paridad de inferencia local no está verificada.
- Los conjuntos de entrenamiento de `swarm8-a-32` se solapan con las suites de evaluación y no se reclama rendimiento en datos no vistos.
- Se omiten registros de entrenamiento, estado del optimizador y trayectorias, lo que dificulta la auditoría y la reproducción completa.
- El piloto de transferencia no guardó adaptador duradero; solo se evaluó en memoria.
- El router requiere mediciones de línea base solo y está ajustado a esos experimentos concretos, por lo que no es transferible sin recalibración.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas y longitud de contexto: no disponibles, lo que impide planificar despliegues multilingües o de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/hanspeterlyngsoeraaschoujensen/swarm-rl
