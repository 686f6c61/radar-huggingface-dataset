# Horizon-Labs/multilingual-basic-emotions-base

## Resumen

Multilingual basic emotions (base) es un modelo de clasificacion de texto desarrollado por Horizon-Labs que asigna a cada texto una de las seis emociones basicas de Ekman (`anger`, `disgust`, `fear`, `joy`, `sadness`, `surprise`) mas una categoria `neutral`. Se construye sobre el encoder multilingue `jhu-clsp/mmBERT-base` (307.535.623 parametros) y amplia a unos 35 idiomas el esquema de siete etiquetas que ya usaban clasificadores en ingles como `j-hartmann/emotion-english-distilroberta-base`, lo que permite sustituir estos modelos en codigo existente sin cambiar el espacio de etiquetas.

Su relevancia actual radica en que cubre un hueco practico: clasificacion emocional multilingue con licencia Apache-2.0, contexto de 8.000 tokens y pesos exportados a ONNX, incluyendo una variante cuantizada int8 de 641 MB. Frente a los clasificadores en ingles comparados, mejora de forma notable la AUC emocional en los 14 conjuntos de idiomas entrenados (0,853 frente a 0,607-0,630), y mantiene un rendimiento util en 14 idiomas no vistos durante el entrenamiento (AUC 0,675).

El modelo esta pensado para inferencia de encoders, no para generacion: devuelve una distribucion softmax sobre siete etiquetas, util cuando un texto mezcla emociones y se necesita la probabilidad completa y no solo la etiqueta ganadora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (mmBERT-base), clasificacion de secuencias |
| Parametros totales | 307.535.623 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | int8 (ONNX cuantizado, 641 MB); fp32 en ONNX y safetensors |
| Idiomas soportados | Multilingue: en, de, fr, es, pt, it, nl, pl, cs, ro, sv, da, fi, hu, el, ru, uk, tt, tr, ar, fa, ur, he, hi, bn, am, sw, zh, ja, ko, vi, th, id (unos 35) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La arquitectura es la de `jhu-clsp/mmBERT-base`, un encoder ModernBERT multilingue con 307,5 millones de parametros y ventana de 8.000 tokens, sobre el que se anade una cabeza de clasificacion de siete clases. La salida es una unica distribucion softmax sobre `anger`, `disgust`, `fear`, `joy`, `neutral`, `sadness` y `surprise`, de modo que un texto con emociones mezcladas reparte probabilidad entre varias etiquetas.

Los datos de entrenamiento se apoyan en `HuggingFaceFW/fineweb-2` y `HuggingFaceFW/fineweb`. El autor indica que nada del conjunto de evaluacion BRIGHTER (SemEval-2025 Task 11, track A) se utilizo para construir o seleccionar el modelo, y que solo se emplearon los splits de test para evaluar. El modelo se presenta como destilado de `Qwen/Qwen3.8-27B` como profesor con prompting, aunque la model card no detalla el procedimiento completo, el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La barra de calidad se fijo antes del entrenamiento (AUC emocional >= 0,836 y AUC emocion frente a neutral >= 0,774 en los 14 idiomas entrenados), y una version pequena que obtuvo 0,834 no se publico.

## Capacidades

- Clasificacion de emociones en seis categorias basicas mas `neutral` con probabilidades por clase.
- Deteccion de texto emocional frente a neutral (`1 - P(neutral)`).
- Clasificacion multilingue en unos 35 idiomas, incluidos arabe, hindi, ruso, chino, japones, coreano, turco y swahili.
- Manejo de textos con emociones mezcladas mediante la distribucion completa de salida.
- Inferencia con contexto largo de hasta 8.000 tokens, util para resenas o hilos completos.
- Compatible con la libreria `transformers` y con `text-embeddings-inference` (tag `endpoints_compatible`).
- Depende de la tarea de clasificacion: no genera texto, no razona en multi-step, no soporta tool calling ni vision.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion de comunidades multilingues: clasificar publicaciones en el idioma del usuario y priorizar contenido con alta probabilidad de `anger` o `disgust` para revision humana.
- Analisis de sentimiento y satisfaccion de clientes en soporte: procesar encuestas y correos en decenas de idiomas con un solo modelo y las mismas siete etiquetas, lo que simplifica dashboards.
- Escucha social de marca: agregar `joy`, `sadness` o `surprise` por region idiomatica y detectar cambios de opinion tras un lanzamiento.
- Triage de resenas de producto: enviar titulos y cuerpo (hasta 8.000 tokens) y enrutar las resenas con `anger` alto al equipo de calidad.
- Investigacion en linguistica computacional: comparar la expresion emocional entre idiomas sobre corpus de FineWeb o de redes sociales con una salida homogenea.
- Monitorizacion de riesgos en soporte financiero: detectar `fear` o `sadness` en reclamaciones para escalar a un agente humano, ya que las probabilidades permiten umbrales ajustables por idioma.
- Clasificacion previa en pipelines de datos: etiquetar grandes volumenes con `onnx/model_quantized.onnx` (int8, 641 MB) antes de pasarlos a modelos generativos o a anotacion humana.

