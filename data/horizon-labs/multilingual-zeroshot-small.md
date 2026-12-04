# Horizon-Labs/multilingual-zeroshot-small

## Resumen

Multilingual Zero-Shot Classifier (small) es un modelo de clasificación zero-shot multilingüe desarrollado por Horizon-Labs. Se trata de un fine-tuning del modelo base jhu-clsp/mmBERT-small, un transformer de arquitectura ModernBERT con 140.642.306 parámetros, especializado en inferencia de lenguaje natural (NLI) para permitir clasificar texto en cualquier conjunto de etiquetas definido por el usuario sin entrenamiento previo.

El modelo resuelve el problema de la clasificación de texto multilingüe sin datos etiquetados: dado un texto en cualquiera de los más de 30 idiomas soportados y una lista de etiquetas candidatas en inglés, devuelve la puntuación de entailment para cada etiqueta. Es relevante porque ofrece una alternativa comercialmente limpia (licencia Apache-2.0, entrenada solo con datos de uso comercial permitido) a modelos como facebook/bart-large-mnli, con un tamaño reducido y una ventana de contexto de 8.000 tokens (aunque el fine-tuning se realizó hasta 1.024 tokens).

El modelo se distribuye con pesos en safetensors y ONNX, lo que facilita su despliegue tanto en servidores como en CPU y en el navegador mediante transformers.js. Forma parte de la colección de modelos abiertos de Horizon Labs orientada a guardas de entrada/salida para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens (fine-tuning hasta 1.024 tokens) |
| Tipos de cuantizacion | no disponible (se incluyen pesos ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | multilingual, en, de, fr, es, pt, it, nl, pl, ru, uk, cs, tr, ar, fa, he, hi, bn, zh, ja, ko, vi, id, th, sw, el |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-small, una variante de ModernBERT de 141M parámetros. ModernBERT es una arquitectura transformer encoder-only que incorpora mejoras de eficiencia respecto a BERT clásico, como atención con rotatory positional embeddings (RoPE) y alternancia entre atención local y global, lo que permite ventanas de contexto más largas. El modelo se ha fine-tuneado para la tarea de NLI (natural language inference), con dos etiquetas de salida: `not_entailment` (0) y `entailment` (1). Para la clasificación zero-shot, se puntúa si el texto implica la hipótesis "This example is {label}." (o la plantilla que defina el usuario).

Los datos de entrenamiento incluyen los conjuntos nyu-mll/multi_nli, stanfordnlp/snli, alisawuffles/WANLI y Horizon-Labs/multilingual-zeroshot-synthetic (datos sintéticos propios). El autor indica explícitamente que se entrenó solo con datos que permiten uso comercial, excluyendo XNLI, ANLI y otros conjuntos con licencias no comerciales. No se detalla en la información proporcionada el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables típicamente a un encoder de clasificación). Como innovación destacable, el modelo incluye exportación ONNX para CPU y navegador, y su ventana de contexto de 8.000 tokens supera la de los encoders NLI habituales.

## Capacidades

- Clasificación zero-shot de texto en más de 30 idiomas con etiquetas definidas por el usuario en inglés.
- Clasificación multi-etiqueta (`multi_label=True`) para casos en los que varias etiquetas aplican simultáneamente.
- Soporte de plantillas de hipótesis personalizadas (`hypothesis_template`) para adaptar la tarea (por ejemplo, "The user wants to {}.").
- Uso como modelo NLI genérico: se puede pasar `text` y `text_pair` a un pipeline de `text-classification`.
- Capacidades multilingües amplias: inglés, alemán, francés, español, portugués, italiano, neerlandés, polaco, ruso, ucraniano, checo, turco, árabe, persa, hebreo, hindi, bengalí, chino, japonés, coreano, vietnamita, indonesio, tailandés, suajili y griego, entre otros.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de clasificación.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar mensajes entrantes de clientes en categorías como "refund request", "shipping question" o "account problem" en cualquier idioma, usando etiquetas en inglés y texto en el idioma del cliente, sin necesidad de entrenar un clasificador por idioma.
- Moderación de contenido multilingüe: detectar si un texto pertenece a categorías como "hate speech", "spam" o "safe" en decenas de idiomas, aprovechando la ventana de contexto de 8.000 tokens para analizar mensajes largos.
- Clasificación de intenciones en asistentes conversacionales: identificar la intención del usuario (por ejemplo, "set an alarm", "play music", "weather") con una plantilla de hipótesis adaptada, útil en sistemas de voice assistants multiidioma.
- Etiquetado de noticias y contenidos editoriales: asignar secciones temáticas ("politics", "sports", "business", "science and technology") a artículos en varios idiomas sin un conjunto de entrenamiento específico.
- Análisis de sentimiento y emociones: clasificar reseñas de productos o comentarios en redes sociales en categorías de sentimiento o emoción, con soporte multi-etiqueta cuando un texto expresa varias emociones.
- Filtrado y guardas de entrada en pipelines de agentes: como parte de la colección agent-i-o-guards, clasificar entradas de usuario para detectar peticiones fuera de dominio o riesgos antes de pasarlas a un LLM.
- Procesamiento en el navegador o en el borde: gracias a los pesos ONNX y transformers.js, clasificar texto en el cliente sin enviar datos a un servidor, útil para aplicaciones con requisitos de privacidad.
- Clasificación de documentos largos: con 8.000 tokens de contexto, se pueden clasificar informes, contratos o hilos de conversación completos sin truncar.

