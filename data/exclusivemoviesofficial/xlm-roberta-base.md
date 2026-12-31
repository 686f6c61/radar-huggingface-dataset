# ExclusiveMoviesOfficial/xlm-roberta-base

## Resumen

Este repositorio es una copia sin modificaciones de los pesos de `FacebookAI/xlm-roberta-base`, republicada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD) el 9 de diciembre de 2026. Segun la propia model card, los 9 ficheros comparados (shards de pesos y ficheros pequenos) son identicos byte a byte al original mediante verificacion sha256 y object ids LFS; no se ha entrenado, ajustado, evaluado ni modificado nada. Su utilidad practica, por tanto, es la del modelo original, no la de una variante nueva.

XLM-RoBERTa base es un encoder transformer multilingue derivado de RoBERTa, preentrenado con el objetivo de modelado de lenguaje enmascarado (MLM) sobre 2,5 TB de datos CommonCrawl filtrados que cubren 100 idiomas. Se publico con el articulo "Unsupervised Cross-lingual Representation Learning at Scale" (Conneau et al., 2019) y su proposito principal es servir de base para fine-tuning en tareas de comprension: clasificacion de secuencias, etiquetado de tokens, question answering y extraccion de caracteristicas. Su relevancia actual radica en que sigue siendo un encoder multilingue ligero y bien soportado en el ecosistema transformers.

