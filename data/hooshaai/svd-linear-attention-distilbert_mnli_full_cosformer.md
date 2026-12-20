# Hooshaai/svd-linear-attention-distilbert_mnli_full_cosformer

## Resumen

`Hooshaai/svd-linear-attention-distilbert_mnli_full_cosformer` es un modelo de clasificación de texto en inglés derivado de `distilbert/distilbert-base-uncased`, publicado por la organización Hooshaai (autor Mohammad Taha Majlesi) como parte de su línea de experimentos de compresión de transformers mediante SVD y atención lineal. El modelo está afinado sobre la tarea MNLI del benchmark GLUE (inferencia de lenguaje natural multigénero) y se distribuye con licencia MIT a través de Hugging Face.

El interés de esta ficha no radica en el rendimiento —los resultados publicados son muy bajos— sino en su valor como artefacto de investigación reproducible: la model card documenta métricas de evaluación, recuento de parámetros antes y después de la transformación y una tasa de compresión de 1,0x, lo que indica que la transformación SVD/atención lineal no redujo el tamaño del modelo en esta ejecución concreta. El estado declarado es `PASS_LOW`, con una accuracy del 35,6 % y un F1 de 0,2446, cifras muy por debajo de lo esperado para MNLI.

Se trata, por tanto, de un modelo pequeño (unos 67,5 millones de parámetros), de contexto corto (el típico de DistilBERT, 512 tokens), monolingüe en inglés y pensado para experimentación con técnicas de compresión más que para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de DistilBERT, con transformación experimental SVD / atención lineal (cosformer) |
| Parametros totales | 67.545.603 (según `efficiency.total_params_after`; 66.955.779 antes de la transformación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (DistilBERT base trabaja habitualmente con 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Pesos de `transformers` (compatible con `AutoModelForSequenceClassification`); formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y aproximadamente 66,9 millones de parámetros, y le aplica una transformación denominada en los tags como `svd` y `linear-attention` (variante cosformer). La model card registra 589.824 parámetros entrenables de recuperación (`trainable_recovery_params`), lo que sugiere un ajuste posterior a la transformación para recuperar capacidad tras la descomposición. El recuento final de parámetros (67.545.603) es ligeramente superior al inicial (66.955.779), con una tasa de compresión de 1,0x y un ratio de compresión del 0,0 %, es decir, la transformación no produjo ahorro de parámetros en esta configuración.

El ajuste se realizó sobre la tarea MNLI del dataset `nyu-mll/glue`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO (poco habitual en un modelo de clasificación) ni hiperparámetros de entrenamiento. La evaluación registrada tuvo una duración de 32,68 segundos (`performance.elapsed_s`), dato coherente con un ajuste y evaluación rápidos sobre un modelo de este tamaño.

## Capacidades

- Clasificación de texto en inglés mediante `AutoModelForSequenceClassification` (tarea MNLI de inferencia de lenguaje natural).
- Salida de logits sobre clases de clasificación; el número exacto de etiquetas no está especificado en la información disponible.
- Integración directa con la librería `transformers` y con `AutoTokenizer`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- Capacidad multilingüe: limitada al inglés.

## Casos de uso

- Investigación en compresión de transformers: el modelo sirve como punto de comparación reproducible para medir el impacto de SVD y atención lineal cosformer sobre un DistilBERT afinado en MNLI, gracias a las métricas y recuentos de parámetros publicados.
- Reproducción de experimentos de la librería NeuralOps: la model card enlaza el repositorio `github.com/tahamajs/NeuralOps`, por lo que el checkpoint puede usarse para validar pipelines de transformación y recuperación de parámetros.
- Evaluación comparativa de técnicas de atención lineal: al estar etiquetado como `linear-attention` y `transformer-compression`, permite contrastar el comportamiento de cosformer frente a atención estándar en una tarea de clasificación de pares de frases.
- Docencia y prototipado de clasificación de texto: por su tamaño reducido (67,5 M de parámetros) y licencia MIT, es adecuado para demostraciones de carga de modelos con `transformers` en entornos con recursos limitados.
- Generación de líneas base de bajo rendimiento: con accuracy del 35,6 % y F1 de 0,2446, puede emplearse como cota inferior en experimentos de ablación para cuantificar cuánto aporta cada modificación arquitectónica.
- Integración en pruebas de regresión de pipelines de compresión: el estado `PASS_LOW` y las métricas registradas permiten comprobar que una nueva versión del pipeline no degrada por debajo de umbrales conocidos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 35,60 % |
| F1 | 0,2446 |
| F1 macro | 0,2446 |
| Precision | 0,3247 |
| Recall | 0,3489 |
| Val loss | 1,0995 |
| Estado | PASS_LOW |
| Tiempo de evaluación | 32,68 s |
| Parámetros antes | 66.955.779 |
| Parámetros después | 67.545.603 |
| Parámetros entrenables de recuperación | 589.824 |
| Tasa de compresión | 1,0x (0,0 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de referencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB solo para pesos (67,5 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en fp16/bf16 bajaría a unos 135 MB.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1650, RTX 3060, RTX 4090 y similares, así como en CPU.
- GPU recomendadas para entrenamiento o ajuste: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; no requiere A100 ni H100.
- Opciones de despliegue: `transformers` (vía `AutoModelForSequenceClassification`), endpoints de Hugging Face (el modelo está marcado como `endpoints_compatible`), y potencialmente exportación a ONNX o cuantización con herramientas estándar, aunque no se documentan formatos GGUF ni despliegue con vLLM/TGI/Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MNLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-distilbert_mnli_full_cosformer` | 67,5 M | No disponible | Accuracy 35,6 %, F1 0,2446 | MIT | Hugging Face |
| `distilbert/distilbert-base-uncased` (base) | 66,9 M | 512 tokens (habitual) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| DistilBERT afinado en MNLI (referencia de la comunidad) | ~67 M | 512 tokens (habitual) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se han publicado en la información proporcionada resultados de modelos alternativos que permitan una comparación numérica rigurosa. Cabe señalar que el rendimiento del modelo aquí descrito (35,6 % de accuracy) es sustancialmente inferior al que cabría esperar de un DistilBERT correctamente afinado en MNLI, lo que refuerza su carácter experimental.

## Limitaciones y advertencias

- Rendimiento muy bajo: accuracy del 35,6 % y F1 de 0,2446 en MNLI, con estado `PASS_LOW`; no es adecuado para uso en producción sin un reentrenamiento o ajuste adicional.
- Tasa de compresión de 1,0x: la transformación SVD/atención lineal no redujo el número de parámetros (de hecho, lo incrementó ligeramente), por lo que no cumple el objetivo habitual de compresión.
- Monolingüe en inglés: no soporta otros idiomas.
- Contexto limitado al de DistilBERT base (no confirmado en la información disponible).
- Riesgo de alucinación no aplica directamente por ser un modelo de clasificación, pero sí existe riesgo de clasificaciones erróneas dadas las métricas publicadas.
- Licencia MIT: permite uso comercial, pero el modelo base DistilBERT tiene su propia licencia (Apache 2.0) que conviene verificar en la cadena de derivación.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de un modelo entrenado en corpus web en inglés, es previsible que herede sesgos del modelo base.
- Repositorio con tamaño de 0,0 GB y 0 descargas: la disponibilidad de los pesos no está confirmada por métricas de uso, y el estado del repositorio podría cambiar.
- No se documentan formatos de cuantización ni soporte para despliegue en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_mnli_full_cosformer
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmark: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE (MNLI): https://huggingface.co/datasets/nyu-mll/glue
