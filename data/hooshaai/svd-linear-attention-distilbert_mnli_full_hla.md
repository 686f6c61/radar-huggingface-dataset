# Hooshaai/svd-linear-attention-distilbert_mnli_full_hla

## Resumen

`Hooshaai/svd-linear-attention-distilbert_mnli_full_hla` es un modelo de clasificación de texto en inglés derivado de `distilbert/distilbert-base-uncased` mediante una técnica experimental de compresión que combina descomposición en valores singulares (SVD) y atención lineal, desarrollada por Hoosha AI (Mohammad Taha Majlesi). El modelo se ha afinado sobre MNLI, la tarea de inferencia de lenguaje natural del benchmark GLUE, y se distribuye con la librería `transformers` y licencia MIT.

El dato más relevante es que se trata de un experimento de investigación con resultados pobres: la propia model card lo etiqueta como `PASS_LOW`, con una precisión del 35,9 % y un F1 de 0,2961 en MNLI. Además, la tasa de compresión efectiva es de 1,0x, es decir, el proceso no redujo el número de parámetros (de 66.955.779 a 67.531.857, un aumento neto de 589.902 parámetros entrenables de recuperación). Por tanto, su interés es metodológico —evaluar la viabilidad de sustituir atención estándar por atención lineal tras SVD en un transformer pequeño— y no práctico para producción.

El modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y el repositorio ocupa 0,0 GB según los metadatos de Hugging Face, lo que sugiere que los pesos podrían no estar completamente subidos o que el tamaño reportado es incorrecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de DistilBERT, con modificación experimental de atención lineal y SVD |
| Parametros totales | 67.531.857 (tras la transformación); 66.955.779 antes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base DistilBERT usa 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (compatible con `transformers`; el tamano del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y aproximadamente 66,9 millones de parámetros. Sobre esa base se aplica una transformación etiquetada como `svd-linear-attention`: presumiblemente se descompone en valores singulares alguna matriz de proyección de la atención y se sustituye el mecanismo de atención estándar por una variante de atención lineal, seguida de una fase de recuperación con 589.902 parámetros entrenables adicionales. La model card no detalla el procedimiento exacto, las capas afectadas ni la naturaleza de los parámetros de recuperación.

El ajuste se realiza sobre MNLI (`nyu-mll/glue`), una tarea de clasificación de tres clases (entailment, neutral, contradiction). No se documenta el número de tokens de entrenamiento, la composición del dataset más allá de GLUE/MNLI, ni si hubo RLHF, DPO u otras técnicas de alineación; en una tarea de clasificación supervisada esto último no aplica. La innovación técnica declarada es la combinación de SVD y atención lineal como método de compresión de transformers, pero en esta configuración concreta la compresión neta es nula (1,0x) y el rendimiento cae muy por debajo de lo esperado para MNLI.

## Capacidades

- Clasificación de texto en inglés con etiquetas de inferencia de lenguaje natural (MNLI: entailment, neutral, contradiction).
- Generación de texto: no, es un modelo de clasificación de secuencias (`AutoModelForSequenceClassification`).
- Razonamiento, código y matemáticas: no disponibles como capacidades declaradas.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales: modo de atención lineal experimental con SVD, sin documentación adicional sobre su comportamiento.

## Casos de uso

- Investigación sobre compresión de transformers: el modelo sirve como punto de comparación para estudiar si la sustitución de atención estándar por atención lineal tras SVD degrada la calidad en tareas de clasificación; su etiqueta `PASS_LOW` y su tasa de compresión 1,0x lo convierten en un caso de estudio de resultados negativos.
- Reproducción de experimentos de Hoosha AI: permite replicar el pipeline descrito en el repositorio `tahamajs/NeuralOps` y comparar con otras variantes del dataset `Hooshaai/neuralops-results`.
- Pruebas de integración con `transformers`: útil para validar que un modelo con atención lineal modificada carga y ejecuta correctamente con `AutoTokenizer` y `AutoModelForSequenceClassification` en pipelines estándar.
- Evaluación de robustez de atención lineal: se puede usar para medir cómo se degrada la precisión en MNLI al cambiar el mecanismo de atención, comparando con el DistilBERT original.
- Docencia y divulgación: ejemplo didáctico de cómo se reportan métricas de eficiencia (parámetros antes/después, tasa de compresión) junto con métricas de rendimiento en una model card.
- No se recomienda para atención al cliente, generación de código, agentes ni ningún caso de producción: la precisión del 35,9 % en una tarea de tres clases está cerca del azar (33,3 %), y el modelo no está diseñado para generación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (MNLI) | 35,90 % |
| F1 | 0,2961 |
| F1 macro | 0,2961 |
| Precision | 0,3384 |
| Recall | 0,3523 |
| Val loss | 1,3036 |
| Estado | PASS_LOW |
| Tiempo de evaluacion | 16,08 s |
| Parametros antes | 66.955.779 |
| Parametros despues | 67.531.857 |
| Parametros entrenables de recuperacion | 589.902 |
| Tasa de compresion | 1,0000x (0,00 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los resultados de MNLI son muy inferiores a los de un DistilBERT afinado estándar en MNLI, lo que confirma que la transformación degrada gravemente la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en FP32 (67,5 M de parámetros × 4 bytes), unos 135 MB en FP16 y unos 70 MB en INT8. Cifras estimadas a partir del número de parámetros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en una RTX 3060, RTX 4090, A100 o H100. También es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (vía `AutoModelForSequenceClassification`), y presumiblemente `optimum`/ONNX si se exporta; no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI, que no están orientados a clasificación de secuencias.
- Latencia y throughput estimados: no disponibles. El único dato de tiempo es el de evaluación (16,08 s para el conjunto de validación de MNLI, sin especificar el hardware).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MNLI (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert_mnli_full_hla | 67,5 M | No disponible (base: 512) | 35,9 % | MIT | Hugging Face |
| distilbert-base-uncased (base sin afinar en MNLI) | 66,9 M | 512 | No disponible en esta ficha; el modelo base no está afinado en MNLI | Apache 2.0 | Hugging Face |
| DistilBERT afinado en MNLI (referencia habitual de la comunidad) | ~67 M | 512 | Por encima del 80 % en configuraciones estándar (dato no presente en la informacion proporcionada; se cita como referencia cualitativa) | Apache 2.0 | Hugging Face |

La comparativa cuantitativa con alternativas no está disponible en la información proporcionada; solo se dispone de las métricas del modelo Hoosha AI y del número de parámetros del base. Cualitativamente, el modelo evaluado rinde muy por debajo de lo esperable para MNLI.

## Limitaciones y advertencias

- Rendimiento muy bajo: 35,9 % de accuracy en una tarea de tres clases, cerca del nivel de azar; el propio autor lo marca como `PASS_LOW`.
- Compresión nula: la tasa de compresión es 1,0x y el número de parámetros aumenta ligeramente (de 66,96 M a 67,53 M), por lo que no cumple el objetivo declarado de comprimir el modelo.
- Sesgos: no documentados, pero hereda los sesgos de `distilbert-base-uncased` y de MNLI; al estar gravemente degradado, sus predicciones pueden ser erráticas e inconsistentes.
- Riesgo de alucinación: no aplica directamente (es clasificación, no generación), pero sí hay riesgo de clasificaciones incorrectas sistemáticas.
- Limitaciones de idioma: solo inglés.
- Restricciones de licencia: MIT, permite uso comercial, pero el estado del modelo lo desaconseja para producción.
- Caveats para producción: no usar en ningún sistema real; el repositorio figura con 0,0 GB de tamaño y 0 descargas, lo que sugiere que los pesos pueden no estar disponibles o estar incompletos; conviene verificar antes de intentar cargarlo.
- La model card no documenta el procedimiento de SVD y atención lineal con suficiente detalle para reproducirlo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_mnli_full_hla
- Organizacion en Hugging Face: https://huggingface.co/Hooshaai
- GitHub: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE/MNLI: https://huggingface.co/datasets/nyu-mll/glue
