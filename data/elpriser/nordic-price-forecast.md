# Elpriser/nordic-price-forecast

## Resumen

Nordic + NL Electricity Price Forecast es un modelo de regresion tabular basado en LightGBM desarrollado por Elpriser que predice precios mayoristas de electricidad del mercado day-ahead con un horizonte de 2 a 9 dias, en resolucion horaria y en EUR/MWh. Cubre las 13 zonas de oferta de Dinamarca (DK1, DK2), Noruega (NO1-NO5), Suecia (SE1-SE4), Finlandia (FI) y Paises Bajos (NL).

En lugar de entrenar trece modelos independientes, utiliza un unico modelo cuantilico agrupado (pooled) con la zona como variable categorica, lo que permite que las zonas con menos datos se beneficien de la estructura compartida del resto. Incorpora 30 caracteristicas por fila que combinan calendario, historicos de precio con lags condicionados a la disponibilidad real en el momento de emision, meteorologia de Open-Meteo (viento, radiacion, temperatura, precipitacion) y niveles de embalses hidroelectricos de ENTSO-E.

Su relevancia radica en que demuestra que un modelo tabular ligero, con ingenieria de caracteristicas cuidadosa y datos fisicos del sistema electrico, supera a lineas base estacionales en las 13 zonas evaluadas, con un regret (coste de seguir la prediccion frente a la eleccion optima) uniforme de 6 a 8 EUR/MWh pese a que los precios medios varian en un factor de cuatro entre zonas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (gradient boosting sobre arboles de decision), modelo cuantilico |
| Parametros totales | no disponible (no se publica el numero de arboles ni de hojas) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular; 30 caracteristicas por fila, horizonte de 2 a 9 dias) |
| Tipos de cuantizacion | no aplica (modelo tabular de arboles; no requiere cuantizacion de pesos) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (pesos de LightGBM; la libreria declarada es `lightgbm`) |

## Arquitectura y entrenamiento

El modelo es un unico LightGBM de regresion cuantilica que trata las 13 zonas como una sola poblacion con `zone` como caracteristica categorica. La motivacion explicita es que las zonas comparten casi toda su estructura (efectos de calendario, fisica meteorologica, comportamiento de lags), de modo que agruparlas permite que una zona con pocos datos herede senal de otra mas densa y reduce el mantenimiento a un solo artefacto. Para que el pooling funcione, el modelo dispone de tres caracteristicas que fijan el nivel de precio de cada zona antes de modelar desviaciones: el identificador de zona, `last_day_mean` y `level_30d` (media movil de 30 dias de la propia zona, medida hasta el ultimo dia conocido).

Las 30 caracteristicas por fila se agrupan en: zona y calendario (`zone`, `h`, `hour`, `weekday`, `month`, `is_weekend`, `doy_sin`, `doy_cos`); historico de precios (`lag1/2/3/7/14/21/28`, rellenados solo cuando son conocidos en el momento de emision, es decir `k >= h-1`, mas `seasonal4w`, `last_day_mean` y `level_30d`); meteorologia de la propia zona al lead correcto (`wind`, `rad`, `temp`, `precip`, `precip_24h`); estado regional (`reg_wind`, `reg_temp`, `hydro_precip`, `hydro_precip_7d`); y embalses (`reservoir_pct`, `reservoir_anom`, `nordic_reservoir_anom`). La meteorologia proviene del archivo previous-runs de Open-Meteo, es decir, la prediccion tal como se emitio N dias antes de la entrega, para que las filas de entrenamiento tengan la misma calidad de informacion que recibe el modelo en produccion. Los niveles de embalses proceden de ENTSO-E A72, con un lag de 14 dias, expresados como fraccion del maximo y como desviacion respecto a la mediana de la zona para esa semana del ano; el agregado nordico se pasa a todas las zonas, incluidas DK y NL, por el acoplamiento del mercado.

