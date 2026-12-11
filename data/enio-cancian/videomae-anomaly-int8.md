# enio-cancian/videomae-anomaly-int8

## Resumen

VideoMAE Anomaly Detector (ONNX INT8) es una versión cuantizada del modelo VideoMAE, un Vision Transformer diseñado para clasificación de vídeo, adaptado aquí a la detección de anomalías en secuencias de vigilancia (CCTV). Lo publica el usuario enio-cancian y su principal atractivo es la eficiencia: el modelo original en FP32 se ha convertido a ONNX y cuantizado dinámicamente a INT8, reduciendo el tamaño a 87,7 MB (un 73,7 % menos que en FP32) y permitiendo inferencia directamente en CPU.

El modelo resuelve el problema de detectar comportamientos anómalos en vídeo sin necesidad de GPU, lo que lo hace adecuado para despliegues en el borde (edge) o en infraestructuras de vigilancia con recursos limitados. Trabaja sobre ventanas espacio-temporales de 16 fotogramas de 224x224 píxeles en RGB y reporta métricas de validación de ROC-AUC en torno a 0,96-0,99 y F1-Score de aproximadamente 0,9020.

Es relevante ahora porque demuestra un patrón práctico de optimización de transformers de visión para producción: cuantización INT8 vía ONNX Runtime manteniendo métricas de detección competitivas, con código y dashboard asociados en un repositorio de GitHub. La información publicada es escasa (sin detalle de arquitectura interna, dataset de entrenamiento ni benchmarks comparativos), por lo que varios datos de esta ficha se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (VideoMAE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 16 fotogramas de 224x224 RGB) |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica via ONNX Runtime) |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) |
| Tamano del artefacto | 87,7 MB |
| Entrada | Ventana espacio-temporal de 16 frames, 224x224, RGB |
| Pipeline | video-classification |
| Region | US |

## Arquitectura y entrenamiento

El modelo se basa en VideoMAE, un Vision Transformer para vídeo que emplea un esquema de autoenmascaramiento (masked autoencoding) sobre parches espacio-temporales. La variante publicada aquí no introduce cambios arquitectónicos: se trata de un artefacto ONNX con cuantización dinámica a INT8, orientado a reducir el coste computacional y el tamaño en disco para inferencia en CPU.

No se dispone de información sobre el número de parámetros del modelo base, el volumen de tokens o clips empleados en el preentrenamiento, la composición del dataset de ajuste fino para detección de anomalías, ni si se aplicaron técnicas de alineación como RLHF o DPO (no aplicables en un modelo de visión). Tampoco se detalla el método exacto de calibración de la cuantización dinámica ni las capas afectadas. Toda esta información se considera no disponible en la documentación publicada.

## Capacidades

- Clasificación de vídeo orientada a detección de anomalías en secuencias de vigilancia (CCTV).
- Procesamiento de ventanas espacio-temporales de 16 fotogramas a resolución 224x224 en RGB.
- Inferencia en CPU gracias a la conversión a ONNX y cuantización INT8.
- Salida de puntuaciones de anomalía sobre las que se calculan métricas de detección (ROC-AUC, F1-Score).
- Integración con un dashboard y código de ejemplo publicados en el repositorio de GitHub del autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento (no aplicables a un modelo de visión).
- No se documentan capacidades de visión general más allá de la clasificación de clips de vídeo.

## Casos de uso

- Vigilancia en CCTV con recursos limitados: el modelo procesa clips de 16 fotogramas en CPU, lo que permite desplegarlo en grabadores o servidores sin GPU y detectar eventos anómalos en tiempo casi real.
- Detección de intrusiones en recintos: analizando ventanas de vídeo de cámaras fijas y emitiendo una puntuación de anomalía que dispare alertas cuando supere un umbral configurable.
- Monitorización de seguridad en comercios: identificación de comportamientos atípicos (merodeo, caídas, aglomeraciones) sobre secuencias de 224x224, suficiente para tareas de cribado previo.
- Control de accesos y perímetros industriales: integración del artefacto ONNX en pipelines de visión existentes para clasificar clips y filtrar falsos positivos antes de la revisión humana.
- Despliegue en el borde (edge computing): el tamaño de 87,7 MB y la inferencia en CPU facilitan su ejecución en dispositivos con memoria y cómputo restringidos.
- Prototipado e investigación en detección de anomalías: el repositorio con código y dashboard permite reproducir la validación (ROC-AUC ~0,96-0,99, F1 ~0,9020) y servir de base para experimentos con otros datasets.
- Filtrado previo en pipelines de analítica de vídeo: usar el modelo como primera etapa de cribado que descarte clips normales y derive solo los sospechosos a modelos más costosos.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| ROC-AUC (validacion) | ~0,96-0,99 |
| F1-Score (validacion) | ~0,9020 |

No se han publicado resultados de benchmarks comparativos (por ejemplo, frente a otros detectores de anomalías en vídeo) en la información disponible. Las cifras anteriores proceden de la model card del autor y no se especifica el dataset de validación empleado.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está optimizado para inferencia en CPU.
- GPU recomendadas: no disponibles; no se documenta soporte GPU ni requisitos específicos.
- Cabe en GPU de consumo: no disponible; el artefacto ONNX INT8 de 87,7 MB podría ejecutarse en GPU, pero no se documenta.
- Opciones de despliegue: ONNX Runtime (CPU), con integración en el repositorio de GitHub del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VideoMAE Anomaly Detector (ONNX INT8) | no disponible | 16 frames 224x224 | ROC-AUC ~0,96-0,99; F1 ~0,9020 | MIT | Hugging Face + GitHub |
| VideoMAE base (FP32) | no disponible | 16 frames 224x224 | no disponible | según variante original | Hugging Face |
| Otros detectores de anomalías en vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas concretas; la información publicada no incluye parámetros del modelo base ni resultados frente a otros detectores.

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan parámetros, dataset de entrenamiento ni metodología de validación, lo que dificulta evaluar su robustez.
- Las métricas ROC-AUC y F1 proceden únicamente del autor y no se especifica el conjunto de validación, por lo que no son verificables de forma independiente.
- Riesgo de falsos positivos y negativos en entornos reales: la detección de anomalías es sensible al dominio (tipo de cámara, iluminación, escena) y no se documenta su generalización.
- La cuantización INT8 puede degradar la precisión respecto al modelo FP32 original; no se publica una comparación directa entre ambas versiones.
- Limitación de entrada: ventanas fijas de 16 fotogramas a 224x224, lo que restringe la resolución y la duración del contexto temporal analizado.
- Sin soporte documentado de idiomas ni de texto; no es un modelo de lenguaje.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y las licencias de los componentes originales (VideoMAE) antes de producción.
- Sin descargas ni likes en el momento de la consulta: modelo muy reciente y sin validación por parte de la comunidad.
- No se documentan sesgos específicos; en vigilancia, existe riesgo de sesgos demográficos y de contexto derivados de los datos de entrenamiento no publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enio-cancian/videomae-anomaly-int8
- Repositorio de código y dashboard: https://github.com/eniocancian/video-transformer-anomaly-detector
