# cyttic/exp42-crnn-p3ft-pinkasadapt-seed43

## Resumen

`exp42-crnn-p3ft-pinkasadapt-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, especializado en líneas de texto manuscrito del conjunto de datos Pinkas. Lo desarrolla el usuario cyttic y corresponde a la ejecución `crnn_p3ft_s43`, un ajuste fino (finetune) de la semilla 43 sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, entrenado con 564 líneas reales de 18 páginas del corpus Pinkas.

El modelo resuelve la transcripción de líneas manuscritas históricas cuando la linealidad del texto no está garantizada, un caso típico en documentos de archivo. Con aproximadamente 5,33 millones de pesos, es un modelo pequeño centrado en una única tarea de visión (lectura de líneas), no un modelo de lenguaje general. Su relevancia radica en que publica métricas explícitas en páginas de desarrollo (CER 0,1237 y WER 0,4240 con decodificación greedy y contraste estirado) y pesos en safetensors, lo que permite reproducir el experimento, aunque la información disponible sobre su arquitectura interna y su entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con salida CTC de una sola línea: una parte convolucional extrae características de la imagen de la línea y una parte recurrente modela la secuencia antes de la decodificación CTC, que permite alinear directamente la salida de caracteres sin segmentación previa. El número total de pesos (5.329.926) indica una capacidad reducida orientada a la clasificación de glifos manuscritos.

El entrenamiento corresponde a un ajuste fino desde `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` con semilla 43, usando 564 líneas reales de 18 páginas del corpus Pinkas. La evaluación se realiza en 3 páginas de desarrollo (108 líneas) con imágenes sometidas a estirado de contraste y decodificación greedy, obteniendo CER 0,1237 y WER 0,4240. No se describe la composición completa del conjunto de entrenamiento, el número de épocas, los hiperparámetros ni el uso de técnicas de regularización o aumento de datos en la información disponible.

## Capacidades

- Reconocimiento de líneas de texto manuscrito (OCR a nivel de línea) con salida de secuencia de caracteres.
- Alineación directa mediante CTC, lo que facilita la lectura de escritura cursiva sin segmentación manual de glifos.
- Transcripción de documentos históricos del dominio Pinkas, en particular páginas con contraste estirado.
- Salida de predicciones a nivel de línea y de página (el repositorio incluye `dev_predictions.tsv`).
- No hay capacidades de generación de texto libre, razonamiento, código, matemáticas, tool calling, agentes, visión general ni audio indicadas en la información disponible.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas de documentos Pinkas y puede integrarse en un pipeline de OCR por bloques de línea para generar transcripciones indexables, gracias a su entrenamiento especifico en ese corpus.
- Autenticación y control de calidad de transcripciones: al comparar la salida CTC con transcripciones humanas mediante CER/WER se puede priorizar qué líneas requieren revisión manual, usando las métricas de desarrollo como umbral.
- Investigación sobre OCR manuscrito: el checkpoint, con 564 líneas de adaptación y semilla fijada, sirve como punto de partida reproducible para comparar estrategias de ajuste fino o aumentos de datos.
- Evaluación de robustez a contraste: las páginas de desarrollo se procesaron con estirado de contraste, por lo que el modelo es útil para medir o calibrar preprocesados de imagen en corpus de colecciones patrimoniales.
- Extracción de datos para humanidades digitales: transcripción automatizada de líneas para construir índices o bases de datos de búsqueda a partir de corpus de archivo.
- Pruebas de despliegue en entornos con recursos limitados: con ~5,3 millones de parámetros cabe en CPU o en GPU de gama baja, lo que permite ejecutar experimentos locales de OCR sin infraestructura dedicada.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la página de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1237 |
| WER | 0,4240 |
| Lineas de desarrollo | 108 (3 paginas) |
| Lineas de adaptacion | 564 (18 paginas) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar; el modelo no es un modelo de lenguaje y no aplican esas evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, pero con 5,33 millones de parámetros en FP32 el peso ocupa aproximadamente 21 MB, y en FP16 unos 11 MB; el consumo real dependerá de los mapas de características de la parte convolucional.
- GPU recomendadas: cualquier GPU moderna con unos pocos GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPUs de consumo: sí, en cualquier modelo de gama media o baja (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no disponible. No hay indicación de exportación a ONNX, TorchScript, TensorRT ni de soporte en vLLM, llama.cpp, Ollama o TGI; al ser un modelo CRNN con CTC, no aplican los servidores de LLM habituales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3ft-pinkasadapt-seed43` | 5.329.926 | no aplica (OCR) | CER 0,1237 / WER 0,4240 en dev | CC-BY-NC-SA-4.0 | Hub de Hugging Face (0 descargas) |
| `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` | no disponible | no aplica (OCR) | no disponible | no disponible | Hub de Hugging Face (checkpoint base) |
| Otros modelos CRNN/OCR de lineas historicas | no disponible | no aplica (OCR) | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no puede establecerse una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir igual y atribución; cualquier aplicación en producción con ánimo de lucro queda fuera del permiso.
- Dominio muy estrecho: el ajuste se realizó con solo 564 líneas de 18 páginas del corpus Pinkas; la generalización a otras colecciones, escrituras o idiomas no está medida.
- Las métricas de desarrollo se obtuvieron con contraste estirado y decodificación greedy; el comportamiento con otras condiciones de imagen o con beam search no se documenta.
- Riesgo alto de alucinación de caracteres en OCR: el CER de 0,1237 y el WER de 0,4240 implican que aproximadamente 4 de cada 10 palabras de desarrollo contienen al menos un error, por lo que se requiere revisión humana en usos sensibles.
- Sesgos no documentados: no se ofrecen análisis de sesgo por escritor, época o tipo de documento.
- Idiomas y alfabetos soportados no disponibles en los metadatos; el corpus Pinkas es manuscrito histórico y el modelo no debe asumirse compatible con otros alfabetos.
- El repositorio tiene 0 descargas y 0 likes; no hay señales de mantenimiento ni de validación por la comunidad.
- No se documenta la cuantización ni el soporte de frameworks de despliegue, lo que obliga a inspeccionar `model.safetensors` para integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Conjunto de datos Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (referencia citada en la model card; no se proporciona URL directa del registro)
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.
