# mohummadmahad/calendar-effects-big-move

## Resumen

`calendar-effects-big-move` es un `PipelineModel` de Spark MLlib que combina un `VectorAssembler` con un clasificador de arboles con gradiente impulsado (`GBTClassifier`, `maxDepth=3`). Lo publica el usuario `mohummadmahad` dentro del proyecto Calendar Effects y su objetivo es puntuar, para cada minorista y cada dia de cotizacion, la probabilidad de que la jornada siguiente registre un "big move": un retorno anormal de magnitud al menos 1,96 veces su tamano habitual. No es un modelo de lenguaje, sino un clasificador tabular de series financieras pensado para ejecutarse dentro de un job de Spark Structured Streaming que escribe una lista de vigilancia en cada micro-lote.

El modelo se entrena con 14 caracteristicas derivadas de datos de mercado y de atencion (retornos anormales, volatilidad, beta, dias hasta y desde un evento, dia de la semana, mes, ratio de volumen, picos de atencion en Wikipedia) y una etiqueta binaria: si el `|z_ar|` del dia siguiente alcanza o supera 1,96. La particion es temporal y purgada (entrenamiento 2016-2023, validacion en un ano intermedio, test en 2024-2025), con ambas clases ponderadas por igual. Su relevancia es metodologica: documenta de forma transparente un flujo completo de deteccion de eventos en finanzas con Spark, incluida la comparacion frente a una linea base sin modelo y el analisis de importancia de variables.

El rendimiento es modesto pero honesto: ROC-AUC de 0,688 y PR-AUC de 0,135 sobre 18.696 dias-accion de test con una tasa base del 5,2 %, lo que supone una precision del 21,5 % en el top 5 % de puntuaciones (lift de 4,1x). El propio autor advierte de que se trata de una ventaja de ordenacion, no de una estrategia de inversion, y de que las puntuaciones no estan calibradas como probabilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de Spark MLlib: `VectorAssembler` + `GBTClassifier` (arboles con gradiente impulsado, `maxDepth=3`) |
| Parametros totales | No disponible (el numero de arboles y el total de nodos no se publica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular; 14 caracteristicas por fila) |
| Tipos de cuantizacion | No aplica (no es un modelo de pesos neuronales) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | CC BY-NC 4.0 (uso no comercial, con atribucion al proyecto) |
| Formato de pesos | Carpeta de `PipelineModel` de Spark MLlib (no safetensors ni GGUF); entrenado con PySpark 4.0.4 |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular basado en arboles con gradiente impulsado implementado en Spark MLlib. El pipeline encadena un `VectorAssembler` que ensambla 14 caracteristicas en un vector y un `GBTClassifier` con profundidad maxima 3. Las caracteristicas son `abs_z_ar`, `z_ar`, `ar_sd`, `beta`, `abs_mkt_ret`, `z_views`, `attention_spike`, `log_vol_ratio`, `abnormal_return`, `days_to_event`, `days_since_event`, `day_of_week`, `month` e `is_online`. La etiqueta es el indicador de que el `|z_ar|` del dia siguiente, para el mismo minorista, sea mayor o igual que 1,96.

El diseno experimental evita fugas de informacion: la particion es siempre temporal, nunca aleatoria, con entrenamiento en 2016-2023, seleccion de modelo y umbral en un ano de validacion y test en 2024-2025. Las filas cuyo "manana" cae en el periodo siguiente se eliminan (particion purgada) y las dos clases se ponderan por igual para compensar el desequilibrio. El umbral de alerta `big_move_alert` se fija en 0,759, que corresponde al 5 % superior de las puntuaciones del ano de validacion. El modelo se construyo el 2026-11-25 a partir del commit `f2eb0c4`.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de un movimiento anormal grande al dia siguiente para un minorista dado.
- Puntuacion por lotes y en streaming: se integra en un job de Spark Structured Streaming que genera una lista de vigilancia por micro-lote.
- Uso de caracteristicas de mercado y de atencion: retornos anormales, volatilidad realizada, beta, ratio de volumen, calendario de eventos y picos de atencion en Wikipedia.
- Umbral operativo predefinido (`big_move_alert` a partir de 0,759) para convertir la puntuacion en una senal binaria.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Lista de vigilancia diaria en produccion: el modelo puntua cada dia-accion dentro de un job de Spark Structured Streaming y escribe en cada micro-lote las filas que superan el umbral 0,759, de modo que un analista recibe solo el 5 % superior de candidatos en lugar de revisar todo el universo.
- Estudio de eventos y calendario: al incluir `days_to_event`, `days_since_event`, `day_of_week` y `month`, permite cuantificar que parte de la probabilidad de un movimiento grande se explica por el calendario y no por la volatilidad reciente.
- Analisis de importancia de variables en investigacion financiera: las importancias publicadas (mes 0,166, ratio de volumen 0,159, retorno absoluto del mercado 0,158) sirven como punto de partida reproducible para discutir que factores anticipan movimientos extremos.
- Linea base para comparar modelos mas complejos: al ser un GBT de profundidad 3 con una linea base sin modelo documentada (ROC-AUC 0,582), cualquier modelo posterior (redes, transformers de series) puede medirse contra el con la misma particion purgada.
- Deteccion de regimenes de volatilidad: la combinacion de `log_vol_ratio` y `ar_sd` permite marcar dias en los que la volatilidad realizada se desvia de su nivel habitual, util para ajustar exposiciones o priorizar revisiones manuales.
- Docencia y reproduccion de pipelines de ML en Spark: el proyecto incluye `src/ml/features.py` y `src/ml/train.py`, por lo que sirve como ejemplo completo de ingenieria de caracteristicas, particion temporal purgada y ponderacion de clases en PySpark.
- Evaluacion de fuentes alternativas de datos: la comparacion entre el modelo con y sin caracteristicas de Wikipedia (`no_attention`) permite decidir si merece la pena mantener esa fuente de datos, dado que el rendimiento es practicamente identico (ROC-AUC 0,689 frente a 0,688).

