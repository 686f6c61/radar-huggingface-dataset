# ChenPansheng/DemandForecast-Agent-RSI

## Resumen

DemandForecast-Agent-RSI es un sistema de prediccion de series temporales de tipo agente, desarrollado por ARTC (Advanced Remanufacturing and Technology Centre) y publicado por el usuario de Hugging Face ChenPansheng. No es un modelo de lenguaje ni una red neuronal con pesos descargables, sino un pipeline agentico de forecasting probabilistico que combina ensamblado de multiples modelos, seleccion automatica de estrategia guiada por validacion y calibracion de incertidumbre.

El sistema resuelve el problema de la prediccion de demanda y series temporales en escenarios heterogeneos (distintas frecuencias, horizontes y dominios) mediante un flujo de trabajo autonomo: perfila la tarea, elige estrategias candidatas y refina iterativamente con validacion historica. Genera distribuciones predictivas calibradas de 9 cuantiles (de 0,1 a 0,9), lo que permite evaluar tanto la precision puntual (MASE) como la calidad distribucional (CRPS).

Su relevancia actual radica en que reporta resultados en el benchmark TIME (50 datasets, 98 tareas) con MASE normalizado de 0,6138 y CRPS normalizado de 0,5129, metricas agregadas como media geometrica relativa al naive estacional. Sin embargo, el propio autor declara que el codigo, los pesos y la configuracion interna no estan liberados publicamente, por lo que la ficha debe leerse como documentacion de un sistema de investigacion cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema agentico de ensamblado de modelos de forecasting probabilistico (no se especifica la arquitectura de los modelos base) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (licencia no estandar; pesos y codigo no liberados) |
| Formato de pesos | No disponible (no se publican pesos) |

## Arquitectura y entrenamiento

La model card describe un sistema agentico con tres componentes principales: perfilado automatico de la tarea, seleccion de estrategias candidatas y refinamiento iterativo guiado por validacion. El componente de ensamblado combina varios modelos probabilisticos, con ponderaciones y calibracion de incertidumbre ajustadas sobre particiones de validacion historicas. No se detalla que familias de modelos base se ensamblan, ni el numero de miembros del ensamble, ni la naturaleza de los datos de entrenamiento.

El sistema produce predicciones en forma de distribucion predictiva con 9 cuantiles (0,1 a 0,9). Un requisito declarado es la ausencia estricta de fuga de datos del conjunto de test: toda seleccion de estrategia, ponderacion del ensamble y calibracion de incertidumbre se realiza exclusivamente sobre splits de validacion anteriores al horizonte de test. No se mencionan fases de RLHF, DPO ni datos de entrenamiento en tokens; el sistema no es un modelo generativo de texto.

## Capacidades

- Prediccion probabilistica de series temporales con 9 cuantiles calibrados (0,1 a 0,9).
- Prediccion puntual evaluable con MASE y prediccion distribucional evaluable con CRPS.
- Flujo agentico autonomo: perfilado de tarea, seleccion de estrategia y refinamiento iterativo.
- Ensamblado multi-modelo con ponderacion y calibracion de incertidumbre.
- Cobertura de multiples frecuencias, horizontes de prediccion (corto, medio y largo plazo) y dominios de aplicacion.
- Protocolo de evaluacion compatible con el benchmark TIME (`save_window_predictions`).
- No se declaran capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multilingue.

## Casos de uso

- Prediccion de demanda en retail y cadena de suministro: el sistema puede generar distribuciones de demanda por SKU y horizonte, permitiendo politicas de inventario basadas en cuantiles (por ejemplo, stock de seguridad al cuantil 0,9) en lugar de solo predicciones puntuales.
- Planificacion de capacidad en manufactura: al cubrir horizontes cortos, medios y largos, es adecuado para programar turnos y aprovisionamiento con estimaciones de incertidumbre calibradas.
- Gestion energetica y prevision de carga: la salida en 9 cuantiles permite dimensionar reservas y margenes operativos segun el riesgo aceptado.
- Evaluacion comparativa de metodos de forecasting: el sistema esta disenado para el protocolo del benchmark TIME, por lo que sirve como referencia metodologica para reproducir la agregacion de MASE y CRPS normalizados.
- Investigacion en seleccion automatica de estrategias: el enfoque de perfilado de tarea y refinamiento guiado por validacion es replicable como diseno de referencia para pipelines agenticos de forecasting.
- Auditoria de fuga de datos en pipelines de prediccion: el requisito explicito de cero fuga en test lo convierte en un ejemplo de diseno para validar protocolos de evaluacion en entornos industriales.
- Calibracion de incertidumbre en dominios con datos limitados: el uso de validacion historica para calibrar cuantiles es aplicable a series con regimenes cambiantes donde los metodos estaticos fallan.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark TIME (50 datasets, 98 tareas), con metricas normalizadas como media geometrica relativa al naive estacional:

| Modelo | Tareas | MASE (norm.) | CRPS (norm.) | Zero-shot | Agentico | Ensamble |
|---|---|---|---|---|---|---|
| DemandForecast-Agent-RSI | 98 / 98 | 0,6138 | 0,5129 | No | Si | Si |

Los valores no estan verificados (`verified: false` en el model-index). No se han publicado en la informacion disponible resultados comparativos frente a otros modelos del leaderboard de TIME.

## Requisitos de hardware

- VRAM estimada: no disponible (no se publican pesos ni arquitectura de los modelos base).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el sistema no se distribuye como pesos descargables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros modelos del leaderboard de TIME ni especificaciones de sistemas comparables. La unica referencia cuantitativa es la propia tabla del autor, que no incluye filas de comparacion.

## Limitaciones y advertencias

- Pesos, codigo y configuracion interna no estan liberados publicamente; el sistema es de investigacion interna de ARTC y no puede desplegarse tal cual.
- La licencia es "other" y no se detallan los terminos de uso comercial; debe consultarse con el autor antes de cualquier uso en produccion.
- Los resultados de benchmark estan declarados por el autor y marcados como no verificados (`verified: false`); no hay replicacion independiente en la informacion disponible.
- No se especifican los modelos base del ensamble, lo que impide evaluar sesgos, robustez o coste computacional.
- No se declaran idiomas ni dominio de aplicacion restringido; la cobertura se limita a las 50 series del benchmark TIME.
- El requisito de cero fuga en test es una afirmacion del autor; no se aporta evidencia reproducible del protocolo.
- No hay informacion sobre comportamiento ante regimenes no estacionarios, cambios de distribucion o series con valores atipicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChenPansheng/DemandForecast-Agent-RSI
- Leaderboard de TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Paper del benchmark TIME (OpenReview): https://openreview.net/forum?id=79TgfXHbsK
