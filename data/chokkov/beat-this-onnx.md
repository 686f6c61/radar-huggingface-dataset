# Chokkov/beat-this-onnx

## Resumen

Beat This! (conversión ONNX) es la exportación a formato ONNX del modelo de seguimiento de pulsos y compases (beat y downbeat tracking) desarrollado por Francesco Foscarin, Jan Schlüter y Gerhard Widmer en el Institute of Computational Perception de la Johannes Kepler University Linz, presentado en el artículo "Beat This! Accurate Beat Tracking Without DBN Postprocessing" (ISMIR 2024). El modelo resuelve la detección de la posición de los pulsos musicales y de los compases en audio, una tarea fundamental para alineación musical, transcripción rítmica y herramientas de producción musical.

Esta ficha corresponde a la conversión de formatos publicada por Chokkov, que incluye los checkpoints `final0` y `small0` junto con un front-end `logmel.onnx` que transforma audio mono a 22.050 Hz en tramas log-mel de 128 bandas a 50 fps. La salida del modelo son logits por trama para beat y downbeat, con una ventana máxima de 1500 tramas por llamada. La relevancia actual radica en que permite ejecutar el modelo sin dependencias de PyTorch mediante ONNX Runtime, con diferencias numéricas frente a la implementación original del orden de 2e-5 en valor absoluto máximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de seguimiento de pulsos; el artículo original la describe, la model card no detalla la topología) |
| Parametros totales | no disponible (tamaños de fichero: `beat_this_final0.onnx` 83.162.700 bytes; `beat_this_small0.onnx` 10.555.642 bytes; `logmel.onnx` 4.468.830 bytes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana máxima de 1500 tramas de entrada por llamada (30 segundos a 50 fps) |
| Tipos de cuantizacion | no disponible (los ficheros publicados son de precisión flotante sin cuantizar según la conversión descrita) |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`beat_this_final0.onnx`, `beat_this_small0.onnx`, `logmel.onnx`) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo; remite al repositorio original de CPJKU (`github.com/CPJKU/beat_this`) y al artículo de ISMIR 2024. El título del artículo indica que el método realiza beat tracking preciso sin postprocesado DBN (Dynamic Bayesian Network), lo que sugiere una predicción directa de logits por trama en lugar de un pipeline con decodificación bayesiana posterior. Los ficheros ONNX se generaron con `tools/beat-this-export/export_beat_this.py` del repositorio PansEcho, usando beat-this 1.1.0 de PyPI, torch 2.15.0, onnx 1.23.2 y onnxruntime 1.31.1.

El front-end `logmel.onnx` aplica un banco de filtros fijo (sin pesos entrenados) que convierte audio mono a 22.050 Hz en tramas log-mel de 128 bandas a 50 fps. Los modelos de beat devuelven logits de beat y downbeat por trama. La conversión verifica que la salida de ONNX Runtime coincide con la de PyTorch dentro de 1e-3, con una diferencia absoluta máxima medida de aproximadamente 2e-5. La model card indica que parte de los datos de entrenamiento originales contiene música con derechos de autor o ficheros bajo términos Creative Commons limitados, y que los pesos se distribuyen por CPJKU como artefactos de investigación.

## Capacidades

- Detección de pulsos (beat tracking) en audio musical, con salida de logits por trama a 50 fps.
- Detección de compases (downbeat tracking), es decir, identificación del primer pulso de cada compás.
- Extracción de características log-mel mediante un front-end ONNX independiente (128 bandas, 22.050 Hz, mono).
- Inferencia con ONNX Runtime sin dependencias de PyTorch.
- Procesamiento de ventanas de hasta 1500 tramas (30 segundos) por llamada.
- Dos variantes de tamaño: `final0` (mayor) y `small0` (menor, aproximadamente 10,5 MB).
- No dispone de capacidades de texto, visión, tool calling, agentes ni multilingüismo, al ser un modelo de señal de audio.

## Casos de uso

