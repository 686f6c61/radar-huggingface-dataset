# Hooshaai/svd-linear-attention-distilbert_mnli_full_inject_galerkin

## Resumen

`Hooshaai/svd-linear-attention-distilbert_mnli_full_inject_galerkin` es un modelo de clasificación de texto en inglés derivado de `distilbert/distilbert-base-uncased`, desarrollado por Hoosha AI (Mohammad Taha Majlesi y el equipo de Hoosha AI). Se trata de un experimento de compresión de transformers que combina descomposición SVD, atención lineal y una técnica de inyección denominada "galerkin", aplicada sobre un DistilBERT afinado para la tarea MNLI del benchmark GLUE (inferencia de lenguaje natural de tres clases: contradicción, neutro y implicación).

El modelo se presenta como parte de la librería NeuralOps y de un conjunto de resultados de benchmarks del propio autor. Su relevancia es metodológica más que práctica: documenta un intento de reducir el coste computacional de la atención en DistilBERT manteniendo la tarea de clasificación. Sin embargo, los resultados publicados son muy bajos (33,7 % de accuracy y F1 de 0,3215, con estado `PASS_LOW`) y la tasa de compresión efectiva es de 1,0x, es decir, el modelo resultante tiene prácticamente los mismos parámetros que el original (67,5 M frente a 67,0 M).

El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta. Está publicado con licencia MIT y es compatible con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con atención lineal y descomposición SVD (variante de DistilBERT) |
| Parametros totales | 67.545.603 (después); 66.955.779 (antes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de DistilBERT base, sin confirmar en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de tamaño 0,0 GB; se carga con `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 M de parámetros. Sobre esa base se aplica una transformación que combina descomposición en valores singulares (SVD) y atención lineal, con una etapa de "inyección" denominada Galerkin y 589.824 parámetros entrenables de recuperación (`trainable_recovery_params`). El objetivo declarado por los tags es la compresión de transformers (`transformer-compression`), pero la tasa de compresión final es 1,0x, lo que indica que la transformación no redujo el número de parámetros: de hecho, el modelo resultante tiene 67,5 M, ligeramente más que el original.

El ajuste se realizó sobre el dataset `nyu-mll/glue`, presumiblemente la partición MNLI. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles del procedimiento de recuperación. La evaluación reportada tarda 17,21 s y produce una pérdida de validación de 1,7525.

## Capacidades

- Clasificación de texto en inglés en tres clases (MNLI: contradicción, neutro, implicación).
- Salida de logits por clase mediante `AutoModelForSequenceClassification`.
- Integración directa con la librería `transformers` y con endpoints compatibles de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo "thinking".
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Experimentación académica en compresión de transformers: sirve como referencia reproducible para comparar técnicas de SVD y atención lineal frente a DistilBERT original en MNLI, con métricas y parámetros documentados.
- Evaluación de pipelines de clasificación NLI en entornos de investigación: permite medir el impacto de la transformación Galerkin sobre la precisión en un dataset estándar de GLUE.
- Reproducción de resultados de NeuralOps: el modelo está asociado a la librería `NeuralOps` y al dataset `Hooshaai/neuralops-results`, por lo que encaja en flujos de benchmarking automatizado.
- Estudio de trade-offs eficiencia/precisión: con 67,5 M de parámetros y 17,2 s de evaluación, es útil para analizar coste computacional en tareas de clasificación de baja complejidad.
- Base para futuros ajustes finos: al estar construido sobre DistilBERT, puede reentrenarse en tareas de clasificación específicas si se necesita un punto de partida compacto.
- Docencia y formación: ejemplo práctico de cómo se aplica SVD y atención lineal a un transformer encoder, con métricas publicadas y código de carga mínimo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 33,7 % |
| F1 | 0,3215 |
| F1 macro | 0,3215 |
| Precision | 0,3411 |
| Recall | 0,3395 |
| Val loss | 1,7525 |
| Estado | PASS_LOW |
| Tiempo de evaluacion | 17,21 s |
| Parametros antes | 66.955.779 |
| Parametros despues | 67.545.603 |
| Parametros entrenables de recuperacion | 589.824 |
| Tasa de compresion | 1,0x (0,00 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (67,5 M de parámetros), aproximadamente 0,3 GB en fp16 y menos de 0,2 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (carga directa con `AutoTokenizer` y `AutoModelForSequenceClassification`), endpoints de Hugging Face; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato es el tiempo de evaluación de 17,21 s sobre el conjunto de validación, sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en MNLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert_mnli_full_inject_galerkin | 67,5 M | No disponible | Accuracy 33,7 %, F1 0,3215 | MIT | Hugging Face, 0 descargas |
| distilbert/distilbert-base-uncased (base) | 66,9 M | 512 tokens (estándar) | No disponible en la ficha | Apache 2.0 | Hugging Face |
| DistilBERT afinado en MNLI (referencia de la comunidad) | ~67 M | 512 tokens | Típicamente > 80 % accuracy en MNLI | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoría no está documentada en la información proporcionada; los valores de referencia de DistilBERT afinado en MNLI son orientativos y no provienen de la model card.

## Limitaciones y advertencias

- Rendimiento muy bajo: 33,7 % de accuracy y F1 de 0,3215 en una tarea de tres clases, lo que está cerca de una clasificación aleatoria y muy por debajo de lo esperado para MNLI.
- Estado `PASS_LOW`: el propio autor marca el resultado como de baja calidad.
- Tasa de compresión de 1,0x: la transformación no reduce parámetros, por lo que no cumple el objetivo declarado de compresión.
- Solo inglés: no se documenta soporte multilingüe.
- Contexto no especificado: no se confirma la longitud máxima de secuencia tras la transformación.
- Riesgo de alucinación no aplica directamente (es un modelo de clasificación), pero la baja precisión implica un alto riesgo de etiquetas incorrectas en producción.
- Licencia MIT: permite uso comercial, pero el rendimiento hace desaconsejable su uso en producción sin reentrenamiento.
- Sin datos de sesgos, robustez ni evaluación fuera de dominio.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_mnli_full_inject_galerkin
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
