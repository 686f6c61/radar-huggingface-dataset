# cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s43

## Resumen

`cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s43` es un modelo de reconocimiento optico de caracteres (OCR) de linea basado en una red convolucional recurrente (CRNN) con capa de salida CTC, al estilo de PyLaia. Lo desarrolla el usuario `cyttic` y esta orientado a la lectura de lineas de texto manuscrito del conjunto de datos HHD, particion Option-B (`cyttic/hhd-optionb-split`).

El modelo tiene 5.329.926 parametros y sigue el esquema de 5 bloques convolucionales seguidos de una BiLSTM de 3 capas. Se ha entrenado en dos fases sobre una inicializacion previa (`cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`), con aumento de datos en tiempo de entrenamiento, alcanzando un CER de 0,0650 y un WER de 0,2794 sobre el conjunto de test de 955 lineas con decodificacion greedy.

Es relevante en entornos de investigacion sobre OCR historico y lectura de manuscritos, ya que publica artefactos completos (pesos, predicciones de test y resultados) que permiten reproducir y comparar experimentos, aunque su licencia no permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con salida CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo OCR de linea, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN clasica para OCR de lineas: cinco bloques convolucionales que extraen caracteristicas de la imagen de entrada y una capa de BiLSTM de tres capas que modela la secuencia de rasgos; la salida se decodifica con una cabeza CTC (sin mapa completo de alineamiento caracter a caracter). El entrenamiento se realizo en dos fases: la fase 1 uso el 80 % de los escritores de train con evaluacion sobre el 20 % restante (mejor epoca: 82), y la fase 2 entreno durante 82 epocas sobre las 4821 lineas completas de train. El punto de partida fue el modelo preentrenado `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, y se activo aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). No hay datos de RLHF ni de DPO: es un modelo supervisado de clasificacion de secuencias.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR de linea), mediante decodificacion greedy.
- Generacion de transcripciones con decodificacion CTC (secuencia de etiquetas de caracteres).
- Evaluacion cuantitativa mediante CER y WER sobre corpus de prueba.
- Entrada de imagen con contraste estirado durante la evaluacion de test.
- No dispone de soporte de tool calling, agentes, vision general, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- No es un modelo de lenguaje: no soporta generacion de texto ni conversacion.

## Casos de uso

- Digitalizacion de manuscritos historicos: aplicar la CRNN sobre lineas recortadas de documentos del corpus HHD para obtener transcripciones con CER de 0,0650 sobre el conjunto de test.
- Linea base de investigacion en OCR: servir como referencia reproducible (pesos, logs y `test_predictions.tsv` incluidos) para comparar variantes de arquitectura, aumento de datos o inicializaciones.
- Reconocimiento de escritura en proyectos academicos: integrar el modelo en pipelines de lectura de documentos con licencia no comercial para analisis de corpus.
- Extraccion de texto en archivos de imagen preprocesados: encadenar estirado de contraste y segmentacion de lineas antes de la inferencia para maximizar la precision medida (CER 0,0650).
- Validacion de tecnicas de pretraining y cambio de dominio: reutilizar el checkpoint preentrenado `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` como punto de partida con aumento de datos activado.
- Evaluacion de decodificacion CTC: analizar el efecto de decodificadores (greedy frente a alternativas) sobre el WER de 0,2794 reportado.

## Benchmarks y rendimiento

| Conjunto | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|
| Test (HHD Option-B) | 955 | greedy, entrada con contraste estirado | 0,0650 | 0,2794 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 M de parametros en precision completa (FP32) el peso ronda los 21 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no documentadas; por tamano, cualquier GPU RTX o incluso CPU es suficiente.
- Cabe en GPU consumer: si, por tamano de parametros, aunque no se indica requisito exacto de VRAM.
- Opciones de despliegue: no documentadas (pesos en safetensors; compatible con cargas directas en PyTorch).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s43` | 5.329.926 | no disponible | CER 0,0650 / WER 0,2794 (955 lineas) | cc-by-nc-sa-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas CRNN/PyLaia externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obliga a compartir derivados con licencia equivalente.
- Modelo especializado en lineas manuscritas del corpus HHD (Option-B); su comportamiento fuera de esa distribucion no esta documentado.
- Inferencia con decodificacion greedy: el WER (0,2794) es notablemente superior al CER (0,0650), lo que indica errores a nivel de palabra que deben considerarse en produccion.
- Entrada sensible al preprocesado: los resultados de test corresponden a entrada con contraste estirado; otros formatos pueden degradar la precision.
- No hay informacion sobre sesgos, idiomas soportados ni robustez ante dominios distintos.
- Es un modelo de OCR de linea, no un modelo de lenguaje: no soporta razonamiento, tool calling ni conversacion.
- Solo 0 descargas y 0 likes a fecha de la informacion: baja validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s43
- Conjunto de datos de particion: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
