# Hooshaai/svd-linear-attention-distilbert-agnews-full-svd-linear-decay

## Resumen

SVD Linear Attention: DistilBERT × DECAY es un checkpoint de clasificación de texto en inglés publicado por Hooshaai, derivado de `distilbert/distilbert-base-uncased` y comprimido mediante una técnica propia de factorización SVD aplicada a las proyecciones de atención lineal (Q, K, V, O). El objetivo declarado es reducir la huella estructurada del modelo sin perder capacidad de representación, usando una asignación simétrica de valores singulares (√Σ) para mantener estabilidad numérica en FP16.

El modelo se presenta como resultado de un pipeline de compresión post-entrenamiento con un "motor" denominado `decay`, validado con un estado PASS según la propia model card. La arquitectura subyacente es DistilBERT: 6 capas transformer, 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros en su versión densa original.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de factorización SVD sobre proyecciones de atención en un transformer pequeño, un enfoque relevante para investigadores que exploran compresión de modelos y atención lineal eficiente. No obstante, la información publicada es incompleta: no se reportan métricas numéricas reales, ni el número de parámetros tras la factorización, ni el tamaño efectivo del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 dimensiones ocultas) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 antes de la factorización; después: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite hasta 512 tokens, pero no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargado vía `huggingface_hub`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, originalmente destilado desde BERT-base. Sobre ese backbone, el autor aplica una etapa de factorización post-entrenamiento: las matrices de proyección de atención lineal (Q, K, V y O) se descomponen mediante SVD y se truncan a un rango adaptativo, con una asignación simétrica de valores singulares (√Σ) entre los factores resultantes para preservar la estabilidad numérica en FP16.

La model card menciona un "module engine" llamado `decay` y una "factorization stage" sobre las proyecciones de atención, pero no detalla el rango efectivo de truncamiento, el número de parámetros resultantes, ni la metodología de validación que justifica el estado PASS. Tampoco se especifican los datos de entrenamiento o ajuste fino: la model card cita el dataset GLUE como referencia de evaluación, pero el identificador del repositorio menciona AG News, lo que sugiere un posible ajuste fino para clasificación de noticias que no queda documentado. No se indica si hubo RLHF, DPO ni ninguna otra etapa de alineación.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Generación de embeddings de secuencia a partir de un encoder transformer.
- Procesamiento de secuencias de hasta 512 tokens (límite estándar de DistilBERT; no confirmado explícitamente en la ficha).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: el modelo está etiquetado únicamente como inglés.
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Clasificación de titulares y noticias en inglés: el identificador del repositorio apunta a AG News, por lo que el uso natural es categorizar textos cortos en tópicos; el modelo es ligero (66,9 M de parámetros en denso) y adecuado para inferencia de baja latencia en CPU.
- Filtrado de contenido en pipelines de ingestión: como clasificador binario o multiclase de textos breves, puede integrarse en un preprocesador que descarte o etiquete documentos antes de pasarlos a un modelo generativo mayor.
- Enrutamiento de consultas en sistemas de atención al cliente: clasificar la intención o el tema de un mensaje entrante para dirigirlo al departamento o al agente adecuado, aprovechando el bajo coste computacional del encoder.
- Etiquetado de datasets a escala: usar el modelo como anotador automático de grandes volúmenes de texto en inglés para preetiquetar y luego revisar manualmente, reduciendo el coste de anotación.
- Investigación en compresión de modelos: servir como referencia reproducible para comparar técnicas de factorización SVD sobre proyecciones de atención frente a poda estructurada o cuantización.
- Detección de spam o toxicidad en foros en inglés: clasificación de mensajes cortos con un modelo que cabe en memoria de cualquier GPU consumer y puede desplegarse en servidores modestos.
- Benchmark de eficiencia en atención lineal: evaluar el impacto de la factorización SVD en latencia y memoria frente al DistilBERT denso original en tareas de clasificación.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero todos los valores medidos aparecen como "N/A". Los únicos datos numéricos son los del baseline denso:

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción de huella estructurada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numéricos en la información disponible. El ratio de compresión declarado (1,00x) no indica reducción efectiva alguna, lo que sugiere que la factorización no se tradujo en un ahorro de parámetros medible o que el dato no se actualizó.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso reporta 420 MB de pico; para el modelo factorizado no se indica, pero al ser un encoder de 66,9 M de parámetros debería situarse en el mismo orden (cientos de MB en FP32, menos en FP16).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX moderna, e incluso en CPU con latencia aceptable para clasificación de textos cortos.
- Opciones de despliegue: la model card solo muestra carga manual con `huggingface_hub` y `torch.load`; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints de Hugging Face, pero no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SVD Linear Attention DistilBERT × DECAY | 66,9 M (antes de factorizar) | No disponible (512 por backbone) | Clasificación de texto (en) | MIT | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 | Clasificación y embeddings (en) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | Clasificación y embeddings (en) | Apache 2.0 | Hugging Face |
| MiniLM-L6-H384 | 22,7 M | 512 | Clasificación y embeddings (en) | MIT | Hugging Face |

Frente a `distilbert-base-uncased`, el modelo comparte backbone y tamaño, pero añade una factorización SVD de la que no se reportan métricas de rendimiento ni ahorro de parámetros. Frente a MiniLM, es aproximadamente tres veces más grande y no ofrece ventajas documentadas de eficiencia. La ventaja diferencial declarada es metodológica (SVD con asignación √Σ para estabilidad FP16), no de rendimiento medido.

## Limitaciones y advertencias

- Ausencia de métricas reales: accuracy, F1, parámetros tras factorizar, VRAM y throughput figuran como N/A, por lo que no hay evidencia numérica de que la compresión preserve el rendimiento.
- Ratio de compresión declarado de 1,00x: no se demuestra reducción efectiva de parámetros ni de memoria.
- Idioma único: solo inglés; no hay soporte multilingüe documentado.
- Contexto limitado: al derivar de DistilBERT, el máximo esperable es 512 tokens, insuficiente para documentos largos.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios distintos al de entrenamiento (posible AG News).
- Ambigüedad de datos de entrenamiento: la ficha cita GLUE como dataset de evaluación pero el identificador menciona AG News; no queda claro el dominio real de ajuste fino.
- Licencia MIT: permite uso comercial, pero el modelo base DistilBERT está bajo Apache 2.0, cuyas condiciones también deben respetarse.
- Repositorio sin tracción: 0 descargas y 0 likes, sin validación externa de la comunidad.
- Carga no estándar: el checkpoint se distribuye como `weights.pt` en lugar de safetensors, lo que requiere `torch.load` y no es directamente compatible con `AutoModelForSequenceClassification.from_pretrained` sin adaptación.
- Caveat de producción: no se recomienda su uso en producción sin una evaluación propia de accuracy y F1 en el dominio objetivo, dado que el autor no publica resultados medidos.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-svd-linear-decay
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita referenciada en la model card (arXiv preprint, 2026): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team (sin enlace directo disponible)
