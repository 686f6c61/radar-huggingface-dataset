# Daemons-Q/qsh-satellite-telemanom-esa

## Resumen

El modelo `qsh-satellite-telemanom-esa`, publicado por el usuario Daemons-Q, es un predictor de series temporales diseñado para la detección de anomalías en telemetría de satélites. Se trata de una implementación en PyTorch del conocido método Telemanom (LSTM-based anomaly detection), adaptada a la receta y las métricas del conjunto de datos ESA-ADB (European Space Agency Anomaly Detection Benchmark). El modelo forma parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación "quantum-safe", aunque el propio autor aclara que se trata de un modelo en texto plano sin cifrado en su ruta de inferencia.

La arquitectura es deliberadamente ligera: dos capas LSTM de 80 unidades ocultas, longitud de secuencia 250, dropout de 0,3 y un horizonte de predicción de 10 pasos del que solo se evalúa el primero. Con 84.860 parámetros totales, el modelo está pensado para ejecutarse en entornos con recursos limitados, incluido onnxruntime-web en el navegador. El pipeline declarado es `time-series-forecasting` y los pesos se distribuyen en formatos ONNX y safetensors.

Su relevancia radica en que reproduce, sobre la partición Mission1 de ESA-ADB, un resultado de F0.5 corregido a nivel de evento de 0,950 (23 verdaderos positivos, 0 falsos positivos, 6 falsos negativos) frente al baseline publicado de Telemanom-ESA-Pruned (0,968) y al baseline ligero de 0,786. El modelo es, por tanto, una pieza de benchmarking reproducible más que un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM apilada (2 x LSTM de 80 unidades), secuencia de 250 pasos, dropout 0,3 |
| Parametros totales | 84.860 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 250 pasos de secuencia (ventana de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, sin capacidades lingüísticas) |
| Licencia | CC BY 3.0 IGO (license: other, license_name: cc-by-3.0-igo) |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo es una red LSTM de dos capas con 80 unidades ocultas por capa, dropout de 0,3 y una ventana de entrada de 250 pasos temporales. Genera una predicción a 10 pasos y solo se evalúa el primer paso del horizonte, siguiendo la formulación clásica de Telemanom. La detección de anomalías se realiza mediante el umbral dinámico no paramétrico de Telemanom, aplicado por canal con poda, tal como lo implementa ESA-ADB en su clase `TelemanomThresholding`.

El entrenamiento sigue la receta de ESA-ADB para la partición Mission1: retención de orden cero (zero-order hold) a 30 segundos, entrenamiento únicamente con ventanas sin etiquetar anteriores al 1 de enero de 2007, parada temprana sobre los meses desde el 1 de octubre de 2006, y escalado y ventanas de entrenamiento propias del benchmark. El autor indica que la implementación es en PyTorch (frente a Keras en ESA-ADB), con inicializadores tomados de Keras, una única semilla y el remuestreo por fichero de ESA-ADB en la partición. El suelo de error se fija en 0,0105 unidades en bruto, elegido sobre los meses de validación mediante una regla declarada. El tiempo de reloj de pared reportado es de 1.499,2 segundos.

## Capacidades

- Predicción de series temporales multivariante: un único modelo cubre seis canales de telemetría de satélite.
- Detección de anomalías mediante umbral dinámico no paramétrico por canal con poda.
- Evaluación con métricas de ESA-ADB: F0.5 corregido a nivel de evento, F1 ajustado por punto y tasa de muestras anómalas.
- Ejecución en navegador mediante onnxruntime-web (etiqueta declarada en el repositorio).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento.
- No dispone de decodificación especulativa ni mecanismos de atención lineal.

## Casos de uso

