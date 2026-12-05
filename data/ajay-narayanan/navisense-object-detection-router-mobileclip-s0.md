# ajay-narayanan/NaviSense-Object-Detection-Router-MobileCLIP-S0

## Resumen

NaviSense Object Detection Router · MobileCLIP-S0 es un modelo derivado de apple/MobileCLIP-S0 publicado por el usuario ajay-narayanan. No es un detector de objetos en sentido estricto, sino un enrutador de políticas: dado un par imagen-consulta textual sobre un objeto, estima la probabilidad de que dos backends de localización distintos (OmDet Full y Moondream) acierten al localizar dicho objeto. Su función es decidir de forma automática qué detector invocar para cada petición, optimizando un compromiso entre tasa de éxito y latencia.

El modelo reutiliza los codificadores de imagen y texto de MobileCLIP-S0 congelados y reparameterizados para inferencia, a los que añade una cabeza de 512 unidades entrenada específicamente para la tarea de enrutamiento, junto con calibración de probabilidad por backend. Todo el conjunto (codificadores, cabeza y calibración) se empaqueta en un único archivo safetensors de 208 MiB, con un total de 54.332.998 parámetros.

Su relevancia es acotada y de investigación: aplica el concepto de model routing a un pipeline de localización asistencial para personas con discapacidad visual, un nicho donde elegir entre un detector rápido pero menos preciso y otro más lento pero más fiable tiene impacto directo en la experiencia de usuario. La licencia Apple AMLR restringe el uso a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileCLIP-S0 (codificadores de imagen y texto congelados) + cabeza lineal de enrutamiento de 512 unidades |
| Parametros totales | 54.332.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo multimodal imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement) |
| Formato de pesos | safetensors (archivo único de 208 MiB) |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, los codificadores de imagen y texto de MobileCLIP-S0, que permanecen congelados y se reparameterizan para inferencia; por otro, una cabeza de 512 unidades entrenada para predecir la probabilidad de éxito de cada backend de detección. La salida se calibra por backend, de modo que las probabilidades de OmDet Full y Moondream sean comparables entre sí. La política de selección maximiza la probabilidad de éxito predicha menos 0,65 veces la latencia estimada en segundos.

El entrenamiento de la cabeza se realizó sobre 8.000 pares imagen-consulta, y la calibración de probabilidades utilizó un subconjunto de los 2.000 casos de validación. La estimación de latencia de cada backend parte de su media en el conjunto de entrenamiento y combina las últimas ocho llamadas observadas con ocho observaciones previas en dicha media. La evaluación mide el éxito de localización del primer punto predicho: este debe caer dentro de la región objetivo anotada.

## Capacidades

- Predicción de probabilidad de éxito de localización de objetos para dos backends concretos (OmDet Full y Moondream).
- Enrutamiento automático de backend por petición imagen-consulta, con política que pondera éxito y latencia.
- Calibración de probabilidades por backend para hacer comparables las estimaciones.
- Estimación de latencia en línea mediante ventana deslizante de observaciones.
- Codificación conjunta imagen-texto heredada de MobileCLIP-S0.
- Orientado a localización asistencial de objetos (accesibilidad).
- No genera texto, no ejecuta tool calling ni razonamiento multi-paso.
- No realiza la detección en sí: delega en backends externos que se ejecutan por separado.

## Casos de uso

- Selección automática de detector en aplicaciones de asistencia visual: el enrutador decide por petición si conviene invocar OmDet Full (rápido) o Moondream (más preciso) según la consulta y la imagen, reduciendo latencia media sin sacrificar demasiada precisión.
- Optimización de coste y latencia en pipelines de localización a gran escala: al desviar solo el 17,8% de las peticiones al backend lento, se mantiene una precisión cercana a la del mejor detector con una latencia media muy inferior.
- Investigación en model routing multimodal: sirve como banco de pruebas reproducible para estudiar políticas de enrutamiento con compromiso éxito-latencia en tareas de percepción.
- Evaluación comparativa de backends de detección: el modelo permite medir de forma sistemática en qué tipos de consulta un backend supera al otro.
- Prototipado de interfaces de accesibilidad en dispositivos móviles: al ser un bundle pequeño (208 MiB) y ligero (54 M de parámetros), es viable integrarlo en el lado del cliente para decidir qué backend remoto invocar.
- Sistemas de localización con restricciones de tiempo real: la política con ventana de latencia observada se adapta a la variabilidad del backend en producción.
- Análisis offline de trazas de detección: reejecutar la política sobre latencias registradas para estimar la utilidad de distintos valores de lambda.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 5.000 casos de test (éxito de localización del primer punto):

