# aezggg/chaika-predict

## Resumen

ChaikaPredict es un modelo de prediccion de demanda para rutas de transporte, desarrollado por el usuario aezggg y publicado en Hugging Face. No es una red neuronal ni un transformer, sino un modelo estadistico personalizado de regresion por kernel (kernel regression) serializado con joblib, que combina estimaciones contextuales ajustadas sobre uno y 36 meses de historial con pesos 0,5/0,5. A partir de la venta media prevista, una politica de stock calibrada convierte la prediccion en recomendaciones de stock inicial por producto al percentil 90.

El modelo esta orientado a un caso de uso muy concreto: predecir la demanda de productos (probablemente de restauracion a bordo) en cuatro rutas rusas sinteticas (`SYN-MOW-KAZAN`, `SYN-MOW-SOCHI`, `SYN-MOW-SPB`, `SYN-SPB-PSKOV`) para una fecha y hora dadas. Se exporta como el artefacto exacto del servicio desplegado en produccion (version `20261206-143240-5f04cd67`), con fecha de corte de historial el 6 de diciembre de 2026 y un horizonte maximo de prediccion de 90 dias.

Su relevancia es limitada fuera de su nicho: no es un modelo de proposito general, no tiene inferencia estandar en el Hub (el campo `inference` es `false`) y depende de codigo Python propio incluido en el repositorio. Es util como ejemplo de empaquetado reproducible de un modelo estadistico custom con trazabilidad de artefactos y checksums.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion por kernel contextual (kernel regression), no neuronal; mezcla 0,5/0,5 de estimaciones sobre 1 mes y 36 meses de historial |
| Parametros totales | no disponible (no es un modelo de parametros; almacena estadisticos suficientes del historial) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada = ID de ruta + timestamp UTC; horizonte de prediccion de 90 dias desde el corte |
| Tipos de cuantizacion | no disponible (artefacto joblib, no cuantizable) |
| Idiomas soportados | ru (nombres de producto en ruso; interfaz de entrada en formato de ruta y timestamp) |
| Licencia | no disponible (el autor no declara licencia nueva para el modelo ni el codigo) |
| Formato de pesos | joblib (`model.joblib`) + modulos Python (`chaikapredict/`, `predictor.py`, `predict.py`) |

## Arquitectura y entrenamiento

El modelo es un estimador estadistico custom basado en regresion por kernel. Combina dos estimaciones contextuales ajustadas sobre ventanas de historial de 1 mes y 36 meses, ponderadas al 50 % cada una. Sobre la prediccion de venta media se aplica una politica de stock ajustada que devuelve la cantidad entera de stock inicial recomendada por producto al percentil 90. El artefacto almacena estadisticos suficientes del historial como parte de sus estimaciones de kernel; no es un checkpoint de red neuronal.

El entrenamiento se realizo sobre el dataset `aezggg/chaika-train-sales`, que contiene ventas sinteticas. No se documenta el numero de tokens (no aplica), la composicion detallada del dataset ni si hubo tecnicas de ajuste tipo RLHF/DPO (no aplica a este tipo de modelo). La exportacion incluye metadatos de calibracion operativa, pero el autor advierte explicitamente de que esas metricas no constituyen una evaluacion independiente en held-out: los datos ya vistos por el modelo no deben presentarse como test.

## Capacidades

- Prediccion de demanda (venta media) para una ruta y un timestamp UTC concretos.
- Conversion de la demanda prevista en recomendacion de stock inicial por producto al percentil 90.
- Salida con ID de producto, nombre en ruso y cantidad entera de stock, mas metadatos de soporte y supuestos equivalentes a la API de produccion.
- Gestion de soporte limitado: las horas de salida poco familiares se marcan como `support: limited`.
- Validacion de entradas: rechaza rutas desconocidas, timestamps mal formados, fechas anteriores al corte y fechas a mas de 90 dias del corte.
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre.
- No infiere etiquetas de dia/noche ni de salida temprana/tardia.

## Casos de uso

- Planificacion de stock a bordo en rutas de transporte: dado un ID de ruta y una fecha de salida, el modelo devuelve la cantidad de stock inicial recomendada por producto al percentil 90, util para aprovisionar cada viaje con margen estadistico.
- Integracion en un backend de operaciones: el wrapper `ChaikaPredictor` permite invocar `predict(route, departure)` desde Python y encadenar la salida con sistemas de inventario o logistica.
- Reproduccion de respuestas de produccion: los ficheros `example_request.json` y `example_response.json` permiten verificar que una instalacion local reproduce la respuesta observada de la API.
- Despliegue como Docker Space: el autor indica que se puede subir `space_repo` como Docker Space para servir el modelo sin inferencia estandar del Hub.
- Analisis de sensibilidad de politicas de stock: al exponer la politica de cuantil 90, se puede comparar el stock recomendado frente a politicas alternativas en las cuatro rutas soportadas.
- Auditoria y trazabilidad de artefactos: `metadata.json`, `artifact.json` y el SHA-256 del modelo permiten verificar integridad y procedencia en pipelines de datos.
- Prototipado de forecasting para nuevas rutas: el codigo y el dataset sintetico sirven de plantilla para adaptar el enfoque de kernel regression a otros dominios de demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las metricas de calibracion guardadas son metadatos operativos y no una puntuacion de test independiente.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es un artefacto joblib de regresion por kernel, no requiere GPU.
- GPU recomendadas: no aplica; la inferencia es CPU-bound y ligera.
- Cabe en cualquier CPU consumer; el repositorio ocupa 0,0 GB segun el Hub.
- Opciones de despliegue: Python 3.11 con `requirements.txt`, wrapper `predictor.py` o CLI `predict.py`; Docker Space subiendo `space_repo`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (forecasting estadistico custom empaquetado en joblib para demanda de rutas).

## Limitaciones y advertencias

- Entrenado con ventas sinteticas: el rendimiento en datos reales no esta validado.
- Solo soporta cuatro rutas concretas; las rutas desconocidas se rechazan y los horarios poco familiares se marcan como `support: limited`.
- Horizonte maximo de prediccion de 90 dias desde el corte; fechas fuera de rango se rechazan.
- El cuantil 90 por producto es una politica estimada, no una garantia de disponibilidad para cada articulo en cada viaje.
- No modela recuentos de pasajeros, roturas de stock reales, husos horarios locales ni rutas no vistas; requieren datos y validacion separados.
- Joblib deserializa objetos Python: solo deben cargarse codigo y artefactos de repositorios de confianza. El checksum detecta corrupcion, no autenticidad del repositorio.
- El modelo no se refresca ni reentrena automaticamente; la exportacion es un artefacto congelado.
- Por defecto no aplica el gate de frescura de 40 dias de la API de produccion; debe activarse con `enforce_source_freshness=True` o `--enforce-source-freshness` si se requiere ese control operativo.
- Licencia no declarada: no se afirma licencia nueva para el modelo ni el codigo; el uso comercial queda sujeto a los terminos que elija el repositorio.
- No hay inferencia estandar en el Hub; requiere el codigo incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aezggg/chaika-predict
- Dataset de entrenamiento: `aezggg/chaika-train-sales` (referenciado en la model card, sin URL directa en la informacion proporcionada)