- Monitorización de telemetría de satélites en órbita: el modelo predice el siguiente paso de seis canales y marca desviaciones respecto al umbral dinámico, adecuado por su bajo coste computacional y su entrenamiento específico sobre Mission1 de ESA-ADB.
- Detección temprana de fallos en constelaciones: con 23 verdaderos positivos y 0 falsos positivos sobre 29 eventos etiquetados en la mitad de test, sirve como filtro de primera línea antes de escalar a analistas humanos.
- Validación de pipelines de anomalías en investigación: al reproducir la receta de ESA-ADB con métricas declaradas, se usa como referencia reproducible para comparar nuevos detectores contra el baseline Telemanom-ESA.
- Despliegue en el borde o en navegador: con 84.860 parámetros y exportación ONNX, cabe en entornos con recursos mínimos y en aplicaciones web vía onnxruntime-web para visualización de telemetría.
- Prototipado de sistemas de alerta en estaciones terrenas: el modelo puede integrarse en un servicio que consuma ventanas de 250 muestras a 30 segundos y emita alertas cuando el error de predicción supere el umbral por canal.
- Docencia y reproducción de benchmarks: su tamaño reducido y su receta documentada permiten reproducir el experimento completo en una GPU de consumo o incluso en CPU en tiempos razonables.
- Investigación en detección de anomalías con etiquetas escasas: el tratamiento del suelo de error y del zero-order hold sirve como caso de estudio sobre fuga de etiquetas en la preparación de series.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| corrected_event_wise_f0_5 | 0,949941 |
| event_wise_f0_5 | 0,950413 |
| event_wise_tp | 23 |
| event_wise_fp | 0 |
| event_wise_fn | 6 |
| n_events_scored | 29 |
| n_anomaly_events_timeline | 51 |
| n_anomaly_intervals | 320 |
| anomaly_sample_rate | 0,00755741 |
| point_adjusted_f1 | 0,948868 |
| published_lightweight_f0_5 | 0,786 |
| published_full_channel_f0_5 | 0,061 |
| windowed_iforest_event_wise_f0_5 | 8,6e-05 |
| windowed_iforest_corrected_event_wise_f0_5 | 5,6e-05 |
| wall_clock_s | 1.499,2 |

El baseline publicado de Telemanom-ESA-Pruned sobre la misma selección de anomalías alcanza 0,968 (precisión 0,999, recall 0,862), según la Tabla Suplementaria 9 de arXiv:2406.17826 v2. El autor señala que replicar dos decisiones del paper (suelo fijado a mano y serie preparada que lee las etiquetas) reproduce ese 0,968 (tp=25, fp=0, fn=4), mientras que su resultado principal de 0,950 se obtiene sin esas dos decisiones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo tiene 84.860 parámetros y una ventana de 250 pasos, por lo que cabe holgadamente en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente. Una RTX 4090, A100 o H100 están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo de los últimos diez años, y también en CPU.
- Opciones de despliegue: ONNX Runtime (incluido onnxruntime-web para navegador), PyTorch nativo, y cualquier runtime compatible con safetensors. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles de forma desagregada; el autor reporta un tiempo de reloj de pared de 1.499,2 segundos para el proceso completo de entrenamiento, umbralización y evaluación, no para inferencia individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F0.5 corregido (evento) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-satellite-telemanom-esa | 84.860 | 250 pasos | 0,950 | CC BY 3.0 IGO | Hugging Face |
| Telemanom-ESA-Pruned (baseline publicado) | no disponible | no disponible | 0,968 | no disponible | ESA-ADB |
| Telemanom-ESA ligero (baseline publicado) | no disponible | no disponible | 0,786 | no disponible | ESA-ADB |
| Windowed Isolation Forest (referencia del autor) | no disponible | no disponible | 5,6e-05 (corregido) | no disponible | interno |

La comparación se limita a los baselines citados en la model card; no se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo es específico de la partición Mission1 de ESA-ADB y de seis canales concretos; no se ha validado su generalización a otras misiones o canales.
- El resultado de 0,950 es inferior al baseline publicado de 0,968; la diferencia se explica por dos decisiones metodológicas (suelo fijado a mano y serie preparada que lee etiquetas) que el autor no replica en su resultado principal.
- El suelo de error (0,0105) se elige sobre meses de validación que contienen solo 2 anomalías, lo que introduce incertidumbre en la calibración.
- La licencia CC BY 3.0 IGO permite uso comercial con atribución, pero el campo `license` del repositorio figura como `other`, lo que puede generar ambigüedad en la interpretación automática por parte de herramientas.
- El modelo no procesa lenguaje natural ni tiene capacidades de razonamiento, por lo que no debe evaluarse con benchmarks de texto.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí existe riesgo de falsos negativos (6 en la evaluación) y de deriva si la distribución de la telemetría cambia respecto al periodo de entrenamiento.
- El autor advierte que el modelo forma parte de una demostración de orquestación "quantum-safe" pero que se ejecuta en texto plano, sin cifrado en la ruta de inferencia.
- No se documentan sesgos demográficos ni lingüísticos por la naturaleza numérica del modelo, pero sí puede heredar sesgos de la selección de canales y del etiquetado de ESA-ADB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-satellite-telemanom-esa
- Repositorio del proyecto QSMPC-QKD-QHE-AI-Hybrid: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Paper ESA-ADB (arXiv:2406.17826): https://arxiv.org/abs/2406.17826
- Licencia CC BY 3.0 IGO: https://creativecommons.org/licenses/by/3.0/igo/