El autor documenta que el primer backtest hacia que el modelo perdiera frente a una media estacional simple en NO1 (+1.3%) y NO2 (+8.1%), sintoma de un driver de nivel ausente; anadir los embalses llevo NO1 a -1.7% y NO2 a -0.3%. El postprocesado incluye un "shape blend" que conserva el nivel diario del modelo y mezcla su forma intradia 50/50 con otra referencia (la informacion disponible se corta en ese punto). Los pesos se actualizan manualmente, no a diario, y el ultimo reentrenamiento documentado es del 24 de diciembre de 2026 sobre datos meteorologicos corregidos.

## Capacidades

- Prediccion horaria de precio day-ahead en EUR/MWh para 13 zonas de oferta: DK1, DK2, NO1, NO2, NO3, NO4, NO5, SE1, SE2, SE3, SE4, FI y NL.
- Horizontes de 2 a 9 dias hacia delante, con una fila por zona, hora y horizonte.
- Regresion cuantilica: permite modelar la distribucion del precio, no solo la media.
- Uso de meteorologia prevista tal como se emitio (previous-runs), alineada con la informacion disponible en produccion.
- Integracion de hidrologia: precipitacion y niveles de embalses como drivers del precio nordico.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multimodales.
- No dispone de capacidades multilingues ni de agentes; su unica funcion es la prediccion numerica tabular.

## Casos de uso

- Gestion de cartera de compra de energia: un comercializador puede usar las predicciones a 2-9 dias para decidir en que horas comprar en el mercado day-ahead y en que horas cubrir con contratos bilaterales, aprovechando que el regret de 6-8 EUR/MWh acota el coste de la incertidumbre.
- Programacion de consumo industrial flexible: plantas con procesos desplazables (electrolisis, bombeo, refrigeracion) pueden planificar su carga semanal siguiendo las tres horas mas baratas que predice el modelo; el regret es precisamente la metrica que mide el coste de esa decision.
- Operacion de activos de almacenamiento: baterias y centrales de bombeo pueden usar la forma intradia pronosticada para decidir ciclos de carga y descarga con varios dias de antelacion, dado que el modelo cubre hasta h=9 con MAE que solo sube de 20.1 a 23.6 EUR/MWh.
- Analisis de riesgo de precios para minoristas: con 13 zonas y horizontes de hasta 9 dias, un minorista puede estimar la exposicion de su cartera por zona y hora y fijar coberturas antes de la subasta.
- Planificacion de mantenimiento y despacho de generacion hidroelectrica: las caracteristicas de embalses y precipitacion permiten anticipar semanas de precio alto en NO y SE, utiles para decidir el calendario de paradas tecnicas.
- Investigacion sobre integracion de renovables: el modelo sirve como linea base reproducible para estudiar el efecto del viento y la radiacion en la formacion de precios, con una licencia CC-BY-4.0 que permite reutilizacion y publicacion.
- Sistemas de alerta temprana para consumidores: un agregador puede emitir avisos cuando la prevision indica picos de precio en las proximas 48-72 horas, con el modelo como unico componente de inferencia y sin necesidad de GPU.

## Benchmarks y rendimiento

Backtest de origen rodante con reentrenamiento mensual, probado de abril de 2025 a julio de 2026. El autor advierte que las cifras se midieron antes de la correccion meteorologica de diciembre de 2026 y no se han recalculado.

| Zona | Precio medio (EUR/MWh) | MAE (EUR/MWh) | Regret (EUR/MWh) | Regret, linea base estacional | Capturado |
|---|---|---|---|---|---|
| DK1 | 86.4 | 25.6 | 6.0 | 7.0 | 89% |
| DK2 | 87.8 | 26.9 | 7.2 | 8.3 | 87% |
| NL | 90.2 | 23.5 | 7.8 | 8.6 | 88% |
| SE4 | 70.6 | 27.0 | 7.4 | 8.5 | 83% |
| SE3 | 55.6 | 22.8 | 6.6 | 7.1 | 79% |
| NO2 | 80.4 | 19.0 | 6.6 | 7.2 | 79% |
| NO1 | 75.3 | 20.5 | 7.9 | 8.5 | 73% |
| FI | 49.1 | 31.8 | 10.7 | 12.4 | 65% |
| NO5 | 68.5 | 17.2 | 7.0 | 7.7 | 60% |
| SE1 | 30.2 | 21.3 | 7.0 | 7.5 | 55% |
| SE2 | 30.4 | 22.1 | 7.2 | 7.9 | 54% |
| NO3 | 46.8 | 16.6 | 7.8 | 8.3 | 46% |
| NO4 | 22.2 | 14.1 | 6.0 | 6.5 | 46% |

