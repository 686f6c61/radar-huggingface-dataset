# Hooshaai/svd-linear-attention-distilbert-agnews-full-hashed-net-class

## Resumen

Hooshaai/svd-linear-attention-distilbert-agnews-full-hashed-net-class es un checkpoint de clasificación de texto derivado de DistilBERT, publicado por Hooshaai, que aplica una etapa de compresión post-entrenamiento basada en descomposición en valores singulares (SVD) sobre las proyecciones de atención (Q, K, V y O). El modelo se presenta como una variante factorizada del backbone DistilBERT de 6 capas, 12 cabezas y dimensión oculta 768, orientada a reducir la huella estructural manteniendo la representación aprendida.

La ficha del repositorio lo etiqueta como un modelo de atención lineal eficiente para clasificación de texto en inglés, con licencia MIT y formato de pesos PyTorch (`weights.pt`), y lo vincula al dataset GLUE como referencia de evaluación. Aunque los tags mencionan `agnews` en el identificador, la model card no aporta métricas numéricas de precisión ni F1: la tabla de benchmarks publicada contiene valores "N/A" en lugar de resultados medidos.

Su relevancia actual es metodológica más que de rendimiento: ilustra un flujo de factorización SVD con asignación simétrica de valores singulares (raíz cuadrada de sigma) para mantener estabilidad numérica en FP16 sin truncar rango de representación, un enfoque aplicable a la compresión de transformers pequeños en entornos con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DistilBERT (6 capas, 12 cabezas, dimensión oculta 768) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso de referencia); parámetros tras la factorización: no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (DistilBERT base trabaja habitualmente con 512 tokens, pero la model card no lo especifica) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en PyTorch `weights.pt`; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT (`distilbert/distilbert-base-uncased`), un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta 768, con 66.955.779 parámetros en su versión densa. Sobre ese backbone se aplica una etapa de factorización post-entrenamiento denominada "class" en la model card, que descompone mediante SVD las proyecciones lineales de atención (Q, K, V y O). La asignación de valores singulares se realiza de forma simétrica con la raíz cuadrada de sigma, con el objetivo declarado de preservar la estabilidad numérica en FP16 sin perder rango de representación.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si hubo etapas de RLHF o DPO. El modelo se asocia al dataset GLUE como referencia de evaluación y el identificador incluye "agnews", pero la model card no detalla qué subconjunto se usó para el ajuste de clasificación ni el procedimiento de validación. Tampoco se especifica el rango adaptativo de truncamiento aplicado en la SVD ni el número de parámetros resultantes tras la factorización.

## Capacidades

