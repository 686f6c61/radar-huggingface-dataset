# cyttic/exp42-crnn-p3augft-aug-unlabself-f2k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-unlabself-f2k3p-seed43` es un modelo experimental de reconocimiento de texto manuscrito (OCR/HTR) publicado por el usuario cyttic en Hugging Face. Concretamente, es un lector CRNN (red convolucional recurrente) con capa de decodificación CTC entrenado para transcribir líneas de manuscrito en hebreo del corpus Pinkas, un conjunto histórico de registros comunitarios judíos. El modelo parte de un ajuste fino sobre el checkpoint `exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed43` (semilla 43) y se ha especializado en un subconjunto de tres páginas del corpus mediante aprendizaje semisupervisado.

A diferencia de los LLM generativos, no maneja contexto largo ni chat: es un modelo de visión por secuencia con 5.329.926 parámetros, pensado exclusivamente para inferencia línea a línea. Su relevancia es técnica: documenta un run concreto de un pipeline de investigación HTR con aumento de datos (rotación, fold 2), autoetiquetado de 121 líneas adicionales sin transcripciones y métricas de desarrollo publicadas (CER 0.1427, WER 0.4673). El resultado es una pieza de referencia para reproducibilidad en OCR manuscrito, no un modelo listo para producción general.

Licencia MIT, pesos en `safetensors`, repo muy pequeño (0 GB indicados en Hub, 5.3M parámetros). El empleo esperado es evaluación y reproducción de experimentos dentro del proyecto exp42, y no hay soporte multilingüe ni interfaz de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo linea a linea, sin ventana de tokens declarada) |
| Tipos de cuantizacion | no disponible (pesos de 5.3M parametros; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible a nivel de ficha; el entrenamiento se declara sobre el dataset Pinkas (escritura hebrea historica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Modelo CRNN con decodificación CTC entrenado como finetune del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed43`, con semilla 43. El entrenamiento se realizó sobre 83 líneas reales de 3 páginas de adaptación del corpus Pinkas más 121 líneas de otras páginas cuyas etiquetas fueron generadas automáticamente por el modelo de 3 páginas, sin transcripciones humanas para esas líneas. Es decir, se aplica autoetiquetado (self-training) sobre datos no etiquetados.

Se activó aumento de datos en tiempo de entrenamiento según `exp42_pinkas/pinkas_augment.py`, mencionándose A1 rotation fold 2. Las páginas retenidas (held-out) son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. No se documentan detalles sobre número de capas, dimensión de las convoluciones ni uso de RLHF/DPO (irrelevante en un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) línea a línea sobre páginas históricas del corpus Pinkas.
- Decodificación CTC greedy, empleada en la evaluación de desarrollo.
- Especialización en escritura hebrea histórica del dominio Pinkas (no hay declaración de otros idiomas o alfabetos).
- Capacidad de adaptación mediante finetune y self-training sobre etiquetas generadas por un modelo previo.
- No dispone de tool calling, function calling, modo razonamiento ni agentes.
- No es multimodal en el sentido habitual (imagen texto): sólo imagen de línea → transcripción.
- No hay soporte de conversación multi-turno ni de contexto extenso.

## Casos de uso

- Reproducción de experimentos del pipeline exp42: validación directa de los resultados de desarrollo (CER 0.1427, WER 0.4673 sobre 108 líneas en 3 páginas) sobre las mismas páginas.
- Benchmark interno de HTR histórico: uso como línea base para comparar futuras iteraciones de CRNN con y sin aumento de datos o self-training.
- Etiquetado asistido de nuevas páginas del corpus Pinkas: aunque el modelo está entrenado con autoetiquetado sobre 3 páginas, se puede emplear para proponer transcripciones y revisar manualmente.
- Estudio de técnicas de autoentrenamiento en OCR de manuscritos: el run documenta explícitamente el uso de etiquetas de un modelo previo (121 líneas) sin transcripciones humanas.
- Investigación sobre aumento de datos (rotación, fold 2) en HTR: la configuración permite aislar el efecto de A1 rotation fold 2 sobre el resultado.
- Reproducción de métricas en entornos académicos: el paquete incluye `results.json`, `dev_predictions.tsv` y `train log`, útiles para auditar exactamente el procedimiento.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre el split de desarrollo (3 páginas, 108 líneas, imagen con estiramiento de contraste, decodificación greedy):

| Metric | Existing conditions | Dev set |
|---|---|---|
| CER | 0.1427 | 3 paginas, 108 lineas |
| WER | 0.4673 | 3 paginas, 108 lineas |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- Con 5.329.926 parámetros, el modelo cabe sin problema en cualquier GPU consumer; en FP32 ocupa ~21 MB de pesos (5.3M × 4 bytes) más los buffers de inferencia, y en FP16 ~11 MB.
- GPU recomendadas: no hay requisitos duros; cualquier NVIDIA consumer (GTX 10xx en adelante) o incluso CPU moderna es suficiente para inferencia línea a línea.
- No se documentan opciones de despliegue específicas (vLLM, TGI o llama.cpp no aplican tal cual a un CRNN CTC; se requiere el código de inferencia del proyecto exp42 o un runtime de PyTorch/TensorFlow equivalente).
- No se ha publicado latencia ni throughput en la información disponible.
- No hay GGUF ni cuantizaciones alternativas publicadas.

## Comparativa con modelos similares

No se dispone de modelos comparables del mismo autor o del dominio Pinkas en la información disponible. Como alternativas del mismo tipo de tarea (HTR/OCR de manuscritos) podrían considerarse pipeline tipo Kraken o Transkribus, pero no se dispone de sus datos de comparación en la información proporcionada, por lo que la comparativa se deja como "no disponible".

## Limitaciones y advertencias

- Modelo altamente especializado en el corpus Pinkas y en 3 páginas de adaptación; el rendimiento fuera de ese dominio no está evaluado.
- Métrica WER 0.4673 en desarrollo: la tasa de error por palabra es alta, lo que limita su uso directo en producción sin revisión humana.
- Entrenado con etiquetas auto-generadas para 121 líneas, lo que puede inducir sesgos heredados del modelo previo.
- Sin declaración de idiomas soportados en la ficha de Hub; la evaluación sólo cubre escritura histórica del dominio Pinkas.
- No proporciona tool calling, contexto largo ni modo razonamiento; no debe considerarse un modelo conversacional.
- Licencia MIT, por tanto uso comercial permitido en el estado actual de la ficha, aunque el corpus subyacente (Pinkas Dataset) tiene licencia CC-BY-4.0: hay que respetar la atribución al dataset.
- Tamaño del repo indicado como 0.0 GB; conviene verificar la integridad de los ficheros al descargar (`model.safetensors`, `results.json`, `dev_predictions.tsv`, `train log`).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlabself-f2k3p-seed43
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0).
- Checkpoint base: `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed43` (referenciado en la model card)
- Script de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (no se dispone de enlace directo en la información proporcionada)
