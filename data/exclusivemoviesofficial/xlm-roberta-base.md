# ExclusiveMoviesOfficial/xlm-roberta-base

## Resumen

`ExclusiveMoviesOfficial/xlm-roberta-base` es una réplica del repositorio `FacebookAI/xlm-roberta-base`, publicada por la entidad EXCLUSIVE MOVIES LTD. Según la propia model card, los ficheros de pesos y los ficheros auxiliares son byte a byte idénticos a los del repositorio original (verificado por sha256 sobre 9 ficheros, con fecha 2026-12-09). No se ha realizado ningún entrenamiento, ajuste fino, evaluación ni modificación por parte de la organización que lo republica.

El modelo subyacente es XLM-RoBERTa en su variante base, un encoder transformer multilingüe presentado por Conneau et al. en el artículo "Unsupervised Cross-lingual Representation Learning at Scale" (arXiv:1911.02116). Se preentrenó con el objetivo de modelado de lenguaje enmascarado (MLM) sobre 2,5 TB de datos de CommonCrawl filtrados que cubren 100 idiomas. Con 278.885.778 parámetros, su propósito principal es servir como extractor de representaciones y como base para ajuste fino en tareas de comprensión (clasificación de secuencias, etiquetado de tokens, question answering), no como modelo generativo.

Su relevancia actual es la de un encoder multilingüe consolidado y ampliamente utilizado como línea base para tareas de PLN en decenas de idiomas, incluido el castellano, con soporte en los principales ecosistemas de inferencia (PyTorch, TensorFlow, JAX y ONNX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, variante de RoBERTa) |
| Parametros totales | 278.885.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base de la familia trabaja habitualmente con 512 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 100 idiomas (multilingual; lista completa en los tags: af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | other (el repositorio original declara MIT en metadatos, sin texto de licencia ni titular de copyright; esta réplica registra "other" y no asume la reclamación) |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX, ONNX |

## Arquitectura y entrenamiento

XLM-RoBERTa base es un transformer encoder bidireccional derivado de RoBERTa, con 12 capas, 768 dimensiones de representación y 12 cabezas de atención (datos de la arquitectura de la familia XLM-R base; la model card no detalla la configuración interna). El preentrenamiento se realizó con el objetivo MLM: se enmascara el 15 % de los tokens de entrada y el modelo predice los tokens enmascarados, lo que permite aprender representaciones bidireccionales de la oración. A diferencia de los modelos autorregresivos como GPT, no enmascara los tokens futuros internamente.

Los datos de entrenamiento consisten en 2,5 TB de CommonCrawl filtrado en 100 idiomas. La model card no indica el número exacto de tokens procesados, la composición por idioma ni si se aplicaron fases de RLHF o DPO (no aplica en un encoder MLM). La innovación destacable del trabajo original es el escalado del aprendizaje de representaciones cross-lingual a 100 idiomas con un vocabulario compartido, lo que permite transferencia entre idiomas en tareas downstream.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) en 100 idiomas.
- Extracción de características y embeddings de texto multilingües para tareas downstream.
- Base para ajuste fino en clasificación de secuencias, etiquetado de tokens y question answering.
- Comprensión bidireccional del contexto de la oración (encoder, no generativo).
- Soporte multilingüe amplio con vocabulario compartido y transferencia cross-lingual.
- No soporta generación de texto autorregresiva, tool calling, function calling, agentes, razonamiento multi-paso ni visión o audio.

## Casos de uso

- Clasificación de textos multilingües: ajuste fino de una cabeza de clasificación sobre los embeddings del encoder para moderación de contenido, análisis de sentimiento o categorización de tickets en castellano y otros idiomas, aprovechando el vocabulario compartido y la transferencia cross-lingual.
- Etiquetado de tokens (NER, POS): ajuste fino para extracción de entidades nombradas en corpus multilingües, con la ventaja de que un único modelo cubre 100 idiomas sin necesidad de modelos por idioma.
- Question answering extractivo: ajuste fino sobre pares pregunta-contexto para localizar la respuesta en el texto, típico de sistemas de búsqueda documental y atención al cliente.
- Búsqueda semántica y recuperación de información: uso de los embeddings del encoder para indexar y recuperar documentos en varios idiomas, con similitud coseno entre representaciones.
- Filtrado y deduplicación de corpus: cálculo de embeddings para detectar documentos duplicados o casi duplicados en pipelines de curación de datos multilingües.
- Análisis de reseñas y opiniones: clasificación de sentimiento y extracción de aspectos en reseñas de productos en múltiples idiomas, con ajuste fino supervisado.
- Detección de idioma y normalización de texto: uso de las representaciones y del tokenizador multilingüe para tareas auxiliares de preprocesamiento en pipelines de PLN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta réplica no incluye métricas propias y remite a las afirmaciones del repositorio original, que no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (278,9 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en fp16/bf16 se reduce a unos 0,56 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; A100, H100, RTX 4090 o RTX 3090 son más que suficientes y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (PyTorch, TensorFlow, JAX), ONNX Runtime, y servidores de inferencia compatibles con modelos de la familia transformers; no se confirma soporte específico de vLLM, llama.cpp u Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/xlm-roberta-base (réplica) | 278,9 M | no disponible | 100 | other | Hugging Face (101 descargas, 0 likes) |
| FacebookAI/xlm-roberta-base (original) | 278,9 M | no disponible | 100 | MIT declarada en metadatos, sin texto de licencia | Hugging Face |
| xlm-roberta-large | no disponible en la informacion | no disponible | 100 | MIT declarada en metadatos | Hugging Face |
| mBERT (bert-base-multilingual-cased) | no disponible en la informacion | no disponible | 104 | Apache 2.0 (según el repositorio original, no confirmado aquí) | Hugging Face |

La réplica es funcionalmente idéntica al original en pesos y ficheros auxiliares; la diferencia relevante es la licencia registrada ("other" frente a la declaración MIT del original) y la ausencia de garantías por parte de la organización que republica.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generación de texto, chat, tool calling ni agentes; la model card recomienda modelos como GPT-2 para generación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de predicciones erróneas en fill-mask y en tareas downstream si el ajuste fino es insuficiente.
- Sesgos conocidos: el preentrenamiento sobre CommonCrawl filtrado puede arrastrar sesgos de género, etnia y dominio; la model card no documenta análisis de sesgo.
- Limitaciones de contexto: la longitud máxima de contexto no se detalla en la información proporcionada; conviene verificar la configuración del tokenizador antes de usarlo en producción.
- Restricciones de licencia: el repositorio registra "other" y no incluye texto de licencia ni titular de copyright; el original declara MIT en metadatos sin texto. Para uso comercial conviene consultar con el titular original y no asumir MIT por la réplica.
- Caveat de producción: al ser una réplica no oficial, no hay garantía de mantenimiento, soporte ni actualizaciones por parte de la organización que la publica; se recomienda usar el repositorio original `FacebookAI/xlm-roberta-base` salvo necesidad específica.
- El tamaño del repositorio (6,3 GB) incluye múltiples formatos de pesos (PyTorch, TensorFlow, JAX, ONNX, safetensors), lo que puede complicar la descarga en entornos con ancho de banda limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/xlm-roberta-base
- Repositorio original: https://huggingface.co/FacebookAI/xlm-roberta-base
- Artículo: https://arxiv.org/abs/1911.02116
- Repositorio de código original: https://github.com/pytorch/fairseq/tree/master/examples/xlmr
- Búsqueda de modelos ajustados de la familia: https://huggingface.co/models?search=xlm-roberta
