# Horizon-Labs/multilingual-emotions-base

## Resumen

Multilingual Emotions (base) es un clasificador de emociones multi-etiqueta desarrollado por Horizon-Labs, entrenado sobre mmBERT-base de JHU CLSP. Emite las 28 etiquetas del conjunto GoEmotions de Google (admiration, amusement, anger, ..., surprise, neutral), con una probabilidad independiente por etiqueta mediante activación sigmoide, de modo que un mismo texto puede recibir varias emociones o solo `neutral`.

El modelo cubre inglés y otros 35 idiomas (entre ellos espanol, aleman, frances, portugues, italiano, neerlandes, polaco, ruso, ucraniano, arabe, hindi, chino, japones, coreano, vietnamita, tailandes, indonesio, suajili, afrikaans, tatar y hausa) y funciona como alternativa multilingue directa a clasificadores GoEmotions solo en ingles como SamLowe/roberta-base-go_emotions: mismas etiquetas, misma salida sigmoide, misma logica de umbrales.

Con 307,5 millones de parametros, licencia Apache-2.0 y artefactos ONNX para CPU y navegador (transformers.js), resulta relevante para pipelines de moderacion, analisis de sentimiento fino y monitorizacion de conversaciones en produccion que necesitan cobertura multilingue sin depender de modelos cerrados. Incluye umbrales por etiqueta (`thresholds.json`) calibrados sobre el conjunto de validacion de GoEmotions y un mapeo a las 6 emociones de Ekman (`ekman_mapping.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-base) |
| Parametros totales | 307.551.772 (308M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX int8 (`onnx/model_quantized.onnx`, embeddings int8, 641 MB), q8 via transformers.js, fp32 |
| Idiomas soportados | 36: ingles y otros 35 (de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, sv, da, no, fi, hu, el, tr, ar, he, fa, hi, mr, bn, ur, zh, ja, ko, vi, th, id, sw, af, tt, ha) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Modelo encoder basado en mmBERT-base de jhu-clsp, una familia ModernBERT multilingue que sustituye la atencion clasica por mecanismos de atencion local y global combinados con mejoras de eficiencia propias de ModernBERT. La cabeza de clasificacion produce 28 salidas independientes con activacion sigmoide para clasificacion multi-etiqueta; el modelo base esta bajo licencia Apache-2.0.

El entrenamiento parte de los datos de GoEmotions (`google-research-datasets/go_emotions`, comentarios de Reddit en ingles) y de `Horizon-Labs/go-emotions-multilingual`, un conjunto multilingue derivado. La model card indica que los benchmarks se usaron solo para evaluacion y que se eliminaron los textos de entrenamiento que aparecian en ellos, para evitar contaminacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Se publican umbrales por etiqueta ajustados sobre el conjunto de validacion de GoEmotions, recomendados en lugar de 0,5 para etiquetas raras (grief, pride, relief, nervousness).

## Capacidades

- Clasificacion multi-etiqueta de emociones con 28 etiquetas GoEmotions (admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise, neutral).
- Asignacion opcional de un umbral especifico por etiqueta mediante `thresholds.json`.
- Agrupacion a las 6 emociones basicas de Ekman (anger, disgust, fear, joy, sadness, surprise) con `ekman_mapping.json` y agregacion por maximo.
- Cobertura multilingue en 36 idiomas, incluidos espanol, aleman, frances, portugues, chino, japones, arabe, hindi y suajili.
- Funciona como alternativa compatible con clasificadores GoEmotions solo en ingles, con la misma interfaz de salida sigmoide.
- Exportaciones ONNX para inferencia en CPU y en navegador mediante transformers.js (`dtype: "q8"`).
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio.

## Casos de uso

- Moderacion de comentarios en plataformas multilingues: clasificar en tiempo real toxicidad y emociones negativas (anger, disgust, disapproval, annoyance) en 36 idiomas y activar revision humana cuando la puntuacion combinada supere los umbrales por etiqueta.
- Analisis de sentimiento fino en encuestas abiertas: sustituir un clasificador binario positivo/negativo por 28 etiquetas que distinguen gratitude de admiration o remorse de sadness, con umbrales calibrados para las etiquetas frecuentes y raras.
- Monitorizacion de atencion al cliente: puntuar transcripciones de chats multilingues para detectar frustracion (anger, annoyance) y escalar automaticamente tickets a un agente senior.
- Investigacion en ciencias sociales y linguistica computacional: etiquetar corpus de redes sociales en varios idiomas con un esquema comun (GoEmotions) y comparar distribuciones de emociones entre idiomas.
- Clasificacion de resenas de producto o aplicacion: detectar quejas concretas (disappointment, disapproval) frente a testimonios positivos (approval, gratitude, excitement) para priorizar incidencias.
- Bienestar y analisis de salud mental en foros: marcar mensajes con alta probabilidad de grief, sadness o nervousness para enrutarlos a recursos de apoyo, con supervision humana.
- Uso en el navegador con transformers.js: integrar la version ONNX int8 (641 MB) en una extension o app web para clasificar texto escrito por el usuario sin enviar datos a servidores externos.
- Enriquecimiento de datasets para entrenamiento: preetiquetar grandes volumenes de texto multilingue a bajo coste en CPU y revisar solo las muestras con puntuaciones en la zona dudosa.

## Benchmarks y rendimiento

Resultados publicados por el autor (macro-F1; GoEmotions test con 5.427 comentarios en ingles; BRIGHTER con hasta 1.500 textos de test por idioma en 28 idiomas, solo modelos con las 28 etiquetas se puntuan en GoEmotions):

| Modelo | Licencia | GoEmotions macro-F1 @0.5 | GoEmotions macro-F1 (umbrales ajustados) | BRIGHTER 6 emociones | BRIGHTER 4 emociones | Etiquetas |
|---|---|---|---|---|---|---|
| multilingual-emotions-base (308M) | Apache-2.0 | 0,473 | **0,516** | 0,420 | 0,449 | 28 GoEmotions, multilingue |
| multilingual-emotions-small (141M) | Apache-2.0 | 0,447 | 0,494 | 0,406 | 0,432 | 28 GoEmotions, multilingue |
| SamLowe/roberta-base-go_emotions (125M) | MIT | 0,450 | 0,519 | 0,282 | 0,291 | 28 GoEmotions, ingles |
| AnasAlokla/multilingual_go_emotions | MIT | 0,455 | 0,538 | 0,337 | 0,355 | 28 GoEmotions, multilingue |
| j-hartmann/emotion-english-distilroberta-base (82M) | no disponible | — | — | 0,297 | 0,315 | 7 etiquetas, ingles |
| MilaNLProc/xlm-emo-t (278M) | no disponible | — | — | — | 0 (dato truncado en la informacion disponible) | no disponible |

Nota adicional del autor: `onnx/model_quantized.onnx` (int8 en embeddings, 641 MB) coincide con fp32 en el 99,1% de 448 textos de test evaluando las 28 etiquetas con umbral 0,5.

## Requisitos de hardware

- Inferencia fp32: unos 1,2 GB de VRAM (308M parametros en fp32), holgado en cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) y viable en CPU para procesamiento por lotes.
- Inferencia int8 ONNX (641 MB): unos 0,7-1 GB de memoria total, ejecutable en CPU y en el navegador con transformers.js (`dtype: "q8"`).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; modelos de datacenter (A100, H100) solo tienen sentido para grandes volumenes en lote, no para latencia individual.
- Opciones de despliegue: transformers (pipeline `text-classification`), transformers.js, ONNX Runtime, text-embeddings-inference y endpoints compatibles de Hugging Face. Compatible tambien con Ollama/llama.cpp solo si el formato consolidado se convierte a GGUF, ya que el modelo no publica pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano (308M, encoder) se situa en el orden de milisegundos por texto corto en GPU y decenas de milisegundos en CPU, pero son estimaciones, no datos del autor.

## Comparativa con modelos similares

| Aspecto | multilingual-emotions-base | SamLowe/roberta-base-go_emotions | multilingual-emotions-small | AnasAlokla/multilingual_go_emotions |
|---|---|---|---|---|
| Parametros | 308M | 125M | 141M | no disponible |
| Idiomas | 36 | Ingles | 36 | multilingue (lista no detallada) |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| GoEmotions macro-F1 (ajustado) | 0,516 | 0,519 | 0,494 | 0,538 |
| BRIGHTER 6 emociones | 0,420 | 0,282 | 0,406 | 0,337 |
| Licencia | Apache-2.0 | MIT | Apache-2.0 | MIT |
| ONNX / transformers.js | Si | ONNX no indicado | Si | no disponible |
| Base | mmBERT-base | RoBERTa-base | mmBERT | no disponible |

Frente a la version small (141M), la base gana 0,026 de macro-F1 en GoEmotions y 0,014 en BRIGHTER con el doble de parametros. Frente a modelos solo en ingles, la ventaja no esta en GoEmotions (ambiguos) sino en BRIGHTER, donde la brecha es de 0,13 puntos en la metrica de 6 emociones. AnasAlokla/multilingual_go_emotions obtiene mejor macro-F1 en GoEmotions (0,538 frente a 0,516), pero pierde en BRIGHTER (0,337 frente a 0,420).

## Limitaciones y advertencias

- El rendimiento en GoEmotions es modesto en terminos absolutos (macro-F1 de 0,516 con umbrales ajustados): las etiquetas raras son dificiles y los errores se concentran en emociones solapadas (annoyance vs anger, admiration vs approval).
- La evaluacion multilingue (BRIGHTER) se hace tras agrupar en 6 emociones; no hay datos publicados de macro-F1 por idioma ni de exactitud en las 28 etiquetas fuera del ingles. El rendimiento en idiomas de bajos recursos (suajili, hausa, tatar) es probablemente peor.
- Riesgo de alucinacion no aplica como tal al ser clasificador, pero si existe sobredeteccion de emociones: usar el umbral 0,5 para etiquetas raras produce falsos positivos recomendables de corregir con `thresholds.json`.
- Calibracion dependiente de la distribucion: los umbrales se ajustaron sobre GoEmotions (Reddit) y BRIGHTER dev; en dominios muy distintos (documentacion tecnica, texto literario) puede requerir reajuste de umbrales.
- Licencia Apache-2.0: uso comercial permitido sin restricciones relevantes, con atribucion; el modelo base mmBERT-base tambien es Apache-2.0.
- El modelo se entrenado sobre Reddit y textos de redes sociales; puede heredar sesgos sociodemograficos y culturales de esos datos y mostrar peor desempeno en registros formales.
- No es un modelo generativo: no produce texto, no mantiene conversation ni soporta tool calling; solo clasifica un texto de entrada.
- La longitud maxima de entrada no esta indicada en la informacion disponible; textos largos deberan dividirse en fragmentos y agregarse, lo que afecta al coste en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-emotions-base
- Version small: https://huggingface.co/Horizon-Labs/multilingual-emotions-small
- Version basic emotions (6 + neutral): https://huggingface.co/Horizon-Labs/multilingual-basic-emotions-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-emotions
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset multilingue: https://huggingface.co/datasets/Horizon-Labs/go-emotions-multilingual
- Dataset BRIGHTER (emociones): https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Alternativa en ingles: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Alternativa multilingue: https://huggingface.co/AnasAlokla/multilingual_go_emotions
- Alternativa 7 emociones (ingles): https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Alternativa XLM: https://huggingface.co/MilaNLProc/xlm-emo-t
