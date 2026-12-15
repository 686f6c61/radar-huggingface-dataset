# cyttic/exp42-crnn-real-aug-fixed100-f0k3p-seed43

## Resumen

`exp42-crnn-real-aug-fixed100-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado por el usuario `cyttic` dentro de una serie experimental denominada "exp42" o "Pinkas pilot". El modelo está especializado en la lectura de líneas de texto manuscrito del corpus *Pinkas* (documentos históricos en hebreo), y se ha entrenado desde cero (from scratch) con 108 líneas reales procedentes de 3 páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento.

El modelo tiene 5.329.926 parámetros totales y se distribuye en formato `safetensors` bajo licencia MIT. Su relevancia es limitada pero específica: sirve como punto de partida reproducible para experimentos de OCR sobre manuscritos históricos, con una semilla fija (seed 43) y un esquema de entrenamiento cerrado de 100 épocas. Los resultados publicados en la model card muestran un CER de 0,2619 y un WER de 0,7117 sobre las páginas de desarrollo, lo que indica un rendimiento todavía preliminar.

No se dispone de información sobre arquitectura detallada, longitud de contexto, idiomas soportados ni pipeline de Hugging Face, ya que la model card es muy escueta y el repositorio ocupa 0,0 GB según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, un esquema clásico para reconocimiento de texto en imágenes que combina capas convolucionales para extraer características visuales, capas recurrentes para modelar la secuencia y una cabeza CTC para alinear la salida con la transcripción sin necesidad de segmentación explícita a nivel de carácter. La model card indica que se trata de un "crnn CTC reader" entrenado "from scratch" con semilla 43.

El entrenamiento se realizó sobre 108 líneas reales del corpus *Pinkas*, procedentes de 3 páginas de adaptación, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) que incluye una rotación A1 con fold 0. Se fijó un esquema de 100 épocas y se seleccionó el modelo final sin usar las páginas de desarrollo para elegir checkpoint ("the dev pages chose nothing"). Las páginas retenidas para evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se especifican detalles sobre el optimizador, la función de pérdida concreta, el tamaño de lote ni la composición exacta del dataset de aumento.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imágenes del corpus Pinkas (documentos históricos en hebreo).
- Decodificación CTC greedy para generar transcripciones a partir de la salida secuencial de la CRNN.
- Evaluación mediante métricas CER (Character Error Rate) y WER (Word Error Rate).
- Aumento de datos en tiempo de entrenamiento (rotación A1, fold 0) para mejorar la robustez frente a variaciones de orientación.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo más allá del corpus de entrenamiento.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de manuscritos históricos en hebreo: el modelo puede procesar líneas segmentadas del corpus Pinkas y producir transcripciones alineadas con la anotación de referencia, útil para digitalización de archivos históricos con revisión humana posterior.
- Línea base reproducible para experimentos de OCR: al estar entrenado con semilla fija (43) y esquema de 100 épocas, sirve como punto de comparación controlado frente a variantes con más datos o aumento distinto.
- Evaluación de técnicas de aumento de datos: el pipeline `pinkas_augment.py` con rotación A1 permite medir el impacto del aumento en CER/WER sobre páginas retenidas.
- Prototipado de lectores CTC para alfabetos no latinos: la arquitectura CRNN+CTC es extrapolable a otros corpus manuscritos si se reentrena con datos anotados equivalentes.
- Análisis de errores en OCR histórico: los archivos `dev_predictions.tsv` y `results.json` permiten estudiar patrones de confusión carácter a carácter y guiar mejoras en preprocesado (por ejemplo, contraste estirado, que ya se aplica en la evaluación).
- Docencia e investigación en reconocimiento de escritura: el tamaño reducido (5,3 M de parámetros) facilita su uso en entornos académicos con recursos limitados para ilustrar el funcionamiento de CRNN+CTC.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son las métricas sobre las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,2619 |
| WER (dev) | 0,7117 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer (por debajo de 1 GB en fp32, aproximadamente 21 MB solo para los pesos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1050, RTX 2060, RTX 3060, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan; al ser un modelo de visión con arquitectura CRNN y pesos en `safetensors`, requeriría un cargador personalizado (por ejemplo, PyTorch) y no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas ni referencias a otros lectores CRNN+CTC para el corpus Pinkas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f0k3p-seed43 | 5.329.926 | no disponible | CER 0,2619 / WER 0,7117 (dev) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento preliminar: CER de 0,2619 y WER de 0,7117 sobre solo 3 páginas de desarrollo indican una precisión baja para uso en producción sin revisión humana.
- Entrenamiento con muy pocos datos: 108 líneas reales de 3 páginas de adaptación, lo que limita la generalización a otras páginas, escribas o estilos.
- Sesgo de dominio: el modelo está especializado en el corpus Pinkas (manuscritos históricos en hebreo); no se espera buen rendimiento fuera de ese dominio.
- Riesgo de alucinación en transcripción: como todo modelo CTC, puede producir caracteres plausibles pero incorrectos en zonas ambiguas o de baja calidad de imagen.
- Idiomas soportados no documentados: la model card no especifica el conjunto de caracteres ni los idiomas cubiertos, aunque el corpus de origen es hebreo.
- Restricciones de licencia: el modelo se publica bajo MIT, pero los datos de entrenamiento (Pinkas Dataset, Zenodo 2019) están bajo CC-BY-4.0, por lo que cualquier uso debe respetar la atribución del dataset.
- Sin pipeline de Hugging Face: el repositorio no declara `pipeline`, lo que dificulta el uso directo con `transformers` sin código personalizado.
- Repositorio de 0,0 GB según metadatos: conviene verificar que los archivos (`model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento) estén realmente disponibles antes de depender de ellos.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f0k3p-seed43
- Dataset Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.
