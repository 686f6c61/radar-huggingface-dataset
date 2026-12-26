# Hooshaai/svd-linear-attention-distilbert-aegis-v5

## Resumen

Hooshaai/svd-linear-attention-distilbert-aegis-v5 es un checkpoint de clasificación de texto derivado de DistilBERT base uncased, publicado por Hooshaai bajo licencia MIT. El modelo aplica una etapa de factorización mediante descomposición en valores singulares (SVD) sobre las proyecciones de atención lineal (Q, K, V y O) del backbone, dentro de un proceso que el autor denomina compresión post-entrenamiento "v5". La arquitectura subyacente es un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros en su versión densa original.

El objetivo declarado es reducir el espacio de parámetros mediante truncamiento de subespacios (rango SVD adaptativo) manteniendo la representación, y el autor afirma haberlo validado ("PASS") en la suite GLUE con tarea de clasificación de secuencias. La asignación simétrica de valores singulares (raíz de sigma) se presenta como mecanismo para sostener estabilidad numérica en FP16.

La relevancia actual es limitada pero concreta: se trata de un experimento de compresión estructural replicable sobre un encoder pequeño, útil para investigadores interesados en técnicas de factorización SVD aplicadas a atención. Conviene señalar que la model card no publica métricas numéricas reales (aparecen como "N/A"), el repositorio ocupa 0.0 GB y los archivos de pesos no están expuestos mediante los mecanismos estándar de `transformers` en el listado disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, 12 cabezas, hidden 768) con proyecciones de atención lineal factorizadas por SVD |
| Parámetros totales | 66.955.779 (modelo denso base); parámetros tras factorización: no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantización | no disponible; la model card menciona estabilidad numérica en FP16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state dict); también etiquetado como `transformers` |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder de 6 capas transformer con 12 cabezas y dimensión oculta de 768, originalmente preentrenado por destilación de BERT. Sobre esa base, el autor aplica una "factorization stage" en la que las proyecciones Q, K, V y O de la atención lineal se descomponen mediante SVD con rango adaptativo, seguida de una reasignación simétrica de valores singulares (√Σ) para preservar el rango de representación en precisión FP16. Este esquema se enmarca en lo que el autor denomina módulo "v5" de compresión post-entrenamiento.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset más allá de la referencia a GLUE, ni si hubo etapas de ajuste supervisado, RLHF o DPO. La cabecera de la model card declara GLUE como dataset y accuracy/F1 como métricas, pero los valores medidos aparecen como "N/A" en la tabla de resultados, por lo que no es posible verificar el impacto cuantitativo de la factorización.

## Capacidades

