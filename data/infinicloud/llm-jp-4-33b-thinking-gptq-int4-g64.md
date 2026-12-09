# InfiniCloud/llm-jp-4-33b-thinking-GPTQ-INT4-G64

## Resumen

llm-jp-4-33b-thinking-GPTQ-INT4-G64 es una versión cuantizada a INT4 del modelo japonés llm-jp-4-33b-thinking, publicada por InfiniCloud. El objetivo es permitir la ejecución de un modelo denso de 33B parámetros de tipo "writer" en japonés sobre GPUs de gama alta de consumo profesional (48 GB), reduciendo el peso serializado de los shards de 66,4 GB en BF16 a 20,6 GB, una reducción de aproximadamente el 69%.

El checkpoint emplea GPTQ W4A16 con pesos INT4 simétricos, activaciones en BF16 y tamaño de grupo 64, cuantizando las 448 proyecciones Linear de atención y MLP en las 64 capas del decodificador. Se mantienen fuera de la cuantización los embeddings, el `lm_head` atado, las normalizaciones y el resto de parámetros no seleccionados. La calibración se realizó con 512 conversaciones de `HuggingFaceH4/ultrachat_200k` (split `train_sft`, semilla 42, máximo 2048 tokens, `reasoning_effort=medium`).

La relevancia del artefacto radica en que ofrece un checkpoint calibrado y verificado, con metadatos de cuantización exactos y comparación frente al modelo BF16 original, de modo que el usuario puede evaluar un artefacto fijo sin repetir el proceso de calibración GPTQ. Está pensado para servir como escritor japonés junto a un VLM en despliegues con GPUs de 80 GB, o de forma autónoma en GPUs de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador de 64 capas), familia Llama |
| Parametros totales | 6.402.217.856 (según safetensors del repo); el modelo base se denomina 33B y la cuantización afecta a 31.205.621.760 elementos de peso |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la evaluación usó un límite de contexto de 16.384 tokens) |
| Tipos de cuantizacion | GPTQ W4A16, INT4 simétrico, grupo 64, activaciones BF16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ, INT4) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de tipo decodificador con 64 capas, identificado en la familia Llama y con 33B parámetros nominales. La versión aquí descrita no reentrena el modelo: aplica cuantización post-entrenamiento GPTQ sobre las proyecciones de atención y MLP, con ordenación de activaciones `weight`, grupo 64 y pesos INT4 simétricos con activaciones en BF16. La calibración utiliza 512 conversaciones de `HuggingFaceH4/ultrachat_200k` con `reasoning_effort=medium`, semilla 42 y truncado a 2048 tokens; el proceso completo de cuantización requirió 56 minutos y 36 segundos y un máximo observado de 22.554 MiB de VRAM.

El modelo base incorpora un modo de razonamiento controlable mediante el parámetro `reasoning_effort` (valores observados: `low` y `medium`), así como una plantilla de chat propia. El tokenizador es de tipo Unigram y el repositorio incluye una modificación de compatibilidad en `llmjp4_tokenizer.py` para Transformers 5.14.1 que preserva el backend Unigram del `tokenizer.json` original; los identificadores de token, la decodificación, la plantilla de chat y el comportamiento de tokens especiales fueron verificados contra el tokenizador fuente fijado. El resto de ficheros del tokenizador son byte-idénticos a la revisión fuente, por lo que `trust_remote_code` es opcional.

## Capacidades

- Generación de texto conversacional y de tipo "writer" en japonés e inglés.
- Razonamiento con modo de esfuerzo configurable mediante `reasoning_effort` (observados `low` y `medium`).
- Razonamiento matemático evaluado sobre el conjunto japonés MGSM (250 preguntas).
- Generación de salida estructurada tipo JSON, aunque sin garantía de cumplimiento estricto (ver limitaciones).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.
- Capacidades multilingües limitadas a inglés y japonés según los metadatos del repositorio.

## Casos de uso

- Escritura y redacción en japonés en producción: el checkpoint está diseñado explícitamente como "Japanese writer" y cabe en una GPU de 48 GB, lo que permite desplegarlo de forma dedicada para generación de contenido, resúmenes y reescritura en japonés con calidad cercana al BF16 (76,0% frente a 78,0% en MGSM japonés).
- Asistente conversacional multi-turno en japonés: la ventana de contexto utilizada en evaluación (16.384 tokens) permite mantener conversaciones largas con historial extenso, adecuado para atención al cliente o soporte técnico en japonés.
- Servicio combinado de escritor japonés junto a un VLM: en GPUs de 80 GB puede convivir con un modelo multimodal (por ejemplo, un modelo de visión en FP8) para tareas de descripción de imágenes, OCR o documentación con salida redactada en japonés.
- Razonamiento matemático y resolución de problemas en japonés: útil para tutores automáticos o herramientas educativas que requieran explicaciones paso a paso en japonés, con modo de razonamiento de bajo esfuerzo para minimizar latencia.
- Generación de JSON para APIs internas: puede emplearse como generador de payloads estructurados siempre que se acompañe de decodificación restringida y validación o reparación de la salida, dado que en `reasoning_effort=low` el modelo tiende a envolver el JSON en bloques de código Markdown.
- Evaluación y benchmarking de cuantizaciones: al incluir manifiesto de cuantización y resumen de evaluación, sirve como artefacto de referencia para comparar el impacto de GPTQ INT4 frente a BF16 en tareas japonesas.
- Despliegue en GPUs sin aritmética NVFP4 nativa: para infraestructuras que soportan kernels GPTQ INT4 pero no disponen de aceleración NVFP4, este checkpoint es una alternativa directa.

