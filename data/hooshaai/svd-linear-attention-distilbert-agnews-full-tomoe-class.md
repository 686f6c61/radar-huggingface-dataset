# Hooshaai/svd-linear-attention-distilbert-agnews-full-tomoe-class

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-tomoe-class` es un checkpoint de clasificación de texto en inglés derivado de `distilbert-base-uncased`, publicado por Hooshaai. Según la model card, se trata de una variante de DistilBERT (6 capas de transformer, 12 cabezas de atención y dimensión oculta de 768) en la que se han factorizado las proyecciones de atención (Q, K, V y O) mediante descomposición en valores singulares (SVD) como técnica de compresión post-entrenamiento.

El modelo se presenta como una exploración de atención lineal eficiente dentro del ecosistema `transformers`, con pipeline `text-classification` y licencia MIT. La model card menciona evaluación sobre GLUE y un conjunto de datos denominado agnews en el identificador del repositorio, aunque no se publican métricas numéricas cerradas.

Su relevancia es limitada pero ilustrativa: sirve como referencia técnica para estudiar técnicas de factorización SVD aplicadas a modelos encoder pequeños, un enfoque habitual para reducir huella de memoria en tareas de clasificación. El repositorio tiene un tamaño declarado de 0,0 GB y apenas un registro de descarga, lo que sugiere un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso de referencia antes de la factorización); el número tras la factorización figura como "N/A" en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`weights.pt`) descargado vía `huggingface_hub`; no se indica disponibilidad en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder de 6 capas y 12 cabezas de atención con dimensión oculta de 768, destilado a partir de BERT-base. Sobre esa base, el autor aplica una etapa de factorización post-entrenamiento: las proyecciones lineales Q, K, V y O se descomponen mediante SVD, asignando los valores singulares de forma simétrica ($\sqrt{\Sigma}$) para mantener estabilidad numérica en FP16 sin perder rango de representación. La model card denomina al motor de compresión `class` y al módulo `tomoe`, sin detallar su implementación.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste fino con RLHF o DPO. El campo `datasets` de la model card cita GLUE y las métricas declaradas son accuracy y F1, pero no se aportan valores medidos. Tampoco se confirma si la factorización se acompañó de un proceso de recuperación de precisión (fine-tuning posterior a la compresión) ni cuánto rango se truncó en cada capa.

## Capacidades

- Clasificación de texto en inglés mediante `AutoModelForSequenceClassification`, con la cabeza de clasificación adaptada al conjunto de datos indicado en el identificador (agnews).
- Extracción de representaciones contextuales de hasta 512 tokens (límite estándar de DistilBERT, no confirmado en la model card).
- Inferencia en CPU y GPU con PyTorch, compatible con la librería `transformers`.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni comportamiento de agente.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Multilingüismo: no disponible; el modelo está etiquetado únicamente como inglés.

## Casos de uso

- Clasificación de titulares y noticias por categoría temática: el identificador del repositorio sugiere entrenamiento sobre AG News, por lo que el uso natural es etiquetar textos cortos en cuatro clases (mundo, deportes, negocios, ciencia/tecnología) con un encoder ligero.
- Moderación de contenido en foros o comentarios: al ser un modelo de 66,9 millones de parámetros, puede ejecutarse en CPU con latencia baja para filtrar mensajes en tiempo real antes de pasar a modelos mayores.
- Enrutamiento de tickets de soporte: clasificar consultas entrantes por departamento o urgencia en un pipeline de atención al cliente, aprovechando el bajo coste de inferencia.
- Etiquetado masivo de corpus para investigación: procesar grandes volúmenes de texto en inglés en lotes con GPU consumer, generando etiquetas preliminares para entrenar modelos posteriores.
- Filtrado de datos de entrenamiento: usar el clasificador para descartar o priorizar documentos por temática antes de construir datasets de mayor tamaño.
- Estudio de compresión de modelos: como referencia reproducible para medir el impacto de la factorización SVD en las proyecciones de atención respecto a DistilBERT denso, siempre que se disponga de las métricas reales en el checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla con las métricas Accuracy y F1 marcadas como "N/A" y una línea base aproximada de ~82,00 % de accuracy y ~0,8190 de F1 para el modelo denso, pero no se reportan valores medidos para el modelo factorizado. Tampoco se aportan datos de throughput, VRAM pico ni ratio de compresión efectivo (figura como 1,00x).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card cita 420,0 MB como VRAM pico de la línea base densa en FP32, valor coherente con un encoder de 66,9 millones de parámetros.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1 GB de VRAM es suficiente, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe holgadamente en GPU consumer y en CPU; el cuello de botella será el throughput, no la memoria.
- Opciones de despliegue: la model card solo muestra carga manual con `torch.load` y `huggingface_hub`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-distilbert-agnews-full-tomoe-class` | 66,9 M (denso de referencia) | No disponible | MIT | Hugging Face, 1 descarga | Factorización SVD de proyecciones de atención; métricas sin publicar |
| `distilbert/distilbert-base-uncased` | 66,9 M | 512 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial; sin factorización SVD |
| `google-bert/bert-base-uncased` | 110 M | 512 tokens | Apache 2.0 | Hugging Face | Encoder de referencia, más pesado que DistilBERT |
| `prajjwal1/bert-tiny` | 4,4 M | 512 tokens | MIT | Hugging Face | Alternativa mucho más pequeña para clasificación |

La comparativa se limita a modelos de la misma familia; no se dispone de datos de rendimiento del modelo factorizado para establecer diferencias cuantitativas frente a sus alternativas.

## Limitaciones y advertencias

- La model card no publica métricas numéricas de accuracy ni F1 para el checkpoint factorizado; las celdas aparecen como "N/A", por lo que no es posible verificar que la compresión preserve el rendimiento del modelo denso.
- El repositorio declara un tamaño de 0,0 GB y un único registro de descarga, lo que sugiere que el artefacto puede no estar completo o no haber sido validado por terceros.
- El identificador menciona AG News, pero la model card cita GLUE como dataset de evaluación; esta discrepancia no se resuelve en la información disponible y conviene verificarla antes de usar el modelo.
- El modelo está etiquetado solo en inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Al ser un encoder de clasificación, no genera texto ni mantiene conversaciones; no debe emplearse como modelo generativo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios alejados de los datos de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero la ausencia de métricas verificadas desaconseja su uso en producción sin una evaluación propia.
- No se documentan sesgos específicos; al derivar de BERT/DistilBERT en inglés, hereda los sesgos conocidos de esos corpus.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-tomoe-class
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita de referencia (arXiv preprint, 2026, según la model card): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team; no se proporciona URL directa.