- Clasificación de texto (pipeline `text-classification`) sobre entradas en inglés.
- Codificación de secuencias mediante un encoder DistilBERT de 6 capas, adecuado para tareas de comprensión (sentiment analysis, NLI, similitude semántica, etc.).
- Inferencia con proyecciones de atención factorizadas por SVD, potencialmente con menor huella de parámetros que el modelo denso.
- Compatibilidad declarada con `endpoints_compatible`, es decir, apto para despliegue en los Managed Endpoints de Hugging Face.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Clasificación de sentimiento en reseñas y tickets en inglés: el modelo puede usarse como clasificador de secuencia corta; su backbone DistilBERT de 6 capas ofrece un coste de inferencia bajo en CPU y GPU pequeña.
- Moderación de contenido en inglés: como encoder de clasificación, permite etiquetar comentarios en categorías binarias o multiclase siempre que se reentrene la cabeza de clasificación sobre el dominio objetivo.
- Filtrado de documentos en pipelines de ingesta: sirve para descartar o priorizar textos en inglés antes de enviarlos a un LLM grande, reduciendo coste por token en la etapa posterior.
- Detección de intención en chatbots de soporte en inglés: se puede integrar como clasificador previo al enrutado de conversaciones a flujos específicos, con latencia inferior a la de un modelo generativo.
- Investigación en compresión de modelos: el checkpoint es un caso reproducible para comparar el efecto de la factorización SVD de proyecciones Q/K/V/O frente al DistilBERT denso sobre GLUE.
- Validación de técnicas de estabilidad numérica en FP16: la asignación simétrica √Σ de valores singulares permite estudiar degradación de precisión en inferencia mixta, un punto relevante para despliegues en GPUs consumer.
- Experimentos educativos sobre atención lineal y truncamiento de subespacios: útil en cursos o laboratorios donde se quiera ilustrar SVD aplicado a matrices de atención sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla con Accuracy y F1 frente a una línea base densa (~82.00% de accuracy y ~0.8190 de F1) pero los valores medidos del modelo factorizado figuran como "N/A", junto con Peak VRAM y Throughput también como "N/A". No es posible, por tanto, afirmar mejora ni degradación cuantificada sobre GLUE.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo denso base DistilBERT ocupa aproximadamente 255 MB en FP32 y ~128 MB en FP16; la model card cita un Peak VRAM de referencia de 420 MB para el modelo denso, sin valor medido para la versión factorizada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 quedan sobredimensionadas para un encoder de este tamaño.
- Cabe en GPU consumer: sí, en práctica totalidad de GPUs consumer actuales; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: la model card muestra carga manual vía `hf_hub_download` del archivo `weights.pt` con `torch.load`; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI. El tag `transformers` y `endpoints_compatible` sugiere integración con `transformers` y Hugging Face Endpoints, aunque el repositorio no expone un `AutoModelForSequenceClassification.from_pretrained` funcional según la información disponible.
- Latencia y throughput estimados: no disponible (la model card indica "N/A tok/s").

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-aegis-v5 | 66.955.779 (denso base); tras factorización: no disponible | no disponible (base DistilBERT: 512) | no disponible (métricas "N/A") | MIT | Hugging Face, repo con `weights.pt` manual |
| distilbert/distilbert-base-uncased | 66,95 M | 512 tokens | GLUE publicado por Hugging Face | Apache 2.0 | Hugging Face, `transformers` estándar |
| bert-base-uncased | 110 M | 512 tokens | GLUE publicado | Apache 2.0 | Hugging Face, `transformers` estándar |
| MiniLM-L6 (p. ej. `nreimers/MiniLM-L6-H384-uncased`) | ~22,7 M | 512 tokens | GLUE publicado | MIT/Apache según variante | Hugging Face, `transformers` estándar |

La comparativa directa en rendimiento no es posible porque el modelo analizado no publica métricas numéricas. Frente al DistilBERT base, el principal diferencial declarado es la factorización SVD de proyecciones de atención; frente a MiniLM-L6, este checkpoint es bastante más grande (66,95 M vs ~22,7 M) sin que se documente una ventaja medible.

## Limitaciones y advertencias

- Ausencia de métricas verificables: accuracy, F1, VRAM y throughput aparecen como "N/A" en la model card, por lo que la afirmación de "Validated (PASS)" no está respaldada por cifras.
- Repositorio de 0.0 GB: el listado de Hugging Face indica un tamaño de repo nulo, y la carga documentada requiere descargar manualmente `weights.pt`, lo que sugiere que la factorización puede no haberse materializado en artefactos estándar de `transformers`.
- La cabecera `pipeline_tag: text-classification` presupone una cabeza de clasificación que no se detalla; no se especifica el número de etiquetas, el dataset concreto (tarea GLUE) ni el esquema de fine-tuning.
- Solo inglés: como DistilBERT base uncased, no soporta castellano de forma fiable sin fine-tuning específico.
- Contexto máximo no declarado en la model card; heredado del backbone, no excede 512 tokens.
- Riesgo de sesgos heredados de BERT/DistilBERT (sesgos de género, raciales y culturales presentes en los corpus de preentrenamiento en inglés).
- Riesgo de alucinación no aplicable en sentido generativo por ser encoder, pero sí hay riesgo de clasificaciones erróneas fuera de dominio.
- Documentación incompleta: la cita BibTeX apunta a un arXiv preprint de 2026 sin identificador, y no se enlazan paper, repositorio de código ni demos.
- Descargas muy bajas (14) y 0 likes: escasa validación comunitaria; conviene tratar el checkpoint como experimental.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantía del autor sobre idoneidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-aegis-v5
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset GLUE: https://huggingface.co/datasets/glue
- Paper de referencia: no disponible (la model card cita un "arXiv preprint" de 2026 sin identificador)
