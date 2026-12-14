# mginesti/classificador-GuiaCat

## Resumen

`mginesti/classificador-GuiaCat` es un modelo de clasificación de texto en catalán obtenido mediante fine-tuning de `projecte-aina/roberta-base-ca-v2`, un encoder tipo RoBERTa entrenado específicamente para catalán por el Projecte AINA. El modelo está publicado en Hugging Face por el usuario mginesti bajo licencia Apache 2.0 y sigue el pipeline estándar de `text-classification` de la librería Transformers.

El modelo resuelve una tarea de clasificación supervisada sobre textos en catalán, presumiblemente relacionada con la GuiaCat (guía de categorización), aunque la model card no detalla el dominio ni el número de clases. Con 124.647.173 parámetros, se trata de un encoder de tamaño base (aproximadamente 125 millones de parámetros), adecuado para tareas de clasificación con requisitos de cómputo moderados.

Su relevancia radica en que amplía el ecosistema de modelos en catalán con un clasificador ajustado y listo para usar, aunque la documentación disponible es mínima y el modelo no presenta métricas de benchmark publicadas más allá de la precisión en validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer) |
| Parametros totales | 124.647.173 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base entrenado en catalán) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `projecte-aina/roberta-base-ca-v2`, un encoder RoBERTa de tamaño base entrenado para catalán. La arquitectura es un transformer bidireccional de tipo encoder, con 124.647.173 parámetros, lo que corresponde a la configuración estándar de RoBERTa-base (12 capas, dimensión oculta 768, 12 cabezas de atención).

El entrenamiento se realizó con el `Trainer` de Transformers durante 3 épocas, con un `learning_rate` de 5e-05, `train_batch_size` y `eval_batch_size` de 16, semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, y un scheduler lineal. El dataset de entrenamiento no está especificado en la model card ("unknown dataset"). Los resultados de validación muestran una pérdida de 0.6200 y una precisión de 0.752 en la última época, con una progresión de precisión de 0.736 (época 1) a 0.748 (época 2) y 0.752 (época 3).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos encoder de clasificación).

## Capacidades

- Clasificación de texto en catalán (pipeline `text-classification`).
- Generación de etiquetas de clase para textos de entrada, presumiblemente relacionadas con la GuiaCat.
- Inferencia mediante Transformers y compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles explícitamente; el modelo base está entrenado en catalán.

## Casos de uso

- Clasificación de documentos en catalán: el modelo puede asignar categorías a textos en catalán en pipelines de procesamiento documental, aprovechando su naturaleza de encoder de clasificación.
- Moderación de contenido en catalán: puede utilizarse para etiquetar textos según categorías predefinidas en flujos de moderación, siempre que las clases del modelo se ajusten al dominio.
- Enrutamiento de consultas en atención al cliente: clasificar mensajes entrantes en catalán para dirigirlos al departamento o cola adecuada.
- Etiquetado automático de contenidos editoriales: asignar categorías temáticas a artículos o entradas de blog en catalán para su organización.
- Análisis de sentimiento o intención (si las clases del modelo lo permiten): procesar reseñas o comentarios en catalán para extraer la categoría correspondiente.
- Clasificación de tickets de soporte: integrar el modelo en un sistema de gestión de incidencias para categorizar tickets en catalán y priorizar su resolución.
- Filtrado de spam o contenido no deseado en catalán: usar el modelo como clasificador binario o multiclase dentro de un pipeline de filtrado.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en la model card durante el entrenamiento:

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Validation loss | 0.6757 | 0.6017 | 0.6200 |
| Accuracy | 0.736 | 0.748 | 0.752 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.5 GB en precisión completa (fp32) para los 124.6M de parámetros; alrededor de 0.25 GB en fp16/bf16; menos de 0.2 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: Transformers, `text-embeddings-inference`, endpoints compatibles; también es posible exportarlo a ONNX o cuantizarlo para despliegue en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mginesti/classificador-GuiaCat | 124.6M | no disponible | Accuracy 0.752 (validación) | Apache 2.0 | Hugging Face |
| projecte-aina/roberta-base-ca-v2 | ~125M | no disponible | no disponible | no disponible | Hugging Face |
| Modelos de clasificación en catalán de Projecte AINA | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la información sobre modelos comparables es limitada.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), por lo que faltan detalles sobre el dataset, las clases y el dominio de aplicación.
- El dataset de entrenamiento es desconocido, lo que impide evaluar sesgos o cobertura.
- Riesgo de alucinación: al ser un modelo de clasificación, no genera texto libre, pero puede asignar etiquetas incorrectas en dominios fuera de su distribución de entrenamiento.
- La precisión de validación (0.752) es moderada; conviene validar el modelo en el dominio concreto de uso antes de desplegarlo en producción.
- No se especifican los idiomas soportados; aunque el modelo base es de catalán, no hay confirmación explícita.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base (`projecte-aina/roberta-base-ca-v2`) por si impone condiciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mginesti/classificador-GuiaCat
- Modelo base: https://huggingface.co/projecte-aina/roberta-base-ca-v2
