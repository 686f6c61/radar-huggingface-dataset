# Horizon-Labs/multilingual-emotions-small

## Resumen

Multilingual Emotions (small) es un clasificador de emociones multi-etiqueta desarrollado por Horizon-Labs. Reutiliza las 28 etiquetas del corpus GoEmotions de Google (admiration, amusement, anger, ... , surprise, neutral) y las extiende a 36 idiomas, incluidos el castellano, el catalan no, pero si el espanol, aleman, frances, portugues, italiano, neerlandes, polaco, ruso, ucraniano, checo, rumano, sueco, danes, noruego, finlandes, hungaro, griego, turco, arabe, hebreo, persa, hindi, marathi, bengali, urdu, chino, japones, coreano, vietnamita, tailandes, indonesio, suajili, afrikaans, tatar y hausa.

El modelo se presenta como una alternativa multilingue directa a clasificadores GoEmotions solo en ingles como SamLowe/roberta-base-go_emotions: mantiene las mismas etiquetas y la misma salida sigmoide multi-etiqueta, de modo que puede sustituir a esos modelos sin cambiar el esquema de etiquetas. Esta construido sobre jhu-clsp/mmBERT-small, un encoder ModernBERT multilingue de 140.652.316 parametros (141M), con licencia Apache-2.0.

Su relevancia practica esta en el segmento de modelos pequenos: 141M parametros permiten inferencia en CPU, en el navegador via transformers.js y en entornos con recursos limitados, manteniendo cobertura de 36 idiomas y un rendimiento en GoEmotions test (macro-F1 de 0.494 con umbrales ajustados) proximo al de modelos solo en ingles mas grandes. Incluye ficheros ONNX cuantizados y umbrales por etiqueta calibrados sobre el conjunto de validacion de GoEmotions.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.652.316 (141M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (model_quantized.onnx, 268 MB); fp32 en safetensors; dtype q8 en transformers.js |
| Idiomas soportados | 36: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, sv, da, no, fi, hu, el, tr, ar, he, fa, hi, mr, bn, ur, zh, ja, ko, vi, th, id, sw, af, tt, ha |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT en su variante multilingue pequena (mmBERT-small, 141M parametros). La cabeza de clasificacion es multi-etiqueta con activacion sigmoide: cada una de las 28 etiquetas GoEmotions recibe una probabilidad independiente, de modo que un texto puede activar varias emociones simultaneamente o solo la etiqueta neutral. Se distribuye ademas un fichero thresholds.json con un umbral por etiqueta calibrado sobre el conjunto de validacion de GoEmotions, y un ekman_mapping.json que agrupa las 28 etiquetas en las 6 emociones de Ekman (anger, disgust, fear, joy, sadness, surprise) tomando el maximo por grupo.

El entrenamiento parte del checkpoint jhu-clsp/mmBERT-small y se afina sobre los datasets google-research-datasets/go_emotions y Horizon-Labs/go-emotions-multilingual. La model card indica que los conjuntos de evaluacion (GoEmotions test y BRIGHTER) se usaron solo para evaluacion y que se eliminaron del entrenamiento los textos que tambien aparecian en ellos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset multilingue ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo).

## Capacidades

- Clasificacion de emociones multi-etiqueta con las 28 etiquetas de GoEmotions (admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise, neutral).
- Salida de probabilidad independiente por etiqueta mediante sigmoide, con umbrales por etiqueta incluidos en thresholds.json.
- Agrupacion en las 6 emociones de Ekman mediante ekman_mapping.json (maximo por grupo).
- Cobertura multilingue de 36 idiomas, incluido el espanol.
- Inferencia en CPU y en navegador mediante ONNX y transformers.js (dtype q8).
- Compatible con la pipeline text-classification de transformers y con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling, agentes, generacion de texto ni vision: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de comunidades multilingues: clasificar comentarios de foros y redes en 36 idiomas y activar revision humana cuando se detecten etiquetas como anger, disgust o annoyance por encima del umbral calibrado, sin necesidad de un modelo distinto por idioma.
- Analisis de sentimiento y emociones en encuestas de satisfaccion: procesar respuestas abiertas en espanol, aleman, frances y portugues con un unico modelo de 141M, agregando las probabilidades por etiqueta para construir paneles de experiencia de cliente.
- Monitorizacion de reputacion de marca en redes sociales: inferir emociones por publicacion y agrupar en las 6 categorias de Ekman para detectar picos de fear o sadness asociados a incidentes, usando el mapeo ekman_mapping.json.
- Enrutamiento de tickets de soporte: asignar automaticamente tickets con emociones negativas (anger, disappointment, annoyance) a colas prioritarias, aprovechando la salida multi-etiqueta para no perder matices.
- Analisis de salud mental asistido (con supervision profesional): detectar senales de sadness, grief o nervousness en textos de usuarios para priorizar revision por parte de equipos clinicos; el modelo no es un diagnostico y requiere validacion experta.
- Investigacion en linguistica computacional: comparar la distribucion de emociones entre idiomas sobre el corpus BRIGHTER o sobre datos propios, dado que el modelo comparte espacio de etiquetas en los 36 idiomas.
- Procesamiento en el navegador o en el borde: integrar el modelo ONNX int8 (268 MB) en una extension o web app con transformers.js para clasificar texto localmente sin enviar datos a un servidor.

## Benchmarks y rendimiento

