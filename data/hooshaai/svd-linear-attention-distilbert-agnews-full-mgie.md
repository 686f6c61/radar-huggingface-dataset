# Hooshaai/svd-linear-attention-distilbert-agnews-full-mgie

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-mgie` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased` sobre el que se ha aplicado una etapa de compresión post-entrenamiento denominada "mgie", consistente en la factorización mediante descomposición en valores singulares (SVD) de las proyecciones de atención lineal (Q, K, V y O). El autor es Hooshaai y el modelo se publica bajo licencia MIT con pesos en PyTorch.

La arquitectura subyacente es DistilBERT: 6 capas de transformer, 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros en su versión densa original. El objetivo declarado es reducir la huella estructurada del modelo manteniendo la representación, mediante asignación simétrica de valores singulares (raíz de sigma) para preservar la estabilidad numérica en FP16.

El modelo está etiquetado para la tarea de clasificación de texto (presumiblemente sobre AG News, según el identificador del repositorio) y para inglés. La relevancia actual es limitada: el repositorio no presenta métricas medidas, el tamaño declarado es de 0,0 GB, no tiene descargas ni "likes", y la propia model card deja la mayoría de valores de rendimiento como "N/A". Debe tratarse como un experimento de compresión más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 en el modelo denso de referencia; el recuento tras la factorización no está disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt` según la model card); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, inicializado desde `distilbert/distilbert-base-uncased`. Sobre ese backbone se aplica una etapa de compresión post-entrenamiento llamada "mgie" que factoriza las proyecciones Q, K, V y O mediante descomposición en valores singulares, con un rango adaptativo y una asignación simétrica de la raíz de los valores singulares para mantener la estabilidad numérica en FP16. La model card describe el resultado como "linear attention" y "efficient-transformers", aunque no queda claro si se sustituye la atención softmax por una atención lineal real o solo se factorizan sus proyecciones.

No se detallan los datos de entrenamiento: el dataset declarado es `glue` en las etiquetas, pero el nombre del repositorio sugiere AG News. No se especifica número de tokens, composición del conjunto, ni si hubo fine-tuning con RLHF o DPO (poco probable en un modelo de clasificación). El artículo citado en la model card ("Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", 2026) no tiene referencia verificable en la información proporcionada.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Inferencia sobre secuencias de hasta 512 tokens (límite típico de DistilBERT).
- Compatible con `transformers` y con `text-embeddings-inference` según las etiquetas.
- No se declaran capacidades de generación, razonamiento, código, matemáticas, visión ni audio.
- No se declara soporte de tool calling, function calling ni agentes.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Clasificación de titulares de noticias por categoría (AG News): el modelo puede asignar una de las cuatro categorías típicas (mundo, deportes, negocios, ciencia/tecnología) a titulares y descripciones cortas, aprovechando su ventana de 512 tokens.
- Moderación de contenido en foros: clasificación binaria o multiclase de mensajes en inglés para filtrar spam o toxicidad, siempre que se haya fine-tuneado para esa tarea concreta.
- Enrutado de tickets de soporte: asignar automáticamente una categoría a tickets cortos en inglés antes de pasarlos a un agente humano.
- Análisis de sentimiento en reseñas: clasificación de reseñas de producto o comentarios en inglés con un coste de inferencia bajo (6 capas, 66 M de parámetros).
- Etiquetado masivo de corpus: procesar grandes volúmenes de documentos en inglés para preclasificarlos antes de un análisis más profundo, gracias al reducido tamaño del modelo.
- Experimentación en compresión de modelos: servir como referencia para reproducir la factorización SVD de proyecciones de atención y medir el impacto en precisión frente al DistilBERT denso.
- Detección de intención en asistentes conversacionales: clasificar la intención del usuario en inglés en un primer paso de un pipeline de diálogo.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero la mayoría de los valores están marcados como "N/A". Los únicos datos numéricos son los de la línea base densa:

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD / descomposición | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks medidos en la información disponible. El ratio de compresión de 1,00x sugiere que la factorización no reduce el número de parámetros de forma efectiva, lo que contradice el objetivo declarado de compresión.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso declara 420 MB de VRAM pico; el valor tras la factorización no está disponible.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para un modelo de 66 M de parámetros en FP32; en FP16 bastaría con menos de 500 MB.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `transformers` (según la model card), `text-embeddings-inference` (según las etiquetas). No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card deja el throughput como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-mgie | 66,9 M (denso de referencia) | 512 tokens (DistilBERT) | Clasificación de texto | MIT | Hugging Face, 0 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Clasificación / MLM | Apache 2.0 | Hugging Face, ampliamente usado |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Clasificación / MLM | Apache 2.0 | Hugging Face, ampliamente usado |
| FacebookAI/roberta-base | 125 M | 512 tokens | Clasificación / MLM | MIT | Hugging Face, ampliamente usado |

Frente a `distilbert-base-uncased`, el modelo comparte arquitectura y número de parámetros densos, pero añade una factorización SVD sin métricas verificadas. Frente a BERT base y RoBERTa base, es más pequeño (66,9 M frente a 110 M y 125 M) pero con menor rendimiento esperado en tareas generales de clasificación.

## Limitaciones y advertencias

- La model card no reporta métricas medidas: accuracy, F1, parámetros tras la factorización, VRAM y throughput aparecen como "N/A". No hay evidencia verificable de que la compresión preserve el rendimiento.
- El ratio de compresión declarado es 1,00x, lo que sugiere que la factorización no reduce el tamaño del modelo de forma efectiva.
- El repositorio tiene 0 descargas y 0 "likes", y un tamaño declarado de 0,0 GB, lo que plantea dudas sobre si los pesos están realmente publicados.
- Solo soporta inglés; no hay capacidades multilingües.
- La ventana de contexto está limitada a 512 tokens (límite de DistilBERT).
- El dataset declarado en las etiquetas es `glue`, pero el nombre del repositorio indica AG News; la tarea exacta de fine-tuning no está clara.
- La referencia al artículo de 2026 no es verificable en la información proporcionada.
- Licencia MIT: permite uso comercial, pero al derivar de `distilbert-base-uncased` (Apache 2.0) conviene revisar las obligaciones de atribución de la licencia base.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de clasificación, pero sí existe riesgo de clasificaciones erróneas si el dominio de uso difiere del de entrenamiento.
- No se declara soporte para cuantización ni para motores de inferencia distintos de `transformers` y `text-embeddings-inference`.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-mgie
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
