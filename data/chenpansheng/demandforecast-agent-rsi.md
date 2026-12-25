# ChenPansheng/DemandForecast-Agent-RSI

## Resumen

DemandForecast-Agent-RSI es un sistema de prediccion probabilistica de series temporales de tipo agente, desarrollado por ARTC (Advanced Remanufacturing and Technology Centre). No es un modelo neuronal con pesos publicados, sino un sistema de orquestacion que combina un ensemble probabilistico multimodelo con seleccion automatica de estrategias guiada por validacion y calibracion de incertidumbre. Resuelve el problema de la previsión de demanda en horizontes, frecuencias y dominios heterogeneos, donde un unico modelo rara vez es optimo para todos los casos.

Su relevancia radica en dos aspectos medibles: por un lado, obtiene resultados competitivos en el benchmark TIME (98 tareas sobre 50 conjuntos de datos), con un MASE normalizado de 0,6096 y un CRPS normalizado de 0,5101 respecto al naive estacional; por otro, aplica un protocolo estricto de cero fuga del conjunto de test, de modo que la seleccion de estrategias, los pesos del ensemble y la calibracion se calculan exclusivamente sobre particiones de validacion historicas. Es un sistema cerrado: el codigo fuente, los pesos y la configuracion interna no se han liberado publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema agente de ensemble probabilistico multimodelo con seleccion de estrategia guiada por validacion; arquitectura de red concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible; opera por ventanas de series temporales segun el protocolo `save_window_predictions` de TIME |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: tarea numerica de series temporales) |
| Licencia | other (licencia no estandar; pesos y codigo no publicados) |
| Formato de pesos | no disponible (los pesos no se distribuyen) |

## Arquitectura y entrenamiento

El sistema se organiza como un flujo agente con tres etapas: perfilado automatico de la tarea (frecuencia, horizonte, dominio y caracteristicas de la serie), seleccion de estrategias candidatas y refinamiento iterativo guiado por validacion. Sobre esas estrategias se construye un ensemble probabilistico cuyas ponderaciones se ajustan con particiones de validacion anteriores al horizonte de test. La salida es una distribucion predictiva calibrada de 9 cuantiles (de 0,1 a 0,9), lo que permite evaluar tanto precision puntual (MASE) como calidad distribucional (CRPS).

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens o ejemplos procesados, ni sobre el uso de tecnicas de ajuste como RLHF o DPO, ya que la model card describe un sistema de ingenieria mas que un entrenamiento de un unico modelo base. La innovacion tecnica destacable es el protocolo de cero fuga del conjunto de test: toda la adaptacion y la calibracion ocurren antes del horizonte de evaluacion, sin acceso a las etiquetas de test.

## Capacidades

- Prevision probabilistica de series temporales con 9 cuantiles calibrados (0,1 a 0,9).
- Prevision puntual optimizada para MASE y evaluacion distribucional para CRPS.
- Flujo agente autonomo: perfilado de tarea, seleccion de estrategias candidatas y refinamiento iterativo.
- Ensemble multimodelo con ponderaciones ajustadas por validacion.
- Operacion en multiples frecuencias, horizontes (corto, medio y largo) y dominios de aplicacion.
- Evaluacion sobre 98 tareas de 50 conjuntos de datos en el benchmark TIME.
- Capacidades de procesamiento de lenguaje natural, vision, audio o tool calling: no disponible.

## Casos de uso

- Planificacion de demanda minorista: el sistema puede prever ventas por referencia y tienda generando cuantiles que alimentan politicas de stock de seguridad; los cuantiles 0,8 y 0,9 son directamente utiles para decidir niveles de inventario.
- Gestion de inventario y reposicion en cadena de suministro: el ensemble permite cubrir series con distinta estacionalidad y frecuencia sin seleccionar un modelo manualmente por SKU.
- Prevision de carga energetica: la calibracion de incertidumbre permite dimensionar reservas de capacidad y activar planes de contingencia ante escenarios de alta demanda.
- Planificacion de capacidad en manufactura: el perfilado automatico de tarea selecciona estrategias segun el horizonte de produccion, desde turnos hasta meses.
- Analisis de riesgo financiero y tesoreria: las distribuciones predictivas de 9 cuantiles sirven para estimar intervalos de confianza sobre flujos de caja o demanda de fondos.
- Evaluacion comparativa de modelos de forecasting: el protocolo de cero fuga de test lo hace adecuado como referencia metodologica en investigacion, al eliminar el sesgo de seleccion sobre el conjunto de evaluacion.
- Monitorizacion de infraestructura y telemetria: el sistema puede prever metricas operativas por serie y frecuencia, con intervalos que facilitan la deteccion de anomalias.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark TIME (98 tareas sobre 50 conjuntos de datos), bajo el protocolo oficial `save_window_predictions`. Las metricas normalizadas son la media geometrica relativa al naive estacional. Los valores no estan verificados de forma independiente (`verified: false`).

| Modelo | Tareas | MASE (norm.) | CRPS (norm.) | Zero-shot | Agentico | Ensemble |
|---|---|---|---|---|---|---|
| DemandForecast-Agent-RSI | 98 / 98 | 0,6096 (0,610 redondeado) | 0,5101 (0,510 redondeado) | No | Si | Si |

## Requisitos de hardware

- VRAM estimada: no disponible. El sistema combina un ensemble multimodelo y un flujo agente, por lo que el consumo depende de las estrategias candidatas y del tamano de las series, no de un unico conjunto de pesos.
- GPU recomendadas: no disponible.
- Ejecucion en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI no son aplicables segun la informacion disponible; el sistema es interno de ARTC y no se distribuyen pesos.
- Latencia y throughput: no disponibles. La nature agente del flujo (perfilado, seleccion y refinamiento iterativo) implica un coste de computacion adicional por tarea frente a un modelo de inferencia unica, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros sistemas en la informacion proporcionada. La model card solo declara la posicion del sistema frente al naive estacional en TIME; no incluye filas de modelos competidores.

| Modelo | Tareas TIME | MASE (norm.) | CRPS (norm.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DemandForecast-Agent-RSI | 98 / 98 | 0,6096 | 0,5101 | other | No publica pesos ni codigo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican pesos, codigo fuente ni configuracion interna: el sistema no es reproducible ni desplegable por terceros, solo evaluable a traves de los resultados declarados.
- Los resultados de benchmark figuran con `verified: false`; no existe verificacion independiente de los valores de MASE y CRPS.
- Licencia marcada como `other` sin texto especifico: las condiciones de uso comercial son desconocidas.
- El flujo agente y el ensemble incrementan el coste computacional frente a una inferencia unica; no se cuantifica ese sobrecoste.
- No hay informacion sobre sesgos, dominios fuera de distribucion ni comportamiento con series muy ruidosas o de baja frecuencia.
- No se especifican requisitos de hardware, latencia ni throughput, lo que impide estimar su viabilidad en produccion.
- Al ser un sistema interno de ARTC, no hay garantia de mantenimiento, soporte ni actualizaciones publicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChenPansheng/DemandForecast-Agent-RSI
- TIME Leaderboard: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Paper del benchmark TIME (ICML 2026): https://openreview.net/forum?id=79TgfXHbsK