- Herramientas de producción musical (DAW): integrar el modelo para marcar automáticamente la rejilla de pulsos y compases de una pista, facilitando cuantización y edición rítmica sin depender de un entorno Python con PyTorch.
- Sincronización de visualizaciones y vídeos musicales: usar los logits de beat para disparar efectos o cortes de plano al ritmo de la música en tiempo casi real con ONNX Runtime.
- Aplicaciones de escritorio multiplataforma: la model card menciona que la app PansEcho para macOS descarga estos ficheros bajo demanda, lo que demuestra su uso en aplicaciones nativas ligeras que no quieren empaquetar el stack de PyTorch.
- Análisis musicológico y corpus de investigación: extraer anotaciones automáticas de beat y downbeat sobre grandes colecciones de audio para estudios de tempo, métrica y estructura rítmica.
- Sistemas de recomendación y clasificación musical: derivar características rítmicas (tempo, regularidad, posición de compás) como entrada para modelos de recuperación o recomendación.
- DJ y mezcla automática: alinear pistas mediante la detección de pulsos y compases para beatmatching y transiciones sincronizadas.
- Educación musical: generar ejercicios de seguimiento de pulso o evaluar la precisión rítmica de interpretaciones comparando la salida del modelo con anotaciones de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la equivalencia numérica de la conversión: la salida de ONNX Runtime coincide con la de PyTorch dentro de 1e-3, con una diferencia absoluta máxima medida de aproximadamente 2e-5. Para métricas de precisión de beat tracking (por ejemplo, F-measure) habría que consultar el artículo original de ISMIR 2024, que no se incluye en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los ficheros (83 MB para `final0`, 10,5 MB para `small0` y 4,5 MB para `logmel`), la huella en memoria es reducida y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (CUDA o CPU) es suficiente. Modelos como RTX 4090, A100 o H100 son innecesarios para este tamaño, pero funcionarían.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño de los pesos.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integración en aplicaciones nativas; la model card menciona la app PansEcho para macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La ventana máxima de 1500 tramas (30 segundos de audio a 50 fps) por llamada sugiere un procesamiento por bloques, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card no incluye comparativas con otras soluciones de beat tracking (por ejemplo, madmom o modelos basados en DBN), y no hay métricas de rendimiento publicadas en esta ficha. Cualquier comparación requeriría consultar el artículo original de ISMIR 2024 y fuentes externas no incluidas aquí.

## Limitaciones y advertencias

- La model card advierte de que parte de los datos de entrenamiento originales contiene música con derechos de autor o ficheros bajo términos Creative Commons limitados; los pesos se distribuyen por CPJKU como artefactos de investigación, lo que puede afectar a su uso comercial pese a la licencia MIT declarada en la conversión.
- La licencia MIT de esta conversión se refiere a los ficheros ONNX; la licencia de los pesos originales y de los datos de entrenamiento debe verificarse en el repositorio de CPJKU.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma porque el modelo no procesa texto; su dominio es exclusivamente audio musical.
- La ventana de entrada está limitada a 1500 tramas (30 segundos a 50 fps) por llamada, por lo que audio más largo requiere segmentación y posiblemente gestión de continuidad entre bloques.
- El modelo está orientado a música con pulso regular; su comportamiento en audio sin pulso claro, música no occidental o grabaciones muy ruidosas no está documentado en la información disponible.
- La conversión se realizó con versiones concretas de dependencias (beat-this 1.1.0, torch 2.15.0, onnx 1.23.2, onnxruntime 1.31.1); diferencias de versión en ONNX Runtime podrían alterar ligeramente la salida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Chokkov/beat-this-onnx
- Repositorio original (código y pesos): https://github.com/CPJKU/beat_this
- Artículo: Foscarin, Schlüter y Widmer, "Beat This! Accurate Beat Tracking Without DBN Postprocessing", ISMIR 2024 (enlace directo no disponible en la información proporcionada)
- Repositorio PansEcho (script de exportación `tools/beat-this-export/export_beat_this.py`): no disponible como URL en la información proporcionada
- Paquete PyPI beat-this 1.1.0: https://pypi.org/project/beat-this/ (referenciado en la model card; URL no verificada en la información proporcionada)
