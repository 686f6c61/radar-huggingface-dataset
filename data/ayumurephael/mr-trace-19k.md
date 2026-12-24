# ayumurephael/MR-TRACE-19k

## Resumen

MR-TRACE(ZS) es un modelo de detección de anomalías en series temporales multivariantes desarrollado por el usuario ayumurephael. Su rasgo principal es que funciona en modo zero-shot: el checkpoint se ha entrenado sobre ventanas sintéticas y produce una puntuación de anomalía por timestamp sin necesidad de fine-tuning sobre el conjunto de datos objetivo. El modelo combina tres resoluciones temporales, comparte contexto entre sensores y decodifica las puntuaciones a la resolución más fina.

El repositorio publicado corresponde al paso 19.000 de entrenamiento (de ahí el sufijo "19k") y ocupa unos 0,1 GB. El checkpoint contiene 33.161.345 parámetros en 379 tensores de PyTorch, aunque la ruta de inferencia de detección de anomalías utiliza 23.176.951 parámetros. Está pensado para investigadores y equipos que necesitan un detector de anomalías generalista sobre telemetría multisensor sin disponer de datos etiquetados del dominio.

Su relevancia radica en que reporta resultados en el benchmark TSB-AD-M (180 series multivariantes), con un VUS-PR medio del 55,79 % y un VUS-ROC del 88,49 %, además de estar integrado como submission número 108 en el repositorio TSB-AD. La licencia Apache 2.0 facilita su uso comercial y su evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de atención multi-resolución con compartición de contexto entre sensores y cabezas de localización de raíz y reconstrucción (detalles internos no disponibles) |
| Parametros totales | 33.161.345 (379 tensores); ruta de detección de anomalías: 23.176.951 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa arrays de forma `[time, channels]`) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento, fichero `.pt`) |
| Idiomas soportados | en (etiqueta del repositorio; el modelo opera sobre series numéricas, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), fichero `MR-TRACE-19k.pt` |

## Arquitectura y entrenamiento

La model card describe un modelo que combina tres resoluciones temporales, comparte contexto entre los distintos sensores (canales) y decodifica las puntuaciones de anomalía en la resolución temporal más fina. El checkpoint incluye cabezas de localización de raíz ("root localization") y de reconstrucción, y la ruta de inferencia de detección de anomalías emplea un subconjunto de 23,2 millones de parámetros. El repositorio de código asociado se denomina "Multi-resolution-TRACE" y la rama de referencia es "Gain-Weighted-Anti-Redundancy-SRSA", lo que sugiere mecanismos de atención con ponderación por ganancia y antisuperfluidad, aunque no se detallan en la información disponible.

El entrenamiento se realizó sobre ventanas sintéticas, lo que habilita el modo zero-shot: no se requiere ajuste sobre el dataset de destino. La exportación conserva la precisión de entrenamiento y excluye el estado del optimizador y los datos de entrenamiento. No se especifican el número de tokens o pasos de datos, la composición del dataset sintético ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La versión publicada corresponde al paso 19.000.

## Capacidades

- Detección de anomalías zero-shot en series temporales multivariantes: devuelve una puntuación por timestamp para arrays de forma `[time, channels]`, sin fine-tuning sobre el dominio objetivo.
- Procesamiento multi-resolución: combina tres escalas temporales para capturar patrones de distinta duración.
- Modelado entre sensores: comparte contexto entre canales, adecuado para telemetría con múltiples variables correlacionadas.
- Localización de anomalías: las puntuaciones más altas indican mayor evidencia de anomalía; el checkpoint incluye una cabeza de localización de raíz.
- Reconstrucción: el checkpoint incorpora una cabeza de reconstrucción (uso concreto no detallado en la model card).
- Inferencia offline: permite fijar `MR_TRACE_WEIGHTS` a la ruta local del fichero de pesos.
- Capacidades de texto, visión, audio, tool calling o agentes: no disponibles (el modelo no es de lenguaje).

## Casos de uso

- Monitorización de infraestructura TI: el modelo puntúa series multivariantes de métricas (CPU, memoria, latencia, tráfico) y permite detectar desviaciones sin entrenar con datos etiquetados de cada servidor, gracias a su funcionamiento zero-shot.
- Mantenimiento predictivo industrial: sobre telemetría de sensores (vibración, temperatura, presión) se obtiene una puntuación por timestamp que ayuda a priorizar inspecciones antes de un fallo, aprovechando la compartición de contexto entre sensores.
- Detección de fraude en transacciones: series temporales de variables por cuenta o comercio pueden puntuarse para señalar patrones anómalos; la salida por timestamp facilita localizar el momento del cambio.
- Monitorización de redes y ciberseguridad: análisis de flujos y contadores por dispositivo para identificar picos o comportamientos atípicos, con umbrales calibrados en un conjunto de desarrollo propio.
- Control de calidad en líneas de producción: sensores de proceso (temperatura, caudal, consumo) puntuados en tiempo casi real para detectar derivas; el modelo procesa arrays de `[time, channels]` directamente.
- Investigación en detección de anomalías: evaluación reproducible sobre TSB-AD-M (180 series multivariantes) y comparación con otros detectores mediante el script de evaluación publicado.
- Análisis de datos de sensores IoT: detección de fallos de lectura o comportamientos anómalos en flotas de dispositivos sin disponer de ejemplos etiquetados por dispositivo.

