# cyttic/optionb-crnn-lc-hhdonly-aug-n100-o43-s42

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n100-o43-s42` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado por el usuario `cyttic` sobre el split `cyttic/hhd-optionb-split` del conjunto de datos HHD. La arquitectura sigue el estilo de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas, con 5.329.926 parámetros en total.

El modelo forma parte de un experimento de curva de aprendizaje (`lc_hhdonly_n100_o43_s42`) en el que se entrena únicamente con 100 líneas de texto manuscrito procedentes de 5 escritores, seleccionados mediante subconjuntos anidados de escritores con semilla 43, y se evalúa sobre un conjunto de desarrollo fijo del 20 %. La relevancia de este artefacto es experimental: documenta el comportamiento de una CRNN CTC en un régimen de datos extremadamente reducido, con CER de 0,3648 y WER de 0,9725 en el conjunto de test de 955 líneas, sin fase de ajuste posterior.

No se dispone de información sobre el tamaño de la ventana de contexto en el sentido de los modelos de lenguaje, ya que se trata de un modelo de visión y secuencia aplicado a lectura de líneas manuscritas. El repositorio ocupa 0,0 GB según los metadatos del Hub y se publica bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de lectura de líneas, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de tipo PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una cabeza de salida con decodificación CTC. El modelo se entrenó desde cero (`from scratch`), sin inicialización a partir de pesos preentrenados.

El entrenamiento se realizó sobre 100 líneas de entrenamiento pertenecientes a 5 escritores, con subconjuntos anidados de escritores (semilla de subconjunto 43) y semilla global 42. Se aplicó aumento de datos durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). La mejor época fue la 44, evaluada sobre el 20 % fijo de escritores de desarrollo, sin fase 2. La evaluación en test se realizó sobre 955 líneas con decodificación greedy y entrada con estiramiento de contraste, obteniendo CER 0,3648 y WER 0,9725. No se menciona el número total de tokens ni el uso de RLHF o DPO, propios de modelos de lenguaje y no aplicables a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea mediante OCR/HTR con decodificación CTC.
- Extracción de características visuales de imágenes de texto mediante bloques convolucionales.
- Modelado secuencial de la salida mediante BiLSTM de tres capas.
- Entrenamiento y evaluación en régimen de pocos datos (100 líneas, 5 escritores).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingüe ni modo de razonamiento (thinking).
- No se documenta soporte de visión general fuera de la lectura de líneas manuscritas.

## Casos de uso

- Investigación en curvas de aprendizaje para HTR: el modelo sirve como punto de referencia de cómo rinde una CRNN CTC con solo 100 líneas de entrenamiento, útil para estudiar la relación entre volumen de datos y CER.
- Evaluación de robustez por escritor: al entrenarse con 5 escritores y evaluarse sobre escritores de desarrollo separados, permite analizar la generalización entre escritores en transcripción manuscrita.
- Línea base para comparación de aumento de datos: el pipeline de aumento (`pinkas_augment.py`) permite medir el impacto de la aumentación en un entorno de datos escasos.
- Prototipado de pipelines de lectura de manuscritos históricos: el formato PyLaia y la salida CTC son compatibles con flujos de transcripción de documentos de archivo, aunque el CER actual limita su uso en producción.
- Reproducibilidad experimental: los ficheros `results.json`, `test_predictions.tsv` y los registros de entrenamiento permiten replicar y auditar el experimento.
- Docencia y formación en OCR/HTR: sirve como ejemplo completo y pequeño (5,3 M de parámetros) para explicar CRNN, CTC y evaluación con CER/WER.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,3648 | Test (955 líneas) | Decodificación greedy, entrada con contraste estirado |
| WER | 0,9725 | Test (955 líneas) | Decodificación greedy, entrada con contraste estirado |
| Mejor época | 44 | Dev (20 % de escritores) | Sin fase 2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros el modelo es muy pequeño y cabe en cualquier GPU consumer, pero no se aportan cifras medidas.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí por tamaño de parámetros (5,3 M), aunque no se documenta.
- Opciones de despliegue: no disponible; el formato safetensors sugiere carga con PyTorch o con el ecosistema PyLaia, pero no se especifica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-hhdonly-aug-n100-o43-s42` | 5,3 M | No aplica | CER 0,3648 / WER 0,9725 en test | MIT | Hugging Face |
| Otros modelos de la familia `cyttic/optionb-*` | No disponible | No aplica | No disponible | No disponible | No disponible |
| Modelos PyLaia preentrenados estándar | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; se indica "no disponible".

## Limitaciones y advertencias

- Rendimiento bajo: CER de 0,3648 y WER de 0,9725 implican que aproximadamente un tercio de los caracteres y casi todas las palabras se transcriben de forma incorrecta en el conjunto de test.
- Entrenamiento con solo 100 líneas y 5 escritores: la generalización a escritores nuevos es muy limitada, como reflejan las métricas.
- Sesgos por escritor: el modelo puede estar sobreajustado a los estilos de los 5 escritores de entrenamiento.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres propia de los modelos CTC con datos escasos.
- Sin información sobre idiomas soportados; no se garantiza cobertura multilingüe.
- Licencia MIT: permite uso comercial, pero el rendimiento actual desaconseja su uso en producción sin un reentrenamiento sustancial.
- No se documentan requisitos de hardware ni procesos de cuantización, lo que dificulta planificar el despliegue.
- Artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-o43-s42
- Split de datos referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Ficheros incluidos en el repositorio: `model.safetensors`, `results.json`, `test_predictions.tsv`, registros de entrenamiento
- Script de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL directa)
