# Horizon-Labs/multilingual-zeroshot-base

## Resumen

Horizon-Labs/multilingual-zeroshot-base es un modelo de clasificación zero-shot multilingüe de 308 millones de parámetros, desarrollado por Horizon Labs y basado en la arquitectura ModernBERT de mmBERT (jhu-clsp/mmBERT-base). Resuelve el problema de clasificar texto en más de 30 idiomas dentro de cualquier conjunto de etiquetas definido por el usuario, sin necesidad de entrenamiento adicional, mediante la formulación de inferencia de lenguaje natural (NLI). Es relevante porque ofrece una alternativa comercialmente limpia (Apache-2.0 y entrenada solo con datos de uso comercial) a modelos como bart-large-mnli, con mayor cobertura idiomática y una ventana de contexto de 8.000 tokens (ajustado hasta 1.024 tokens). Se distribuye con pesos safetensors y ONNX para ejecución en CPU y navegador via transformers.js.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT), transformer encoder |
| Parametros totales | 307.531.778 (308M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens (entrenado hasta 1.024 tokens) |
| Tipos de cuantizacion | ONNX (cuantización int8 para CPU y navegador); no se detallan otras |
| Idiomas soportados | 30+ idiomas: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, tr, ar, fa, he, hi, bn, zh, ja, ko, vi, id, th, sw, el |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente una adaptación de jhu-clsp/mmBERT-base con 308M parámetros. Se ha afinado para clasificación zero-shot mediante la formulación NLI: para cada etiqueta candidata, el modelo puntúa si el texto implica la hipótesis generada con una plantilla (por defecto "This example is {label}."), devolviendo etiquetas `not_entailment` (0) y `entailment` (1). Soporta clasificación multi-etiqueta y plantillas de hipótesis personalizadas.

El entrenamiento se realizó exclusivamente con datos de licencia comercial: MultiNLI, SNLI, WANLI y un dataset sintético multilingüe propio (Horizon-Labs/multilingual-zeroshot-synthetic). No se usaron conjuntos no comerciales como XNLI o ANLI. Según la model card, el dataset sintético v1.1 incluye taxonomías genéricas de etiquetas (temas, secciones de noticias, tópicos de preguntas, emociones, sentimiento) cuyos nombres se solapan con algunos benchmarks de evaluación, lo que debe tenerse en cuenta al interpretar los resultados. No se especifica el número de tokens de entrenamiento.

## Capacidades

- Clasificación zero-shot de texto en 30+ idiomas con etiquetas definidas por el usuario, usando el pipeline `zero-shot-classification` de transformers.
- Clasificación multi-etiqueta (`multi_label=True`) y plantillas de hipótesis personalizadas (`hypothesis_template`).
- Uso NLI directo pasando pares de texto a un pipeline `text-classification`.
- Etiquetas y plantillas en inglés; el texto de entrada en cualquiera de los idiomas soportados.
- Ejecución en CPU y navegador mediante ONNX y transformers.js.
- Contexto largo de hasta 8.000 tokens (aunque el ajuste se hizo hasta 1.024).
- No dispone de generación de texto, razonamiento conversacional, tool calling ni capacidades de visión.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: clasificar mensajes en español, alemán o francés en categorías como "refund request", "shipping question" o "account problem" sin entrenar un clasificador específico; adecuado por su cobertura multilingüe y su tamaño reducido.
- Moderación de contenido multilingüe: asignar etiquetas de toxicidad, spam o tema a publicaciones en 30+ idiomas con un único modelo y plantillas ajustables.
- Clasificación de intentos en asistentes conversacionales: detectar intenciones definidas en inglés sobre consultas en otros idiomas; los benchmarks de MASSIVE (0,505) y MTOP (0,420) indican un rendimiento moderado en este escenario.
- Análisis de sentimiento y emociones: usar etiquetas como "positive", "negative", "neutral" o emociones, con soporte multi-etiqueta para textos que expresan múltiples sentimientos.
- Etiquetado de documentos largos: aprovechar la ventana de 8.000 tokens para clasificar artículos, informes o correos extensos sin truncar.
- Despliegue en navegador o edge: integrar la versión ONNX con transformers.js para clasificar texto localmente en el cliente sin servidor.
- Clasificación de reseñas de producto por aspecto: etiquetas como "battery", "camera", "price" con `multi_label=True` para extraer múltiples aspectos mencionados en una misma reseña.

## Benchmarks y rendimiento

Precisión en clasificación single-label (`multi_label=False`), plantillas y etiquetas en inglés, mismo script para todos los modelos. § indica etiquetas presentes en los datos sintéticos de entrenamiento (no estrictamente zero-shot respecto a los nombres de etiquetas). ‡ indica entrenamiento parcial con datos no comerciales.

| Benchmark | Este modelo (308M) | small (141M) | large (568M) | bge-m3-zeroshot-v2.0-c (568M) | mDeBERTa-v3-base-xnli (278M) | xlm-roberta-large-xnli (560M) | bge-m3-zeroshot-v2.0 (568M) ‡ |
|---|---|---|---|---|---|---|---|
| MASSIVE intents (60 etiquetas), 16 idiomas | 0,505 | 0,418 | 0,535 | 0,411 | 0,351 | 0,404 | 0,611 |
| MTOP intents (88 etiquetas), 6 idiomas | 0,420 | 0,350 | 0,424 | 0,303 | 0,353 | 0,386 | 0,442 |
| SIB-200 topics (7 etiquetas), 16 idiomas § | 0,826 | 0,797 | 0,834 | 0,782 | 0,654 | 0,526 | 0,837 |

Rendimiento por idioma (media de MASSIVE y SIB-200):

| Idioma | Este modelo | small | large | bge-m3-v2.0-c | mDeBERTa-xnli | xlm-roberta-xnli | bge-m3-v2.0 ‡ |
|---|---|---|---|---|---|---|---|
| Inglés | 0,713 | 0,681 | 0,716 | 0,596 | 0,537 | 0,504 | 0,752 |
| Alemán | 0,675 | 0,600 | 0,685 | 0,607 | 0,527 | 0,472 | 0,748 |
| Francés | 0,703 | 0,653 | 0,704 | 0,617 | 0,526 | 0,487 | 0,753 |
| Español | 0,645 | 0,596 | 0,658 | 0,561 | 0,488 | 0,456 | 0,742 |
| Portugués | 0,692 | 0,640 | 0,679 | 0,585 | 0,491 | 0,446 | 0,713 |
| Ruso | 0,671 | 0,633 | 0,663 | 0,597 | 0,497 | 0,453 | 0,724 |
| Polaco | 0,679 | 0,639 | 0,712 | 0,640 | 0,533 | 0,486 | 0,756 |
| Turco | 0,671 | 0,592 | 0,680 | 0,605 | 0,491 | 0,455 | 0,713 |
| Árabe | 0,620 | 0,554 | 0,666 | 0,559 | 0,476 | 0,433 | 0,681 |
| Hindi | 0,641 | 0,563 | 0,675 | 0,589 | 0,511 | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2-1,5 GB en fp32 para 308M parámetros; alrededor de 0,6 GB en fp16; menos de 0,4 GB con ONNX int8.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100 (estas últimas muy sobredimensionadas para este tamaño).
- Cabe en GPU de consumo y en CPU; la versión ONNX está pensada para CPU y navegador.
- Opciones de despliegue: transformers (pipeline `zero-shot-classification`), ONNX Runtime, transformers.js, y cualquier runtime compatible con modelos encoder (vLLM no aplica a este tipo de modelo de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MASSIVE intents | SIB-200 | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este modelo | 308M | 8.000 tokens | 0,505 | 0,826 | Apache-2.0 | Multi-etiqueta, ONNX, entrenamiento comercialmente limpio |
| bge-m3-zeroshot-v2.0-c | 568M | no disponible | 0,411 | 0,782 | licencia comercial (según model card) | Mayor tamaño, peor rendimiento en intents |
| bge-m3-zeroshot-v2.0 ‡ | 568M | no disponible | 0,611 | 0,837 | parcialmente no comercial | Mejor rendimiento global, pero entrenado con datos no comerciales |
| mDeBERTa-v3-base-xnli | 278M | no disponible | 0,351 | 0,654 | licencia no especificada en el extracto | Entrenado con XNLI (dataset no comercial) |
| xlm-roberta-large-xnli | 560M | no disponible | 0,404 | 0,526 | licencia no especificada en el extracto | Entrenado con XNLI |

## Limitaciones y advertencias

- Los benchmarks de SIB-200, Yahoo Answers y AG News tienen solapamiento de nombres de etiquetas con el dataset sintético de entrenamiento (§): el rendimiento en esos casos no es estrictamente zero-shot.
- Las etiquetas y plantillas deben estar en inglés; el rendimiento depende de la calidad de la traducción conceptual de las etiquetas.
- El rendimiento en clasificación de intenciones (MASSIVE 0,505, MTOP 0,420) es moderado, especialmente frente a modelos más grandes.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero puede asignar puntuaciones de entailment altas a etiquetas incorrectas en textos ambiguos o muy cortos.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse con datasets NLI en inglés, puede heredar sesgos de esos corpus.
- Licencia Apache-2.0 permite uso comercial sin restricciones, pero el rendimiento de los benchmarks ‡ no es comparable en condiciones equivalentes por las diferencias de licencia de los datos de entrenamiento.
- El contexto anunciado es de 8.000 tokens, pero el ajuste se realizó hasta 1.024 tokens; el rendimiento en secuencias más largas no está validado.
- La versión v1.1 incluye nombres de etiquetas de dominios genéricos en el entrenamiento, lo que puede inflar resultados en benchmarks con etiquetas similares.

## Enlaces

- Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-base
- Demo en navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot
- Leaderboard comparativo: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot-leaderboard
- Colección de modelos de Horizon Labs: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Código fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
