# Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-aurora

## Resumen

El modelo `svd-linear-attention-distilbert-agnews-full-minimal-aurora`, publicado por Hooshaai, es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased` al que se ha aplicado una factorización por descomposición en valores singulares (SVD) de las proyecciones de atención lineal (Q, K, V y O). Forma parte de un experimento de compresión post-entrenamiento denominado "aurora", orientado a reducir la huella estructural del modelo sin perder representación.

El checkpoint se presenta como validado (estado PASS) y etiquetado para la tarea de clasificación de texto en inglés, con el conjunto AG News implícito en el nombre y GLUE citado como dataset de referencia. La model card no reporta métricas numéricas finales: accuracy, F1, parámetros tras la factorización, VRAM pico y throughput figuran como "N/A", por lo que no es posible cuantificar la ganancia real de la compresión a partir de la información disponible.

Su relevancia es metodológica más que de rendimiento: documenta una técnica concreta de factorización de proyecciones de atención con asignación simétrica √Σ de valores singulares para mantener estabilidad numérica en FP16. El repositorio tiene un tamaño de 0,0 GB, una descarga y cero "likes", lo que indica un artefacto experimental de baja adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con proyecciones de atención factorizadas mediante SVD |
| Parametros totales | 66.955.779 antes de la factorización; después: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (la model card menciona estabilidad en FP16, pero no lista formatos de cuantización) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state_dict); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta 768, inicializado desde `distilbert/distilbert-base-uncased`. Sobre este backbone se aplica el motor de compresión `aurora`, que factoriza las proyecciones lineales de atención (Q, K, V, O) mediante descomposición en valores singulares. La asignación de valores singulares se realiza de forma simétrica con √Σ para preservar la estabilidad numérica en FP16 sin reducir el rango de representación. El rango de descomposición se describe como "adaptativo", frente al rango completo de 768 del modelo denso.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia a GLUE y al nombre del checkpoint, que alude a AG News), ni si hubo fases de ajuste fino supervisado, RLHF o DPO. Tampoco se detalla el procedimiento de validación que justifica el estado PASS. La única referencia bibliográfica es una cita a un preprint de 2026 del equipo de investigación de Hoosha AI sobre factorización post-entrenamiento con atención lineal SVD.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Generación de representaciones de secuencia mediante el encoder DistilBERT.
- Inferencia con proyecciones de atención factorizadas por SVD, potencialmente con menor huella de parámetros que el modelo denso original.
- Compatibilidad con la librería `transformers` y con `text-embeddings-inference` según los tags del repositorio.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de titulares de noticias por categoría temática: el checkpoint está orientado a AG News y puede emplearse para etiquetar titulares o textos breves en inglés en una de las categorías del corpus, aprovechando la arquitectura encoder de DistilBERT para inferencia rápida en CPU o GPU pequeña.
- Filtrado y enrutado de contenidos en pipelines de datos: usar el clasificador como etapa previa para dirigir documentos hacia colas o procesadores específicos según su categoría, con un coste de parámetros inferior al de un modelo denso equivalente.
- Moderación y triaje de comentarios: clasificar textos cortos en inglés para separar categorías de contenido antes de aplicar reglas más costosas o revisión humana.
- Investigación en compresión de modelos: servir como referencia reproducible para comparar el efecto de la factorización SVD de proyecciones de atención frente al DistilBERT denso en tareas de clasificación.
- Evaluación de estabilidad numérica en FP16: el checkpoint incorpora una asignación simétrica √Σ de valores singulares, por lo que es útil como caso de estudio para medir degradación de precisión en inferencia de baja precisión.
- Prototipado de clasificadores ligeros en entornos con recursos limitados: al estar basado en DistilBERT y aplicar compresión estructural, es adecuado para pruebas de concepto en máquinas sin GPU dedicada, siempre que se validen las métricas reales antes de producción.
- Integración en servicios de inferencia compatibles con `transformers` y `text-embeddings-inference`: el checkpoint puede cargarse mediante `AutoModelForSequenceClassification` y el tokenizador de `distilbert-base-uncased`, lo que facilita su despliegue en infraestructura estándar de Hugging Face.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero los valores medidos del checkpoint figuran como "N/A". Los únicos datos numéricos son los del baseline denso y los parámetros previos a la factorización.

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructural declarada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks concluyentes en la información disponible: no hay valores de accuracy, F1 ni throughput para el modelo factorizado, y el ratio de compresión declarado es 1,00x, idéntico al baseline, lo que no permite verificar una reducción efectiva de parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el checkpoint factorizado. El baseline denso de 66.955.779 parámetros se reporta con 420,0 MB de VRAM pico en la model card.
- GPU recomendadas: no disponible. Por tamaño del backbone (DistilBERT base), el modelo denso equivalente cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, pero este dato no está confirmado en la información proporcionada.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del backbone, aunque no se documenta de forma explícita.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`), `text-embeddings-inference` y endpoints de Hugging Face según los tags. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card marca el throughput como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-aurora | 66.955.779 antes de factorizar; después no disponible | no disponible | Accuracy y F1 no disponibles | MIT | Hugging Face (1 descarga) |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens (modelo base) | No reportado en esta ficha | Apache 2.0 | Hugging Face |
| DistilBERT fine-tuned en AG News (checkpoints comunitarios) | ~66,9 M | 512 tokens | Variable según checkpoint; no disponible aquí | Variable (a menudo MIT o Apache 2.0) | Hugging Face |

La comparación se limita a modelos de la misma familia y tamaño, ya que no se dispone de métricas del checkpoint factorizado. El modelo base `distilbert-base-uncased` es la referencia directa; los checkpoints comunitarios ajustados a AG News son los comparables funcionales más cercanos, pero no se han identificado resultados concretos en la información disponible.

## Limitaciones y advertencias

- Ausencia de métricas verificables: accuracy, F1, parámetros tras la factorización, VRAM y throughput figuran como "N/A", por lo que no se puede confirmar que la compresión preserve el rendimiento del baseline.
- Ratio de compresión declarado de 1,00x: idéntico al modelo denso, lo que sugiere que la reducción estructural puede ser nula o no medida.
- Sesgos conocidos: no disponibles. Al derivar de `distilbert-base-uncased` y entrenarse sobre datos en inglés (GLUE/AG News), es previsible que herede sesgos del corpus original, aunque no se documentan.
- Riesgo de alucinación: limitado por ser un modelo de clasificación, no generativo; el riesgo principal es la clasificación errónea en dominios alejados del entrenamiento.
- Limitaciones de idioma: solo inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Limitaciones de contexto: la model card no especifica la longitud máxima; el backbone DistilBERT base admite hasta 512 tokens, pero no está confirmado para este checkpoint.
- Restricciones de licencia: MIT, permite uso comercial con atribución y sin garantía; no obstante, el modelo base `distilbert-base-uncased` tiene licencia Apache 2.0, que debe respetarse en la redistribución.
- Caveats para producción: el repositorio tiene 1 descarga y 0 "likes", con tamaño de 0,0 GB y estado experimental; no se recomienda su uso en producción sin una evaluación propia sobre el conjunto objetivo.
- Formato de pesos: se distribuye como `weights.pt` (state_dict de PyTorch), no como safetensors ni GGUF, lo que requiere cargarlo manualmente y no es directamente compatible con todos los motores de inferencia.
- La cita bibliográfica apunta a un preprint de 2026 sin identificador de arXiv, lo que dificulta la verificación de la metodología.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-aurora
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos.
