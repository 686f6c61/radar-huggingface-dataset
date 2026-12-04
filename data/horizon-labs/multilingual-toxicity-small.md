# Horizon-Labs/multilingual-toxicity-small

## Resumen

Multilingual Toxicity (small) es un clasificador de comentarios toxicos multi-etiqueta desarrollado por Horizon-Labs. Se construye sobre el encoder mmBERT-small (140,6 millones de parametros) y reproduce el conjunto de etiquetas de Detoxify: toxicity, severe_toxicity, obscene, threat, insult, identity_attack y sexual_explicit. Su proposito es ofrecer un sustituto multilingue de los clasificadores de moderacion de contenido que hasta ahora solo funcionaban bien en ingles, cubriendo 34 idiomas.

El modelo resuelve un problema concreto de produccion: los pipelines de moderacion basados en Detoxify o en unbiased-toxic-roberta degradan su rendimiento de forma acusada fuera del ingles. Esta version entrena sobre Civil Comments (CC0) y traducciones del mismo corpus, de modo que mantiene las mismas etiquetas y la misma interfaz de salida (probabilidades independientes por etiqueta mediante sigmoide), lo que permite sustituir el modelo ingles sin reescribir la logica de negocio.

Es relevante ahora porque incluye pesos en safetensors y ONNX (incluida una version int8 de 268 MB para CPU y navegador via transformers.js), esta publicado bajo licencia Apache-2.0 y es compatible con los escaneres de toxicidad de LLM Guard. Con 1.383 descargas y un tamano de repo de 1,4 GB, esta pensado para despliegues ligeros de moderacion en tiempo real, no para generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small), clasificacion multi-etiqueta |
| Parametros totales | 140.644.231 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en la configuracion de LLM Guard; no se especifica otro limite en la model card) |
| Tipos de cuantizacion | fp32 (safetensors), int8 (ONNX cuantizado, 268 MB) |
| Idiomas soportados | 34: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, sv, da, fi, hu, el, tr, ar, he, fa, hi, bn, ur, zh, ja, ko, vi, th, id, sw, am, tt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT en su variante mmBERT-small, con 140,6 millones de parametros, adaptado a clasificacion de texto multi-etiqueta. La cabeza de clasificacion produce siete logits independientes que se activan con sigmoide, de forma que cada etiqueta recibe una probabilidad propia y no compiten entre si, igual que en Detoxify. Esto permite que un mismo comentario sea simultaneamente obsceno e insultante, por ejemplo.

El entrenamiento parte de Civil Comments (licencia CC0) y de un corpus de traducciones propio, Horizon-Labs/civil-comments-multilingual. La model card indica que los conjuntos de evaluacion se usaron solo para evaluacion y que se eliminaron del entrenamiento los textos que aparecian en ellos, lo que reduce el riesgo de contaminacion. No se detalla el numero exacto de tokens de entrenamiento ni si hubo una fase de RLHF o DPO; al tratarse de un clasificador, el ajuste se realiza con perdida supervisada por etiqueta. La innovacion practica mas destacable es la inclusion de artefactos ONNX listos para CPU y navegador: la version int8 presenta una desviacion media de 0,0009 en probabilidad respecto a fp32 sobre 448 textos de prueba.

## Capacidades

- Clasificacion multi-etiqueta de toxicidad con siete etiquetas del conjunto Detoxify: toxicity, severe_toxicity, obscene, threat, insult, identity_attack y sexual_explicit.
- Deteccion multilingue en 34 idiomas, incluidos espanol, aleman, frances, portugues, ruso, arabe, hindi, chino, japones y coreano.
- Salida con probabilidad independiente por etiqueta (sigmoide), apta para umbrales configurables por plataforma.
- Compatibilidad con transformers.js para inferencia en navegador con cuantizacion q8.
- Integracion directa con los escaneres de toxicidad de LLM Guard, tanto de entrada (prompts) como de salida (respuestas).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Moderacion de comentarios en foros y redes sociales: el modelo puntua cada comentario nuevo con las siete etiquetas y permite bloquear o enviar a revision humana los que superen el umbral de toxicity o insult, con cobertura en 34 idiomas sin cambiar de modelo por region.
- Filtrado de resenas de producto en comercio electronico: se aplica sobre el texto enviado por el usuario antes de publicarlo, usando la etiqueta obscene y threat para retener automaticamente contenido que incumple las normas de la plataforma.
- Escaneo de prompts y respuestas en aplicaciones de LLM: integrado como scanner de LLM Guard, intercepta entradas y salidas del modelo generativo para detectar insultos, amenazas o contenido sexual explicito antes de mostrarselos al usuario final.
- Moderacion en chat en tiempo real: al ser un encoder de 141M con version ONNX int8 de 268 MB, puede ejecutarse en CPU con latencia baja y desplegarse en el mismo nodo que el servicio de chat, sin necesidad de GPU.
- Clasificacion en el navegador con transformers.js: la version q8 permite filtrar comentarios en el cliente antes de enviarlos al servidor, reduciendo coste de backend y ancho de banda en aplicaciones web.
- Analisis retrospectivo de corpus: procesar lotes de comentarios historicos para etiquetar toxicidad por categoria y generar informes de moderacion o datasets de entrenamiento para modelos posteriores.
- Enrutamiento a equipos de confianza y seguridad: usar identity_attack y threat como senales para escalar casos a revision humana prioritaria, mientras el resto se gestiona de forma automatica.

