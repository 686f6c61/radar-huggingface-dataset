# AhmedSSabir/ModernBERT-Ja-CNN-RL-Caption-Reranker

## Resumen

ModernBERT-Ja-CNN-RL-Caption-Reranker es un modelo de re-ranking de candidatos de subtitulado (captioning) en japones desarrollado por AhmedSSabir. Su funcion no es generar descripciones de imagenes, sino seleccionar la mejor entre las 9 hipotesis (beams) que ya ha producido un modelo vision-lenguaje externo, como Gemma 4 12B o Qwen4 35B-A3B. El modelo no reentrena al generador de subtitulos ni utiliza traduccion o nuevas anotaciones: actua como un verifier o reranker de segunda etapa. Se basa en el backbone `sbintuitions/modernbert-ja-130m` (un transformer encoder de 130 millones de parametros especializado en japones) al que se anade una cabeza CNN (32 filtros, kernel 3, hasta 64 tokens) y parametros de recompensa por posicion de beam (`b_k`) y ponderacion (`w`).

La relevancia practica es acotada pero concreta: los sistemas de captioning multibeam suelen degradar la calidad al apostar por la hipotesis con mayor probabilidad del decodificador, que no necesariamente es la mas fiel a la imagen. Este reranker aprende, mediante refuerzo (RL) con recompensa CIDEr esperado, a corregir esa seleccion a partir de un contexto visual en japones (lista de objetos del tipo `物体、物体、…の写真`) y de las 9 beams en el orden de decodificacion. La liberacion es reciente (diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, y su codigo de entrenamiento y evaluacion esta pendiente de publicacion ("coming soon").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-Ja-130M (transformer encoder) + cabeza CNN (32 filtros, kernel 3, hasta 64 tokens) + parametros de beam (`b_k`) y peso (`w`) |
| Parametros totales | 130 millones aproximadamente (backbone ModernBERT-Ja; la cabeza CNN no esta cuantificada en la ficha) |
| Parametros activos | No disponible (no es una arquitectura MoE) |
| Longitud de contexto | No disponible explicitamente; la ficha menciona procesamiento de la lista de objetos visuales y hasta 64 tokens en la cabeza CNN; el limite total del backbone no se indica |
| Tipos de cuantizacion | No disponible (pesos en `model.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | `other` (sin detalle adicional en la ficha) |
| Formato de pesos | `model.pt` (PyTorch), con SHA-256 en `model.pt.sha256`; tokenizer en `tokenizer/` |

## Arquitectura y entrenamiento

El modelo combina un encoder ModernBERT-Ja-130M con una cabeza CNN ligera y dos parametros aprendidos por posicion de beam. Se entrena en dos etapas. La primera (Stage I) es un BERT-CNN de puntuacion de relacion visual tomado de Sabir et al. (2023), entrenado sobre el dataset japones `AhmedSSabir/Textual-Image-Caption-Dataset-JA` (config `t2`, umbral 0.3). La segunda (Stage II, el modelo publicado) aplica RL con recompensa esperada CIDEr sobre 19.253 fotos de entrenamiento de COCO, con 734 fotos de validacion para seleccion de checkpoint, siguiendo la misma receta que el modelo ingles homonimo `ModernBERT-CNN-Reward-Caption-Reranker`.

La configuracion de entrenamiento es: optimizador Adam, learning rates 1e-6 para ModernBERT, 1e-5 para la cabeza CNN y 1e-2 para `b_k` y `w`; 8 fotos por batch y 4 epocas. El entrenamiento completo costo aproximadamente 10 minutos en una unica NVIDIA RTX 4090 (24 GB). El mejor checkpoint corresponde a la epoca 2, con CIDEr de validacion 1.088 frente a 0.865 antes del RL. Como innovacion destacable, el modelo introduce un sesgo por posicion de beam que permite a la reranker aprender desviaciones sistematicas respecto a la probabilidad del decoder, algo que un clasificador de relacion visual puro no captura.

## Capacidades

- Re-ranking de 9 beams de subtitulado japones generados por un modelo externo, en el orden original del decoder.
- Puntuacion de relacion visual entre una lista de objetos en japones (`物体、物体、…の写真`) y cada candidato.
- Aprendizaje por refuerzo con recompensa CIDEr esperado, que reduce levemente la tasa de objetos inventados (CHAIRs).
- Generalizacion a captioners no vistos en entrenamiento (se demuestra con Qwen4 35B-A3B).
- Operacion muy ligera: 130 millones de parametros y entrenamiento en una sola RTX 4090.
- No genera texto: su salida es la seleccion de la mejor beam y una puntuacion por candidato.
- No soporta tool calling, function calling, agentes, vision ni audio; el haptic visual llega como texto del capturador.

## Casos de uso

- Mejora de pipelines de captioning en japones: dado un generador de beams (por ejemplo Gemma 4 12B), se inserta este reranker entre la generacion y la salida final, elevando CIDEr de 0.839 a 1.024 en COCO Karpathy 5K.
- Etiquetado automatico de imagenes para entrenamiento de modelos de vision: al seleccionar la beam mas fiel y con menor tasa de objetos inventados, las anotaciones derivadas contienen menos ruido.
- Sistemas de accesibilidad para usuarios japoneses: descripcion de escenas asistida por VLM con una segunda pasada de verificacion a bajo coste (130M de parametros).
- Moderacion o filtrado de contenido en catalogo de imagenes: la combinacion de contexto visual y beam permite detectar descripciones incoherentes con los objetos realmente presentes.
- Integracion en pipelines de produccion con presupuesto de GPU reducido: el modelo cabe en una GPU de consumo y puede correr en la misma maquina que el captioner o en un servicio independiente.
- Investigacion en RL para captioning: como checkpoint de partida o referencia para reproducir la receta RS con recompensa CIDEr en idiomas distintos del ingles.
- Evaluacion comparativa de captioners: al fijar las 9 beams, se puede medir la calidad real del captioner independientemente de su seleccion top-1.

## Benchmarks y rendimiento

Resultados sobre COCO Karpathy 5K test split (5 captions STAIR por imagen). B-4 = BLEU-4, M = METEOR, R = ROUGE-L, C = CIDEr, CHAIRs = porcentaje de captions que nombran un objeto COCO ausente, V = tamano de vocabulario.

**Gemma 4 12B (visto en entrenamiento)**

| Sistema | B-4 | M | R | C | BERTScore | CHAIRs ↓ | V |
|---|---|---|---|---|---|---|---|
| B0: top beam | 0.284 | 0.282 | 0.459 | 0.839 | 0.793 | 4.6% | 2673 |
| B1: BERT-CNN (Sabir et al., 2023) | 0.278 | 0.282 | 0.454 | 0.833 | 0.793 | 3.9% | 2575 |
| B1 + Consensus | 0.291 | 0.285 | 0.462 | 0.868 | 0.794 | 4.2% | 2566 |
| **Este modelo** | **0.356** | **0.315** | **0.527** | **1.024** | **0.807** | 4.1% | 2343 |
| ORACLE (mejor de las 9) | 0.424 | 0.333 | 0.549 | 1.241 | 0.815 | 3.5% | 2386 |

**Qwen4 35B-A3B (captioner no visto en entrenamiento)**

| Sistema | B-4 | M | R | C | BERTScore | CHAIRs ↓ | V |
|---|---|---|---|---|---|---|---|
| B0: top beam | 0.271 | 0.272 | 0.458 | 0.747 | 0.808 | 4.8% | 2265 |
| B1: BERT-CNN (Sabir et al., 2023) | 0.262 | 0.277 | 0.457 | 0.762 | 0.809 | 4.1% | 2299 |
| B1 + Consensus | 0.280 | 0.279 | 0.467 | 0.791 | 0.811 | 4.5% | 2199 |
| **Este modelo** | **0.345** | **0.306** | **0.529** | **0.931** | **0.816** | **3.9%** | 1985 |
| ORACLE (mejor de las 9) | 0.412 | 0.326 | 0.555 | 1.156 | 0.832 | 3.9% | 2069 |

Notas metodologicas: las metricas se calculan con `pycocoevalcap` sobre tokens MeCab; METEOR usa coincidencia exacta de palabra sin stemming ni sinonimos en japones; SPICE no se reporta porque su parser es solo ingles; BERTScore se calcula con `bert-base-multilingual-cased`. Pruebas bootstrap emparejadas (5.000 remuestreos, IC 95%): mejora de CIDEr frente a top beam de +0.185 [+0.172, +0.198] con Gemma y +0.184 [+0.171, +0.198] con Qwen4; frente a B1 de +0.192 y +0.169 respectivamente. Reduccion de CHAIRs frente a top beam: -0.5 puntos con Gemma y -0.9 con Qwen4, ambas significativas.

## Requisitos de hardware

- VRAM estimada: en inferencia fp32 el backbone de 130M ocupa aproximadamente 0.5 GB; en fp16/bf16 unos 0.26 GB, mas el tokenizer y los buffers. El repositorio ocupa 0.5 GB en disco.
- GPU recomendadas: cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090. Para entrenamiento se uso una unica RTX 4090 (24 GB) durante aproximadamente 10 minutos.
- Cabe en GPU de consumo: si, con amplio margen, tanto en fp32 como en fp16.
- Opciones de despliegue: el modelo se distribuye como `model.pt` con codigo `inference.py` (clase `CaptionReranker`, argumento `device='cuda'` opcional). No se publican pesos GGUF, ONNX ni integraciones con vLLM, TGI, llama.cpp u Ollama; el despliegue se realiza con PyTorch y `snapshot_download` de `huggingface_hub`.
- Latencia y throughput: no se proporcionan mediciones. Por el tamano del backbone (130M) y el procesamiento de 9 beams de hasta 64 tokens en la cabeza, es esperable una inferencia del orden de milisegundos en GPU de consumo, pero no hay dato oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ModernBERT-Ja-CNN-RL-Caption-Reranker (este) | ~130M | no disponible | `other` | Hugging Face, 0 descargas | Reranker japones con RL y recompensa CIDEr |
| `AhmedSSabir/ModernBERT-CNN-Reward-Caption-Reranker` | no disponible | no disponible | no disponible | Hugging Face | Version inglesa de la misma receta; base de la etapa II |
| BERT-CNN de Sabir et al. (2023) | no disponible (etapa I sobre ModernBERT-Ja-130M) | no disponible | no disponible | Referencia en arXiv:2301.08784 | Puntuador de relacion visual sin RL; la mitad de rendimiento en CIDEr |
| ORACLE (mejor de las 9 beams) | no aplica | no aplica | no aplica | No es un modelo | Cota superior empirica: CIDEr 1.241 con Gemma y 1.156 con Qwen4 |

No se dispone de datos publicados de rerankers japoneses de captioning comparables fuera del ecosistema del autor.

## Limitaciones y advertencias

- Entrenado solo con fotos COCO y con subtitulos STAIR como recompensa; la recompensa CIDEr favorece formulaciones que coinciden con las referencias, por lo que las captions seleccionadas usan un vocabulario mas reducido que el top beam (V -12% en ambos captioners).
- Requiere exactamente 9 beams en el orden del decoder y un contexto visual japones con el formato `物体、物体、…の写真`; no funciona con otro numero de beams ni con contextos en otro idioma.
- Metricas en japones limitadas: METEOR usa coincidencia exacta sin stemming ni sinonimos, SPICE no esta disponible y no hay evaluacion humana en japones.
- Riesgo de alucinacion: la propia metrica CHAIRs revela entre 3.9% y 4.1% de captions con objetos COCO inventados; el sistema reduce pero no elimina este fenomeno.
- Licencia `other`: no se especifican terminos de uso comercial; conviene verificar la licencia en la ficha de Hugging Face antes de produccion.
- El codigo de entrenamiento y evaluacion esta pendiente de publicacion ("coming soon"), lo que dificulta la reproducibilidad.
- Depende activamente del captioner emisor: si las 9 beams son de baja calidad, el reranker no puede superar la cota ORACLE (CIDEr 1.241 con Gemma y 1.156 con Qwen4).
- Repositorio recien creado con 0 descargas y 0 likes; sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedSSabir/ModernBERT-Ja-CNN-RL-Caption-Reranker
- Modelo ingles homonimo: https://huggingface.co/AhmedSSabir/ModernBERT-CNN-Reward-Caption-Reranker
- Diagrama de entrenamiento: https://huggingface.co/AhmedSSabir/ModernBERT-CNN-Reward-Caption-Reranker/blob/main/training_process.png
- Dataset japones: https://huggingface.co/datasets/AhmedSSabir/Textual-Image-Caption-Dataset-JA
- Paper BERT-CNN (Sabir et al., 2023): https://arxiv.org/abs/2301.08784
- Backbone: https://huggingface.co/sbintuitions/modernbert-ja-130m
