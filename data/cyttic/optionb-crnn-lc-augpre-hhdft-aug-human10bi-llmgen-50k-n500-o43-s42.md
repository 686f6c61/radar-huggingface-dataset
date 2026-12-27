# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o43-s42

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o43-s42` es un modelo de reconocimiento de texto manuscrito (line reader) basado en una CRNN con CTC, entrenado por el usuario cyttic sobre el corpus HHD y publicado con licencia MIT. El modelo combina 5 bloques convolucionales con una BiLSTM de 3 capas al estilo PyLaia, y cuenta con 5.329.926 parámetros en sus pesos completos.

Se trata de un experimento de curva de aprendizaje ("learning curve") con un conjunto de entrenamiento reducido de 500 líneas procedentes de 31 escritores, derivado del split HHD Option-B (`cyttic/hhd-optionb-split`) bajo la ejecución `lc_wgsaug_n500_o43_s42` con semilla 42. El punto de partida es el checkpoint pretrainado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, y se seleccionó la mejor época (época 85) sobre un 20 % fijo de escritores de desarrollo, sin fase 2.

Su relevancia es acotada pero técnica: sirve como referencia reproducible de cómo rinde un CRNN ligero de reconocimiento de líneas escritas a mano con muy pocos datos etiquetados bajo aumento de datos activado (`pinkas_augment.py`). No es un modelo de propósito general ni un LLM, pese a aparecer en el Hub con formato safetensors y etiqueta `region:us`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN + CTC: 5 bloques convolucionales y BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa líneas de texto manuscrito, no ventana de tokens) |
| Tipos de cuantizacion | No disponibles (solo safetensors en fp32/fp16 según peso) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (repo: model.safetensors, results.json, test_predictions.tsv, train logs) |

## Arquitectura y entrenamiento

La red es un CRNN (Convolutional Recurrent Neural Network) con decodificación CTC. La parte convolucional consta de 5 bloques que extraen mapas de características de la imagen de una línea manuscrita; la parte recurrente es una BiLSTM de 3 capas (estilo PyLaia) que modela la secuencia de características para predecir la salida de caracteres con CTC. Sumando pesos, el modelo tiene 5.329.926 parámetros.

El entrenamiento se realizó sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), con subconjunto de 500 líneas de entrenamiento procedentes de 31 escritores (selección anidada con `SUBSET_SEED 43`, semilla 42). Se partió del checkpoint pretrainado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Se usó aumento de datos durante entrenamiento (`exp42_pinkas/pinkas_augment.py`), y se eligió la mejor época (85) evaluando sobre un 20 % fijo de escritores de desarrollo, sin fase 2. No se menciona RLHF, DPO ni otros métodos de preferencia.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea: convierte una imagen de línea de escritura en una secuencia de caracteres mediante CRNN + CTC.
- Decodificación greedy en inferencia (el test se evaluó con greedy).
- Entrada contrast-stretched: el autor indica que el test se midió sobre entradas con contraste realzado.
- Aumento de datos para entrenamiento (`pinkas_augment.py`), pensado para escenarios con pocos datos.
- No dispone de capacidades de generación de texto libre, razonamiento general, código, matemáticas, tool calling, agentes, visión general, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (no se ha detallado el conjunto de caracteres ni los idiomas del corpus HHD).

## Casos de uso

- Reconocimiento de líneas de manuscrito histórico en digitalización de archivos: el modelo está entrenado específicamente sobre HHD y produce secuencias de caracteres vía CTC, por lo que se aplica directamente a la transcripción de líneas en colecciones manuscritas digitalizadas.
- Línea base de investigación en HTR con pocos datos: al tratarse de una curva de aprendizaje con 500 líneas de 31 escritores, permite comparar el efecto del tamaño de datos y del aumento de datos frente a modelos pretrainados.
- Integración en pipelines de evaluación de HTR: el repo incluye `test_predictions.tsv` y `results.json`, que sirven como réferencia reproducible de CER/WER sobre el test del split Option-B.
- Preprocesado de OCR manuscrito en proyectos de patrimonio documental: al ser un modelo pequeño (5,3 M de parámetros), cabe en CPU para priorizar líneas y derivar candidatos a transcripción antes de revisiones humanas.
- Experimento de ablación de augmentation: el checkpoint permite medir la aportación de `pinkas_augment.py` comparando contra el pretrainado de origen.
- Componente de sistema de búsqueda en fondos manuscritos: las transcripciones CTC generadas pueden indexarse para búsqueda por palabra clave, aun con WER alto.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (test: 955 líneas, decodificación greedy, entrada contrast-stretched):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0977 |
| WER (Word Error Rate) | 0,4081 |
| Mejor epoca | 85 |

No hay tabla comparativa con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: con 5,33 M de parámetros, la inferencia es extremadamente ligera; con fp32 en torno a 21 MB de pesos, más activaciones de la BiLSTM y de los mapas convolucionales (dependiente de la altura de la imagen de línea).
- GPU recomendadas: no hay requisitos de gama alta; apto para cualquier GPU consumer (GTX 10xx, RTX 20xx en adelante) e incluso inferencia en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: carga directa con PyTorch a partir de `model.safetensors` (el repo solo incluye el tensor de pesos); no se menciona integración con vLLM, llama.cpp, Ollama ni TGI (no aplican a un CRNN de visión).
- Latencia y throughput: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o43-s42` | 5,33 M | No aplica (línea de imagen) | 0,0977 / 0,4081 | MIT | Hub (0 descargas, 0 likes) |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (pretrainado de origen) | No disponible | No aplica | No disponible | No disponible | Hub (referenciado en la model card) |
| Otros modelos PyLaia/CRNN-CTC de HTR de 5-10 M | No disponible | No aplica | No disponible | Variable | No disponible |

No se han proporcionado resultados de benchmarks ni alternativas concretas comparables en la información disponible.

## Limitaciones y advertencias

- Modelo de reconocimiento de líneas de escritura manuscrita, no un LLM: no responde a prompts, no razona ni genera texto libre.
- WER del 40,81 % en test: la tasa de error por palabra es alta, y el CER de ~9,8 % implica que la transcripción requiere revisión humana en producción.
- Alto riesgo de sustitución de caracteres/letras: el CTC con entrada contrast-stretched puede degradarse si el contraste del escaneo no coincide con el preprocesado usado en el test.
- Conjunto de entrenamiento muy reducido (500 líneas, 31 escritores): baja generalización a escritores y estilos no vistos; se ha validado con un 20 % fijo de escritores de desarrollo, lo que debe considerarse en la interpretación de resultados.
- Idiomas, alfabeto y niveles de anotación del corpus HHD no están especificados en la información disponible.
- Licencia MIT permite uso comercial y redistribución, pero no hay garantías de exactitud; los datos de entrenamiento (HHD) pueden tener condiciones propias no detalladas aquí.
- El repo pesa 0,0 GB según el Hub y tiene 0 descargas y 0 likes: es un experimento de autor individual, sin mantenimiento ni soporte garantizado.
- No se especifican pasos de preprocesado obligatorios (contrast stretching, segmentación de líneas) más allá de la mención en la model card, que conviene replicar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o43-s42
- Split HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split (referenciado en la model card)
- Checkpoint pretrainado de origen: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (referenciado en la model card)
- Código de aumento de datos `exp42_pinkas/pinkas_augment.py`: no disponible como enlace directo (solo nombre de fichero en la model card)
