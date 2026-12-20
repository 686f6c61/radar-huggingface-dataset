# Hooshaai/svd-linear-attention-distilbert_mnli_full_asvd

## Resumen

`Hooshaai/svd-linear-attention-distilbert_mnli_full_asvd` es un modelo de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, ajustado sobre la tarea MNLI del benchmark GLUE (inferencia de lenguaje natural multigénero) y publicado por Hoosha AI (autoría de Mohammad Taha Majlesi). Forma parte de la familia de experimentos `svd-linear-attention`, orientada a la compresión de transformers mediante descomposición en valores singulares (SVD) y mecanismos de atención lineal.

El modelo resuelve la tarea de clasificación de pares de frases en inglés (implicación, contradicción y neutralidad) con una precisión del 75,9 % y un F1 de 0,7503. Su interés radica en que documenta un pipeline reproducible de compresión de transformers (la librería NeuralOps del autor) con métricas de eficiencia explícitas: el modelo final tiene 67.505.635 parámetros frente a los 66.955.779 del modelo base, es decir, una tasa de compresión de 1,0x (sin reducción neta) y 589.824 parámetros de recuperación entrenables.

Es relevante ahora como referencia metodológica para quien investiga compresión de modelos y atención lineal, no como un clasificador de producción de alto rendimiento: la tasa de compresión reportada es nula y el rendimiento queda por debajo de los DistilBERT-MNLI estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con variante de atención lineal y compresión SVD |
| Parámetros totales | 67.505.635 (tras compresión); 66.955.779 antes |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de DistilBERT, 512 tokens según el modelo base) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`, `AutoModelForSequenceClassification`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 M de parámetros, y aplica un procedimiento de compresión basado en SVD combinado con atención lineal, según indican las etiquetas `svd`, `linear-attention` y `transformer-compression`. El ajuste se realiza sobre `nyu-mll/glue`, concretamente la tarea MNLI, con 589.824 parámetros de recuperación entrenables destinados a compensar la pérdida de capacidad tras la transformación.

Las métricas de eficiencia publicadas indican `compression_rate = 1.0000` y `compression_ratio_pct = 0.0000`, lo que significa que en esta configuración concreta (`full_asvd`) no se ha logrado reducir el número de parámetros: el modelo resultante es ligeramente mayor que el base. El entrenamiento completo de la evaluación reportada consumió 31,8 segundos y el estado del experimento es `PASS`. No se documentan el número de tokens de entrenamiento, la composición del dataset más allá de MNLI, ni el uso de RLHF o DPO (no aplicables a una tarea de clasificación).

## Capacidades

- Clasificación de pares de frases en inglés (NLI: implicación, contradicción, neutralidad) mediante `text-classification`.
- Clasificación de secuencias en general, al ser un `AutoModelForSequenceClassification` ajustable a otras tareas de GLUE.
- Inferencia en inglés únicamente.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de modo de razonamiento (thinking), visión, audio ni capacidades de agente.
- No se documenta soporte multilingüe.

## Casos de uso

- Detección de contradicciones en bases de conocimiento: el modelo puede comparar pares de afirmaciones extraídas de documentación interna y marcar inconsistencias, aprovechando su ajuste específico en MNLI.
- Filtrado de duplicados semánticos en pipelines de datos: clasificar pares de titulares o resúmenes como equivalentes o no equivalentes antes de deduplicar un corpus en inglés.
- Evaluación de cobertura en sistemas de recuperación (RAG): comprobar si un fragmento recuperado implica o contradice la pregunta del usuario, como señal auxiliar de relevancia.
- Moderación de contenido basada en pares: comparar un mensaje entrante con una política escrita y clasificar la relación lógica entre ambos.
- Validación de paráfrasis en anotación de datos: asistir a anotadores humanos marcando pares candidatos como implicación o neutralidad antes de la revisión manual.
- Banco de pruebas de compresión de modelos: usar este checkpoint como referencia reproducible en experimentos de SVD y atención lineal, comparando sus métricas de eficiencia (`total_params_before`/`after`, `compression_rate`) con otras variantes de la familia NeuralOps.
- Clasificación de reclamaciones y respuestas en atención al cliente en inglés: determinar si la respuesta propuesta contradice la política citada, siempre con supervisión humana por el riesgo de alucinación en la etiqueta.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Accuracy | 75,90 % |
| F1 | 0,7503 |
| F1 macro | 0,7503 |
| Precision | 0,7850 |
| Recall | 0,7544 |
| Val loss | 0,8846 |
| Estado | PASS |
| Tiempo de evaluación | 31,8 s |
| Parámetros antes | 66.955.779 |
| Parámetros después | 67.505.635 |
| Parámetros de recuperación entrenables | 589.824 |
| Tasa de compresión | 1,0000x (0,00 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (67,5 M de parámetros), más overhead de activaciones; en fp16 alrededor de 135 MB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y en CPU.
- GPUs de datacenter (A100, H100) no son necesarias; el modelo es de escala pequeña.
- Opciones de despliegue: `transformers` (referencia), exportación a ONNX, y en general cualquier runtime compatible con modelos de clasificación de Hugging Face. No se documenta compatibilidad explícita con vLLM, TGI, llama.cpp u Ollama (estos últimos orientados a modelos generativos).
- Latencia y throughput: no disponibles. El único dato temporal publicado es el tiempo total de evaluación (31,8 s) sobre el conjunto de validación de MNLI, sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MNLI (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-distilbert_mnli_full_asvd` | 67,5 M | no disponible (base: 512) | 75,9 % | MIT | Hugging Face |
| `distilbert-base-uncased` (base sin ajuste MNLI) | 66,9 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| DistilBERT ajustado en MNLI (referencia de la comunidad) | ~67 M | 512 | ~82 % (referencia habitual, no verificada en esta búsqueda) | Apache 2.0 | Hugging Face |
| RoBERTa-base ajustado en MNLI | ~125 M | 512 | ~87 % (referencia habitual, no verificada en esta búsqueda) | MIT | Hugging Face |

Los valores de referencia de la comunidad se incluyen solo como orientación; no proceden de la información proporcionada y deben verificarse antes de usarse en decisiones técnicas.

## Limitaciones y advertencias

- Tasa de compresión efectiva nula (1,0x): el checkpoint no reduce parámetros respecto al modelo base, por lo que no debe presentarse como un modelo comprimido en sentido estricto.
- Rendimiento moderado: 75,9 % de accuracy en MNLI está por debajo de los DistilBERT ajustados convencionalmente, lo que sugiere pérdida de calidad asociada a la transformación SVD/atención lineal.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo de alucinación en la etiqueta: como clasificador, puede asignar implicación o contradicción de forma errónea en pares ambiguos o con negaciones complejas; se recomienda umbral de confianza y revisión humana en producción.
- Sesgos: no se documentan análisis de sesgo; al heredar de `distilbert-base-uncased` y de MNLI, es previsible que arrastre sesgos de género, raza y dominio del corpus de entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base (Apache 2.0) y del dataset GLUE/MNLI.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación independiente.
- La model card no documenta la longitud máxima de secuencia tras la atención lineal; debe verificarse en el código antes de desplegar.
- Fecha de creación y actualización en 2026: el modelo es muy reciente y puede cambiar sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_mnli_full_asvd
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de la organización: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
