# Mengeang/khmer-handwriting-ocr

## Resumen

Khmer handwriting OCR es un modelo de reconocimiento óptico de caracteres especializado en escritura manuscrita jemer (khmer). Lo desarrolla Eng Mengeang (@EngMengeang) en el marco de un proyecto de curso de visión por computador en el CADT (2026). El modelo resuelve un problema muy concreto: dada una imagen de una única línea de texto manuscrito en jemer, devuelve la transcripción en texto editado.

Técnicamente es un CRNN clásico (red convolucional recurrente) con pérdida CTC: 7 bloques convolucionales, una LSTM bidireccional de 2 capas y decodificación CTC, entrenado desde cero sin pesos preentrenados. Tiene aproximadamente 5,5 millones de parámetros y 22 MB de pesos, lo que lo hace extremadamente ligero y apto para CPU o GPUs de gama baja.

Su relevancia radica en que cubre un idioma y una modalidad (manuscrito jemer) con muy pocos recursos abiertos disponibles. Publica métricas de CER y WER en validación y test, e incluye la opción de búsqueda por haz (beam search) con un modelo de lenguaje de caracteres de 6-gramas. Está bajo licencia MIT, tanto código como pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN: 7 bloques convolucionales + LSTM bidireccional de 2 capas + CTC |
| Parámetros totales | ~5,5 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (reconoce una línea de imagen; altura fija de 64 px en escala de grises) |
| Tipos de cuantización | no disponible (pesos PyTorch, ~22 MB en precisión original) |
| Idiomas soportados | jemer (km) |
| Licencia | MIT (código y pesos); los datasets conservan sus licencias propias |
| Formato de pesos | PyTorch (librería `pytorch`); no se menciona GGUF ni safetensors en la información disponible |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN: la rama convolucional (7 bloques) extrae mapas de características de la imagen de entrada, que se procesa en escala de grises con una altura rasterizada de 64 px. Esa secuencia de características se pasa a una LSTM bidireccional de 2 capas y la salida se decodifica con CTC, lo que permite alinear imágenes y cadenas de texto de longitud variable sin etiquetado a nivel de carácter. El entrenamiento se hizo desde cero (sin pesos preentrenados) y el notebook de entrenamiento (`notebooks/train_crnn_ctc.ipynb`) está disponible para ejecución en Kaggle con GPU.

El conjunto de entrenamiento se compone de 12.605 líneas: 1.606 proceden de un dataset privado de clase y el resto de tres fuentes públicas (Thareah/khmer-handwriting, SoyVitou/khmer-handwritten-dataset-4.2k y LaySopanha/Khmer-Handwritten-Dataset), tras eliminar duplicados y cualquier elemento que pudiera solaparse con las particiones de validación o test. El dataset de clase es privado y no forma parte del repositorio. Para la decodificación con búsqueda por haz se construyó un modelo de lenguaje de caracteres de 6-gramas a partir del texto de entrenamiento de la clase y de los tres conjuntos públicos; ese modelo de lenguaje no se incluye en la distribución. Los tres conjuntos públicos están bajo MIT (los dos de Hugging Face) y CC BY 4.0 (el de GitHub).

La innovación técnica principal es la incorporación opcional de un modelo de lenguaje de 6-gramas para la búsqueda por haz, que reduce de forma significativa CER y WER, y la ligereza extrema del modelo, que cabe en un entorno de inferencia mínimo. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento de una línea de texto manuscrito en jemer a partir de una imagen (rasterizada a 64 px de alto y convertida a escala de grises).
- Decodificación CTC sin modelo de lenguaje y búsqueda por haz (beam search) con un modelo de lenguaje de caracteres de 6-gramas.
- Inferencia de una imagen cada vez (`predict.py`) o por lotes con padding (como en el notebook).
- Modelo entrenado desde cero, sin dependencia de pesos preentrenados.
- Idiomas: únicamente jemer; no hay soporte multilingüe.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión de escena, audio ni modo "thinking".

## Casos de uso

- Digitalización de cuadernos de clase analógicos: el modelo procesa una línea por imagen y, alimentado con el modelo de lenguaje opcional, reduce el coste de revisión manual. Es adecuado por su tamaño (22 MB) y porque el dominio de entrenamiento incluye texto de clase y tres datasets públicos de escritura jemer.
- Corrección y búsqueda en corpus históricos ou administrativos manuscritos en jemer: se puede desplegar en local sobre CPU para indexar documentos línea a línea y luego aplicar búsqueda textual; la CER de referencia (5,96% en test con beam search y LM, 8,87% sin LM) marca el margen de error esperado.
- Extracción de campos en formularios impresos o manuscritos de una sola línea: al ser un modelo de línea y muy ligero, se encaja detrás de un detector de líneas para construir un pipeline OCR por recortes.
- Aplicación móvil o de escritorio sin conexión: con 22 MB y un CRNN+LSTM, puede ejecutarse en Python en dispositivos modestos, útil para organizaciones que procesan documentos en zonas con conectividad limitada.
- Etiquetado asistido para construir nuevos datasets de escritura jemer: el modelo propone transcripciones sobre lotes nuevos y un revisor humano corrige, aprovechando la opción de beam search para priorizar hipótesis más consistentes.
- Investigación lingüística o educativa sobre escritura manuscrita jemer: permite medir tasas de acierto por escritor/bolígrafo/calidad de foto cuando se dispone de una línea de referencia por muestra.
- Integración como componente en un pipeline mayor de imagen-a-texto (pipeline_tag `image-to-text`): puede combinarse con clasificadores de documento o segmentadores de línea para montar un OCR completo de página.