## Benchmarks y rendimiento

Evaluacion sobre BRIGHTER (SemEval-2025 Task 11, track A), con AUC emocional como media del ROC AUC de cada emocion, AUC emocion frente a neutral y acierto de la emocion principal. Solo splits de test.

| Modelo | Parametros | Licencia | AUC emocional (14 idiomas entrenados) | AUC emocion vs neutral | Acierto emocion principal | AUC emocional (28 conjuntos) | AUC emocional (14 idiomas no entrenados) |
|---|---|---|---|---|---|---|---|
| Este modelo | 307M | Apache-2.0 | 0,853 | 0,841 | 0,727 | 0,764 | 0,675 |
| j-hartmann/emotion-english-distilroberta-base | 82M | no declarada | 0,610 | 0,564 | 0,324 | 0,579 | 0,549 |
| j-hartmann/emotion-english-roberta-large | 355M | no declarada | 0,630 | 0,598 | 0,344 | 0,589 | 0,548 |
| michellejieli/emotion_text_classifier | 82M | no declarada | 0,607 | 0,607 | 0,371 | 0,576 | 0,545 |
| MilaNLProc/xlm-emo-t | 278M | no declarada | 0,836 | 0,665 | 0,757 | 0,749 | 0,661 |
| Horizon-Labs/multilingual-emotions-base | 307M | Apache-2.0 | 0,812 | 0,764 | 0,638 | 0,733 | 0,655 |
| Qwen/Qwen3.8-27B (profesor, con prompt) | 27B | Apache-2.0 | 0,857 | 0,875 | 0,799 | 0,791 | 0,726 |

Nota: los modelos de j-hartmann y michellejieli solo se entrenaron en ingles; xlm-emo-t emplea 4 etiquetas, por lo que no es directamente comparable.

Resultados por idioma entrenado (AUC emocional):

| Idioma | n | Este modelo | Emocion vs neutral | j-hartmann distilroberta | GoEmotions base agrupado |
|---|---|---|---|---|---|
| Chino | 5284 | 0,864 | 0,871 | 0,533 | 0,817 |
| Aleman | 5208 | 0,849 | 0,874 | 0,600 | 0,750 |
| Ingles | 5528 | 0,806 | 0,773 | 0,750 | 0,752 |
| Espanol | 3390 | 0,897 | no disponible | 0,625 | 0,868 |
| Hindi | 2020 | 0,971 | 0,987 | 0,554 | 0,925 |
| Indonesio | 851 | 0,784 | 0,841 | 0,563 | 0,743 |
| Portugues (Brasil) | 4452 | 0,841 | 0,846 | 0,599 | 0,793 |
| Portugues (Mozambique) | 1552 | 0,804 | 0,639 | 0,620 | 0,756 |
| Rumano | 2238 | 0,852 | 0,908 | 0,613 | 0,821 |
| Ruso | 2000 | 0,940 | 0,985 | 0,648 | 0,913 |
| Swahili | 3312 | 0,716 | 0,649 | 0,606 | 0,704 |
| Sueco | 2376 | 0,832 | 0,853 | 0,603 | 0,810 |

La tabla por idioma esta truncada en la model card: faltan las filas de los idiomas restantes.