Con 278.885.778 parametros en el checkpoint (incluyendo la cabeza de MLM, y sin contar el embedding de posiciones adaptativo), arquitectura de 12 capas y un vocabulario compartido de 250.002 tokens para 100 idiomas, es un modelo de embedding/encoding, no un generador de texto. El pipeline declarado es `fill-mask`. La licencia registrada en el Hub es `other` (nombre declarado: `proprietary-exclusive-movies-ltd`), con la advertencia explicita de que el repositorio no puede respaldar la licencia MIT que declara el original en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia RoBERTa / XLM-R), 12 capas, bidireccional |
| Parametros totales | 278.885.778 (metadatos del Hub, incluye cabeza MLM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los modelos XLM-R base se usan tipicamente con 512 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (el tag `base_model:quantized:FacebookAI/xlm-roberta-base` indica que existen copias cuantizadas del modelo base, sin detalle de metodos) |
| Idiomas soportados | 100 idiomas, incluyendo es, ca, gl, eu, en, fr, de, it, pt, ar, zh, ja, hi y el resto de la lista de etiquetas del Hub |
| Licencia | `other` (nombre declarado: proprietary-exclusive-movies-ltd); el upstream declara MIT sin texto de licencia ni titular |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX y ONNX (segun etiquetas del Hub) |

Otros datos del repositorio: tamano del repo 6,3 GB; 243 descargas; 1 like; creado el 2026-12-09; actualizado el 2026-12-31; libreria `transformers`; compatible con endpoints.

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en RoBERTa, multilingue, con vocabulario SentencePiece compartido de 250.002 tokens entre los 100 idiomas soportados. No hay modificaciones respecto del checkpoint `FacebookAI/xlm-roberta-base` en la revision `e73636d4f797dec63c3081bb6ed5c7b0bb3f2089`. El preentrenamiento del original empleo 2,5 TB de datos CommonCrawl filtrados y el objetivo MLM: se enmascara el 15 % de los tokens de la entrada y el modelo predice los tokens enmascarados, lo que produce representaciones bidireccionales de la frase. No hay informacion en la model card sobre algoritmos de optimizacion, numero exacto de pasos, datos de RLHF o DPO (no aplican a un encoder MLM) ni innovaciones tecnicas adicionales.

La model card del repositorio advierte explicitamente de que las afirmaciones de entrenamiento, evaluacion y benchmarks son de los autores originales (checkeables en el repositorio fuente) y no de ExclusiveMoviesOfficial. La republicacion no anade entrenamiento, ajuste ni evaluacion; el unico cambio documentado es la propia model card.

## Capacidades

- Modelado de lenguaje enmascarado (`fill-mask`): predice el token oculto en huecos de una frase, con distribucion de probabilidades por candidato.
- Extraccion de caracteristicas y embeddings de frase para tareas downstream: el uso previsto es el fine-tuning en clasificacion de secuencias, etiquetado de tokens y question answering.
- Representaciones contextuales bidireccionales, adecuadas para decisiones sobre la frase completa (potencialmente enmascarada).
- Cobertura multilingue de 100 idiomas con vocabulario compartido, lo que permite transferencia entre idiomas al ajustar el modelo.
- No incluye generacion de texto libre: la model card remite a modelos como GPT-2 para tareas de generacion.
- No se documentan capacidades de tool calling, function calling, razonamiento en varios pasos, agentes, modo think, vision ni audio.

## Casos de uso

- Clasificacion de textos multilingues: ajustar una cabeza de clasificacion sobre las representaciones del encoder para moderacion de contenido, deteccion de spam o analisis de sentimiento en 100 idiomas con un unico modelo.
- Busqueda semantica y recuperacion: usar los embeddings de frase extraidos del encoder como vector de representacion para un indice de busqueda multilingue, reduciendo la necesidad de modelos separados por idioma.
- Etiquetado de entidades (NER) en correos o documentos: el pipeline de token classification del ecosistema transformers funciona directo sobre el encoder tras un fine-tuning con un dataset etiquetado de entidades.
- Question answering extractivo: entrenar la cabeza de QA sobre pares pregunta-respuesta con contexto para respuestas tipo span, adecuado para sistemas de FAQ corporativos multilingues.
- Completado de huecos en formularios o bases de datos: el pipeline `fill-mask` puede resolver campos incompletos o ambiguos en entradas de datos de paises con varios idiomas.
- Integracion como backbone de sistemas de analisis de reseñas o tickets: al ser un encoder de 278 M parametros, el coste de inferencia es bajo comparado con modelos generativos, y su salida se puede usar como entrada de clasificadores o rerankers.
- Transferencia entre idiomas en pocos datos: ajustar el modelo en un idioma con datos etiquetados y evaluar en otro idioma relacionado, gracias al vocabulario y al preentrenamiento comunes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio incluye unicamente la cita bibliografica al articulo original y ejemplos de uso en `fill-mask` y extraccion de caracteristicas; no hay numeros de MMLU, GLUE, XNLI ni similares en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en float32 (278,9 M parametros x 4 bytes) y unos 0,56 GB en float16/bfloat16; el checkpoint completo con todos los formatos del repo ocupa 6,3 GB en disco.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM (por ejemplo GTX 1650, RTX 3050) para encoders en precision media; recomendadas A100, H100 o L4 para fine-tuning o lotes grandes.
- Cabe en GPU de consumo: si, un modelo de este tamano cabe en RTX 3060, RTX 4090 y similares con amplio margen.
- Opciones de despliegue: `transformers` (libreria declarada), servidores de inferencia compatibles con pipelines de transformers y despliegue por ONNX Runtime; no hay ficha de despliegue especifica en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLM-RoBERTa base (este repo) | 278.885.778 | No disponible | Encoder MLM, 100 idiomas | `other` (proprietary-exclusive-movies-ltd) en este repo; MIT declarada en upstream | Hub, copia byte a byte del original |
| FacebookAI/xlm-roberta-base | No disponible en esta ficha | No disponible | Encoder MLM, 100 idiomas | MIT declarada en metadatos, sin texto de licencia | Hub |
| Copias cuantizadas de FacebookAI/xlm-roberta-base | No disponible | No disponible | Encoder MLM cuantizado | Depende de cada repo | Hub (referenciadas por el tag `base_model:quantized`) |

No se dispone de datos de rendimiento para esta comparativa, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El repo no entrena, ajusta, evalua ni modifica el modelo; no hay mejora alguna sobre el original y las afirmaciones de la model card pertenecen a los autores originales.
- La licencia es `other` con nombre declarado `proprietary-exclusive-movies-ltd`; el upstream declara MIT sin texto de licencia ni titular. Es necesario revisar los terminos antes de uso comercial y no se puede asumir la licencia MIT del original para esta copia.
- El modelo es un encoder MLM: no genera texto de forma fiable y la model card desaconseja su uso para tareas de generacion.
- No hay datos de sesgos, alucinacion o limitaciones de contexto en la informacion disponible; el entrenamiento sobre CommonCrawl introduce potenciales sesgos de contenido web no auditados en esta ficha.
- No es apto para tool calling, agentes, question answering generativo ni tareas de razonamiento en varios pasos.
- La ficha de benchmarks esta vacia: no hay evidencia cuantitativa de rendimiento en el material proporcionado para valorar el modelo frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/xlm-roberta-base
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper: https://arxiv.org/abs/1911.02116
- Codigo original (fairseq): https://github.com/pytorch/fairseq/tree/master/examples/xlmr
- Busqueda de modelos XLM-R en el Hub: https://huggingface.co/models?search=xlm-roberta
