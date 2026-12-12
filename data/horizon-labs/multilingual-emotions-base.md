# Horizon-Labs/multilingual-emotions-base

## Resumen

Multilingual Emotions (base) es un clasificador de emociones multi-etiqueta entrenado por Horizon-Labs sobre el modelo base jhu-clsp/mmBERT-base. Utiliza las 28 etiquetas del conjunto de datos GoEmotions de Google (admiration, amusement, anger, ... , surprise, neutral) y funciona sobre texto en inglés y otras 35 lenguas. Se posiciona como una alternativa multilingüe directa a los modelos GoEmotions solo en inglés, como SamLowe/roberta-base-go_emotions: mantiene las mismas etiquetas y la misma salida sigmoide multi-etiqueta.

El modelo tiene 307.551.772 parámetros (aproximadamente 308M) y una arquitectura ModernBERT (mmBERT) para clasificación de texto. Emplea una cabeza de clasificación multi-etiqueta con una probabilidad independiente por etiqueta, de modo que un texto puede recibir varias emociones simultáneamente o solo `neutral`. Incluye ficheros ONNX para CPU y navegador mediante transformers.js, y un fichero `thresholds.json` con umbrales por etiqueta ajustados sobre el conjunto de validación de GoEmotions.

Su relevancia actual radica en cubrir el análisis de emociones multilingüe con licencia Apache-2.0 y pesos abiertos, un nicho hasta ahora dominado por modelos monolingües o con licencias más restrictivas. La versión cuantizada int8 (`onnx/model_quantized.onnx`, 641 MB) coincide con fp32 en el 99,1% de 448 textos de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-base) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 307.551.772 (aproximadamente 308M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX cuantizado); fp32 en safetensors |
| Idiomas soportados | multilingual, en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, sv, da, no, fi, hu, el, tr, ar, he, fa, hi, mr, bn, ur, zh, ja, ko, vi, th, id, sw, af, tt, ha (36 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe, al que se añade una cabeza de clasificación para 28 etiquetas de emoción con activación sigmoide independiente por etiqueta (clasificación multi-etiqueta). El pipeline declarado es `text-classification` y la librería es transformers, con artefactos ONNX adicionales para inferencia en CPU y en el navegador vía transformers.js.

El entrenamiento parte de los datos de GoEmotions (google-research-datasets/go_emotions) y de un conjunto multilingüe propio, Horizon-Labs/go-emotions-multilingual. Los benchmarks se usaron únicamente para evaluación y se eliminaron los textos de entrenamiento que también aparecían en ellos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. Como innovación destacable, el modelo incluye umbrales por etiqueta ajustados sobre el conjunto de validación de GoEmotions (`thresholds.json`), pensados especialmente para etiquetas raras como grief, pride, relief o nervousness, y un mapeo a las 6 emociones de Ekman (`ekman_mapping.json`) mediante el máximo por grupo.

## Capacidades

- Clasificación de emociones multi-etiqueta con las 28 etiquetas de GoEmotions (admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise, neutral).
- Asignación de una probabilidad independiente por etiqueta: un mismo texto puede recibir varias emociones o solo `neutral`.
- Soporte multilingüe en 36 idiomas, incluyendo lenguas con alfabetos no latinos (árabe, hebreo, persa, hindi, maratí, bengalí, urdu, chino, japonés, coreano, vietnamita, tailandés) y lenguas de bajos recursos (suajili, afrikáans, tártaro, hausa).
- Agrupación a las 6 emociones básicas de Ekman (anger, disgust, fear, joy, sadness, surprise) mediante el mapeo oficial del paper de GoEmotions y el máximo por grupo.
- Umbrales por etiqueta ajustados para mejorar la detección de emociones raras.
- Inferencia en CPU y en navegador gracias a los ficheros ONNX y a transformers.js.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio: es un clasificador de texto, no un modelo generativo.

## Casos de uso

- Moderación de comunidades y redes sociales: el modelo puede etiquetar comentarios con emociones como anger, disgust o annoyance para priorizar revisiones humanas, aprovechando su salida multi-etiqueta y su cobertura de 36 idiomas en foros multilingües.
- Análisis de sentimiento a nivel de emoción en atención al cliente: clasificar tickets y mensajes de soporte en emociones concretas (frustración, gratitud, confusión) para enrutar casos críticos o medir la satisfacción emocional de las conversaciones.
- Monitorización de reputación de marca: procesar menciones en redes sociales en varios idiomas y agregar las emociones detectadas por región o producto, usando el mapeo a las 6 emociones de Ekman para informes ejecutivos.
- Investigación en ciencias sociales y psicolingüística: anotar corpus multilingües con las 28 etiquetas de GoEmotions de forma reproducible y con licencia Apache-2.0, facilitando estudios comparativos entre lenguas.
- Análisis de reseñas de producto y opiniones: detectar emociones como disappointment, approval o excitement en reseñas en distintos idiomas para segmentar la percepción del producto.
- Filtrado y priorización de contenido en tiempo real en el navegador: desplegar la versión ONNX int8 con transformers.js para clasificar emociones localmente sin enviar texto a un servidor, útil en extensiones o aplicaciones web con requisitos de privacidad.
- Enriquecimiento de datasets para entrenamiento de otros modelos: generar etiquetas de emoción multilingües como característica auxiliar en pipelines de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card. Macro-F1 sobre las 28 etiquetas en GoEmotions test (inglés, 5.427 comentarios de Reddit) a umbral 0,5 y con umbrales ajustados; y macro-F1 medio sobre idiomas en BRIGHTER (textos humanos en 28 idiomas, 6 emociones y 4 emociones).

| Modelo | Licencia | GoEmotions macro-F1 @0,5 | GoEmotions macro-F1 (umbrales ajustados) | BRIGHTER 6 emociones | BRIGHTER 4 emociones | Etiquetas |
|---|---|---|---|---|---|---|
| **este modelo** (308M) | Apache-2.0 | 0,473 | **0,516** | 0,420 | 0,449 | 28 GoEmotions, multilingüe |
| multilingual-emotions-small (141M) | Apache-2.0 | 0,447 | 0,494 | 0,406 | 0,432 | 28 GoEmotions, multilingüe |
| SamLowe/roberta-base-go_emotions (125M) | MIT | 0,450 | 0,519 | 0,282 | 0,291 | 28 GoEmotions, inglés |
| AnasAlokla/multilingual_go_emotions | MIT | 0,455 | 0,538 | 0,337 | 0,355 | 28 GoEmotions, multilingüe |
| j-hartmann/emotion-english-distilroberta-base (82M) | no indicada | — | — | 0,297 | 0,315 | 7 etiquetas, inglés |
| MilaNLProc/xlm-emo-t (278M) | no indicada | — | — | — | — | — |

Los datos de la última fila aparecen truncados en la información disponible. La comparación directa en GoEmotions muestra que AnasAlokla/multilingual_go_emotions obtiene mejor macro-F1 con umbrales ajustados (0,538 frente a 0,516), mientras que este modelo supera claramente a las alternativas en BRIGHTER (0,420 y 0,449 frente a 0,337 y 0,355 del siguiente multilingüe).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 (308M parámetros) y unos 0,6 GB en int8 (ONNX cuantizado de 641 MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para fp32; el modelo es pequeño y no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada moderna son suficientes.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM, y también en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, transformers.js en navegador, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no se publican cifras concretas en la información disponible. Por el tamaño (308M, encoder) se espera una latencia de milisegundos por texto en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GoEmotions macro-F1 (ajustado) | BRIGHTER 6 emociones | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| **este modelo** | 308M | no disponible | 0,516 | 0,420 | Apache-2.0 | 36 |
| multilingual-emotions-small | 141M | no disponible | 0,494 | 0,406 | Apache-2.0 | multilingüe |
| SamLowe/roberta-base-go_emotions | 125M | no disponible | 0,519 | 0,282 | MIT | inglés |
| AnasAlokla/multilingual_go_emotions | no disponible | no disponible | 0,538 | 0,337 | MIT | multilingüe |

Frente a SamLowe/roberta-base-go_emotions, este modelo pierde ligeramente en GoEmotions (0,516 frente a 0,519) pero gana de forma notable en cobertura multilingüe medida en BRIGHTER (0,420 frente a 0,282). Frente a AnasAlokla/multilingual_go_emotions, queda por detrás en GoEmotions (0,516 frente a 0,538) pero muy por delante en BRIGHTER (0,420 frente a 0,337). La versión small (141M) es una alternativa más ligera con una pérdida moderada de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y negativos en la clasificación: los umbrales por etiqueta son críticos, especialmente para etiquetas raras (grief, pride, relief, nervousness), donde el 0,5 por defecto no es adecuado.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre GoEmotions (comentarios de Reddit en inglés) y un conjunto multilingüe propio, puede heredar sesgos de dominio y de estilo de esos datos.
- Limitaciones de idioma: aunque declara 36 idiomas, el rendimiento por idioma no se detalla; BRIGHTER se evalúa en 28 idiomas y la media puede ocultar diferencias grandes entre lenguas.
- Longitud de contexto no especificada: al ser un encoder ModernBERT, la ventana es limitada en comparación con modelos generativos de contexto largo; no se indica el máximo exacto.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación con atribución; conviene revisar las licencias de los datasets de origen (GoEmotions y el conjunto multilingüe propio).
- Caveat para producción: la salida es multi-etiqueta con probabilidades independientes, no una distribución normalizada; hay que aplicar los umbrales de `thresholds.json` y, si se necesitan 6 emociones, agrupar con `ekman_mapping.json`.
- La cuantización int8 reduce el tamaño a 641 MB con una concordancia del 99,1% frente a fp32 en 448 textos de prueba, pero puede degradar ligeramente etiquetas raras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-emotions-base
- Versión small: https://huggingface.co/Horizon-Labs/multilingual-emotions-small
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-emotions
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset multilingüe propio: https://huggingface.co/datasets/Horizon-Labs/go-emotions-multilingual
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Alternativa solo inglés: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Alternativa multilingüe: https://huggingface.co/AnasAlokla/multilingual_go_emotions
- Modelo de 6 emociones básicas: https://huggingface.co/Horizon-Labs/multilingual-basic-emotions-base
- Modelo de referencia de 7 etiquetas: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Modelo XLM-EMO: https://huggingface.co/MilaNLProc/xlm-emo-t
