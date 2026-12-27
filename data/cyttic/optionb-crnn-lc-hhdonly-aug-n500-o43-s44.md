# cyttic/optionb-crnn-lc-hhdonly-aug-n500-o43-s44

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n500-o43-s44` es un modelo de reconocimiento óptico de caracteres de línea manuscrita (line-level handwritten text recognition) desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, construida al estilo PyLaia, formada por cinco bloques convolucionales seguidos de una BiLSTM de tres capas. Es un modelo de segmento de línea, por lo que transcribe una imagen de línea completa a texto, no palabras aisladas.

El modelo se ha entrenado desde cero sobre una fracción de la partición HHD Option-B (`cyttic/hhd-optionb-split`), concretamente con 500 líneas de entrenamiento procedentes de 31 escritores, como parte de una curva de aprendizaje (learning curve) del run `lc_hhdonly_n500_o43_s44` con semilla 44. No es un modelo generalista de OCR, sino un artefacto experimental de investigación centrado en medir el impacto del número de escritores y líneas de entrenamiento en un corpus concreto, con aumento de datos activado en tiempo de entrenamiento.

Es relevante por su carácter reproducible y de bajo coste: pesa unos 5,3 millones de parámetros en `safetensors`, encaja en GPU de consumo y permite experimentar con pipelines CRNN + CTC sin depender de modelos de visión-lenguaje. La licencia MIT facilita su reutilización, si bien sus métricas (CER 0,1270 y WER 0,4989) reflejan la limitación de datos de entrenamiento y no deben extrapolarse fuera del dominio evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de línea; el contexto implicito es la longitud de la línea transcrita) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red sigue el esquema clásico de reconcimiento de texto manuscrito a nivel de línea: cinco bloques convolucionales que extraen un mapa de características a lo largo del eje horizontal de la imagen, seguidos de una BiLSTM de tres capas que modela dependencias secuenciales, y una cabeza lineal con función de pérdida CTC para alinear la secuencia predicha con la transcripción sin segmentación explícita a nivel de carácter. El pipeline es de tipología PyLaia, un marco ampliamente usado en HTR para lenguas manuscritas.

El entrenamiento se realizó desde cero ("from scratch") con 500 líneas de tren procedentes de 31 escritores (subconjuntos anidados de escritores, `SUBSET_SEED 43`), sobre la partición `cyttic/hhd-optionb-split`, correspondiente al split HHD Option-B. Se aplicó aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). El mejor checkpoint se obtuvo en la época 58 evaluando sobre los escritores fijos del 20 % de dev, sin fase 2. La evaluación en test (955 líneas, decodificación greedy y entrada con contraste estirado) arroja CER 0,1270 y WER 0,4989. No se documenta RLHF ni ajuste por preferencias, algo esperable en un modelo OCR discriminatorio.

## Capacidades

- Transcripción de texto manuscrito a nivel de línea (HTR) a partir de imagen, mediante decodificación CTC.
- Modelado secuencial de contexto dentro de la línea mediante la BiLSTM de tres capas, útil para desambiguar caracteres con trazo similar.
- Robustez parcial a variabilidad de escritura merced al aumento de datos aplicado en entrenamiento.
- Entrenado sobre un conjunto restringido de 31 escritores; no se declara cobertura multilingüe ni multiescritura amplia.
- Capacidad de decodificación greedy; no se documenta decodificación con modelo de lenguaje ni búsqueda por haz.
- No soporta tool calling, function calling, ni comportamiento de agentes: es un modelo puramente perceptivo de OCR.
- No dispone de modo de razonamiento, visión general ni audio; su entrada es una imagen de línea y su salida una cadena de texto.

## Casos de uso

- Evaluación científica de curvas de aprendizaje en HTR: el modelo permite analizar cómo evoluciona el CER con 500 líneas y 31 escritores frente a configuraciones con más datos, gracias a las particiones anidadas y a las métricas registradas en `results.json`.
- Investigación en aumento de datos para OCR manuscrito: se puede comparar la variante `aug` frente a experimentos sin aumento (referencia `pinkas_augment.py`) midiendo el impacto en CER y WER sobre las mismas 955 líneas de test.
- Línea base para nuevos modelos en el corpus HHD Option-B: al ser un modelo reproducible de 5,3 M de parámetros, sirve como referencia mínima para validar arquitecturas más complejas o modelos fundacionales de HTR.
- Despliegue didáctico y pruebas de concepto en archivística o digitalización: permite montar un pipeline CRNN + CTC en una GPU de consumo para transcribir apuntes, cartas o formularios de un dominio de escritura similar, siempre con validación humana por su WER elevado.
- Segmentación y transcripción de manuscritos para proyectos de humanidades digitales: en conjuntos de una o dos páginas por procedencia (similar al dominio de entrenamiento) permite obtener transcripciones preliminares sobre las que aplicar corrección posterior.
- Generación de transcripciones preliminares en pipelines de indexación: al serializar la salida en `test_predictions.tsv` y con un coste computacional mínimo, puede integrarse en procesos batch de indexación de manuscritos, marcando las líneas de baja confianza para revisión manual.

## Benchmarks y rendimiento

Únicamente se dispone de las métricas del propio autor sobre su conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1270 |
| WER (Word Error Rate) | 0,4989 |
| Conjunto de evaluacion | 955 lineas (split HHD Option-B test) |
| Entrenamiento | 500 lineas, 31 escritores, 500 lineas (semilla 44), best epoch 58 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no ser aplicables a un modelo OCR de este tipo ni haberse documentado.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB para pesos en precisión nativa (5,3 M de parámetros en FP32 equivalen a ~21 MB; el grueso del consumo vendrá de las activaciones de los mapas de características convolucionales y de la BiLSTM según la longitud de la línea). Estimación aproximada, no consta una cifra oficial en la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o, en servidor, T4 y L4 son más que suficientes.
- Cabe en GPU de consumo sinproblemas; también puede ejecutarse en CPU para volúmenes moderados de líneas.
- Opciones de despliegue: al estar en `safetensors`, se puede cargar con PyTorch; no se documentan exportaciones a ONNX, GGUF, vLLM, TGI, Ollama ni llama.cpp (estas herramientas están orientadas a modelos de lenguaje y no aplican directamente a una CRNN).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos CRNN sobre el mismo conjunto de test en la información proporcionada. Comparativa a nivel de categoría, marcando los datos no disponibles:

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento en HHD | Licencia |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-hhdonly-aug-n500-o43-s44` | CRNN + CTC (BiLSTM x3) | 5,33 M | linea de imagen | CER 0,1270 / WER 0,4989 | MIT |
| Modelos PyLaia genericos de HTR | CRNN + CTC (BiLSTM) | no disponible | linea de imagen | no disponible | no disponible |
| Modelos fundacionales tipo TrOCR (encoder-decoder transformer) | Vision-encoder + decoder | no disponible | linea de imagen | no disponible | no disponible |
| Modelos de VLM tipo Qwen-VL / Pixtral aplicados a OCR | Vision-language | cientos de millones a miles de millones | imagen completa | no disponible | no disponible |

