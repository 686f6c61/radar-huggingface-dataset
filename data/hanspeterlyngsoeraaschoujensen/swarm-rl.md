# hanspeterlyngsoeraaschoujensen/swarm-rl

## Resumen

swarm-rl es un repositorio de adaptadores LoRA (rango 16) publicados por el usuario hanspeterlyngsoeraaschoujensen, procedentes de un estudio sobre delegacion opcional en agentes que usan herramientas. No es un modelo base, sino un conjunto de cuatro snapshots de adaptadores entrenados con aprendizaje por refuerzo sobre un modelo base de Tinker (no identificado en la informacion disponible), con un total de 3,0 GB en el repositorio.

El interes del repositorio es metodologico: compara una politica "elastica" capaz de delegar trabajo (con preferencia por velocidad, por ejemplo con un peso lambda de 4) frente a un comparador "solo" entrenado de forma independiente, partiendo ambos de una inicializacion comun. Cada snapshot incluye los efectos acumulados de las actualizaciones anteriores y se carga uno a la vez sobre su modelo base original.

El repositorio incluye ademas un selector de estrategia independiente (`router/round-05.json`) compuesto por seis modelos ridge ajustados sobre recompensas de estrategias previas. El autor advierte explicitamente de que estos adaptadores experimentales no garantizan mejor calidad ni velocidad, y de que la paridad de inferencia local no ha sido probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre modelo base de Tinker, con atencion, MLPs y unembedding habilitados |
| Parametros totales | No disponible (adaptadores LoRA; no se indica el tamano del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato de exportacion externa de Tinker) |

Snapshots incluidos en el repositorio:

| ID | Batch | Actualizaciones | Tokens puntuados | Rol |
|---|---:|---:|---:|---|
| elastic-32 | 32 | 32 | 578.377 | Politica elastica usada para evaluacion y transferencia |
| solo-32 | 32 | 2 | 13.818 | Comparador solo optimizado de forma independiente |
| warm-04 | 4 | 4 | 82.981 | Inicializacion comun y referencia congelada de recompensa solo |
| warm-01 | 1 | 1 | 14.398 | Punto de recuperacion para reanudar la ejecucion warm |

## Arquitectura y entrenamiento

El entrenamiento se ejecuto con el harness Pi sobre tareas de Harbor, con cuatro intentos por grupo, cuatro grupos por lote, un presupuesto de 4.096 tokens generados y como maximo diez llamadas por intento. Se usaron ventajas leave-one-out, importance sampling y AdamW con tasa de aprendizaje de 1e-5. La politica elastica podia delegar trabajo y recibia una preferencia de velocidad (por ejemplo, peso de velocidad lambda = 4); su recompensa combinaba calidad de la tarea con un ajuste acotado por tiempo transcurrido y coste en tokens frente a intentos solo congelados.

La ejecucion se reanudo desde warm-01 hasta alcanzar warm-04; a partir de warm-04, las ramas solo y elastica iniciaron optimizadores independientes. La rama solo realizo solo dos actualizaciones del optimizador a lo largo de 32 lotes porque los grupos con recompensas identicas no proporcionaban senal de aprendizaje.

Los pesos estan en el formato de exportacion externa de Tinker, con su disposicion de expertos y nombres de tensor propios; los cargadores PEFT genericos pueden necesitar una conversion. El SDK de Tinker 0.43 permite la reimportacion mediante `RestClient.external_weights_upload_start` y `external_weights_upload_finish`. La validacion del autor cubre los tensores exportados y los hashes de fichero.

El selector de estrategia (`router/round-05.json`) contiene seis modelos ridge ajustados sobre recompensas de estrategias anteriores, cada uno excluyendo una suite de benchmark. Un estudio separado de cinco rondas mantuvo congelados los pesos del modelo de lenguaje y en su quinta ronda selecciono una de cuatro estrategias del harness con esos coeficientes. Para un vector de caracteristicas x se elige el brazo que maximiza `bias + ((x - mu) / scale) @ coef`, usando logaritmos naturales donde se indica. El router es especifico de esos experimentos y es independiente de los adaptadores LoRA.