## Benchmarks y rendimiento

Datos de evaluación publicados por el autor (precisión, etiqueta única, plantillas en inglés):

| Benchmark | Este modelo (141M) | Base (308M) | Large (568M) | bge-m3-zeroshot-v2.0-c (568M) | mDeBERTa-v3-base-xnli (278M) | xlm-roberta-large-xnli (560M) |
|---|---|---|---|---|---|---|
| MASSIVE intents (60 etiquetas), 16 idiomas | 0.418 | 0.505 | 0.535 | 0.411 | 0.351 | 0.404 |
| MTOP intents (88 etiquetas), 6 idiomas | 0.350 | 0.420 | 0.424 | 0.303 | 0.353 | 0.386 |
| SIB-200 topics (7 etiquetas), 16 idiomas | 0.797 | 0.826 | 0.834 | 0.782 | 0.654 | 0.526 |

Precisión por idioma (media de MASSIVE y SIB-200):

| Idioma | Este modelo | Base (308M) | Large (568M) |
|---|---|---|---|
| Inglés | 0.681 | 0.713 | 0.716 |
| Alemán | 0.600 | 0.675 | 0.685 |
| Francés | 0.653 | 0.703 | 0.704 |
| Español | 0.596 | 0.645 | 0.658 |
| Portugués | 0.640 | 0.692 | 0.679 |
| Ruso | 0.633 | 0.671 | 0.663 |
| Polaco | 0.639 | 0.679 | 0.712 |
| Turco | 0.592 | 0.671 | 0.680 |
| Árabe | 0.554 | 0.620 | 0.666 |
| Hindi | 0.563 | 0.641 | 0.675 |

Nota del autor: en SIB-200 y en algunas filas de MASSIVE los nombres de etiqueta coinciden con taxonomías genéricas vistas en los datos sintéticos de entrenamiento, por lo que esas filas no son estrictamente zero-shot respecto a los nombres de etiqueta. Los conjuntos MASSIVE, Banking77, MTOP y XNLI no se usaron en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 141M parámetros, en fp32 ocupa aproximadamente 0,56 GB, en fp16 unos 0,28 GB y en int8 unos 0,14 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 y H100, aunque para este tamaño las GPU de gama alta no aportan ventajas significativas frente a una GPU consumer.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (pipeline `zero-shot-classification`), ONNX Runtime, transformers.js para el navegador, y servidores de inferencia compatibles con endpoints (el tag `endpoints_compatible` está presente). No se mencionan vLLM, llama.cpp ni Ollama, que no son adecuados para un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que es "pequeño y rápido" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Comercial | Notas |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-zeroshot-small | 141M | 8.000 tokens | Apache-2.0 | Sí | Multilingüe, ONNX, entrenado solo con datos comerciales |
| Horizon-Labs/multilingual-zeroshot-base | 308M | no disponible | no disponible | no disponible | Variante mayor del mismo autor, mejores resultados en benchmarks |
| Horizon-Labs/multilingual-zeroshot-large | 568M | no disponible | no disponible | no disponible | Variante mayor del mismo autor |
| bge-m3-zeroshot-v2.0-c | 568M | no disponible | no disponible | Sí | Buen rendimiento en MASSIVE y MTOP, superado en SIB-200 por este modelo |
| mDeBERTa-v3-base-xnli | 278M | no disponible | no disponible | no disponible | Entrenado con XNLI; menor rendimiento en los benchmarks del autor |
| xlm-roberta-large-xnli | 560M | no disponible | no disponible | no disponible | Entrenado con XNLI; menor rendimiento en los benchmarks del autor |

## Limitaciones y advertencias

- Las etiquetas y la plantilla de hipótesis deben estar en inglés; el texto puede estar en cualquier idioma soportado. Esto limita su uso si se necesitan etiquetas en otros idiomas.
- El fine-tuning se realizó con secuencias de hasta 1.024 tokens, aunque la arquitectura soporta 8.000; el rendimiento en textos muy largos puede degradarse.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas: las puntuaciones de entailment no son probabilidades calibradas y pueden ser engañosas con etiquetas ambiguas o solapadas.
- Sesgos conocidos: no se detallan en la información proporcionada; al entrenarse con MultiNLI, SNLI, WANLI y datos sintéticos, puede heredar sesgos de esos corpus (por ejemplo, dominancia del inglés en la composición).
- Limitaciones de idioma: aunque soporta más de 30 idiomas, el rendimiento varía notablemente (por ejemplo, 0,681 en inglés frente a 0,554 en árabe en la media de MASSIVE y SIB-200).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor advierte que se excluyeron conjuntos no comerciales; conviene verificar la procedencia de los datos sintéticos si se requiere cumplimiento estricto.
- En producción, la precisión en tareas con muchas etiquetas (MASSIVE con 60 etiquetas: 0,418; MTOP con 88 etiquetas: 0,350) es modesta y puede requerir umbrales ajustados o validación humana.
- El tag `§` del autor advierte que algunas filas de benchmark no son estrictamente zero-shot respecto a los nombres de etiqueta, lo que puede inflar la percepción de rendimiento en taxonomías genéricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-small
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot
- Leaderboard de clasificación zero-shot multilingüe: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot-leaderboard
- Colección de modelos abiertos de Horizon Labs: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Código fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