Resultados publicados en la model card. GoEmotions test: 5.427 comentarios de Reddit en ingles, 28 etiquetas, macro-F1 a umbral 0.5 y con umbrales ajustados sobre validacion. BRIGHTER: textos etiquetados por humanos en 28 idiomas, agrupados en 6 emociones (o 4: anger, fear, joy, sadness), macro-F1 medio entre idiomas.

| Modelo | Licencia | GoEmotions macro-F1 @0.5 | GoEmotions macro-F1 (umbrales ajustados) | BRIGHTER 6 emociones | BRIGHTER 4 emociones | Etiquetas |
|---|---|---|---|---|---|---|
| multilingual-emotions-small (141M) | Apache-2.0 | 0.447 | 0.494 | 0.406 | 0.432 | 28 GoEmotions, multilingue |
| multilingual-emotions-base (308M) | Apache-2.0 | 0.473 | 0.516 | 0.420 | 0.449 | 28 GoEmotions, multilingue |
| SamLowe/roberta-base-go_emotions (125M) | MIT | 0.450 | 0.519 | 0.282 | 0.291 | 28 GoEmotions, ingles |
| AnasAlokla/multilingual_go_emotions | MIT | 0.455 | 0.538 | 0.337 | 0.355 | 28 GoEmotions, multilingue |
| j-hartmann/emotion-english-distilroberta-base (82M) | no indicada | no disponible | no disponible | 0.297 | 0.315 | 7 etiquetas, ingles |
| MilaNLProc/xlm-emo-t (278M) | no indicada | no disponible | no disponible | no disponible | no disponible | no disponible |

Ademas, la model card indica que onnx/model_quantized.onnx (int8, 268 MB) coincide con fp32 en el 98,7% de 448 textos de prueba con las 28 etiquetas umbralizadas a 0.5.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 0,56 GB de pesos (141M parametros x 4 bytes), holgado en cualquier GPU consumer y ejecutable en CPU.
- Inferencia ONNX int8: fichero de 268 MB; cabe en dispositivos de borde y en el navegador.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) acelera el throughput.
- Cabe en GPU consumer: si, en todas las del mercado actual, dado su tamano.
- Despliegue: transformers (pipeline text-classification), ONNX Runtime, transformers.js en navegador, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Criterio | multilingual-emotions-small | multilingual-emotions-base | SamLowe/roberta-base-go_emotions | AnasAlokla/multilingual_go_emotions |
|---|---|---|---|---|
| Parametros | 141M | 308M | 125M | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Idiomas | 36 | multilingue (no detallado) | ingles | multilingue |
| GoEmotions macro-F1 (ajustado) | 0.494 | 0.516 | 0.519 | 0.538 |
| BRIGHTER 6 emociones | 0.406 | 0.420 | 0.282 | 0.337 |
| Licencia | Apache-2.0 | Apache-2.0 | MIT | MIT |
| Formato | safetensors, ONNX | safetensors, ONNX | safetensors | safetensors |

La comparativa muestra el compromiso clasico: los modelos solo en ingles o con mas parametros obtienen mejor macro-F1 en GoEmotions test, pero el modelo de Horizon-Labs supera claramente a los alternativos en BRIGHTER, que mide rendimiento real en 28 idiomas. Frente a multilingual-emotions-base, la version small pierde entre 0,02 y 0,03 puntos de macro-F1 a cambio de menos de la mitad de parametros.

## Limitaciones y advertencias

- Es un clasificador de emociones, no un modelo generativo: no responde preguntas ni mantiene conversaciones.
- Riesgo de falsos positivos y negativos en etiquetas raras (grief, pride, relief, nervousness); la model card recomienda usar thresholds.json en lugar del umbral fijo 0.5.
- El rendimiento en BRIGHTER (0.406 en 6 emociones) es moderado; no debe tratarse como una verdad absoluta sobre el estado emocional de una persona.
- Los datos de entrenamiento principales son comentarios de Reddit en ingles (GoEmotions); el comportamiento en dominios muy distintos (clinico, legal, literario) puede degradarse.
- No se detalla la composicion del dataset multilingue ni el volumen de datos por idioma; el rendimiento puede variar notablemente entre los 36 idiomas, y los menos representados (tt, ha, sw, af) probablemente rindan peor.
- Posibles sesgos heredados de Reddit y de los anotadores de GoEmotions, incluyendo sesgos culturales y de genero en la percepcion de emociones.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base mmBERT-small debe verificarse igualmente; no se indican restricciones adicionales.
- No usar para diagnostico de salud mental ni para decisiones automatizadas de alto impacto sin revision humana.
- El contexto maximo no esta documentado en la informacion disponible; textos largos pueden truncarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-emotions-small
- Version base (308M): https://huggingface.co/Horizon-Labs/multilingual-emotions-base
- Version de 6 emociones basicas + neutral: https://huggingface.co/Horizon-Labs/multilingual-basic-emotions-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-emotions
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset multilingue de entrenamiento: https://huggingface.co/datasets/Horizon-Labs/go-emotions-multilingual
- Dataset BRIGHTER (evaluacion): https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Alternativa solo en ingles: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Alternativa multilingue: https://huggingface.co/AnasAlokla/multilingual_go_emotions
- Alternativa 7 emociones en ingles: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Alternativa XLM-EMO: https://huggingface.co/MilaNLProc/xlm-emo-t
