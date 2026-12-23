# jidoren/NorBERTo-base-extraglue-mrpc

## Resumen

NorBERTo-base-extraglue-mrpc es un modelo de clasificación de secuencias para portugués, obtenido mediante ajuste fino (fine-tuning) de Itau-Unibanco/NorBERTo-base, un encoder ModernBERT preentrenado en portugués. Lo desarrolla el usuario jidoren (Victor Hugo Bitencourt) y está diseñado para la tarea de paráfrasis del subconjunto MRPC (Microsoft Research Paraphrase Corpus) del benchmark PORTULAN ExtraGLUE en su configuración pt-BR.

El modelo resuelve la tarea de determinar si dos frases en portugués son paráfrasis semántica (PARAPHRASE) o no (NOT_PARAPHRASE). Con 149,6 millones de parámetros y un ajuste fino de solo 3 épocas sobre el checkpoint 200, reporta 0,8504 de accuracy y 0,8902 de F1 en el conjunto de test. Es relevante como referencia ligera y de licencia MIT para tareas de similitud semántica en portugués brasileño, desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT soporta hasta 8192 tokens en su versión base, no confirmado en este ajuste) |
| Tipos de cuantizacion | no disponible (pesos en fp16/safetensors) |
| Idiomas soportados | portugués (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de NorBERTo-base, un encoder de la familia ModernBERT preentrenado en portugués por Itau-Unibanco. Sobre esa base se añade una cabeza de clasificación de secuencias para la tarea MRPC, que recibe pares de textos y produce una etiqueta binaria (PARAPHRASE / NOT_PARAPHRASE).

El ajuste fino se realizó con la API Trainer de Transformers durante 3 épocas, con batch size de entrenamiento y evaluación de 32, precisión fp16, evaluación y guardado cada 50 pasos, y 2 workers en el DataLoader. El checkpoint seleccionado fue el 200. El entrenamiento se ejecutó en una NVIDIA L4 vía Google Colab CLI. El resto de hiperparámetros son los valores por defecto de Transformers Trainer. No se documenta el número de tokens de entrenamiento ni si hubo técnicas adicionales como RLHF o DPO (no aplicables en este tipo de encoder).

## Capacidades

- Clasificación binaria de pares de frases en portugués: paráfrasis frente a no paráfrasis.
- Detección de similitud semántica entre dos textos cortos.
- Inferencia con la API `pipeline` de Transformers en modo `text-classification` con `text_pair`.
- Compatible con Text Embeddings Inference y endpoints compatibles (según tags del Hub).
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Deduplicación de preguntas frecuentes: comparar pares de preguntas de usuarios en portugués para detectar duplicados semánticos antes de almacenarlas en una base de conocimiento, aprovechando su salida binaria de paráfrasis.
- Agrupación de titulares o noticias: detectar titulares que describen el mismo evento con redacciones distintas, usando el modelo como filtro previo a un clustering más costoso.
- Detección de contenido duplicado en foros o comentarios: comparar pares de mensajes para señalar repeticiones o spam semántico en portugués brasileño.
- Validación de traducciones o reformulaciones: comprobar si una frase reescrita mantiene el significado de la original en flujos editoriales o de generación aumentada.
- Búsqueda semántica ligera en catálogos: puntuar pares consulta-documento cortos como señal de relevancia en un pipeline de recuperación de baja latencia.
- Filtrado previo en sistemas de preguntas y respuestas: descartar pares de pregunta y respuesta candidata que no son equivalentes antes de pasar a un modelo generativo más grande.

## Benchmarks y rendimiento

| Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| PORTULAN ExtraGLUE MRPC (PT-BR), config mrpc_pt-BR | test | Accuracy | 0,8504 | No |
| PORTULAN ExtraGLUE MRPC (PT-BR), config mrpc_pt-BR | test | F1 | 0,8902 | No |

Los resultados son los declarados por el autor en el model-index de la model card. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 300-400 MB para los pesos (149,6 M de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en NVIDIA L4. Funciona en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (`pipeline`), Text Embeddings Inference (según tags del Hub), y exportación a ONNX o cuantización dinámica con las herramientas estándar de Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy MRPC PT-BR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NorBERTo-base-extraglue-mrpc | 149,6 M | no disponible | 0,8504 | MIT | Hugging Face |
| Itau-Unibanco/NorBERTo-base | no disponible | no disponible | no disponible (modelo base sin ajuste MRPC) | no disponible | Hugging Face |
| Otros modelos ajustados en PORTULAN ExtraGLUE MRPC | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa claramente comparable en la información disponible es el modelo base NorBERTo-base, que no está ajustado específicamente para MRPC. No se dispone de datos de otros modelos ajustados a la misma tarea en portugués.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea de paráfrasis MRPC en portugués; no es un modelo generativo ni un encoder de propósito general listo para otras tareas sin reajuste.
- Los resultados de benchmark no están verificados (`verified: false`); proceden del autor y no han sido reproducidos de forma independiente.
- El ajuste fino es muy corto (3 épocas, checkpoint 200) y con hiperparámetros por defecto, lo que puede limitar el rendimiento fuera del dominio de MRPC.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en pares ambiguos o con negación, ironía o cambios de dominio.
- No se documenta el comportamiento con textos largos ni la longitud máxima efectiva de entrada en este ajuste concreto.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base NorBERTo-base (no detalladas en la información disponible).
- El modelo tiene 79 descargas y 0 likes en el Hub, por lo que su validación en producción es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/jidoren/NorBERTo-base-extraglue-mrpc
- Modelo base: https://huggingface.co/Itau-Unibanco/NorBERTo-base
- Dataset PORTULAN/extraglue: https://huggingface.co/datasets/PORTULAN/extraglue
- Imagen de pérdidas de entrenamiento/evaluación: https://cdn-uploads.huggingface.co/production/uploads/69a716eb49a0eabcfbdba7a9/cuoFJYNE1LGTn6ICqQkm_.png
- Imagen de métricas de evaluación: https://cdn-uploads.huggingface.co/production/uploads/69a716eb49a0eabcfbdba7a9/Ttxl8gdlgLe4S1RuQtdTZ.png
- Imagen de métricas de evaluación (2): https://cdn-uploads.huggingface.co/production/uploads/69a716eb49a0eabcfbdba7a9/OuZnSy7bpfkLCR7ziABhq.png
