# cyttic/exp42-crnn-p3augft-aug-f1k12p

## Resumen

exp42-crnn-p3augft-aug-f1k12p es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en las anotaciones de la colección Pinkas. Lo desarrolla cyttic dentro de una línea experimental denominada exp42, y se trata de un fine-tuning del modelo previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` sobre 374 líneas reales de manuscritos, correspondientes a 12 páginas adaptadas. No es un modelo generativo de lenguaje, sino un lector CTC basado en una red neuronal convolucional recurrente (CRNN) entrenada para transcribir líneas de texto manuscrito.

El modelo es relevante para el nicho de digitalización de patrimonio documental y humanidades digitales: los sistemas OCR genéricos fallan con escritura manuscrita histórica, y este tipo de modelos especializados permite transcribir corpus como el Pinkas Dataset, un conjunto de anotaciones comunitarias judías históricas publicado en Zenodo (2019) bajo licencia CC-BY-4.0. El modelo tiene 5.329.926 parámetros y se distribuye en formato safetensors con licencia MIT.

Por sus dimensiones reducidas y su naturaleza de tarea única (transcripción de líneas), está pensado para integrarse en pipelines de digitalización más que para uso general. El autor reporta un CER de 0,1031 y un WER de 0,3492 sobre un conjunto de desarrollo de 3 páginas y 108 líneas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de línea, no de secuencia larga) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo manuscrito histórico (implícito por el dataset; no declarado formalmente) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un esquema clásico en reconocimiento de texto manuscrito: capas convolucionales para extraer rasgos visuales de la imagen de línea, seguidas de capas recurrentes que modelan la secuencia temporal de caracteres, y una cabeza CTC que alinea la salida con la transcripción sin necesidad de segmentación explícita a nivel de carácter.

El modelo parte de un checkpoint anterior (`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k`) y se ajusta con 374 líneas reales del Pinkas, repartidas en 12 páginas adaptadas, con semilla 42. El entrenamiento emplea aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, incluyendo una rotación (A1) y un esquema de validación cruzada por páginas: las páginas retenidas son pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. El conjunto de desarrollo consta de 3 páginas y 108 líneas, con contraste estirado y decodificación greedy.

## Capacidades

- Transcripción de líneas de escritura manuscrita hebrea histórica (dominio Pinkas).
- Reconocimiento de texto a nivel de línea con alineación CTC, sin segmentación manual de caracteres.
- Robustez parcial a variaciones introducidas por el aumento de datos (rotación, estiramiento de contraste).
- No soporta tool calling ni function calling: es un modelo de visión-a-texto de tarea única.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- Capacidad multilingüe: no disponible; el modelo está especializado en un único corpus.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades.

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo transcribe líneas de manuscritos del corpus Pinkas, lo que permite convertir imágenes de páginas en texto indexable para investigación genealógica e histórica.
- Enriquecimiento de catálogos de bibliotecas y archivos: integrado en un pipeline que recorta líneas de una página y las pasa al CRNN, se obtiene una transcripción preliminar que un revisor humano corrige, reduciendo el coste de transcripción manual.
- Investigación en humanidades digitales: permite generar corpus textuales a partir de manuscritos para análisis lingüístico, estadístico o de redes sociales históricas.
- Entrenamiento de modelos posteriores: las transcripciones generadas pueden servir como datos de preentrenamiento o como pseudoetiquetas para modelos de lenguaje especializados en hebreo histórico.
- Evaluación comparativa de sistemas OCR: al ser un modelo pequeño y reproducible (semilla 42, páginas retenidas documentadas), sirve como línea base en experimentos de reconocimiento de escritura manuscrita.
- Preservación digital de bajo coste: con ~5,3 millones de parámetros puede ejecutarse en hardware modesto, lo que lo hace viable para instituciones con recursos limitados que necesitan procesar lotes de imágenes localmente.

## Benchmarks y rendimiento

Datos reportados por el autor sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1031 |
| WER (Word Error Rate) | 0,3492 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha aceleradores de gran escala.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en CPU para lotes pequeños.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime propio (PyTorch u ONNX Runtime); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos transformer generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f1k12p | 5,3 M | no aplica (línea) | OCR manuscrito hebreo (Pinkas) | MIT | Hugging Face |
| Kraken / modelos HTR genéricos | variable (decenas de M) | no aplica | OCR/HTR multi-idioma | mayoritariamente open source | repos públicos |
| Tesseract (LSTM) | no disponible | no aplica | OCR impreso y algo manuscrito | Apache 2.0 | repos públicos |

No se dispone de datos de benchmarks comparativos directos en la información proporcionada; la comparación anterior es cualitativa y basada en categorías de modelos, no en mediciones sobre el mismo conjunto de evaluación.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente sobre líneas del corpus Pinkas; su rendimiento fuera de ese dominio (otras manos, otros alfabetos, texto impreso) es previsiblemente muy inferior.
- Sesgo de dominio: las 374 líneas de entrenamiento y las 12 páginas adaptadas limitan la generalización; las páginas retenidas documentadas permiten reproducir la evaluación, pero no garantizan robustez en colecciones nuevas.
- Riesgo de error de transcripción: un CER de 0,1031 implica que aproximadamente 1 de cada 10 caracteres puede ser incorrecto en el conjunto de desarrollo; en producción se recomienda revisión humana.
- WER elevado: 0,3492 indica que aproximadamente un tercio de las palabras pueden contener errores, lo que afecta a la búsqueda por palabra clave.
- Idiomas: no hay declaración formal de idiomas soportados; el uso previsto es hebreo manuscrito histórico.
- Licencia MIT: permite uso comercial y modificación, pero el dataset Pinkas subyacente está bajo CC-BY-4.0, por lo que conviene atribuir la fuente de los datos.
- Sin soporte de herramientas estándar de despliegue generativo (vLLM, TGI, Ollama): requiere integración ad hoc con PyTorch u ONNX.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f1k12p
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, 2019): https://zenodo.org/record/3234343 (Zenodo, CC-BY-4.0)
