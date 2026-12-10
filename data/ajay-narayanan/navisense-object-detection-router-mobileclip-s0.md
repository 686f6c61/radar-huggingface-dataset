# ajay-narayanan/NaviSense-Object-Detection-Router-MobileCLIP-S0

## Resumen

NaviSense Object Detection Router es un modelo de enrutamiento (router) desarrollado por ajay-narayanan que, dada una imagen y una consulta de objeto, predice qué backend de detección —OmDet Full o Moondream— tendrá más probabilidad de localizar correctamente el objeto solicitado. No es un detector en sí: es un clasificador binario que decide a qué detector delegar cada consulta, optimizando un compromiso entre probabilidad de éxito y latencia del backend. El bundle parte de los codificadores de imagen y texto congelados de apple/MobileCLIP-S0, reparametrizados para inferencia, y añade una cabeza entrenada de 512 unidades con calibración de probabilidad por backend.

El modelo resuelve un problema práctico de sistemas de asistencia visual: elegir dinámicamente entre un detector rápido pero menos preciso (OmDet Full, ~121 ms de media) y uno más lento pero más preciso (Moondream, ~489 ms de media). La política maximiza la probabilidad de éxito predicha menos 0,65 veces la latencia estimada del backend, lo que permite reducir latencia sin sacrificar demasiada precisión en tareas de localización de un solo punto.

Con 54,3 millones de parámetros y un repositorio de 0,2 GB, el router es ligero y está pensado para integrarse en pipelines de accesibilidad y asistencia visual donde el coste de invocar el backend equivocado es alto. La licencia es apple-amlr, heredada del modelo base, y el uso queda restringido a investigación según el acuerdo original de Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificadores MobileCLIP-S0 congelados (imagen y texto) reparametrizados para inferencia + cabeza MLP de 512 unidades con calibración de probabilidad |
| Parámetros totales | 54.332.998 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,2 GB |
| Modelo base | apple/MobileCLIP-S0 |
| Pipeline | object-detection |
| Dataset de entrenamiento | ajay-narayanan/NaviSense-Object-Detection-Router |

## Arquitectura y entrenamiento

El router reutiliza los codificadores de imagen y texto de MobileCLIP-S0 en modo congelado, reparametrizados para inferencia, y añade una cabeza de 512 unidades entrenada sobre las representaciones conjuntas imagen-texto. La salida es una probabilidad calibrada por backend (OmDet Full y Moondream), almacenada junto con los pesos en `model.safetensors`. Los backends de detección se ejecutan por separado y no forman parte del bundle.

La cabeza se entrenó sobre 8.000 pares imagen-consulta; la calibración de probabilidad usó un subconjunto de los 2.000 pares de validación, y la evaluación se realizó sobre 5.000 pares de test. La métrica es el éxito de localización del primer punto: el primer punto predicho debe caer dentro de la región objetivo anotada. La política de selección maximiza `probabilidad de éxito predicha − 0,65 × latencia estimada del backend en segundos`. La estimación de latencia de cada backend combina sus últimas ocho llamadas seleccionadas con ocho observaciones previas a la media de su conjunto de entrenamiento; solo el backend seleccionado actualiza su historial. No se especifican detalles sobre el dataset de entrenamiento más allá de su identificador, ni sobre técnicas de RLHF o DPO.

## Capacidades

- Predicción de probabilidad de éxito de localización de un objeto para dos backends concretos (OmDet Full y Moondream).
- Enrutamiento dinámico con compromiso explícito entre precisión y latencia mediante el parámetro λ = 0,65.
- Calibración de probabilidad por backend para que las probabilidades sean comparables entre detectores.
- Estimación de latencia adaptativa por backend basada en historial de llamadas recientes.
- Procesamiento conjunto de imagen y consulta textual (representaciones multimodales de MobileCLIP-S0).
- Integración como componente de un pipeline de detección, no como detector autónomo.
- No soporta tool calling, agentes, ni generación de texto; no es un modelo generativo.

## Casos de uso

- Asistencia visual para personas con discapacidad visual: el router decide en milisegundos si delegar la localización de un objeto a OmDet Full (rápido) o a Moondream (más preciso), reduciendo la latencia media percibida en consultas de localización de un solo punto.
- Sistemas de navegación asistida en interiores: dado un flujo de imágenes y consultas como "busca la puerta", el router selecciona el backend adecuado para mantener una tasa de éxito alta sin saturar el presupuesto de latencia del dispositivo.
- Optimización de coste en pipelines de detección en producción: al enrutar solo el 17,8% de los casos a Moondream (según la evaluación), se reduce el uso del backend más caro manteniendo una precisión del 77,34%.
- Robótica de bajo consumo: en plataformas con presupuesto computacional limitado, el router permite usar un detector ligero por defecto y escalar al pesado solo cuando la probabilidad de éxito del ligero es baja.
- Evaluación comparativa de detectores: el router sirve como herramienta para medir en qué tipos de consultas un detector rápido falla y otro más lento acierta, informando decisiones de selección de modelo.
- Monitorización de calidad en tiempo real: el historial de latencias y la probabilidad predicha permiten detectar degradaciones del backend y ajustar el enrutamiento sin reentrenar.
- Investigación en sistemas multimodales de enrutamiento: la arquitectura (codificadores congelados + cabeza calibrada) sirve como plantilla para enrutar entre otros pares de modelos.