Nota: la columna de rendimiento en HHD no está publicada para los modelos de referencia, por lo que la comparativa debe considerarse a título cualitativo salvo el dato de este modelo.

## Limitaciones y advertencias

- Sesgos de dominio: el modelo está entrenado con solo 31 escritores y 500 líneas; su rendimiento fuera de ese dominio es imprevisible y probablemente muy inferior al reportado.
- Elevado WER (0,4989) en test: incluso con CER 0,1270, cerca de la mitad de las palabras se transcriben mal; no es apto para producción sin revisión humana o corrección posterior con un modelo de lenguaje.
- Riesgo de alucinación en el sentido de transcripciones plausibles pero incorrectas: un CTC mal calibrado puede generar caracteres confundibles (0/O, 1/l, etc.) sin advertir de la baja confianza.
- Idiomas soportados no declarados: no se documenta que cubra castellano ni frente a otras lenguas; el corpus procede del split HHD Option-B y la naturaleza del alfabeto no está especificada en la información disponible.
- Entrada particular: requiere imagen de línea con contraste estirado (según la model card); omitir este preprocesado degrada la inferencia.
- Licencia MIT: permite uso comercial y redistribución, manteniendo el aviso de copyright; no obstante, la calidad del modelo no está garantizada.
- No ofrece decodificación con modelo de lenguaje ni búsqueda por haz: cualquier mejora de precisión exige implementarla a nivel de pipeline.
- No se documentan vocabulario de salida ni longitud máxima de línea; conviene validar con ejemplos reales antes de integrarlo.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta: no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-o43-s44
- Split de datos referenciado: `cyttic/hhd-optionb-split` (referenciado en la model card, sin URL directa en la información proporcionada)
- Fichero de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (ruta interna de la model card, sin URL adicional)