## Benchmarks y rendimiento

Resultados sobre el conjunto de test 2024-2025 (18.696 dias-accion, tasa base del 5,2 %):

| Modelo | Caracteristicas | Particion | ROC-AUC | PR-AUC | Precision del top 5 % | Lift |
|---|---|---|---|---|---|---|
| gbt | todas | test | 0,688 | 0,135 | 21,5 % | 4,1x |
| gbt | sin atencion (`no_attention`) | test | 0,689 | 0,133 | 21,6 % | 4,2x |
| baseline `abs_z_ar` | `abs_z_ar` | test | 0,582 | 0,082 | 12,6 % | 2,4x |

La linea base sin modelo ordena los dias por el `|z_ar|` del dia actual. La eliminacion de las dos caracteristicas de Wikipedia (`z_views` y `attention_spike`) no altera la puntuacion, por lo que la atencion no aporta a este modelo.

Importancia de caracteristicas del modelo de arboles con gradiente impulsado:

| Caracteristica | Importancia |
|---|---|
| `month` | 0,166 |
| `log_vol_ratio` | 0,159 |
| `abs_mkt_ret` | 0,158 |
| `ar_sd` | 0,113 |
| `days_to_event` | 0,097 |
| `days_since_event` | 0,079 |
| `day_of_week` | 0,069 |
| `abs_z_ar` | 0,050 |
| `beta` | 0,040 |
| `z_views` | 0,024 |
| `z_ar` | 0,022 |
| `is_online` | 0,019 |
| `attention_spike` | 0,002 |
| `abnormal_return` | 0,000 |

## Requisitos de hardware

- VRAM: no aplica; es un `PipelineModel` de Spark MLlib que se ejecuta en CPU y memoria del cluster, no en GPU.
- Memoria y CPU: no se publican requisitos concretos; el entrenamiento y la inferencia dependen del tamano del conjunto de datos y del cluster de Spark. Con 18.696 filas de test el coste es minimo.
- GPU recomendadas: ninguna; Spark MLlib no acelera `GBTClassifier` en GPU de forma nativa.
- Despliegue: `PipelineModel.load("big_move")` desde PySpark, integrado en un job de Spark Structured Streaming. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Compatibilidad de versiones: el modelo se guardo con Spark 4.0.4 y puede no cargar en versiones anteriores; el propio autor indica que el cluster del curso usa Spark 3.5 y recomienda reentrenar con `src/ml/train.py` si falla la carga.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas | ROC-AUC (test) | PR-AUC (test) | Precision top 5 % | Licencia |
|---|---|---|---|---|---|---|
| calendar-effects-big-move (gbt) | GBT de Spark MLlib, profundidad 3 | 14 | 0,688 | 0,135 | 21,5 % | CC BY-NC 4.0 |
| calendar-effects-big-move (sin atencion) | GBT de Spark MLlib, profundidad 3 | 12 | 0,689 | 0,133 | 21,6 % | CC BY-NC 4.0 |
| baseline `abs_z_ar` | Regla sin modelo | 1 | 0,582 | 0,082 | 12,6 % | No aplica |

No se dispone de comparativas con otros modelos publicados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Un ROC-AUC de 0,69 supone una ventaja de ordenacion, no una estrategia de inversion; el propio autor lo senala de forma explicita.
- Las puntuaciones no estan calibradas como probabilidades, por lo que no deben interpretarse como tal sin un paso de calibracion adicional.
- El modelo reacciona sobre todo a lo que acaba de ocurrir (volumen, volatilidad, movimiento del mercado), de modo que alrededor de eventos sus alertas suelen llegar un dia despues de que empiece una racha de movimientos grandes.
- Las caracteristicas de atencion (Wikipedia) no aportan rendimiento segun el propio analisis (`no_attention` obtiene 0,689 frente a 0,688).
- Requiere que las caracteristicas se construyan exactamente como en `src/ml/features.py`; cualquier desviacion invalida la inferencia.
- El modelo se guardo con Spark 4.0.4 y puede no cargar en Spark 3.5; es necesario reentrenar en ese caso.
- Licencia CC BY-NC 4.0: prohibido el uso comercial y obligatoria la atribucion al proyecto.
- No es asesoramiento financiero; el autor lo indica explicitamente.
- No disponible: sesgos conocidos, riesgo de alucinacion (no aplica a un modelo tabular), cobertura geografica del universo de minoristas y numero exacto de arboles del ensamblado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohummadmahad/calendar-effects-big-move
- Dataset: https://huggingface.co/datasets/calendar-effects/calendar-effects
- Dashboard: https://huggingface.co/spaces/calendar-effects/dashboard
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
