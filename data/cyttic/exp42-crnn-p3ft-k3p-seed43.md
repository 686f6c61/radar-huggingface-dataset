# cyttic/exp42-crnn-p3ft-k3p-seed43

## Resumen

El modelo `cyttic/exp42-crnn-p3ft-k3p-seed43` es una red neuronal convolucional recurrente (CRNN) con cabecera CTC para reconocimiento óptico de escritura manuscrita (OCR/HWR) sobre líneas de texto, desarrollada por el autor cyttic dentro de una serie de experimentos denominada exp42. No es un modelo de lenguaje generativo: es un modelo de reconocimiento de secuencias de imagen a texto, entrenado específicamente para transcribir líneas manuscritas del corpus histórico Pinkas.

El modelo parte de un ajuste fino (fine-tuning) sobre el checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` y se ha entrenado con 83 líneas reales del Pinkas Dataset repartidas en 3 páginas de adaptación, con semilla 43. Su relevancia radica en el dominio tan específico: transcripción automática de manuscritos históricos hebreos del corpus Pinkas, un caso de uso de humanidades digitales donde los modelos OCR genéricos rinden mal.

Con 5.329.926 parámetros (aproximadamente 5,3 millones), es un modelo muy ligero, orientado a ejecución en CPU o GPU de gama baja, y publicado con licencia MIT. Los resultados reportados en las páginas de desarrollo son CER 0.2643 y WER 0.7381 en decodificación greedy con contraste estirado, lo que indica un rendimiento moderado, propio de un ajuste con muy pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (reconocimiento de lineas de imagen a texto) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada como imagen de linea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es Pinkas, manuscrito histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN, es decir, una pila de capas convolucionales que extraen rasgos de la imagen de la línea de texto, seguidas de capas recurrentes que modelan la secuencia horizontal, y una capa final con función de pérdida CTC que alinea la secuencia de caracteres sin necesidad de segmentación explícita. Esta es la arquitectura clásica para reconocimiento de texto manuscrito (estilo CRNN de Shi et al.), adecuada para líneas de longitud variable.

El entrenamiento consiste en un ajuste fino desde el checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` con 83 líneas reales del Pinkas Dataset correspondientes a 3 páginas de adaptación, usando la semilla 43. No se dispone de información sobre el número total de tokens o pasos de entrenamiento, la composición exacta del dataset más allá de esas 83 líneas, ni sobre el uso de técnicas de aumento de datos o regularización. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0). El repositorio incluye además `results.json`, `dev_predictions.tsv` y el log de entrenamiento, que permiten auditar el proceso.

## Capacidades

- Reconocimiento de líneas de texto manuscrito: convierte una imagen de línea en una secuencia de caracteres mediante decodificación CTC.
- Transcripción de manuscritos históricos del dominio Pinkas, con ajuste específico sobre ese corpus.
- Salida a nivel de línea (no de página completa ni de palabra aislada).
- Decodificación greedy en la evaluación reportada.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas ni modo de razonamiento, visión general o audio.
- No es un modelo generativo de texto: no produce respuestas conversacionales.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas manuscritas de registros históricos, lo que permite indexar y buscar contenido en archivos digitalizados sin transcripción manual.
- Investigación en humanidades digitales: sirve como baseline reproducible (semilla 43, resultados y predicciones publicadas) para comparar mejoras de OCR sobre manuscritos hebreos históricos.
- Preprocesado de pipelines de archivo: integrado como paso de reconocimiento de línea tras un detector de líneas, permite convertir páginas escaneadas en texto alineado para su posterior análisis lingüístico.
- Ajuste fino adicional con pocos datos: al ser un modelo de 5,3 millones de parámetros y licencia MIT, es viable reentrenarlo con nuevas páginas de un archivo concreto en una GPU de gama baja.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en CPU para pruebas rápidas de transcripción antes de escalar a modelos mayores.
- Evaluación de técnicas de adaptación de dominio: el experimento documenta el efecto de ajustar un CRNN preentrenado con solo 83 líneas reales, útil para estudiar estrategias de adaptación con datos escasos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.2643 |
| WER (dev) | 0.7381 |
| Lineas de dev | 108 |
| Paginas de dev | 3 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros, el modelo en fp32 ocupa aproximadamente 21 MB, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o A100 están sobredimensionadas para este modelo. Es perfectamente ejecutable en CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU reciente.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere cargar la arquitectura definida por el autor (no es compatible con vLLM, llama.cpp ni Ollama, que están orientados a modelos de lenguaje). Se puede servir con PyTorch/TorchScript o exportar a ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos por línea en CPU y menor en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3ft-k3p-seed43 | 5,3 M | OCR de lineas manuscritas (Pinkas) | no aplica | MIT | Hugging Face |
| Tesseract (LSTM) | no disponible | OCR impreso y manuscrito generico | no aplica | Apache 2.0 | Codigo abierto |
| Kraken (modelos HTR) | variable | HTR historico multiidioma | no aplica | Apache 2.0 | Codigo abierto y modelos |
| TrOCR (Microsoft) | 334 M (base) | OCR impreso y manuscrito | no aplica | MIT | Hugging Face |

No se dispone de comparaciones de rendimiento directas entre estos modelos y el modelo descrito en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento moderado: CER 0.2643 y WER 0.7381 en desarrollo indican que aproximadamente una de cada cuatro letras y tres de cada cuatro palabras se transcriben mal en esas páginas; no es apto para producción sin revisión humana.
- Entrenamiento con muy pocos datos (83 líneas reales), lo que limita la generalización a otras páginas, estilos de escritura o manuscritos fuera del corpus Pinkas.
- Sesgos de dominio: el modelo está ajustado al estilo y la caligrafía del Pinkas Dataset; su comportamiento en otros corpus históricos no está documentado.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede emitir secuencias plausibles pero incorrectas en zonas de baja calidad de imagen.
- Limitaciones de idioma: no se declaran idiomas soportados; el corpus es manuscrito histórico, probablemente hebreo, pero no se confirma en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de entrenamiento (Pinkas Dataset) está bajo CC-BY-4.0, por lo que conviene revisar las obligaciones de atribución al redistribuir derivados.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento ni tareas conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/records/3234360 (referencia citada en la model card; URL exacta no verificada en la información disponible)
