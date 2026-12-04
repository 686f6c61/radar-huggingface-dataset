# delvek/versalit-snn-forecast

## Resumen

Versalit SNN-Forecast es una red neuronal de pulsos (spiking neural network, SNN) desarrollada por Delvek de Sousa, ingeniero de IA e investigador de la UFPA, dentro del proyecto Versalit. El modelo resuelve un problema concreto de visión neuromórfica: predecir la posición futura de un objeto a partir únicamente de eventos ON/OFF generados por una cámara de eventos (DVS) simulada, sin recibir en ningún momento la posición ni la velocidad real del objeto. La red consume 8 fotogramas de eventos de 2×64×64 (que representan 32 fotogramas de histórico) y regresa cinco posiciones futuras en los horizontes +4, +8, +12, +16 y +20 fotogramas.

El interés del modelo es doble. Por un lado, demuestra que una SNN convolucional de solo 413.450 parámetros puede aprender dinámica física (gravedad, rebote y reflexión) y superar a la extrapolación lineal a partir del horizonte +8, a pesar de que las referencias lineales reciben la posición real del objeto. Por otro, explora el despliegue de SNN en PyTorch puro sin dependencias neuromórficas específicas, lo que facilita su inspección y reproducción. El repositorio incluye además un segundo modelo experimental (`SeqForecastSNN`, 10.762 parámetros) orientado a tráfico real.

