# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s43

## Resumen

optionb-crnn-lc-hhdonly-aug-n1000-s43 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, pensada para leer líneas completas de texto manuscrito a partir de imágenes. La arquitectura sigue el estilo PyLaia: cinco bloques convolucionales para la extracción de características visuales seguidos de una BiLSTM de tres capas para el modelado secuencial.

El modelo se ha entrenado desde cero sobre la partición *Option-B* del conjunto HHD (referenciada como `cyttic/hhd-optionb-split`), en la ejecución `lc_hhdonly_n1000_s43` con semilla 43. Forma parte de un estudio de curva de aprendizaje (*learning curve*) en el que se usan 1000 líneas de entrenamiento procedentes de 74 escritores, seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42). El mejor epoch registrado es el 1, evaluado sobre el 20 % fijo de escritores de desarrollo, sin fase 2.

Con 5.329.926 parámetros, es un modelo compacto orientado a experimentación académica más que a producción. Su relevancia es metodológica: documenta el comportamiento de un lector de líneas CRNN en un régimen de datos muy reducido. Los resultados de test (955 líneas, decodificación greedy, entrada con contraste estirado) son CER 1.0000 y WER 1.0000, es decir, el modelo no produce ninguna predicción correcta en el conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión sobre líneas de imagen, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: cinco bloques convolucionales que actúan como extractor de características sobre la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una capa de salida con pérdida CTC para alinear caracteres sin segmentación previa. Los pesos están en formato safetensors y el repositorio incluye `model.safetensors`, `results.json`, `test_predictions.tsv` y los registros de entrenamiento.

El entrenamiento se realizó desde cero sobre la partición HHD Option-B, con 1000 líneas de entrenamiento de 74 escritores y un 20 % fijo de escritores reservados para desarrollo. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. El mejor epoch fue el 1 y no hubo fase 2. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni el uso de RLHF o DPO (técnicas no aplicables a un modelo CTC de reconocimiento).

## Capacidades

- Reconocimiento de texto manuscrito en líneas completas de imagen (transcripción a nivel de carácter mediante CTC).
- Extracción de características visuales con convoluciones y modelado secuencial con BiLSTM.
- Decodificación greedy de la salida CTC.
- Procesamiento de entrada con contraste estirado (*contrast-stretched*), según la configuración de test documentada.
- No dispone de tool calling, function calling, soporte de agentes ni razonamiento multi-paso.
- No hay capacidades multilingües declaradas ni modo de razonamiento (*thinking*).
- No se documentan capacidades de visión general más allá del reconocimiento de líneas de texto manuscrito.

## Casos de uso

- Investigación en curvas de aprendizaje: el modelo sirve como punto de referencia para estudiar cómo escala un CRNN de HTR con muy pocos datos (1000 líneas), comparando ejecuciones con distintos tamaños de subconjunto.
- Reproducción de experimentos académicos: al incluir `results.json`, `test_predictions.tsv` y logs, permite replicar y auditar el resultado de CER/WER 1.0000 como caso límite de fallo.
- Estudio de aumento de datos: el uso de `pinkas_augment.py` permite analizar el impacto del aumento de datos en un régimen de datos escaso.
- Docencia y formación: útil como ejemplo didáctico de arquitectura CRNN+CTC y de su pipeline de evaluación (CER/WER, decodificación greedy).
- Comparación de particiones de dataset: sirve como referencia frente a otras particiones del conjunto HHD para evaluar el efecto del reparto de escritores.
- Análisis de sesgo por escritor: al entrenar con 74 escritores y evaluar sobre escritores de test distintos, permite estudiar la generalización entre escritores.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Test (955 líneas, greedy, contraste estirado) | 1.0000 |
| WER | Test (955 líneas, greedy, contraste estirado) | 1.0000 |
| Mejor epoch | Dev (20 % escritores fijos) | 1 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (por ejemplo, pérdida de validación o CER en dev).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB, dado el tamaño de 5,3 M de parámetros; no se dispone de cifra oficial.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es más que suficiente.
- Cabe holgadamente en GPU de consumo (RTX 4090, RTX 3080, RTX 2060, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan en la información disponible; al ser un modelo PyTorch con safetensors, requeriría un script de inferencia propio compatible con la arquitectura PyLaia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n1000-s43 | 5.329.926 | no aplica | 1.0000 / 1.0000 (test) | MIT | Hugging Face |
| Modelos CRNN PyLaia de referencia | no disponible | no aplica | no disponible | no disponible | no disponible |
| TrOCR (Transformer HTR) | no disponible en esta ficha | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Rendimiento nulo en test: CER y WER de 1.0000 indican que el modelo no acierta ninguna línea en el conjunto de evaluación; no es apto para uso práctico.
- Entrenamiento insuficiente: el mejor epoch es el 1, lo que sugiere un ajuste muy limitado o inestable con solo 1000 líneas.
- Dataset reducido: 1000 líneas de 74 escritores limitan la generalización a otros escritores y estilos.
- Sesgo por escritor: la evaluación se hace sobre escritores no vistos en entrenamiento, lo que puede penalizar el rendimiento.
- Sin información sobre idiomas soportados ni sobre sesgos demográficos o de estilo.
- Licencia MIT: permite uso comercial, pero el rendimiento actual desaconseja cualquier despliegue en producción.
- Riesgo de alucinación: en un modelo CTC no aplica en el sentido de los LLM, pero sí puede producir transcripciones incorrectas o vacías.
- No hay garantías de reproducibilidad más allá de los artefactos incluidos (logs, predicciones y resultados).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s43
- Partición del dataset referenciada: https://huggingface.co/cyttic/hhd-optionb-split
- Script de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL)
- Resultados y predicciones: `results.json` y `test_predictions.tsv` dentro del repositorio de Hugging Face