Metricas agregadas: MAE agrupado de 22.2 EUR/MWh frente a 25.7 de la linea base estacional y 28.2 de persistencia. El MAE por horizonte crece de forma suave, de 20.1 en h=2 a 23.6 en h=9. "Capturado" es la proporcion del ahorro disponible por temporizacion que captura el modelo frente a operar en una hora aleatoria.

## Requisitos de hardware

- Al ser un modelo LightGBM tabular, la inferencia es en CPU y no requiere GPU.
- VRAM estimada: 0 GB; el consumo relevante es memoria RAM, no disponible en la informacion proporcionada.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer, incluido un portatil basico, siempre que se instale la libreria `lightgbm`.
- Opciones de despliegue: inferencia directa con LightGBM en Python; no consta soporte nativo para vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de arboles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elpriser/nordic-price-forecast | LightGBM cuantilico agrupado | 13 zonas (DK, NO, SE, FI, NL) | 2-9 dias, horario | CC-BY-4.0 | Hugging Face |
| Elpriser/denmark-price-forecast | LightGBM especializado | Dinamarca | no disponible | no disponible | Hugging Face |
| Linea base estacional (referencia del autor) | Media estacional | 13 zonas | 2-9 dias | no aplica | interna al backtest |
| Persistencia (referencia del autor) | Ultimo valor conocido | 13 zonas | 2-9 dias | no aplica | interna al backtest |

Frente a las lineas base, el modelo mejora el MAE agrupado (22.2 frente a 25.7 estacional y 28.2 persistencia) y el regret en las 13 zonas. Frente al modelo especifico para Dinamarca del mismo autor, la diferencia es de alcance: el especializado cubre solo DK, mientras que el agrupado cubre 13 zonas con un unico artefacto. No se dispone de datos de benchmarks del modelo especializado de Dinamarca en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas porcentuales de MAE enganan entre zonas: NO4 tiene un MAE de 14.1 EUR/MWh, inferior al de DK1 (25.6), pero se lee como 64% porque su precio medio es de 22 EUR/MWh. No usar MAE porcentual para comparar zonas.
- La tasa de acierto de la hora minima mide el diferencial diario de precios, no la habilidad del modelo: en NO4 el diferencial mediano es de 12 EUR/MWh y el 28% de los dias son practicamente planos, por lo que la tasa cae al 24% sin que el pronostico sea peor. El propio autor recomienda usar regret como metrica principal.
- Las cifras de rendimiento se midieron antes de la correccion de datos meteorologicos de diciembre de 2026 y no se han recalculado, por lo que pueden no reflejar el comportamiento actual del modelo.
- Los pesos se actualizan manualmente, no a diario; desde el 8 de noviembre de 2026 elpriser.org usa una receta mas nueva para parte de las zonas, de modo que las predicciones publicadas en el sitio difieren de las de este modelo.
- El modelo no es un modelo de lenguaje: no admite instrucciones en lenguaje natural, no genera texto y no tiene capacidades de razonamiento, vision ni audio.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es obligatorio citar al autor y la licencia en cualquier redistribucion o producto derivado.
- El modelo depende de fuentes externas (Open-Meteo previous-runs y ENTSO-E A72) para construir las caracteristicas; si esas fuentes cambian de formato o de disponibilidad, el pipeline de inferencia se rompe.
- No se documentan sesgos ni evaluacion de robustez ante regimenes de precios extremos (crisis energeticas, cambios regulatorios del mercado nordico).

## Enlaces

- Hugging Face: https://huggingface.co/Elpriser/nordic-price-forecast
- Modelo companero para Dinamarca: https://huggingface.co/Elpriser/denmark-price-forecast
- Sitio del autor: https://elpriser.org