La relevancia actual reside en la combinación de tres factores: eficiencia paramétrica extrema (menos de medio millón de parámetros), entrada puramente basada en eventos y licencia Apache-2.0. No obstante, el propio autor advierte que el resultado sólido es el sintético y que el modelo de vídeo real solo mejora a la extrapolación lineal en el horizonte más largo. El modelo se publicó el 29 de noviembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN convolucional con neuronas LIF (leaky integrate-and-fire): 3 convoluciones + capa densa de 128 con LIF |
| Parametros totales | 413.450 (modelo sintético `ForecastSNN`); 10.762 (modelo de vídeo real `SeqForecastSNN`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 fotogramas de eventos 2×64×64, equivalentes a 32 fotogramas de histórico; 16 pasos de tiempo internos |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | portugués (pt) e inglés (en) para documentación y código; la tarea es de predicción numérica, no lingüística |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoints PyTorch (`.pt`): `forecast_snn.pt` y `forecast_real.pt` |

## Arquitectura y entrenamiento

La arquitectura es una SNN convolucional escrita desde cero en PyTorch puro. El flujo es: simulador balístico que genera trayectorias, conversión a eventos ON/OFF mediante un simulador de cámara DVS, agrupación de 32 fotogramas de histórico en 8 fotogramas de eventos, y paso de cada fotograma por 2 pasos de tiempo (16 pasos en total). La red aplica tres convoluciones con neuronas LIF seguidas de una capa densa de 128 unidades también con LIF; la salida acumula potencial de membrana y produce cinco posiciones futuras (x, y). La dinámica del movimiento se conserva en el potencial de membrana entre pasos, sin ventana gigante ni RNN explícita.

El entrenamiento del modelo sintético es completamente sintético: trayectorias balísticas con gravedad, rebote y reflexión sobre un grid de 64×64, con un dataset generado en el momento (dataset infinito). El script de entrenamiento ejecuta 30 épocas por defecto. La evaluación reportada usa 1.000 trayectorias nuevas con semillas 100000+, distintas de las del entrenamiento, y el autor señala que el script original medía el test con semillas 0–399 presentes en entrenamiento, con resultados prácticamente idénticos (7,65 px frente a 7,67 px). No se documenta uso de RLHF ni DPO, algo esperable en una tarea de regresión numérica. El modelo de vídeo real se entrena con aproximadamente 340 trayectorias extraídas mediante un rastreador y predice una corrección sobre la extrapolación lineal a partir de los últimos 16 centroides (desplazamientos normalizados por velocidad más posición absoluta).

## Capacidades

- Predicción de trayectoria a partir de eventos DVS: regresa posiciones futuras en cinco horizontes (+4, +8, +12, +16 y +20 fotogramas) sobre un grid de 64×64.
- Aprendizaje implícito de dinámica física: gravedad, rebote y reflexión, sin recibir posición ni velocidad como entrada.
- Procesamiento de eventos neuromórficos: entrada ON/OFF de 2 canales, compatible con el formato de cámaras DVS.
- Memoria temporal mediante potencial de membrana: retiene información entre pasos de tiempo sin recurrencia explícita.
- Modo de corrección sobre extrapolación lineal (`SeqForecastSNN`): lee secuencias de centroides de un rastreador y aplica una corrección a la predicción lineal.
- Integración con pipeline de visión: incluye detector, rastreador y extractor de trayectorias (`src/detect.py`, `src/tracker.py`, `src/extract_trajs.py`).
- No soporta tool calling, function calling, agentes, visión RGB convencional, audio ni modo de razonamiento textual; es un modelo numérico especializado.

## Casos de uso

- Predicción de trayectorias balísticas en entornos simulados: el modelo estima dónde estará un objeto con física de gravedad y rebote a partir de eventos DVS, útil para validar algoritmos de seguimiento neuromórfico antes de desplegarlos en hardware real.
- Investigación en visión neuromórfica: sirve como referencia reproducible (413K parámetros, PyTorch puro) para comparar SNN frente a extrapolación lineal y modelos recurrentes en tareas de forecasting sobre eventos.
- Prototipado de seguimiento en cámaras de eventos: al consumir directamente eventos ON/OFF, puede integrarse en pipelines de bajo consumo energético orientados a sensores DVS, donde el coste de procesar fotogramas completos es prohibitivo.
- Análisis de tráfico con cámara fija (experimental): el modelo `SeqForecastSNN` corrige la extrapolación lineal de trayectorias de vehículos extraídas por un rastreador, con mejora únicamente en el horizonte +20 fotogramas.
- Docencia y divulgación de SNN: el repositorio incluye simulador balístico, simulador DVS, entrenamiento, demo y evaluación, lo que permite explicar de extremo a extremo cómo se entrena una SNN convolucional con neuronas LIF.
- Generación de datos sintéticos para aumento de dataset: el simulador balístico con dataset infinito puede emplearse para preentrenar o aumentar modelos de predicción de trayectoria antes de ajustarlos con datos reales.
- Evaluación comparativa de horizontes de predicción: las tablas de error por horizonte permiten estudiar a partir de qué distancia temporal una SNN supera a métodos analíticos simples, informando decisiones de diseño en sistemas de anticipación.

## Benchmarks y rendimiento

Datos sintéticos: 1.000 trayectorias nuevas (semillas 100000+), error en píxeles sobre grid de 64×64. Las referencias lineales reciben la posición real del objeto, información que la SNN no tiene.

| Horizonte | SNN (solo eventos) | Extrapolación lineal* | Parado en última posición* |
|---|---|---|---|
| +4 fotogramas | 6,5 | 6,2 | 8,4 |
| +8 fotogramas | 7,7 | 13,8 | 13,5 |
| +12 fotogramas | 7,7 | 21,8 | 17,5 |
| +16 fotogramas | 8,0 | 29,6 | 20,5 |
| +20 fotogramas | 8,4 | 37,0 | 22,8 |
| Media | 7,7 | 21,7 | 16,5 |

\* Las referencias reciben la posición real del objeto.

Vídeo real `c02` (presente también en entrenamiento), error en píxeles sobre fotograma 320×240:

| Horizonte | Solo extrapolación lineal | Lineal + corrección SNN |
|---|---|---|
| +4 | 10,3 | 12,6 |
| +8 | 17,8 | 21,6 |
| +12 | 25,7 | 32,7 |
| +16 | 34,1 | 41,2 |
| +20 | 80,2 | 44,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 413.450 parámetros en precisión completa (FP32), los pesos ocupan aproximadamente 1,65 MB; el cuello de botella es el estado de las neuronas LIF y los fotogramas de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 y GPUs integradas modernas.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer de los últimos diez años, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (scripts `src/demo.py` y `src/demo_real.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (menos de medio millón de parámetros y 16 pasos de tiempo), se espera latencia de milisegundos en GPU, pero no se aportan cifras medidas.
- Requisitos de software: `pip install -r requirements.txt`; el repositorio incluye simulador, entrenamiento y evaluación. Para el modelo de vídeo real se necesita OpenCV u equivalente para el rastreador, no detallado en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Versalit SNN-Forecast | 413.450 (sintético); 10.762 (real) | 8 fotogramas de eventos 2×64×64 (32 de histórico) | Forecasting de trayectoria desde eventos DVS | Apache-2.0 | Hugging Face, 0 descargas |
| Extrapolación lineal (referencia del autor) | 0 | Posiciones reales | Forecasting de trayectoria | no aplica | Método analítico |
| Modelos SNN de forecasting publicados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos SNN comparables de la misma categoría en la documentación proporcionada. La comparativa más informativa es la que ofrece el propio autor frente a la extrapolación lineal y la predicción estática, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- El resultado sólido es sintético: un único objeto, fondo limpio, física simple (gravedad, rebote, reflexión) y grid de 64×64. No se ha validado en escenas con oclusión, múltiples objetos o fondos complejos.
- En vídeo real, la SNN solo supera a la extrapolación lineal en +20 fotogramas (44,3 frente a 80,2 px); en horizontes cortos empeora la predicción lineal. El autor lo describe explícitamente como experimento, no como resultado.
- El entrenamiento en vídeo real usa pocas trayectorias (unas 340) y el vídeo de evaluación `c02` también formó parte del entrenamiento, por lo que las cifras de vídeo real están contaminadas y no son generalizables.
- El script de entrenamiento original evalúa con semillas 0–399 presentes en entrenamiento; los números de la model card corrigen esto usando semillas 100000+, pero conviene verificar cualquier reproducción con semillas nuevas.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí existe riesgo de predicciones físicamente imposibles fuera de la distribución de entrenamiento (velocidades, escalas o geometrías no vistas).
- Sesgos conocidos: no documentados por el autor; el dataset es 100% sintético y puede no reflejar la distribución de eventos de cámaras DVS reales (ruido, latencia, umbrales).
- La entrada está fijada a 8 fotogramas de eventos 2×64×64; no admite resoluciones mayores ni secuencias más largas sin reentrenamiento.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delvek/versalit-snn-forecast
- Página del modelo en Versalit: https://versalit.ia.br/modelos/snn-forecast.html
- Repositorio de código: incluido en el propio repositorio de Hugging Face (directorios `src/` y `eval_real.py`)
- Demo visual: `demo/forecast.gif` dentro del repositorio
- Paper, blog o publicación técnica adicional: no disponible en la información proporcionada
