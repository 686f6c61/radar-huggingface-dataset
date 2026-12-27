# cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s43

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s43` es un modelo de reconocimiento automático de escritura manuscrita (HTR, *handwritten text recognition*) entrenado desde cero por el autor `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, de arquitectura al estilo PyLaia (5 bloques convolucionales seguidos de una BiLSTM de 3 capas), orientada a la lectura de líneas de texto manuscrito.

El modelo forma parte de un experimento de curva de aprendizaje ("learning curve") sobre el particionado `cyttic/hhd-optionb-split`: se entrenó con solo 100 líneas de entrenamiento procedentes de 7 escritores (subconjuntos anidados de escritores con `SUBSET_SEED 44`), sin fase 2, y se evaluó sobre los escritores de desarrollo fijos (20 %) con una época óptima en la 45. Los resultados publicados en la model card son CER 0,2386 y WER 0,7731 sobre un conjunto de test de 955 líneas en decodificación greedy con entrada con estiramiento de contraste.

Es relevante ahora porque documenta un punto extremo de la curva de aprendizaje (100 líneas) en reconocimiento de escritura manuscrita con aumento de datos activado, lo que permite medir empíricamente la degradación (o el mínimo utilizable) de un CRNN CTC con datos muy limitados. Con 5.329.926 parámetros, es un modelo pequeño, entrenable e inferible en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo secuencia-a-secuencia por línea, sin ventana de contexto tipo LLM) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones no declaradas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un CRNN CTC de tipo PyLaia: una pila de 5 bloques convolucionales que extrae características de la imagen de la línea manuscrita, seguida de una BiLSTM de 3 capas que modela la secuencia temporal y una cabeza de clasificación con pérdida CTC, decodificada de forma greedy. El entrenamiento se realizó desde cero (*from scratch*) sobre el split `cyttic/hhd-optionb-split`, con la configuración `lc_hhdonly_n100_o44_s43`, semilla 43.

El conjunto de entrenamiento se limitó deliberadamente a 100 líneas de 7 escritores, con subconjuntos anidados de escritores controlados por `SUBSET_SEED 44` (un experimento de curva de aprendizaje). Se activó aumento de datos durante el entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. La mejor época sobre los escritores de desarrollo (20 % fijo) fue la 45, sin fase 2. No se indica en la model card el número de tokens de entrenamiento ni el uso de RLHF/DPO (no aplica a un modelo de reconocimiento de texto).

## Capacidades

- Reconocimiento de escritura manuscrita a nivel de línea (HTR), con decodificación CTC greedy.
- Producción de transcripciones a partir de imágenes de líneas de texto.
- Evaluación con métricas estándar de HTR: CER (carácter) y WER (palabra).
- Aumento de datos integrado en el proceso de entrenamiento (vía script `exp42_pinkas/pinkas_augment.py`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la entrada es imagen de escritura.

## Casos de uso

- Digitalización de archivos históricos manuscritos: el CRNN transcribe líneas de texto a nivel de carácter mediante CTC, lo que permite construir pipelines de OCR de documentos escaneados cuando el modelo se haya reentrenado con datos suficientes para el alfabeto del corpus.
- Transcripción de formularios y anotaciones manuscritas en entornos de back-office: con 5,3 M de parámetros, el modelo cabe en CPU/GPU modestas y puede procesar lotes de imágenes de líneas en servidores sin GPU de gama alta.
- Investigación en reconocimiento de escritura con pocos datos: los resultados del experimento (CER 0,2386 con solo 100 líneas) sirven de línea base para medir el efecto del número de escritores y líneas en la curva de aprendizaje.
- Validación de pipelines de aumento de datos: el experimento `lc_hhdonly_n100_o44_s43` permite comparar configuraciones de aumento (pinkas) frente a baselines sin aumento en las mismas particiones.
- Detección de particionados y splits de escritores: sirve para verificar protocolos de particionado por escritor (evitando fuga de escritores entre train y dev) en benchmarks propios.
- Componente embebido en sistemas de lectura de notas manuscritas de pequeño tamaño: al ser un modelo de 5,3 M de parámetros con licencia MIT, puede integrarse en aplicaciones sin restricciones de licencia comercial, siempre que la precisión (WER 0,7731 en este punto de la curva) sea aceptable tras reentrenar con más datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de test de 955 líneas, decodificación greedy, entrada con estiramiento de contraste):

| Métrica | Valor |
|---|---|
| CER | 0,2386 |
| WER | 0,7731 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 5,3 M de parámetros, el modelo pesa decenas de MB en fp32, por lo que la inferencia del modelo en sí ocupa muy poco espacio en memoria (el cuello de botella estará en el tamaño de las imágenes y el batching).
- GPU recomendadas: no disponible; al ser un modelo pequeño, cabe en GPU de consumo (RTX 3090/4090, e incluso GPUs de gama media) y probablemente en CPU para cargas por lotes pequeñas.
- Cabe en consumer GPU: sí, por el tamaño de parámetros (5,3 M).
- Opciones de despliegue: no disponible (el repo solo contiene `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento; no se indica integración con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un CRNN).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado datos comparativos con modelos de la misma categoría en la información disponible. Como referencia estructural, cualquier CRNN CTC estilo PyLaia (por ejemplo, los modelos de línea habituales de la familia PyLaia) compartiría la misma arquitectura (bloques convolucionales + BiLSTM + CTC), pero no se dispone de sus cifras en la información proporcionada.

| Modelo | Parámetros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s43 | 5.329.926 | no disponible | CER 0,2386 / WER 0,7731 (test 955 líneas) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precisión limitada: WER 0,7731 y CER 0,2386 sobre el test de 955 líneas; el modelo se entrenó con solo 100 líneas de 7 escritores, por lo que no es apto para producción sin reentrenar con más datos.
- Posible sobreajuste al dominio: el resultado corresponde a la curva de aprendizaje con `SUBSET_SEED 44` y escritores de desarrollo fijos (20 %), por lo que la generalización a otros escritores o corpus no está garantizada.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el decodificador CTC greedy puede producir inserciones y sustituciones de caracteres; la métrica CER cuantifica ese error.
- Limitaciones de contexto o idioma: no disponible; no se declaran idiomas soportados ni tamaño de vocabulario de caracteres.
- Restricciones de licencia: licencia MIT, sin restricciones comerciales conocidas.
- Caveats para producción: el repo pesa 0,0 GB y no declara pipeline; hay que aportar el propio código de inferencia (preprocesado de imagen con estiramiento de contraste, decodificación CTC y mapeo de caracteres del corpus HHD).

## Enlaces

- [Hugging Face: cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s43](https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s43)
- [Particionado de datos: cyttic/hhd-optionb-split](https://huggingface.co/datasets/cyttic/hhd-optionb-split) (referenciado en la model card)
- Script de aumento de datos citado en la model card: `exp42_pinkas/pinkas_augment.py` (no se ha encontrado enlace público en la información disponible)