| Politica | Precision | Latencia media backend | Latencia p95 backend | Utilidad (lambda = 0,65) |
|---|---:|---:|---:|---:|
| Siempre OmDet Full | 71,96% | 120,9 ms | 144,7 ms | 0,6410 |
| Siempre Moondream | 81,86% | 489,4 ms | 797,2 ms | 0,5005 |
| Router NaviSense | 77,34% | 186,3 ms | 558,3 ms | 0,6523 |

El router seleccionó Moondream en 889 de los 5.000 casos de test (17,8%). La utilidad se calcula como éxito binario de localización menos 0,65 veces la latencia observada en segundos. Los resultados replican latencias registradas de los backends y excluyen la inferencia del propio router. La latencia extremo a extremo en iPhone no se midió en este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle pesa 208 MiB en safetensors; en FP32 serían aproximadamente 0,2 GB de pesos, más overhead de activaciones de los codificadores MobileCLIP-S0.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo base MobileCLIP-S0 está diseñado para despliegue en dispositivo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: el paquete Python `object_detection_router` (extra `router[encoder]`) desde el repositorio fuente de NaviSense; requiere autenticación en Hugging Face con acceso al modelo. Los backends (OmDet Full, Moondream) se despliegan por separado.
- Latencia y throughput: el router en sí no tiene latencia publicada; las latencias de la tabla corresponden a los backends, no al enrutador. La latencia extremo a extremo en iPhone no está medida.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de enrutamiento de detección de objetos en la documentación proporcionada. Como referencia del componente base:

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| NaviSense Router (este) | 54,3 M | Enrutamiento entre dos backends de detección | apple-amlr (investigación) | Hugging Face, 7 descargas |
| apple/MobileCLIP-S0 | no disponible | Codificación imagen-texto (CLIP) | apple-amlr | Hugging Face |
| OmDet Full | no disponible | Detección de objetos open-vocabulary | no disponible | backend externo |
| Moondream | no disponible | Detección y VQA ligera | no disponible | backend externo |

## Limitaciones y advertencias

- Licencia apple-amlr: uso restringido a investigación bajo los términos de Apple Machine Learning Research Model License Agreement; no apta para uso comercial sin revisión legal.
- No es un detector: solo enruta entre dos backends concretos; fuera de ese par de backends no tiene utilidad.
- Evaluación limitada: el benchmark mide solo éxito del primer punto de localización, no calidad de caja, y no incluye la latencia del router ni la latencia extremo a extremo en dispositivo.
- La estimación de latencia depende de observaciones en línea; con flujos de peticiones concurrentes o no estacionarios puede degradarse (se recomienda una instancia de política por flujo secuencial).
- Idiomas soportados no documentados; el rendimiento del codificador de texto de MobileCLIP-S0 condiciona las consultas no inglesas.
- Riesgo de sesgo heredado de los datos de entrenamiento (8.000 pares imagen-consulta) y de los propios backends; no se documentan análisis de sesgo.
- Riesgo de que la calibración de probabilidades no se transfiera a dominios de imagen distintos del conjunto de entrenamiento.
- Solo 7 descargas y 0 likes: modelo muy poco validado por la comunidad, sin revisión externa.
- Fecha de creación en el repositorio (2026-11-18) posterior a la fecha actual en muchos entornos; conviene verificar la integridad del artefacto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajay-narayanan/NaviSense-Object-Detection-Router-MobileCLIP-S0
- Dataset de entrenamiento: https://huggingface.co/datasets/ajay-narayanan/NaviSense-Object-Detection-Router
- Revisión concreta del dataset citada: https://huggingface.co/datasets/ajay-narayanan/NaviSense-Object-Detection-Router/tree/46bab0b0286eaed036eafe3f3c0c1f7a39e04695
- Modelo base: https://huggingface.co/apple/MobileCLIP-S0
- Repositorio fuente de NaviSense (paquete `object_detection_router`): no disponible en la información proporcionada
- Paper o blog de NaviSense: no disponible en la información proporcionada