## Benchmarks y rendimiento

Resultados publicados en la model card. Civil Comments test: 20.000 comentarios en ingles, AUC por etiqueta con binarizacion a >= 0,5; se muestra la media sobre las 6 etiquetas con al menos 20 positivos. TextDetox: binario toxico/no toxico en 15 idiomas, 1.000 textos equilibrados por idioma.

| Modelo | Licencia | Civil Comments, AUC media (6 etiquetas) | Civil Comments, AUC toxicity | TextDetox (15 idiomas), AUC | TextDetox, F1 @ 0,5 | Etiquetas |
|---|---|---|---|---|---|---|
| Este modelo (141M) | Apache-2.0 | 0,988 | 0,972 | 0,835 | 0,547 | 7 Detoxify, multilingue |
| Horizon-Labs/multilingual-toxicity-base (308M) | Apache-2.0 | 0,988 | 0,971 | 0,854 | 0,433 | 7 Detoxify, multilingue |
| unitary/unbiased-toxic-roberta (125M) | Apache-2.0 | 0,985 | 0,969 | 0,588 | 0,086 | 7 Detoxify + identidad, ingles |
| unitary/toxic-bert (110M) | Apache-2.0 | 0,946 | 0,926 | 0,623 | 0,142 | 6 etiquetas, ingles |
| s-nlp/roberta_toxicity_classifier (125M) | OpenRAIL | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM para fp32: aproximadamente 0,6 GB para los pesos (141M parametros x 4 bytes), mas activaciones; cabe en cualquier GPU consumer.
- VRAM para ONNX int8: unos 268 MB, ejecutable en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para alto throughput, una T4, L4 o RTX 4090 ofrecen margen sobrado. A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de VRAM libre (GTX 1650, RTX 3060, etc.), y en CPU.
- Opciones de despliegue: transformers (pipeline), ONNX Runtime, transformers.js, Text Embeddings Inference (tag text-embeddings-inference), LLM Guard con backend ONNX.
- Latencia y throughput: no se publican cifras concretas. La model card solo indica que la version int8 difiere de fp32 en 0,0009 de probabilidad media, lo que sugiere que la cuantizacion es adecuada para produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-toxicity-small | 141M | 512 | 34 | Apache-2.0 | Version ligera, ONNX int8, F1 TextDetox 0,547 |
| Horizon-Labs/multilingual-toxicity-base | 308M | no disponible | multilingue | Apache-2.0 | Mayor AUC en TextDetox (0,854) pero menor F1 a 0,5 (0,433) |
| unitary/unbiased-toxic-roberta | 125M | 512 | ingles | Apache-2.0 | Referencia Detoxify; AUC TextDetox 0,588, F1 0,086 |
| unitary/toxic-bert | 110M | 512 | ingles | Apache-2.0 | 6 etiquetas; AUC TextDetox 0,623 |

## Limitaciones y advertencias

- Las puntuaciones en textos no ingleses tienden a ser mas bajas que en ingles; la model card recomienda ajustar el umbral (por ejemplo, por debajo de 0,5) y validarlo con datos propios.
- Riesgo de alucinacion no aplica al ser un clasificador, pero si de falsos positivos y falsos negativos: la calibracion depende del dominio y del idioma.
- El modelo detecta toxicidad en comentarios, no peticiones daninas a un LLM (armas, autolesion); para eso el autor remite a content-safety-guard-small.
- No cubre hate speech con identificacion del grupo objetivo; para ello existe multilingual-hate-speech-base.
- La evaluacion multilingue se limita a 15 idiomas en TextDetox, aunque el modelo declara 34; el rendimiento en los idiomas no evaluados es incierto.
- La etiqueta severe_toxicity no tiene positivos suficientes en Civil Comments a umbral 0,5, por lo que su AUC no se reporta en esa metrica.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios concretos; se recomienda validacion previa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-toxicity-small
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Version base (308M): https://huggingface.co/Horizon-Labs/multilingual-toxicity-base
- Guard de seguridad de contenido: https://huggingface.co/Horizon-Labs/content-safety-guard-small
- Modelo de hate speech: https://huggingface.co/Horizon-Labs/multilingual-hate-speech-base
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Dataset de traducciones: https://huggingface.co/datasets/Horizon-Labs/civil-comments-multilingual
- Dataset TextDetox: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
- Detoxify (repositorio): https://github.com/unitaryai/detoxify
- unbiased-toxic-roberta: https://huggingface.co/unitary/unbiased-toxic-roberta
- toxic-bert: https://huggingface.co/unitary/toxic-bert
- LLM Guard: https://github.com/protectai/llm-guard
