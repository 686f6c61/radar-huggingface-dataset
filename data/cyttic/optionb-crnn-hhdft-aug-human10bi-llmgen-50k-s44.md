# cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s44

## Resumen

`optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s44` es un modelo de reconocimiento óptico de caracteres (OCR) de línea manuscrita basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector de líneas de texto entrenado específicamente sobre el subconjunto "HHD Option-B" del autor, con aproximadamente 5,33 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros aptos para despliegue en entornos con recursos limitados.

El modelo se entrenó en dos fases: una primera fase con el 80 % de los autores del conjunto de entrenamiento (mejor época 74 evaluada sobre el 20 % restante) y una segunda fase de 74 épocas sobre las 4.821 líneas de entrenamiento completas. Emplea aumento de datos en tiempo de entrenamiento (`pinkas_augment.py`) y parte de un modelo preentrenado del propio autor (`cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`). Sobre el conjunto de test (955 líneas, decodificación greedy con contraste estirado) alcanza un CER de 0,0671 y un WER de 0,2913.

Su relevancia radica en que demuestra una receta reproducible de entrenamiento y evaluación para OCR manuscrito histórico con recursos computacionales modestos, publicando predicciones de test y registros de entrenamiento junto con los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de OCR por línea, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no especificado en la model card) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (junto con `results.json`, `test_predictions.tsv` y registros de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica en el estilo de PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea de texto, seguidos de una pila de tres capas de BiLSTM que modela el contexto secuencial y una capa de salida con decodificación CTC. Es un diseño sin mecanismos de atención ni transformer, pensado para OCR línea a línea de documentos manuscritos.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split` en dos fases: fase 1 con el 80 % de los autores de entrenamiento y evaluación sobre el 20 % restante, alcanzando su mejor época en la época 74; fase 2 durante 74 épocas adicionales sobre las 4.821 líneas de entrenamiento al completo. Partió del modelo preentrenado `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`. Se aplicó aumento de datos durante el entrenamiento mediante el script del repositorio `exp42_pinkas/pinkas_augment.py`, y en inferencia se emplea un preprocesado de contraste estirado con decodificación greedy. No hay información disponible sobre el número de tokens, la composición detallada del dataset ni sobre etapas de RLHF o DPO, que no aplican en este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea mediante OCR (salida a nivel de carácter y palabra).
- Decodificación CTC greedy sobre la secuencia de caracteres reconocida.
- Preprocesado específico de contraste estirado incluido en la evaluación.
- Aumento de datos reproducible para reentrenamiento (script `pinkas_augment.py`).
- No incluye tool calling, function calling ni soporte de agentes.
- No es un modelo generativo de texto ni de conversación: no dispone de modo de razonamiento (etiquetas think), visión general ni audio.
- Capacidades multilingües no documentadas en la información disponible.

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo transcribe líneas de texto escrito a mano y sus métricas de error (CER 0,0671, WER 0,2913) permiten estimar la calidad de transcripción antes de integrarlo en un pipeline de archivo digital.
- Procesos de indexación y búsqueda en fondos documentales: al producir transcripciones línea a línea, puede alimentar motores de búsqueda textual o sistemas de gestión documental en archivos y bibliotecas.
- Extracción de campos en formularios históricos o censos: segmentando las líneas de una página, el modelo puede reconocer cada campo escrito a mano antes de aplicar extracción posterior.
- Prototipado de OCR especializado en un dominio concreto: al ser un modelo de 5,33 millones de parámetros, es adecuado para experimentación rápida y reentrenamiento con un dataset propio y recursos modestos.
- Evaluación reproducible de recetas de OCR: el repositorio incluye predicciones de test y registros de entrenamiento, por lo que sirve para comparar configuraciones de arquitectura (CRNN frente a transformer) y estrategias de aumento de datos.
- Investigación en OCR manuscrito con restricciones de licencia no comercial: para proyectos académicos y de investigación, la licencia CC BY-NC-SA permite usar y adaptar el modelo siempre que no haya uso comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0671 | Test HHD Option-B (955 líneas, greedy, contraste estirado) |
| WER | 0,2913 | Test HHD Option-B (955 líneas, greedy, contraste estirado) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de OCR) ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,33 millones de parámetros en safetensors el modelo pesa decenas de megabytes, por lo que cabe con holgura en GPUs de consumo (por ejemplo, RTX 3060 o superiores).
- GPU recomendadas: no hay datos concretos; por tamaño, puede ejecutarse en GPU de consumo o incluso en CPU para procesamiento por lotes.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo CRNN CTC específico de OCR, normalmente se sirve mediante el propio código de entrenamiento (estilo PyLaia) o como servicio de inferencia propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s44 | 5,33 M | No aplica | CER 0,0671 / WER 0,2913 | CC BY-NC-SA 4.0 | Hugging Face (0 descargas, 0 likes) |
| cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k | No disponible | No aplica | No disponible | No disponible | Hugging Face (referenciado como preentrenamiento) |
| Modelos CRNN/PyLaia generales de OCR manuscrito | No disponible | No aplica | No disponible en esta información | No disponible | No disponible |

No se dispone de datos comparables de benchmarks de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual any derivado; no es apta para productos o servicios comerciales sin permiso del autor.
- Riesgo de alucinación y errores de reconocimiento: con un CER de 0,0671 y un WER de 0,2913, aproximadamente uno de cada quince caracteres y casi tres de cada diez palabras pueden ser incorrectos en el conjunto de test; la salida debe revisarse en aplicaciones sensibles.
- Dominio restringido: entrenado sobre un único split (HHD Option-B) con 4.821 líneas; no hay evidencia de generalización a otras escrituras, caligrafías, idiomas o condiciones de escaneo.
- Idiomas no documentados: la model card no especifica el idioma o idiomas de los documentos; no debe asumirse soporte multilingüe.
- Estado de publicación incipiente: 0 descargas y 0 likes en el Hub, sin pipeline declarado; no hay evidencia externa de validación independiente.
- Repositorio vacío o mínimo: el tamaño del repo figura como 0,0 GB; conviene verificar la disponibilidad efectiva de los archivos (`model.safetensors`, `results.json`, `test_predictions.tsv`) antes de integrarlo.
- Sin documentación de cuantización ni de requisitos de hardware: no se ofrece guía para despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s44
- Split de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado referenciado: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Licencia: https://creativecommons.org/licenses/by-nc-sa/4.0/