## Capacidades

- Politica de agente con soporte de uso de herramientas (hasta diez llamadas por intento).
- Delegacion opcional de subtareas a otros agentes o instancias ("politica elastica"), con preferencia configurable de velocidad frente a coste.
- Optimizacion con aprendizaje por refuerzo en formato de grupo (cuatro intentos por grupo, ventajas leave-one-out e importance sampling).
- Selector de estrategia ridge para elegir entre cuatro estrategias de harness a partir de caracteristicas medidas, incluido un baseline solo.
- Capacidades de generacion de texto, razonamiento, codigo o multilingue: no disponibles, dependen del modelo base de Tinker, que no se identifica.
- Modo "thinking", vision y audio: no disponibles.

## Casos de uso

- Estudio de delegacion en agentes: comparar una politica que delega contra una politica sola partiendo de la misma inicializacion (warm-04), para medir el efecto de la delegacion sobre calidad y coste.
- Investigacion en aprendizaje por refuerzo multi-agente: reutilizar los snapshots como referencias congeladas (warm-01, warm-04) o como puntos de partida de optimizadores independientes.
- Experimentacion con recompensas multiobjetivo: usar la combinacion de calidad, tiempo transcurrido y coste en tokens como plantilla para disenar funciones de recompensa con ajuste acotado.
- Seleccion de estrategia en harness de evaluacion: aplicar el router ridge (`router/round-05.json`) para elegir entre cuatro estrategias segun caracteristicas observadas, siempre acompanado de mediciones del baseline solo.
- Reproduccion de resultados de un estudio de RL: reimportar los adaptadores en Tinker mediante el SDK 0.43 y validar los tensores y hashes incluidos.
- Pruebas de conversion de adaptadores: banco de pruebas para convertir pesos en formato Tinker a PEFT generico y verificar paridad de inferencia (aun no probada por el autor).
- Analisis de senal de aprendizaje por lotes: el caso solo-32, con solo dos actualizaciones en 32 lotes por recompensas identicas, sirve como ejemplo de diagnostico de degeneracion del grupo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que estos adaptadores experimentales no garantizan mejor calidad ni velocidad, y que la paridad de inferencia local no ha sido probada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base de Tinker, que no se identifica en el repositorio.
- GPU recomendadas: no disponibles.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: el autor solo documenta la reimportacion en Tinker SDK 0.43 (`RestClient.external_weights_upload_start` y `external_weights_upload_finish`). vLLM, llama.cpp, Ollama y TGI no estan documentados para estos pesos; los cargadores PEFT genericos pueden requerir conversion.
- Latencia y throughput estimados: no disponibles; el entrenamiento registro tiempo transcurrido y coste en tokens por intento, pero no se publican cifras de inferencia.
- Tamano del repositorio: 3,0 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no describe modelos comparables en la misma categoria (adaptadores de RL sobre Tinker para delegacion en agentes).

## Limitaciones y advertencias

- Los adaptadores son experimentales: el autor declara que no hay garantia de mejor calidad ni velocidad.
- La paridad de inferencia local no ha sido probada.
- Los pesos usan la disposicion de expertos y nombres de tensor de Tinker; los cargadores PEFT genericos pueden necesitar conversion.
- Se debe cargar un unico adaptador cada vez sobre su modelo base original; cada snapshot incluye los efectos acumulados de actualizaciones previas.
- El router ridge requiere mediciones del baseline solo y es especifico de los experimentos originales; no debe reutilizarse fuera de ese contexto sin validacion.
- El piloto de transferencia final evaluo la politica en memoria y no guardo adaptador persistente.
- No se publican logs de entrenamiento, estado del optimizador ni trayectorias.
- Licencia no disponible: no hay base explicita para uso comercial.
- Idiomas y sesgos no documentados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; depende del modelo base, no identificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanspeterlyngsoeraaschoujensen/swarm-rl
- Descarga de snapshot via `huggingface_hub.snapshot_download` (patron de ejemplo en la model card)
- SDK de Tinker 0.43 (reimportacion de pesos externos): sin URL en la informacion disponible