## Benchmarks y rendimiento

Métricas publicadas en la model card (CER = proporción de caracteres erróneos; WER = proporción de palabras erróneas, separadas con `khmercut`; menor es mejor):

| Método de lectura | Split | CER | WER |
|---|---|---:|---:|
| Sin modelo de lenguaje, como lee `predict.py` (imagen a imagen) | validación, 194 líneas | 8,87% | no medido |
| Sin modelo de lenguaje, como lee el notebook (lotes con padding) | validación, 194 líneas | 8,65% | 28,39% |
| Beam search + modelo de lenguaje | validación, 194 líneas | 6,65% | 19,94% |
| Beam search + modelo de lenguaje | **test, 217 líneas** | **5,96%** | **20,66%** |

Caveats indicados por el autor: los resultados con beam search y LM usan un modelo de lenguaje de 6-gramas de caracteres construido con texto de entrenamiento de la clase y los tres conjuntos públicos; el texto de clase es privado, por lo que ese LM no se incluye y los resultados con `predict.py` diferirán. El conjunto de test se puntuó durante ejecuciones anteriores de desarrollo, así que no es un test completamente inédito. Todos los resultados proceden de un único dataset de clase. No hay comparación publicada con otros modelos.

## Requisitos de hardware

- VRAM estimada: muy baja. Con 5,5 M de parámetros y 22 MB de pesos, la inferencia a una línea del tamaño previsto (altura 64 px) requiere mucha menos de 1 GB de VRAM.
- GPU recomendadas: no requiere GPU. Funciona en CPU; en GPU, cualquier tarjeta moderna (RTX 4090, A100, H100) es sobrada y el cuello de botella pasará a ser el preprocesado de imagen, no el modelo.
- ¿Cabe en GPU de consumo? Sí, en cualquier GPU de consumo actual y también en entornos sin GPU.
- Opciones de despliegue: Python con PyTorch y `predict.py` (incluye descarga con `huggingface_hub`); el notebook muestra el flujo por lotes en Kaggle. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable al no ser un modelo de lenguaje autoregresivo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia estructural, este modelo se encaja en la categoría de CRNN+CTC de línea (mismo tipo de arquitectura que los OCR de línea clásicos), pero no dispongo de cifras ni especificaciones de alternativas concretas para una comparativa fiable.

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khmer handwriting OCR (este) | ~5,5 M | no aplica (una línea, 64 px) | CER 5,96% / WER 20,66% en test con beam search + LM | MIT | Hugging Face + GitHub |
| Alternativas de OCR de línea en jemer | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados con beam search y modelo de lenguaje (6,65% / 5,96% CER) dependen de un LM de 6-gramas que no se incluye (entrenado con texto de clase privado); con `predict.py` y sin LM los números no serán esos.
- El conjunto de test se evaluó en ejecuciones previas de desarrollo; puede estar parcialmente "visto".
- Todos los resultados proceden de un único dataset de clase; el autor advierte de que se deben esperar más errores con otros escritores, bolígrafos, papeles y calidades de foto.
- Solo reconoce una línea por imagen. No hay detección ni segmentación de líneas/párrafos/páginas.
- Entrada fija a escala de grises con altura 64 px; el rendimiento dependerá del preprocesado y de la resolución del recorte.
- Idioma único: jemer. No hay soporte multilingüe ni para otros alfabetos.
- Modelo entrenado desde cero con ~12,6 mil líneas: riesgo de sobreajuste al dominio del dataset de clase y de sesgo hacia los escritores presentes en las fuentes públicas.
- Licencia MIT para código y pesos; los datasets de terceros conservan sus licencias (MIT y CC BY 4.0) y deben respetarse al redistribuir o entrenar derivados.
- No se publican métricas de latencia, throughput ni consumo, ni resultados de WER sin LM en el modo `predict.py`.
- No hay información de cuantización ni de despliegue en formatos alternativos (GGUF, ONNX, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/Mengeang/khmer-handwriting-ocr
- GitHub del proyecto: https://github.com/EngMengeang/khmer-handwriting-ocr
- Perfil del autor: https://github.com/EngMengeang
- Dataset público 1: https://huggingface.co/datasets/Thareah/khmer-handwriting
- Dataset público 2: https://huggingface.co/datasets/SoyVitou/khmer-handwritten-dataset-4.2k
- Dataset público 3: https://github.com/LaySopanha/Khmer-Handwritten-Dataset
