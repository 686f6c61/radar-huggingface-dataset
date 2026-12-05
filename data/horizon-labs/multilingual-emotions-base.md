# Horizon-Labs/multilingual-emotions-base

## Resumen

Multilingual Emotions (base) es un clasificador de emociones multi-etiqueta desarrollado por Horizon-Labs que reproduce las 28 etiquetas del corpus GoEmotions de Google (admiration, amusement, anger, ... , surprise, neutral) sobre texto en ingles y otros 35 idiomas. Se presenta como una alternativa multilingue directa a los modelos GoEmotions solo en ingles, como SamLowe/roberta-base-go_emotions: mantiene las mismas etiquetas y la misma salida sigmoide multi-etiqueta, de modo que puede sustituir a estos modelos sin cambiar el pipeline de etiquetado.

El modelo se construye sobre jhu-clsp/mmBERT-base, un encoder ModernBERT multilingue, y cuenta con 307.551.772 parametros (308M) en formato safetensors. Su funcion principal es la clasificacion de texto, no la generacion: asigna a cada etiqueta una probabilidad independiente, de forma que un mismo texto puede activar varias emociones o solo neutral.

Su relevancia actual reside en dos factores. Por un lado, cubre 36 idiomas con un unico modelo Apache-2.0, algo poco habitual en la familia GoEmotions, dominada por clasificadores monoidioma. Por otro, incluye artefactos ONNX para CPU y navegador (transformers.js), ademas de umbrales por etiqueta calibrados sobre el conjunto de validacion de GoEmotions y un mapeo a las 6 emociones de Ekman, lo que facilita su despliegue en produccion y en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, familia mmBERT) |
| Parametros totales | 307.551.772 (308M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (model_quantized.onnx, 641 MB); q8 en transformers.js |
| Idiomas soportados | 36: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, sv, da, no, fi, hu, el, tr, ar, he, fa, hi, mr, bn, ur, zh, ja, ko, vi, th, id, sw, af, tt, ha |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo ModernBERT, heredado de jhu-clsp/mmBERT-base, adaptado a clasificacion de texto multi-etiqueta. La cabeza de clasificacion produce 28 logits independientes, uno por etiqueta GoEmotions, con activacion sigmoide en lugar de softmax: cada etiqueta se evalua de forma binaria e independiente, lo que permite asignar varias emociones a un mismo texto.

El entrenamiento parte de los datos de GoEmotions (google-research-datasets/go_emotions) y del dataset propio Horizon-Labs/go-emotions-multilingual. La model card indica que los benchmarks se usaron solo para evaluacion y que se eliminaron los textos de entrenamiento que tambien aparecian en ellos, lo que reduce el riesgo de contaminacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un clasificador de este tipo lo habitual seria un ajuste supervisado con entropia cruzada binaria por etiqueta, pero ese detalle no se confirma.

Como innovaciones practicas destacan: umbrales por etiqueta calibrados sobre el conjunto de validacion de GoEmotions (fichero thresholds.json), utiles sobre todo para etiquetas raras como grief, pride, relief o nervousness; un mapeo a las 6 emociones de Ekman (ekman_mapping.json) que agrupa las 28 etiquetas y toma el maximo por grupo; y una version ONNX cuantizada a int8 que coincide con fp32 en el 99,1% de 448 textos de prueba con todas las etiquetas umbralizadas a 0,5.

## Capacidades

- Clasificacion de emociones multi-etiqueta con las 28 etiquetas de GoEmotions (admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise, neutral).
- Salida de probabilidad independiente por etiqueta mediante sigmoide, con posibilidad de aplicar umbrales especificos por etiqueta.
- Agrupacion a las 6 emociones de Ekman (anger, disgust, fear, joy, sadness, surprise) mediante el mapeo incluido.
- Cobertura multilingue de 36 idiomas con un unico modelo.
- Inferencia en CPU y en navegador gracias a los artefactos ONNX y a transformers.js.
- Integracion con la pipeline text-classification de transformers y compatibilidad con text-embeddings-inference y endpoints.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de comunidades multilingues: el modelo puede puntuar comentarios en 36 idiomas y activar alertas cuando las probabilidades de anger, disgust o disapproval superan los umbrales calibrados, sin necesidad de desplegar un clasificador distinto por idioma.
- Analisis de sentimiento y emociones en encuestas: procesar respuestas abiertas de clientes en varios paises y agregar las 28 etiquetas (o las 6 de Ekman) para construir cuadros de mando por mercado con una unica taxonomia.
- Enrutamiento de tickets de soporte: clasificar el tono emocional de un mensaje entrante y derivar a atencion prioritaria los casos con alta probabilidad de anger, fear o nervousness, usando el umbral por etiqueta en lugar de 0,5.
- Monitorizacion de reputacion de marca en redes sociales: ejecutar el modelo sobre menciones en multiples idiomas y detectar picos de emociones negativas (annoyance, disappointment, remorse) para alertar al equipo de comunicacion.
- Investigacion en linguistica computacional: comparar la distribucion de emociones entre idiomas sobre corpus como BRIGHTER, aprovechando que el modelo aplica la misma taxonomia de 28 etiquetas en todos ellos.
- Analisis de salud mental y bienestar: detectar senales de sadness, grief o nervousness en foros de apoyo, con la cautela de que se trata de un clasificador y no de una herramienta diagnostica.
- Aplicaciones web sin backend pesado: desplegar la version ONNX int8 con transformers.js para clasificar emociones directamente en el navegador, por ejemplo en un editor de diario personal o en un widget de feedback.
- Etiquetado automatico de corpus: preanotar grandes volumenes de texto con las 28 etiquetas y usar el resultado como punto de partida para revision humana, gracias a la salida multi-etiqueta y a los umbrales por clase.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con alternativas de la misma tarea. La metrica principal es macro-F1; en GoEmotions se evalua sobre 5.427 comentarios de Reddit en ingles con las 28 etiquetas; en BRIGHTER, sobre textos escritos originalmente en 28 idiomas (hasta 1.500 textos de prueba por idioma) agrupados en 6 emociones o en el subconjunto de 4 emociones (anger, fear, joy, sadness) que cubren todos los modelos comparados.

| Modelo | Licencia | GoEmotions macro-F1 @0,5 | GoEmotions macro-F1 (umbrales ajustados) | BRIGHTER 6 emociones | BRIGHTER 4 emociones | Etiquetas |
|---|---|---|---|---|---|---|
| multilingual-emotions-base (308M) | Apache-2.0 | 0,473 | 0,516 | 0,420 | 0,449 | 28 GoEmotions, multilingue |
| multilingual-emotions-small (141M) | Apache-2.0 | 0,447 | 0,494 | 0,406 | 0,432 | 28 GoEmotions, multilingue |
| SamLowe/roberta-base-go_emotions (125M) | MIT | 0,450 | 0,519 | 0,282 | 0,291 | 28 GoEmotions, ingles |
| AnasAlokla/multilingual_go_emotions | MIT | 0,455 | 0,538 | 0,337 | 0,355 | 28 GoEmotions, multilingue |
| j-hartmann/emotion-english-distilroberta-base (82M) | no indicada | no disponible | no disponible | 0,297 | 0,315 | 7 etiquetas, ingles |
| MilaNLProc/xlm-emo-t (278M) | no indicada | no disponible | no disponible | no disponible | 0,456 | 4 etiquetas, multilingue |
| tabularisai/multilingual-emotion-classification (135M) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Lectura de los datos: en GoEmotions en ingles el modelo queda ligeramente por detras de SamLowe y de AnasAlokla con umbrales ajustados (0,516 frente a 0,519 y 0,538), pero en BRIGHTER multilingue la diferencia es amplia (0,420 frente a 0,282 y 0,337 en 6 emociones), lo que refleja su ventaja fuera del ingles. Frente a MilaNLProc/xlm-emo-t en el subconjunto de 4 emociones, el resultado es similar (0,449 frente a 0,456), con la diferencia de que este ultimo solo cubre 4 etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (308M parametros), mas activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- Version ONNX int8: 641 MB, apta para CPU y navegador; el rendimiento en CPU es suficiente para clasificacion por lotes de textos cortos.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100, L40S o RTX 4090. Para desarrollo y pruebas, RTX 3060 o superior.
- Cabe en GPU consumer: si, en todas las tarjetas con al menos 4 GB de VRAM en fp32 y en la mayoria de equipos solo con CPU usando la version cuantizada.
- Opciones de despliegue: transformers (pipeline text-classification), ONNX Runtime, transformers.js en navegador, text-embeddings-inference y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 308M, se espera un throughput alto en GPU y adecuado en CPU con int8, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Criterio | multilingual-emotions-base | SamLowe/roberta-base-go_emotions | AnasAlokla/multilingual_go_emotions | MilaNLProc/xlm-emo-t |
|---|---|---|---|---|
| Parametros | 308M | 125M | no disponible | 278M |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Idiomas | 36 | ingles | multilingue (sin detalle) | multilingue (tweets) |
| Etiquetas | 28 GoEmotions | 28 GoEmotions | 28 GoEmotions | 4 (anger, fear, joy, sadness) |
| GoEmotions macro-F1 (ajustado) | 0,516 | 0,519 | 0,538 | no disponible |
| BRIGHTER 6 emociones | 0,420 | 0,282 | 0,337 | no disponible |
| BRIGHTER 4 emociones | 0,449 | 0,291 | 0,355 | 0,456 |
| Licencia | Apache-2.0 | MIT | MIT | no indicada |
| ONNX / navegador | si | no indicado | no indicado | no indicado |

El modelo se posiciona como la opcion mas equilibrada para despliegues multilingues con las 28 etiquetas: pierde marginalmente en ingles frente a SamLowe y AnasAlokla, pero gana con claridad en BRIGHTER y ofrece licencia Apache-2.0 y artefactos ONNX listos para produccion.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto, no razona y no admite tool calling ni agentes.
- Riesgo de falsos positivos y negativos: las etiquetas raras (grief, pride, relief, nervousness) requieren umbrales especificos; usar 0,5 de forma indiscriminada degrada la precision en esas clases.
- El rendimiento en ingles es ligeramente inferior al de clasificadores especializados en ingles; si el caso de uso es exclusivamente anglofono, conviene evaluar alternativas como SamLowe.
- La cobertura de 36 idiomas no garantiza la misma calidad en todos ellos: los resultados de BRIGHTER varian por idioma y no se publican desgloses por lengua en la informacion disponible.
- Sesgos potenciales: al entrenarse sobre GoEmotions (comentarios de Reddit) y datos multilingues, puede heredar sesgos de dominio, de registro informal y de las anotaciones humanas originales; no se detallan analisis de sesgo en la model card.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de sobreinterpretacion: una probabilidad alta de una emocion no equivale a una verdad psicologica sobre el autor del texto.
- No debe usarse como herramienta diagnostica de salud mental ni para tomar decisiones sobre personas sin supervision humana.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (GoEmotions y BRIGHTER tienen sus propias licencias) si se redistribuyen datos derivados.
- No se especifican la longitud maxima de contexto ni el comportamiento con textos muy largos; para entradas extensas habria que truncar o segmentar.
- La fecha de creacion indicada (2026-10-01) y la de actualizacion (2026-11-29) son posteriores a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio; conviene verificarlo antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-emotions-base
- Version small: https://huggingface.co/Horizon-Labs/multilingual-emotions-small
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-emotions
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset multilingue propio: https://huggingface.co/datasets/Horizon-Labs/go-emotions-multilingual
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Alternativa en ingles: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Alternativa multilingue: https://huggingface.co/AnasAlokla/multilingual_go_emotions
- Alternativa 7 etiquetas: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Alternativa 4 etiquetas: https://huggingface.co/MilaNLProc/xlm-emo-t
- Alternativa tabularisai: https://huggingface.co/tabularisai/multilingual-emotion-classification
