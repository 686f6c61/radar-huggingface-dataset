# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s42

## Resumen

El modelo `cyttic/optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s42` es un reconocedor de líneas de texto manuscrito basado en una red neuronal recurrente convolucional (CRNN) con capa de salida CTC, desarrollado por el usuario `cyttic`. Se ha entrenado desde cero sobre el conjunto de datos HHD (Higgs Handwriting Dataset) en su partición "Option-B" (`cyttic/hhd-optionb-split`), dentro de un experimento de curva de aprendizaje con 1000 líneas de entrenamiento procedentes de 74 escritores y un schedule fijo de 70 épocas.

El modelo resuelve la tarea de lectura automática de líneas manuscritas (line-level handwritten text recognition), convirtiendo una imagen de una línea de escritura en su transcripción textual. Su relevancia radica en que documenta el rendimiento de una arquitectura CRNN clásica estilo PyLaia en un régimen de datos deliberadamente reducido, lo que permite evaluar la eficiencia de datos y el efecto de la aumentación en la transcripción de escritura histórica o manuscrita.

Con 5.329.926 parámetros, el modelo es lo suficientemente compacto para inferencia en CPU o GPUs de gama media, y se distribuye en formato `safetensors` bajo licencia MIT. No se han publicado detalles de arquitectura más allá de la descripción de la model card, ni benchmarks adicionales fuera del conjunto de test propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con salida CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (transcribe escritura manuscrita del corpus HHD) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica compuesta por 5 bloques convolucionales seguidos de una BiLSTM de 3 capas y una capa de salida CTC, en el estilo de PyLaia. Esta combinación extrae características espaciales de la imagen de la línea manuscrita y modela dependencias secuenciales del texto antes de decodificar mediante CTC.

El entrenamiento se realizó desde cero sobre la partición HHD Option-B, usando 1000 líneas de entrenamiento de 74 escritores seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42). Se aplicó un schedule fijo de 70 épocas y aumentación de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). Los escritores de desarrollo no se emplearon en el entrenamiento. No se documenta uso de RLHF, DPO ni otras técnicas de alineación, ni el número total de tokens o composición detallada del dataset más allá de las 1000 líneas citadas.

## Capacidades

- Reconocimiento de líneas de texto manuscrito (HWR) a nivel de línea mediante decodificación greedy CTC.
- Transcripción de imágenes de escritura con contraste ajustado (contrast-stretched input) en el conjunto de test.
- Entrenamiento incremental documentado mediante curva de aprendizaje (subconjuntos de escritores y líneas).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo transcribe líneas de escritura a texto, útil para proyectos de preservación documental donde se dispone de pocas líneas anotadas (1000 líneas en este experimento).
- Evaluación de eficiencia de datos en HWR: sirve como referencia para medir cuánto rendimiento se obtiene con un presupuesto reducido de anotaciones (CER 0.1058, WER 0.4306 en test).
- Baseline para comparar arquitecturas CRNN frente a modelos transformer en transcripción manuscrita.
- Prototipado de pipelines de OCR manuscrito en entornos con recursos limitados, dado su tamaño de 5,3 M de parámetros.
- Investigación sobre aumentación de datos: el modelo documenta el efecto de la aumentación (`pinkas_augment.py`) en un régimen de datos pequeño.
- Integración en sistemas de indexación de documentos manuscritos donde se requiere un modelo ligero y de licencia permisiva (MIT) para uso comercial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste ajustado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1058 |
| WER (Word Error Rate) | 0.4306 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 M de parámetros en safetensors, el peso en fp32 ronda los 21 MB, por lo que la inferencia es viable en CPU y en GPUs consumer.
- GPU recomendadas: no documentadas; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: no documentadas; al ser un CRNN con pesos safetensors, requeriría un runtime compatible con PyTorch/PyLaia; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s42 | 5.329.926 | no aplica | CER 0.1058, WER 0.4306 (test HHD) | MIT | Hugging Face |
| Otros modelos CRNN/PyLaia para HWR | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 1000 líneas de 74 escritores: la generalización a otros escritores o dominios no está garantizada y el WER (0.4306) es elevado.
- El modelo está especializado en el corpus HHD Option-B; no se documenta soporte multilingüe ni de otros alfabetos.
- Riesgo de errores de transcripción (alucinación a nivel de caracteres/palabras) inherente a la decodificación CTC, reflejado en el CER y WER publicados.
- No se documentan sesgos específicos, pero el sesgo de escritores del corpus HHD puede afectar al rendimiento en poblaciones no representadas.
- Licencia MIT: permite uso comercial, pero no se ofrecen garantías de precisión para producción.
- No se documentan opciones de cuantización ni runtimes de despliegue, lo que puede requerir trabajo de integración adicional.
- El repositorio tiene 0 descargas y 0 likes, y tamaño 0.0 GB en los metadatos, lo que sugiere un artefacto experimental de investigación más que un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s42
- Dataset de partición: `cyttic/hhd-optionb-split` (referenciado en la model card; URL no proporcionada directamente en la búsqueda)
- Script de aumentación: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; URL no proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