## Benchmarks y rendimiento

Resultados publicados en TSB-AD-M (media aritmética sobre 180 series multivariantes, con igual peso por fichero):

| Metrica | Media (0-1) | Media (%) |
|---|---:|---:|
| VUS-PR ↑ | 0,557912 | 55,7912 % |
| VUS-ROC ↑ | 0,884881 | 88,4881 % |
| AUC-PR ↑ | 0,534383 | 53,4383 % |
| AUC-ROC ↑ | 0,874146 | 87,4146 % |
| Standard-F1 ↑ | 0,568170 | 56,8170 % |
| PA-F1 ↑ | 0,730998 | 73,0998 % |
| Event-based-F1 ↑ | 0,652042 | 65,2042 % |
| R-based-F1 ↑ | 0,543618 | 54,3618 % |
| Affiliation-F ↑ | 0,881644 | 88,1644 % |

No se han publicado en la información disponible resultados comparativos frente a otros detectores del leaderboard de TSB-AD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 33,2 millones de parámetros en precisión de entrenamiento (probablemente float32, unos 133 MB de pesos) el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, con amplio margen; también puede ejecutarse en CPU para series de tamaño moderado.
- Opciones de despliegue: paquete de inferencia instalable desde el repositorio de GitHub (`pip install "git+https://github.com/ayumurephael/Multi-resolution-TRACE.git@556e27debad99c552b36abae6d092ef274215bec"`), con la función `score(x)` del módulo `shifted_attention.evaluation.mr_trace`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de series temporales).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables (por ejemplo, otros detectores zero-shot de series temporales del leaderboard TSB-AD). La model card únicamente referencia la submission número 108 en TSB-AD, sin tabla comparativa.

| Modelo | Parametros | Contexto | VUS-PR (TSB-AD-M) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-TRACE(ZS) 19k | 33,2 M (23,2 M en ruta de detección) | no disponible | 55,79 % | Apache 2.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo puntúa secuencias ya registradas y puede utilizar observaciones posteriores; no está diseñado para detección estrictamente causal en tiempo real sin revisar este aspecto.
- Una puntuación alta puede extenderse a regiones normales adyacentes a la anomalía, por lo que la localización temporal no es exacta.
- Es necesario elegir los umbrales de decisión sobre datos de desarrollo separados antes del despliegue; no se proporcionan umbrales por defecto.
- El benchmark multivariante público ha influido en la selección del modelo y de la configuración de inferencia, por lo que el rendimiento en despliegues independientes está por medir (posible sesgo de selección).
- No hay información sobre sesgos por dominio, sensores o tipos de señal; el entrenamiento con ventanas sintéticas puede no cubrir la distribución de datos reales de un despliegue concreto.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar los términos del código del repositorio asociado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta pipeline ni proceso de revisión por pares; el modelo debe considerarse experimental.
- No se especifican requisitos de normalización o preprocesado de las series de entrada más allá del tipo float32 y la forma `[time, channels]`.

## Enlaces

- Hugging Face: https://huggingface.co/ayumurephael/MR-TRACE-19k
- Pesos: https://huggingface.co/ayumurephael/MR-TRACE-19k/resolve/cff2bb61be856053e5ef4a25f643ea2dd8b5c0e8/MR-TRACE-19k.pt
- Código fuente y ejemplos: https://github.com/ayumurephael/Multi-resolution-TRACE/tree/Gain-Weighted-Anti-Redundancy-SRSA
- Código de inferencia: https://github.com/ayumurephael/Multi-resolution-TRACE/blob/556e27debad99c552b36abae6d092ef274215bec/shifted_attention/evaluation/mr_trace.py
- Submission TSB-AD #108: https://github.com/TheDatumOrg/TSB-AD/pull/108
- Resultados por fichero (CSV): https://github.com/ayumurephael/TSB-AD/blob/2f1dde402ded4b2e8ca77703b7bd53e97c9bf102/benchmark_exp/leaderboard_results/Multi_MR-TRACE%28ZS%29.csv
- Script de evaluación: https://github.com/ayumurephael/TSB-AD/blob/2f1dde402ded4b2e8ca77703b7bd53e97c9bf102/benchmark_exp/Run_Detector_M.py