## Benchmarks y rendimiento

Resultados de evaluación sobre 5.000 pares de test (éxito de localización del primer punto; latencias de backend medidas por replay offline, excluyendo la inferencia del router):

| Política | Precisión | Latencia media del backend | Latencia p95 del backend | Utilidad con λ = 0,65 |
|---|---:|---:|---:|---:|
| Siempre OmDet Full | 71,96% | 120,9 ms | 144,7 ms | 0,6410 |
| Siempre Moondream | 81,86% | 489,4 ms | 797,2 ms | 0,5005 |
| Router NaviSense | 77,34% | 186,3 ms | 558,3 ms | 0,6523 |

El router seleccionó Moondream en 889 de los 5.000 casos de test (17,8%). La utilidad promedia el éxito binario de localización menos 0,65 veces la latencia observada del backend en segundos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 54,3 millones de parámetros y pesos en safetensors, el bundle ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; tarjetas como RTX 3060, RTX 4090, A100 o H100 son sobradas para el router, aunque el coste real lo dominan los backends (OmDet Full y Moondream) que se ejecutan por separado.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para el router.
- Opciones de despliegue: el paquete `object_detection_router` con extra `encoder` desde el checkout del código fuente; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el modelo no es generativo).
- Latencia y throughput: las latencias reportadas (120,9 ms OmDet Full, 489,4 ms Moondream, 186,3 ms media del router) corresponden a los backends y excluyen la inferencia del router; no se publica latencia del propio router ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre otros routers de detección comparables en la documentación proporcionada. La comparación más directa es contra las políticas triviales evaluadas en la propia model card:

| Política | Precisión | Latencia media | Utilidad (λ=0,65) | Licencia |
|---|---:|---:|---:|---|
| Siempre OmDet Full | 71,96% | 120,9 ms | 0,6410 | según backend |
| Siempre Moondream | 81,86% | 489,4 ms | 0,5005 | según backend |
| Router NaviSense | 77,34% | 186,3 ms | 0,6523 | apple-amlr |

No se conocen modelos comparables de enrutamiento entre detectores con los que contrastar parámetros, contexto o disponibilidad.

## Limitaciones y advertencias

- El router solo predice éxito de localización del primer punto; no realiza detección completa ni bounding boxes.
- Está especializado en dos backends concretos (OmDet Full y Moondream); no generaliza a otros detectores sin reentrenamiento.
- Las métricas de latencia provienen de replay offline de llamadas grabadas y excluyen la inferencia del router, por lo que la latencia real en producción será mayor.
- La evaluación usa 5.000 pares de test de un dataset específico; el rendimiento en dominios distintos (otras cámaras, otros objetos, otros idiomas de consulta) no está caracterizado.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento más allá del identificador.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración incorrecta: probabilidades mal calibradas en dominios fuera de distribución pueden llevar a elegir el backend equivocado.
- Idiomas soportados no disponibles; las consultas de texto dependen del codificador de texto de MobileCLIP-S0.
- Licencia apple-amlr: uso gobernado por el Apple Machine Learning Research Model License Agreement; el uso comercial puede estar restringido y debe revisarse el acuerdo antes de desplegar en producción.
- El repositorio fue recreado desde una copia de seguridad verificada; los pesos y la configuración no cambiaron, pero conviene consultar `provenance/restoration.json` para verificar checksums.
- Requiere mantener una instancia de política por flujo de peticiones secuencial, lo que condiciona el diseño del servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajay-narayanan/NaviSense-Object-Detection-Router-MobileCLIP-S0
- Dataset: https://huggingface.co/datasets/ajay-narayanan/NaviSense-Object-Detection-Router/tree/46bab0b0286eaed036eafe3f3c0c1f7a39e04695
- Modelo base: https://huggingface.co/apple/MobileCLIP-S0
- Metadatos de restauración: https://huggingface.co/ajay-narayanan/NaviSense-Object-Detection-Router-MobileCLIP-S0/blob/main/provenance/restoration.json
- Licencia: https://huggingface.co/ajay-narayanan/NaviSense-Object-Detection-Router-MobileCLIP-S0/blob/main/LICENSE