## Benchmarks y rendimiento

Evaluación sobre el conjunto japonés MGSM (250 preguntas), mismos prompts, tokenizador fuente, cinco ejemplos few-shot, `reasoning_effort=low`, temperatura 0, semilla 42, límite de generación de 4096 tokens y contexto de 16.384 tokens:

| Modelo | Correctas | Puntuación | Respuestas finales completas | Terminadas por longitud |
|---|---:|---:|---:|---:|
| Fuente BF16 | 195/250 | 78,0% | 249/250 | 1 |
| GPTQ INT4 G64 | 190/250 | 76,0% | 250/250 | 0 |
| Diferencia INT4 − BF16 | −5 | −2,0 pp | +1 | −1 |

En el análisis por pares, 7 preguntas erróneas en BF16 pasaron a correctas con INT4 y 12 correctas en BF16 pasaron a erróneas con INT4. El autor advierte que se trata de una única ejecución fija y que no establece equivalencia estadística ni calidad general. La regla de extracción estricta puntuó 0 en ambos modelos porque la redacción de las respuestas no coincidía con la frase exigida, por lo que se empleó extracción numérica flexible.

## Requisitos de hardware

- Peso serializado del checkpoint: 20,606 GB (19,191 GiB) en dos shards, frente a 66,439 GB (61,876 GiB) del BF16 original.
- VRAM recomendada para uso autónomo: GPU de clase 48 GB, con margen para caché KV, workspace de ejecución y peticiones largas o concurrentes.
- GPU de 32 GB: puede funcionar con contexto y concurrencia limitados.
- GPU de 24 GB (por ejemplo, L4): insuficiente para el perfil denso probado; el autor sugiere el modelo relacionado 32B-A3B para objetivos autónomos de 24 GB.
- GPU de 80 GB: permite ejecutar este modelo junto a otro modelo (por ejemplo, un VLM en FP8) en el mismo dispositivo.
- VRAM máxima observada durante la cuantización: 22.554 MiB (no es un requisito de inferencia).
- Opciones de despliegue: vLLM (soporte explícito y probado); compatible con Transformers. Otros runners (llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4-33b-thinking-GPTQ-INT4-G64 | 33B nominales (6,4B según safetensors del repo) | no disponible (evaluado a 16.384) | GPTQ INT4, grupo 64 | apache-2.0 | Hugging Face, 40 descargas |
| llm-jp-4-33b-thinking (BF16) | 33B nominales | no disponible | BF16 | apache-2.0 | Hugging Face (modelo base) |
| Modelo relacionado 32B-A3B mencionado por el autor | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de comparativas con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad respecto al BF16: −2,0 puntos porcentuales en MGSM japonés en una única ejecución fija; no se establece equivalencia estadística.
- Cumplimiento estricto de JSON no garantizado: en `reasoning_effort=low` tanto el INT4 como el BF16 envuelven el JSON en bloques de código Markdown y fallan un `json.loads` directo; en `reasoning_effort=medium` ambos pasaron las tres peticiones fijas. Para APIs que requieran JSON legible por máquina, usar decodificación restringida y validar, reparar o reintentar la salida.
- Idiomas limitados a inglés y japonés; no se declaran capacidades multilingües adicionales.
- Longitud de contexto nativa no documentada en la información disponible; la evaluación se realizó con un límite de 16.384 tokens.
- El tokenizador incluye una modificación de compatibilidad en `llmjp4_tokenizer.py`; si se activa `trust_remote_code`, conviene revisar el código antes de su uso.
- Los usuarios que descargaron el repositorio antes del 2026-10-04 deben volver a descargar `tokenizer_config.json`, `tokenizer.json` y `special_tokens_map.json`; los pesos no cambiaron.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación más allá de los inherentes al modelo base.
- Licencia apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InfiniCloud/llm-jp-4-33b-thinking-GPTQ-INT4-G64
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4-33b-thinking
- Revisión del modelo base utilizada: `9e6928628594b205bd3ccd93c2813064aa53fe97`
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k (revisión `8049631c405ae6576f93f445c6b8166f76f5505a`)
- Sitio del autor: https://infinicloud.com/
- Manifiesto de cuantización: `quantization-manifest.json` (incluido en el repositorio)
- Resumen de evaluación: `evidence/evaluation-summary.json` (incluido en el repositorio)
- README en japonés: `README.ja.md` (incluido en el repositorio)
