# aymenmerabta12/trustpay-fraud-catboost

## Resumen

Trustpay fraud detector es un clasificador tabular de deteccion de fraude desarrollado por el usuario aymenmerabta12 y publicado en Hugging Face. El modelo se basa en CatBoost, un algoritmo de gradient boosting sobre arboles de decision, y esta entrenado para predecir la variable objetivo `is_fraud` en transacciones de pago mediante codigo QR en Argelia. No se trata de un modelo de lenguaje ni de un transformer: es un modelo de machine learning clasico para datos tabulares, orientado a un pipeline de scoring de fraude en tiempo real.

El modelo se entrena sobre un dataset simulado de 400.000 filas que cubre el periodo del 1 de enero al 31 de octubre de 2026, con una prevalencia de fraude del 0,9213 %. La particion es temporal: enero a mayo para entrenamiento, junio y julio para validacion y agosto a octubre para test. Las caracteristicas incluyen canal, importe, sector y wilaya del comercio, wilaya de residencia e IP del pagador, indicadores de desajuste geografico, sistema operativo y antiguedad del dispositivo, hora, indicador nocturno, PIN fallidos y agregados de velocidad de una hora calculados solo hacia atras.

Su relevancia es limitada y muy especifica: se trata de un artefacto de investigacion o demostracion sobre un dataset sintetico calibrado, no de un modelo listo para produccion. El propio autor advierte que las filas no son pagos argelinos observados y que algunas caracteristicas generadas por escenario inflan las metricas. El repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CatBoost (gradient boosting sobre arboles de decision) |
| Parametros totales | no disponible (no aplica; modelo de arboles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular con features definidas) |
| Tipos de cuantizacion | no disponible (no aplica a CatBoost) |
| Idiomas soportados | no disponible (no procesa texto libre) |
| Licencia | no disponible |
| Formato de pesos | `.cbm` (formato nativo de CatBoost) |

## Arquitectura y entrenamiento

El modelo emplea CatBoost, un algoritmo de gradient boosting sobre arboles de decision con soporte nativo para variables categoricas y entrenamiento en CPU. La tarea es una clasificacion binaria sobre la columna `is_fraud`. Las features incluyen variables categoricas (canal, sector del comercio, wilaya del comercio, wilaya de residencia del pagador, wilaya de la IP, sistema operativo del dispositivo), variables numericas (importe, antiguedad del dispositivo, hora, PIN fallidos) y agregados de velocidad de una hora calculados exclusivamente hacia atras para evitar fuga de informacion temporal. Se excluyen identificadores, timestamps y cualquier columna derivada de la etiqueta.

El entrenamiento se realizo sobre un dataset simulado de 400.000 filas con particion temporal estricta (enero-mayo train, junio-julio validacion, agosto-octubre test). El umbral operativo se ajusta en validacion maximizando F1 y se aplica sin cambios al test. El autor documenta un bucle de auto-mejora cuyos registros se guardan en `metrics.jsonl`. No se especifican hiperparametros, numero de iteraciones ni profundidad de los arboles en la informacion disponible.

## Capacidades

- Clasificacion binaria de fraude (`is_fraud`) sobre transacciones de pago QR con features tabulares predefinidas.
- Manejo nativo de variables categoricas de alta cardinalidad (wilayas, sectores, canales) sin necesidad de codificacion manual.
- Uso de agregados de velocidad temporal (ventanas de una hora) para capturar patrones de rafaga por pagador y dispositivo.
- Deteccion de desajustes geograficos entre wilaya de residencia, wilaya de la IP y wilaya del comercio.
- Scoring por transaccion con umbral operativo fijado en validacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador tabular, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Scoring de fraude en pasarelas de pago QR: el modelo evalua cada transaccion con las features disponibles en el momento de la autorizacion y devuelve una probabilidad de fraude que se compara con el umbral operativo.
- Motor de reglas complementario en un sistema antifraude: las importancias de features (`best_feature_importance.csv`) permiten derivar reglas interpretables para equipos de riesgo.
- Deteccion de rafagas por dispositivo o pagador: los agregados de velocidad de una hora permiten identificar multiples intentos concentrados en el tiempo.
- Analisis de desajuste geografico: la combinacion de wilaya de residencia, wilaya de IP y wilaya del comercio sirve para marcar operaciones con incoherencias de localizacion.
- Prototipado y evaluacion de pipelines antifraude: el codigo de entrenamiento (`train_catboost.py`) y los logs de metricas (`metrics.jsonl`) permiten reproducir el flujo y comparar variantes.
- Benchmark interno de modelos tabulares: al ser un CatBoost con particion temporal documentada, sirve como linea base frente a alternativas como XGBoost o LightGBM en el mismo dataset.
- Investigacion sobre datos sinteticos calibrados: el dataset y las notas de evaluacion honesta son utiles para estudiar el efecto del sobremuestreo de fraude y de las features generadas por escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que `best_report.json` contiene las metricas completas de validacion y test de la mejor ronda, y que `metrics.jsonl` registra las metricas de cada ronda, pero no se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; CatBoost ejecuta en CPU y el modelo `.cbm` es de tamano reducido (repo de 0,0 GB).
- GPU recomendadas: no necesarias; el entrenamiento documentado es en CPU.
- Cabe en cualquier equipo consumer: el cuello de botella es la CPU y la memoria RAM, no la GPU.
- Opciones de despliegue: libreria CatBoost nativa (Python, C++, Java, etc.), exportacion del modelo a otros formatos soportados por CatBoost, o servicio de inferencia propio envolviendo el `.cbm`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Algoritmo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trustpay-fraud-catboost | CatBoost | no aplica | no aplica | no disponible | Hugging Face (0 descargas) |
| XGBoost (modelos tabulares de fraude) | Gradient boosting | no aplica | no aplica | Apache 2.0 (libreria) | Amplia |
| LightGBM (modelos tabulares de fraude) | Gradient boosting | no aplica | no aplica | MIT (libreria) | Amplia |
| Modelos de fraude en produccion (p. ej. Stripe Radar) | Propietario | no disponible | no disponible | Propietario | Comercial |

La comparacion se limita al algoritmo y al tipo de tarea, ya que no existen modelos publicos comparables entrenados sobre el mismo dataset simulado. No se dispone de metricas para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El dataset es una simulacion calibrada, no pagos argelinos observados; las filas son sinteticas aunque las estadisticas de mercado sean reales.
- Las columnas `device_is_new` y los agregados `*_1h` son generadas por escenario, por lo que las metricas con ellas activadas son optimistas; la ablacion sin escenario es la variante mas honesta.
- La prevalencia de fraude esta sobremuestreada 3,09 veces respecto al 0,29795 % asumido como real; la metrica `p_at_cap_real_prevalence` corrige este sesgo, pero otras metricas no.
- El recall a nivel de evento depende de una agrupacion de rafagas documentada (escenario + pagador + dispositivo, con hasta 2 horas de separacion), lo que condiciona su interpretacion.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Modelo de un unico autor con 0 descargas y 0 likes; no hay validacion externa ni mantenimiento conocido.
- Riesgo de sobreajuste a la simulacion: el rendimiento en datos reales de produccion es desconocido y probablemente inferior.
- No procesa texto libre ni datos no tabulares; requiere un pipeline de features identico al del entrenamiento (mismas columnas, mismo orden y misma logica de agregados hacia atras).
- No se documentan sesgos demograficos ni geograficos mas alla de las variables de wilaya incluidas como features.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aymenmerabta12/trustpay-fraud-catboost
- Documentacion de CatBoost: https://catboost.ai/docs/
- Repositorio de CatBoost: https://github.com/catboost/catboost