Respecto a la cuantizacion, el autor informa de que `onnx/model_quantized.onnx` (int8 en embeddings, 641 MB) coincide con el modelo ONNX fp32 en la etiqueta principal en el 99,8 % de 476 textos de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,2 GB en fp32 para el encoder de 307M parametros mas margen para activaciones y batch; unos 641 MB para la variante ONNX int8.
- GPU recomendadas: A100, H100, L4, A10G para servicio de alto throughput; RTX 4090 o RTX 3090 para desarrollo y lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060), y tambien en CPU con ONNX int8.
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), ONNX Runtime (fp32 o int8), `text-embeddings-inference` (tag `endpoints_compatible`), vLLM no aplica por ser un encoder de clasificacion, y despliegue en Hugging Face Spaces o Inference Endpoints.
- Latencia y throughput estimados: no disponible; el autor solo publica la tasa de coincidencia de la etiqueta principal entre ONNX int8 y fp32 (99,8 % en 476 textos).

## Comparativa con modelos similares

| Criterio | Este modelo | j-hartmann/emotion-english-distilroberta-base | MilaNLProc/xlm-emo-t | Horizon-Labs/multilingual-emotions-base |
|---|---|---|---|---|
| Parametros | 307M | 82M | 278M | 307M |
| Contexto | 8.000 tokens | no disponible | no disponible | 8.000 tokens |
| Etiquetas | 7 (6 emociones + neutral) | 7 (mismas) | 4 (anger, fear, joy, sadness) | 28 etiquetas GoEmotions |
| Idiomas | ~35 | ingles | multilingue | ~35 |
| Licencia | Apache-2.0 | no declarada | no declarada | Apache-2.0 |
| AUC emocional (14 idiomas entrenados) | 0,853 | 0,610 | 0,836 (4 etiquetas) | 0,812 |
| Formato | safetensors y ONNX | no disponible | no disponible | safetensors y ONNX |

El modelo se compara favorablemente con los clasificadores en ingles de j-hartmann y michellejieli en entornos multilingues, y supera ligeramente a su propio modelo GoEmotions agrupado (0,853 frente a 0,812). Frente al profesor Qwen3.8-27B con prompting (0,857), queda a dos milesimas en los idiomas entrenados y a 0,027 en los 28 conjuntos, con una ventaja de coste de inferencia de dos ordenes de magnitud en parametros.

## Limitaciones y advertencias

- El esquema de etiquetas es grueso: solo seis emociones basicas, insuficiente para matices como culpa, orgullo o envidia; para eso el autor remite al modelo de 28 etiquetas GoEmotions.
- En 14 idiomas no vistos durante el entrenamiento la AUC baja a 0,675, con idiomas de bajo rendimiento como swahili (0,716); no conviene asumir calidad uniforme en los 35 idiomas declarados.
- El codigo de idioma no se especifica en los tags: 14 de los idiomas evaluados en BRIGHTER no estaban en el entrenamiento (lenguas africanas, marati, arabe argelino y marroqui), por lo que la cobertura real es inferior a la sugerida por la lista de idiomas.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede asignar emociones con confianza alta a textos sarcasticos, ironicos o neutros; la salida softmax debe usarse con umbrales calibrados por idioma.
- Las etiquetas provienen exclusivamente de textos anotados en BRIGHTER y FineWeb; pueden reflejar sesgos culturales en la interpretacion de emociones.
- El contexto de 8.000 tokens es amplio, pero el modelo devuelve una unica distribucion por documento, no por fragmento; en textos largos se pierde la localizacion de la emocion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no detalla si los datos de entrenamiento o el profesor imponen restricciones adicionales; conviene revisar los terminos de Qwen3.8-27B si se redistribuye el modelo destilado.
- No se documentan el numero de tokens de entrenamiento, el procedimiento de destilacion ni la calibracion de probabilidades, lo que dificulta reproducir o auditar los resultados.
- La tabla de benchmarks por idioma esta truncada en la model card, por lo que faltan datos de varios idiomas declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-basic-emotions-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-basic-emotions
- Variante con 28 etiquetas GoEmotions: https://huggingface.co/Horizon-Labs/multilingual-emotions-base
- Clasificador comparable en ingles: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Clasificador comparable en ingles (RoBERTa large): https://huggingface.co/j-hartmann/emotion-english-roberta-large
- Clasificador comparable en ingles: https://huggingface.co/michellejieli/emotion_text_classifier
- Clasificador multilingue de 4 etiquetas: https://huggingface.co/MilaNLProc/xlm-emo-t
- Dataset de evaluacion BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
