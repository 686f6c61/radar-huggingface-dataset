# mobilint/Qwen3-VL-2B-Instruct-aries-rb

## Resumen

Qwen3-VL-2B-Instruct-aries-rb es una compilación del modelo multimodal Qwen3-VL-2B-Instruct de Qwen, preparada por Mobilint para su acelerador NPU aries-rb. No es un modelo nuevo entrenado desde cero, sino una versión cuantizada y compilada del checkpoint original, con pesos en formato propietario `.mxq` y un runtime específico (`transformers-mblt`) que permite ejecutar inferencia de imagen-texto sobre hardware dedicado de Mobilint.

El modelo resuelve el problema de desplegar un VLM de 2.000 millones de parámetros (3.135.242.224 parámetros según metadatos del Hub) en un dispositivo de borde con NPU, manteniendo una retención de precisión del 96,80 % frente al modelo en coma flotante en MMMU. Su relevancia actual radica en que demuestra que un modelo multimodal de Qwen puede ejecutarse con cuantización W8A8/W8A16 en hardware no-GPU con contexto de caché de hasta 16.384 tokens, algo poco habitual en el ecosistema open source.

La variante compilada fija `maxSequenceLength` en 1.024 tokens y `maxCacheLength` en 16.384, con batch size 1 y modo de núcleo único en el decodificador. La licencia se mantiene como Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador LLM + codificador de visión), compilado para NPU |
| Parametros totales | 3.135.242.224 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens de secuencia; caché máxima de 16.384 tokens (prefill en bloques de 256, caches de 4096/8192/12288) |
| Tipos de cuantizacion | W8A8 y W8A16 (pesos de 8 bits; activaciones de 8 o 16 bits según proyección) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxq` (formato propietario Mobilint), `model.safetensors`, `HF_RUNTIME_MANIFEST.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-VL-2B-Instruct` (commit `e2378df056d88153dc44616229fa371fcb87e236`) y se compila para el dispositivo aries-rb mediante el runtime `transformers-mblt` 0.1.0. La arquitectura sigue el esquema de Qwen3-VL: un codificador de visión y un decodificador de lenguaje transformer, ambos cuantizados a 8 bits en pesos. En el decodificador, las proyecciones query, key, value, head y router usan activaciones de 8 bits, mientras que output, ffn.up, ffn.gate y ffn.down usan activaciones de 16 bits. El componente de visión emplea el mismo esquema de bits con modo de núcleo `global8` y dos clústeres (`0:0`, `0:1`).

No se dispone de información sobre el dataset de entrenamiento ni sobre fases de RLHF o DPO en la información proporcionada; esos detalles corresponden al modelo upstream Qwen3-VL-2B-Instruct y no se reproducen aquí. La compilación usa un dataset de calibración publicado por Mobilint (`mobilint/Qwen3-VL-2B-Instruct_CalibrationDataset`) y la variante de compilación `llm-w8-s1024-c16k-cut3-all-visdef`, con run `20261222T095240Z-dc9e8db1`. No hay overrides de bits por capa.

## Capacidades

- Generación de texto e inferencia imagen-texto (pipeline `image-text-to-text`).
- Procesamiento de imágenes y vídeo (incluye `video_preprocessor_config.json` y `preprocessor_config.json`).
- Conversación multi-turno mediante plantilla de chat (`chat_template.json`).
- Razonamiento multimodal orientado a preguntas de opción múltiple (evaluado en MMMU).
- Ejecución en NPU aries-rb con batch size 1 y modo de núcleo único.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Inferencia multimodal en dispositivo de borde: el modelo se ejecuta sobre la NPU aries-rb con cuantización W8A8/W8A16, lo que permite clasificar imágenes o responder preguntas sobre ellas en hardware de bajo consumo sin GPU.
- Evaluación de preguntas visuales de opción múltiple: con una retención del 96,80 % en MMMU frente al modelo en coma flotante, es adecuado para tareas de VQA estructurada donde se requiere precisión cercana al modelo original.
- Asistentes de inspección visual en producción: el pipeline `image-text-to-text` y la plantilla de chat permiten integrar el modelo en flujos conversacionales que reciben una imagen y devuelven una respuesta textual.
- Procesamiento de vídeo en el borde: la presencia de `video_preprocessor_config.json` indica soporte de entrada de vídeo, útil para resúmenes o descripciones de clips cortos dentro del límite de 1.024 tokens de secuencia.
- Prototipado con transformers: al cargarse con `AutoModelForImageTextToText` y `trust_remote_code=True`, se integra en pipelines de Python existentes sin reescribir el código de inferencia.
- Despliegue con contexto extendido en caché: aunque la secuencia máxima es 1.024, la caché de hasta 16.384 tokens permite mantener estado entre turnos en conversaciones multimodales dentro de las limitaciones del runtime.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| MMMU | mmmu/mmmu-val-choice-loglikelihood@1 | mmmu/validation/all-847 | 847 | Acc | 0.4286 | 0.4427 | 96,80 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (no GPU). El modelo está compilado específicamente para este dispositivo.
- VRAM estimada: no aplica directamente; el consumo se mide en memoria del NPU. El repositorio ocupa 9,8 GB e incluye `decoder.mxq` (1.888.441.603 bytes), `encoder.mxq` (420.852.489 bytes) y `model.safetensors` (1.254.097.128 bytes).
- GPU recomendadas: no disponible; el modelo no está pensado para ejecutarse en GPU con este formato.
- Compatibilidad con GPU de consumo: no disponible para el formato `.mxq`; requeriría usar el modelo upstream Qwen3-VL-2B-Instruct.
- Opciones de despliegue: `transformers-mblt==0.1.0` con `AutoModelForImageTextToText` y `AutoProcessor`, `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la información proporcionada. El runtime fija batch size 1, prefill chunk size 256 y modo de núcleo único.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-VL-2B-Instruct-aries-rb | 3.135.242.224 | 1.024 secuencia / 16.384 caché | Apache 2.0 | `.mxq`, safetensors | Hugging Face (584 descargas) |
| Qwen/Qwen3-VL-2B-Instruct (upstream) | no disponible en la información | no disponible en la información | Apache 2.0 | safetensors | Hugging Face |
| Otros VLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo upstream, ya que no se han proporcionado datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Secuencia máxima de 1.024 tokens: el runtime compilado limita la longitud de secuencia, lo que restringe entradas largas aunque la caché llegue a 16.384 tokens.
- Batch size fijo de 1: no soporta procesamiento por lotes en esta compilación.
- Dependencia de hardware propietario: los pesos `.mxq` solo son utilizables con la NPU aries-rb y el runtime `transformers-mblt`; no son portables a GPU ni a otros aceleradores.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que herede del modelo upstream.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 heredada del upstream; el repositorio no concede derechos adicionales.
- Retención de precisión: 96,80 % en MMMU implica una pérdida de aproximadamente 1,4 puntos porcentuales respecto al modelo en coma flotante, que debe tenerse en cuenta en aplicaciones sensibles a la precisión.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `proxy_qwen3_vl.py` antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-2B-Instruct-aries-rb
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Checkpoint upstream: `Qwen/Qwen3-VL-2B-Instruct@e2378df056d88153dc44616229fa371fcb87e236`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-VL-2B-Instruct_CalibrationDataset/tree/3416ecb6fcabeb1eb9dd0a4808424b3a6d47303f
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Runtime PyPI: `transformers-mblt==0.1.0`
