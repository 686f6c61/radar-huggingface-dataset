# Horizon-Labs/multilingual-zeroshot-small

## Resumen
Horizon-Labs/multilingual-zeroshot-small es un modelo de clasificación zero-shot multilingüe desarrollado por Horizon Labs, afinado sobre jhu-clsp/mmBERT-small (arquitectura ModernBERT multilingüe) con 140.642.306 parámetros. Resuelve el problema de clasificar texto en etiquetas arbitrarias definidas en tiempo de inferencia sin entrenamiento adicional, en más de 30 idiomas, con un tamaño aproximado de 141M de parámetros.

Su relevancia radica en tres factores concretos: licencia Apache-2.0 con datos de entrenamiento que el autor declara utilizables comercialmente (sin XNLI, ANLI ni otros conjuntos no comerciales), una ventana de contexto de 8.000 tokens (aunque el ajuste se realizó hasta 1.024 tokens) y distribución en safetensors y ONNX, lo que permite ejecución en CPU y en navegador mediante transformers.js. Está pensado como alternativa ligera y multilingüe a facebook/bart-large-mnli dentro del pipeline zero-shot-classification de transformers, para tareas de filtrado, enrutamiento y moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT multilingüe (mmBERT) para clasificación de pares de secuencias tipo NLI |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens de ventana; fine-tuning realizado hasta 1.024 tokens |
| Tipos de cuantizacion | ONNX incluido para CPU y navegador; cuantizaciones adicionales no disponibles |
| Idiomas soportados | multilingüe, en, de, fr, es, pt, it, nl, pl, ru, uk, cs, tr, ar, fa, he, hi, bn, zh, ja, ko, vi, id, th, sw, el (26 códigos de idioma listados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura ModernBERT del backbone mmBERT-small de jhu-clsp, con 141M de parámetros, y produce dos logits de clasificación (`not_entailment` = 0, `entailment` = 1). Funciona como un clasificador NLI: para cada etiqueta candidata se puntúa si el texto implica la hipótesis generada a partir de una plantilla configurable (`hypothesis_template`), con `multi_label=False` o `True` según se quiera etiqueta única o múltiple.

Los datos de entrenamiento proceden de nyu-mll/multi_nli, stanfordnlp/snli, alisawuffles/WANLI y Horizon-Labs/multilingual-zeroshot-synthetic, un conjunto sintético que según el autor incluye taxonomías genéricas de etiquetas (temas, secciones de prensa, temas de preguntas y respuestas, emociones, sentimiento). La model card declara que no se emplearon XNLI, ANLI u otros conjuntos con licencias no comerciales. No se detalla el número de tokens de entrenamiento, la composición porcentual del dataset ni si hubo RLHF o DPO; no disponible.

## Capacidades
- Clasificación zero-shot de texto en etiquetas arbitrarias definidas por el usuario, sin reentrenamiento.
- Clasificación multi-etiqueta (`multi_label=True`) cuando varias categorías aplican al mismo texto, y clasificación de etiqueta única por defecto.
- Uso NLI directo: con `text` y `text_pair` en un pipeline `text-classification` se obtienen las puntuaciones de implicación.
- Plantillas de hipótesis personalizables mediante `hypothesis_template` (por ejemplo, "The user wants to {}.") para tareas específicas.
- Multilingüe: el texto puede estar en cualquiera de los idiomas listados; las etiquetas y la plantilla de hipótesis se mantienen en inglés.
- Ejecución en navegador y CPU mediante ONNX y transformers.js.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso
- Enrutamiento de tickets de atención al cliente: clasificar un mensaje entrante en categorías como "refund request", "shipping question" o "account problem" sin entrenamiento por idioma, aprovechando que el texto puede estar en castellano, alemán o japonés con etiquetas en inglés y ventanas de hasta 8.000 tokens para hilos largos.
- Moderación y filtrado de contenido en comunidades multilingües: aplicar etiquetas de política a mensajes en 30 idiomas con un modelo de 141M parámetros ejecutable en CPU, lo que reduce el coste frente a un modelo generativo de igual cobertura.
- Análisis de reseñas de producto con clasificación multi-etiqueta: detectar simultáneamente quejas sobre batería, pantalla, precio y cámara en reseñas en varios idiomas usando `multi_label=True`.
- Clasificación de noticias y secciones editoriales: asignar temas (política, deportes, ciencia y tecnología) a titulares y cuerpos de texto en distintos idiomas con plantillas específicas como "This text is about {}.".
- Detección de intenciones en asistentes de voz o chat: mapear enunciados a un conjunto cerrado de intenciones (poner alarma, reproducir música, consultar el tiempo) con plantillas adaptadas al dominio, ejecutable en el cliente vía transformers.js.
- Etiquetado previo en pipelines de anotación: preclasificar grandes volúmenes de documentos antes de una revisión humana, empleando el modelo como primera pasada con coste bajo y umbral configurable.
- Filtro de entrada en sistemas de agentes: descartar o enrutar solicitudes según su temática antes de invocar modelos mayores, reduciendo el consumo de tokens en las etapas posteriores.

## Benchmarks y rendimiento
Resultados de precisión en etiqueta única (`multi_label=False`), con plantillas y etiquetas en inglés para todos los idiomas y el mismo script para todos los modelos.

| Benchmark | este modelo (141M) | base (308M) | large (568M) | bge-m3-zeroshot-v2.0-c (568M) | mDeBERTa-v3-base-xnli (278M) | xlm-roberta-large-xnli (560M) | bge-m3-zeroshot-v2.0 (568M) † |
|---|---|---|---|---|---|---|---|
| MASSIVE intents (60 etiquetas), 16 idiomas | 0,418 | 0,505 | 0,535 | 0,411 | 0,351 | 0,404 | 0,611 |
| MTOP intents (88 etiquetas), 6 idiomas | 0,350 | 0,420 | 0,424 | 0,303 | 0,353 | 0,386 | 0,442 |
| SIB-200 topics (7 etiquetas), 16 idiomas § | 0,797 | 0,826 | 0,834 | 0,782 | 0,654 | 0,526 | 0,837 |

Medias por idioma de MASSIVE y SIB-200:

| Idioma | este modelo (141M) | base (308M) | large (568M) | bge-m3-zeroshot-v2.0-c (568M) | mDeBERTa-v3-base-xnli (278M) | xlm-roberta-large-xnli (560M) | bge-m3-zeroshot-v2.0 (568M) † |
|---|---|---|---|---|---|---|---|
| Inglés | 0,681 | 0,713 | 0,716 | 0,596 | 0,537 | 0,504 | 0,752 |
| Alemán | 0,600 | 0,675 | 0,685 | 0,607 | 0,527 | 0,472 | 0,748 |
| Francés | 0,653 | 0,703 | 0,704 | 0,617 | 0,526 | 0,487 | 0,753 |
| Español | 0,596 | 0,645 | 0,658 | 0,561 | 0,488 | 0,456 | 0,742 |
| Portugués | 0,640 | 0,692 | 0,679 | 0,585 | 0,491 | 0,446 | 0,713 |
| Ruso | 0,633 | 0,671 | 0,663 | 0,597 | 0,497 | 0,453 | 0,724 |
| Polaco | 0,639 | 0,679 | 0,712 | 0,640 | 0,533 | 0,486 | 0,756 |
| Turco | 0,592 | 0,671 | 0,680 | 0,605 | 0,491 | 0,455 | 0,713 |
| Árabe | 0,554 | 0,620 | 0,666 | 0,559 | 0,476 | 0,433 | 0,681 |
| Hindi | 0,563 | 0,641 | 0,675 | 0,589 | 0,511 | no disponible en la tabla | no disponible en la tabla |

† = entrenado parcialmente con datos de licencia no comercial (la variante comercial utilizable es la marcada con -c). § = nombres de etiquetas presentes en los datos sintéticos de entrenamiento del autor; en SIB-200 la superposición con el conjunto de etiquetas del benchmark es relevante, por lo que estas cifras no son estrictamente zero-shot respecto a los nombres de etiqueta. La model card indica que en CLINC150 unos 31 de los 150 nombres de intención aparecen en sus datos de entrenamiento, y que no se usaron los conjuntos de etiquetas de MASSIVE, Banking77, MTOP ni XNLI (salvo coincidencias casuales de uno o dos nombres).

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K por tratarse de un modelo de clasificación.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,56 GB en fp32 para 141M parámetros de pesos, alrededor de 0,28 GB en fp16 y del orden de 0,15 GB en cuantización de 8 bits (estimación basada en el tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta con más de 2 GB de VRAM es suficiente, incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100.
- Cabe holgadamente en cualquier GPU de consumo, incluidas las integradas con más de 1 GB de memoria disponible.
- Opciones de despliegue: pipeline `zero-shot-classification` o `text-classification` de transformers, ONNX Runtime (CPU o GPU), transformers.js en navegador, y endpoints compatibles del Hub (etiqueta endpoints_compatible). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI por ser un modelo de clasificación tipo encoder y no un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | MASSIVE (16 idiomas) | SIB-200 | Disponibilidad |
|---|---|---|---|---|---|---|
| Horizon-Labs/multilingual-zeroshot-small | 141M | 8.000 tokens (fine-tuning 1.024) | Apache-2.0 | 0,418 | 0,797 | transformers, ONNX, transformers.js |
| base (308M) de Horizon-Labs | 308M | no disponible | no disponible | 0,505 | 0,826 | según collection de Horizon Labs |
| large (568M) de Horizon-Labs | 568M | no disponible | no disponible | 0,535 | 0,834 | según collection de Horizon Labs |
| bge-m3-zeroshot-v2.0-c | 568M | no disponible | comercial (variante -c) | 0,411 | 0,782 | no disponible |
| mDeBERTa-v3-base-xnli | 278M | no disponible | no disponible | 0,351 | 0,654 | no disponible |
| xlm-roberta-large-xnli | 560M | no disponible | no disponible | 0,404 | 0,526 | no disponible |
| bge-m3-zeroshot-v2.0 | 568M | no disponible | entrenado parcialmente con datos no comerciales | 0,611 | 0,837 | no disponible |

La elección de este modelo frente a bge-m3-zeroshot-v2.0-c no se justifica por precisión (0,418 frente a 0,411 en MASSIVE, pero 0,797 frente a 0,782 en SIB-200 con nombres de etiqueta vistos en entrenamiento) sino por tamaño (141M frente a 568M), licencia Apache-2.0 y distribución ONNX/transformers.js. Frente a mDeBERTa-v3-base-xnli y xlm-roberta-large-xnli, la ganancia en MASSIVE es de 0,067 y 0,014 respectivamente, y en SIB-200 de 0,143 y 0,271; en cambio, queda por detrás de bge-m3-zeroshot-v2.0 (no comercial) en todos los benchmarks.

## Limitaciones y advertencias
- Riesgo de alucinación de etiquetas: al ser un modelo NLI, las puntuaciones de implicación no están calibradas de forma universal; conviene fijar umbrales por dominio y validar con datos propios.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el rendimiento varía de forma apreciable por idioma (0,554 en árabe frente a 0,681 en inglés), lo que implica un trato desigual entre lenguas.
- Idiomas: las etiquetas y la plantilla de hipótesis deben estar en inglés aunque el texto esté en otro idioma; no se ha evaluado el uso de etiquetas en el idioma del texto.
- Longitud: la ventana es de 8.000 tokens, pero el ajuste se realizó hasta 1.024 tokens, por lo que el comportamiento más allá de ese límite no está validado.
- Caveat de zero-shot: los datos sintéticos de entrenamiento contienen nombres de etiquetas que coinciden con los de varios benchmarks (Yahoo Answers y AG News de forma casi exacta, 31 de 150 intenciones de CLINC150, taxonomías de temas y sentimiento); sus resultados en esos conjuntos no deben presentarse como estrictamente zero-shot.
- Restricciones de licencia: Apache-2.0 permite uso comercial, y el autor declara que los datos de entrenamiento son comercialmente utilizables; aun así, la model card indica que no se usaron XNLI ni ANLI por sus licencias, y las variantes marcadas con ‡ de otros modelos tienen restricciones no comerciales.
- En producción: es un clasificador de etiquetas cerradas, no un generador; no sirve para resúmenes, extracción generativa ni diálogo. En tareas de 60 a 88 etiquetas la precisión cae a 0,350-0,418 en MASSIVE/MTOP, por lo que en catálogos grandes conviene combinar con recuperación de etiquetas candidatas o modelos mayores.
- El repositorio ocupa 4,2 GB por la inclusión de pesos y artefactos ONNX; conviene verificar qué archivos se descargan si el espacio o el ancho de banda son limitados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-small
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot
- Leaderboard de clasificación zero-shot multilingüe: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot-leaderboard
- Colección de modelos de Horizon Labs: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Código fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset sintético: https://huggingface.co/datasets/Horizon-Labs/multilingual-zeroshot-synthetic
- Conjuntos de datos empleados: https://huggingface.co/datasets/nyu-mll/multi_nli, https://huggingface.co/datasets/stanfordnlp/snli, https://huggingface.co/datasets/alisawuffles/WANLI
