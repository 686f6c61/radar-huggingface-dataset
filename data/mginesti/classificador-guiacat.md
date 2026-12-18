# mginesti/classificador-GuiaCat

## Resumen

`mginesti/classificador-GuiaCat` es un modelo de clasificación de texto en catalán obtenido mediante ajuste fino (fine-tuning) de `projecte-aina/roberta-base-ca-v2` sobre el conjunto de datos `projecte-aina/GuiaCat`. Lo publica el usuario `mginesti` en Hugging Face y está pensado para tareas de clasificación de texto (pipeline `text-classification`), presumiblemente relacionadas con el corpus GuiaCat, un recurso del proyecto AINA orientado a contenidos de guías y documentación en catalán.

Se trata de un modelo encoder de tipo RoBERTa con 124.647.173 parámetros de pesos completos, entrenado durante 3 épocas con un learning rate de 5e-05, batch de 16 y semilla 42, alcanzando una accuracy de 0,752 y una pérdida de validación de 0,6200 en el conjunto de evaluación. Su relevancia es acotada: es un modelo pequeño, de nicho lingüístico (catalán) y de propósito específico, útil como componente de clasificación dentro de pipelines en catalán, no como modelo generativo generalista.

La licencia es Apache 2.0, lo que permite uso comercial y modificación, y el repositorio ocupa 0,5 GB en formato safetensors, compatible con `transformers` y con `text-embeddings-inference` según las etiquetas del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer), base `projecte-aina/roberta-base-ca-v2` |
| Parametros totales | 124.647.173 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del tokenizador del modelo base; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible en metadatos; el modelo base es de catalán |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `projecte-aina/roberta-base-ca-v2`, un encoder RoBERTa preentrenado para catalán por el proyecto AINA. La tarea añadida es clasificación de texto, con una cabeza de clasificación sobre la representación del token de clasificación. El entrenamiento se realizó con `transformers` (versión 5.27.1), PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3, usando el optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal, 3 épocas, batch de entrenamiento y evaluación de 16 y semilla 42.

No se documenta en la model card el número de tokens de entrenamiento, la composición del dataset `projecte-aina/GuiaCat`, ni si hubo técnicas de regularización o aumentación de datos. Tampoco se indica el número de clases ni el esquema de etiquetas del clasificador, datos imprescindibles para interpretar la accuracy de 0,752. No hay innovaciones técnicas destacables más allá del ajuste fino estándar.

## Capacidades

- Clasificación de texto en catalán (pipeline `text-classification`).
- Inferencia sobre secuencias de texto mediante `transformers` y compatibilidad declarada con `text-embeddings-inference` y endpoints.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del catalán del modelo base.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de documentos de guías en catalán: el modelo puede etiquetar fragmentos de texto del dominio GuiaCat en categorías predefinidas, integrándose en un pipeline de procesamiento documental con `transformers`.
- Moderación o filtrado de contenido en catalán: como clasificador binario o multietiqueta de textos, útil para descartar o priorizar entradas en un flujo de revisión.
- Enrutamiento de consultas en un asistente en catalán: clasificar la intención o el tema de una consulta antes de enviarla a un modelo generativo o a una base de conocimiento, reduciendo coste computacional.
- Etiquetado asistido de corpus: preanotar grandes volúmenes de texto en catalán para su posterior revisión humana, aprovechando el bajo coste de inferencia de un encoder de 125M de parámetros.
- Análisis de sentimiento o temática en reseñas y foros en catalán: el modelo puede ajustarse o usarse como base para tareas de clasificación de opiniones si las etiquetas coinciden con las del entrenamiento.
- Detección de categorías en formularios o tickets: clasificación rápida de texto corto en catalán en entornos con recursos limitados, dado que el modelo cabe en GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación):

| Metrica | Valor |
|---|---|
| Accuracy | 0,752 |
| Validation loss | 0,6200 |

Evolución durante el entrenamiento:

| Epoca | Step | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 297 | 0,6757 | 0,736 |
| 2 | 594 | 0,6017 | 0,748 |
| 3 | 891 | 0,6200 | 0,752 |

El bloque `model-index` del autor está vacío (`results: []`), por lo que no hay comparación con otros modelos en la información disponible. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos más overhead de activaciones; en fp16/bf16 alrededor de 0,25 GB.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) y también en CPU para volúmenes moderados.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4 para servir lotes grandes; para uso puntual, cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline de clasificación), `text-embeddings-inference` (según etiquetas del Hub), y servidores de inferencia compatibles con endpoints. No se documenta soporte explícito de llama.cpp, Ollama o vLLM para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (125M parámetros) se espera inferencia de milisegundos por lote en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mginesti/classificador-GuiaCat | 124,6M | no disponible | Accuracy 0,752 (eval. propia) | Apache 2.0 | Hugging Face |
| projecte-aina/roberta-base-ca-v2 | ~125M (base) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Modelos de clasificación en catalán de projecte-aina (p. ej. variantes fine-tuned) | ~125M | no disponible | no disponible | no disponible | Hugging Face |

La comparación cuantitativa con alternativas no está disponible porque la model card no publica resultados frente a otros modelos y el `model-index` está vacío. La alternativa más directa es el propio modelo base `projecte-aina/roberta-base-ca-v2`, del que este modelo hereda arquitectura y tokenizador.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), por lo que faltan detalles sobre el dataset, las clases y el uso previsto.
- No se especifica el número de clases ni el esquema de etiquetas, lo que impide interpretar la accuracy de 0,752 sin conocer la línea base (por ejemplo, un clasificador trivial).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- El modelo está orientado al catalán; su rendimiento en otros idiomas no está documentado y previsiblemente será pobre.
- Sesgos conocidos: no documentados; al derivar de un corpus específico (GuiaCat), puede heredar sesgos de ese dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Para producción: conviene validar el modelo en el dominio objetivo y revisar el tokenizador y la longitud máxima de secuencia del modelo base antes de desplegarlo.
- El modelo tiene 43 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mginesti/classificador-GuiaCat
- Modelo base: https://huggingface.co/projecte-aina/roberta-base-ca-v2
- Dataset: https://huggingface.co/datasets/projecte-aina/GuiaCat