- Clasificación de texto en inglés mediante la pipeline `text-classification` de transformers.
- Codificación de secuencias con un encoder DistilBERT preentrenado y ajustado para tareas de clasificación.
- Inferencia en PyTorch con carga directa del `state_dict` factorizado desde `weights.pt`.
- Compatibilidad declarada con text-embeddings-inference y endpoints compatibles (tags `text-embeddings-inference` y `endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: limitada al inglés según el campo `language: en`.

## Casos de uso

- Clasificación de titulares y noticias en inglés: el modelo está etiquetado con el identificador "agnews" y la tarea `text-classification`, por lo que encaja en pipelines de categorización de noticias por tema, siempre que se validen las métricas reales antes de producción.
- Moderación de contenido en inglés: un encoder de 66,9 M de parámetros permite clasificar comentarios o publicaciones en lotes sobre CPU o GPU de gama baja, con latencia baja por muestra.
- Enrutamiento de tickets de soporte: usar la salida de clasificación para asignar categorías a tickets en inglés antes de pasarlos a un modelo generativo o a un sistema de agentes.
- Filtrado previo en pipelines de recuperación: clasificar documentos candidatos por relevancia temática antes de un reranking más costoso, aprovechando el bajo coste computacional del encoder.
- Experimentación en compresión de modelos: el checkpoint sirve como referencia reproducible para estudiar el efecto de la factorización SVD de proyecciones de atención en tareas de clasificación.
- Evaluación comparativa de eficiencia: medir el impacto de la factorización en memoria pico y throughput frente al DistilBERT denso original en un entorno controlado.
- Despliegue en entornos con memoria limitada: al ser un encoder pequeño con pesos en PyTorch, puede ejecutarse en instancias CPU o GPU consumer para tareas de clasificación por lotes.

## Benchmarks y rendimiento

La model card publica una tabla de métricas, pero todos los valores medidos aparecen como "N/A":

| Metrica | Valor medido | Baseline (denso) |
|---|---|---|
| Accuracy | N/A | ~82,00 % |
| F1 Score | N/A | ~0,8190 |
| Rango SVD | adaptativo | 768 (completo) |
| Ratio de compresión | 1,00x | 1,00x |
| Parámetros (antes) | 66.955.779 | 66.955.779 |
| Parámetros (después) | N/A | 66.955.779 |
| VRAM pico | N/A MB | 420,0 MB |
| Throughput | N/A tok/s | Baseline |

No se han publicado resultados de benchmarks con valores numéricos medidos en la información disponible. El baseline de ~82 % de accuracy y ~0,8190 de F1 se presenta como referencia del modelo denso, no como resultado verificado del checkpoint factorizado.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso reporta 420,0 MB de VRAM pico; para el checkpoint factorizado el valor es no disponible. Con 66,9 M de parámetros en FP32, el peso del modelo ocupa aproximadamente 268 MB, y en FP16 unos 134 MB, a lo que se suman activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para un encoder de este tamaño; no se especifican GPU concretas en la documentación.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: carga directa con `transformers` (`AutoModelForSequenceClassification` y `AutoTokenizer`) y `huggingface_hub`; los tags indican compatibilidad con text-embeddings-inference y endpoints compatibles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card marca "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-hashed-net-class | 66,9 M (denso de referencia); factorizado: no disponible | no disponible | Métricas medidas: no disponibles | MIT | Hugging Face (2 descargas, 0 likes) |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (habitual en DistilBERT) | Baseline reportado en la model card: ~82 % accuracy, ~0,8190 F1 en la tarea de referencia | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos encoder de clasificación de tamaño similar (por ejemplo, variantes de BERT/DistilBERT ajustadas a GLUE) | ~66-110 M | 512 tokens | Depende del ajuste; no disponible en esta ficha | Variable (Apache 2.0, MIT) | Hugging Face |

La comparativa se limita al backbone de referencia porque la model card no aporta métricas del checkpoint factorizado que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia de métricas verificadas: accuracy, F1, parámetros tras la factorización, VRAM pico y throughput aparecen como "N/A" en la model card, por lo que no hay evidencia publicada del rendimiento real del checkpoint.
- Ratio de compresión declarado de 1,00x: la propia tabla indica que no se ha demostrado reducción de huella estructural respecto al modelo denso.
- Solo inglés: el campo `language: en` restringe el uso a texto en inglés; no hay evaluación multilingüe.
- Longitud de contexto no documentada: no se especifica el máximo de tokens soportado, lo que obliga a asumir el límite habitual de DistilBERT (512 tokens) o a validarlo empíricamente.
- Riesgo de alucinación: al ser un modelo de clasificación, no genera texto, pero puede producir etiquetas incorrectas con alta confianza en dominios alejados de los datos de ajuste.
- Sesgos: no se documentan análisis de sesgo; al derivar de `distilbert-base-uncased`, hereda los sesgos del corpus de preentrenamiento en inglés.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantía; el modelo base DistilBERT tiene licencia Apache 2.0, por lo que conviene revisar la compatibilidad de obligaciones al redistribuir.
- Caveat de producción: el repositorio tiene 2 descargas y 0 likes, y el tamaño del repo se reporta como 0.0 GB, lo que sugiere que los pesos pueden no estar presentes o no ser verificables; antes de desplegar hay que comprobar que `weights.pt` se descarga correctamente y que el `state_dict` carga en el modelo esperado.
- Procedimiento de factorización poco detallado: no se especifica el rango adaptativo aplicado ni el impacto numérico en la precisión, por lo que la afirmación de "representación preservada" no está respaldada por datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-hashed-net-class
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset GLUE (referencia declarada): https://huggingface.co/datasets/glue
- Cita del autor (arXiv preprint, 2026): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team; enlace no disponible.
