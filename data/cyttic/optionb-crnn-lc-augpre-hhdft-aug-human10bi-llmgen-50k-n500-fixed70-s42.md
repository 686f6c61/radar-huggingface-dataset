# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-fixed70-s42

## Resumen

`cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-fixed70-s42` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC al estilo de PyLaia, compuesta por 5 bloques convolucionales y una BiLSTM de 3 capas, con 5.329.926 parámetros de pesos.

El modelo forma parte de un experimento de curva de aprendizaje (*learning curve*) sobre el conjunto de datos HHD (`cyttic/hhd-optionb-split`), entrenado únicamente con 500 líneas de texto procedentes de 29 escritores, y parte del punto de control preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Su relevancia radica en documentar el rendimiento de un lector de líneas manuscritas en un escenario de datos muy limitados, con un CER de 0,1020 y un WER de 0,4242 sobre 955 líneas de test.

No es un modelo de propósito general ni un LLM: es un extractor especializado de transcripciones de líneas manuscritas, orientado a investigación en HTR y a la evaluación de estrategias de aumento de datos y preentrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre imágenes de línea manuscrita, no sobre texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema clásico de PyLaia para HTR de línea: una pila de 5 bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguida de una red recurrente bidireccional formada por 3 capas de BiLSTM y una capa de salida con decodificación CTC. El modelo se ejecuta como lector de líneas (*line reader*), es decir, recibe una imagen recortada de una sola línea de escritura y devuelve la secuencia de caracteres transcrita de forma codiciosa (*greedy decoding*).

El entrenamiento se realizó sobre la partición `cyttic/hhd-optionb-split`, en la ejecución `lc_wgsaug_n500_fixed70_s42` con semilla 42, partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La curva de aprendizaje emplea 500 líneas de entrenamiento pertenecientes a 29 escritores, seleccionados mediante subconjuntos anidados de escritores con `SUBSET_SEED 42`. El esquema de entrenamiento fue fijo de 70 épocas y se tomó el modelo final; los escritores de desarrollo no se usaron. Se aplicó aumento de datos durante el entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, y la entrada de test se procesó con estirado de contraste (*contrast-stretched input*).

## Capacidades

- Reconocimiento de escritura manuscrita a nivel de línea (transcripción imagen texto).
- Decodificación CTC con salida de secuencia de caracteres en modo codicioso (*greedy*).
- Robustez a variaciones de estilo derivada del aumento de datos en tiempo de entrenamiento.
- Solicitud de entrada específica: imágenes de línea manuscrita preprocesadas con estirado de contraste.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo transcribe líneas de documentos codificados con un formato similar a HHD, lo que permite vectorizar colecciones sin transcripción manual.
- Evaluación de métodos de entrenamiento con pocos datos: con 500 líneas y 29 escritores, sirve como referencia reproducible (semilla 42, esquema fijo de 70 épocas) para comparar estrategias de aumento y preentrenamiento.
- Investigación en reconocimiento de escritura manuscrita (HTR): constituye un punto de control de bajo coste computacional para integraciones en pipelines PyLaia o CTC.
- Prototipado de lectores de formularios manuscritos: al procesar líneas individuales, se encadena con un detector de líneas para transcribir campos de formularios escaneados.
- Extracción de texto en proyectos de bajo presupuesto: sus 5,3 millones de parámetros permiten inferencia en CPU o GPU de gama baja, adecuado para entornos sin recursos de centro de datos.
- Generación de conjuntos etiquetados sintéticos: puede actuar de transcriber base para validar o filtrar predicciones en corpus en los que se necesita una línea base antes de aplicar modelos mayores.
- Reproducibilidad y auditoría de experimentos: los artefactos `results.json`, `test_predictions.tsv` y los registros de entrenamiento facilitan trazar el origen de las cifras de CER y WER.

## Benchmarks y rendimiento

Resultados proporcionados por el autor sobre el test de 955 líneas, decodificación codiciosa y entrada con estirado de contraste:

| Conjunto | Líneas | Decodificación | CER | WER |
|---|---|---|---|---|
| Test | 955 | Greedy | 0,1020 | 0,4242 |

No se han publicado resultados de benchmarks comparativos (por ejemplo, MMLU, HumanEval, GSM8K) en la información disponible; dichos benchmarks no son aplicables a una tarea de HTR. No se han publicado cifras de comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros, el peso del modelo en `safetensors` ocupa del orden de decenas de megabytes, por lo que la inferencia en FP32 requiere muy poca memoria, ampliable según el tamaño del lote y las imágenes.
- GPU recomendadas: no se especifican; por tamaño y arquitectura CRNN recurrente, cualquier GPU consumer reciente es suficiente y también es viable en CPU.
- Cabe en GPU consumer: sí, cabe en cualquier GPU consumer con capacidad razonable de memoria (no se cita un umbral concreto).
- Opciones de despliegue: el formato safetensors es compatible con cargadores de PyTorch/PyLaia; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no aplicables a una CRNN de reconocimiento de línea).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros modelos comparables ni cifras de referencia de HTR con las que contrastar.

## Limitaciones y advertencias

- El modelo se entrenó solo con 500 líneas de 29 escritores, por lo que la generalización a escritores o dominios distintos de HHD es incierta.
- El WER de 0,4242 frente a un CER de 0,1020 indica errores a nivel de palabra significativos aunque la tasa de caracteres sea inferior al 11 %.
- El preprocesado de entrada (estirado de contraste) forma parte del procedimiento de test; alterar ese preprocesado puede degradar el rendimiento.
- No se especifican los idiomas ni el alfabeto soportados: no disponible.
- La licencia MIT permite uso comercial, pero el repositorio no documenta restricciones sobre los datos HHD subyacentes; se recomienda revisar los términos del conjunto de datos original.
- No es un modelo conversacional ni de texto general: la entrada debe ser una imagen de línea manuscrita, y la salida es una transcripción de caracteres.
- Riesgo de alucinación: en HTR los modos de fallo se manifiestan como sustituciones, inserciones y deletes en la transcripción, no como afirmaciones inventadas; no obstante, la decodificación CTC codiciosa sin modelo de lenguaje agrava los errores en palabras poco frecuentes.
- No se han publicado sesgos específicos ni evaluaciones por subgrupos (escritor, género, tipografía), por lo que no disponible.
- El tamaño del repositorio figura como 0,0 GB y no hay descargas ni likes registrados; no se dispone de validación externa del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-fixed70-s42
- Modelo preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Partición de datos HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Ficheros mencionados en la model card (dentro del repo): `model.safetensors`, `results.json`, `test_predictions.tsv` y registros de entrenamiento (`exp42_pinkas/pinkas_augment.py` como script de aumento no disponible mediante enlace).
