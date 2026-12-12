# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-fp16-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-fp16-ngram-mtp es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor ha aplicado la herramienta oQ (oMLX v0.8.6rc1) para reducir la precision de los pesos del transformer y del codificador visual, manteniendo en FP16 la tabla de embeddings n-gram y los cabezales MTP actualizados de Qwen4.

El modelo base es un Mixture-of-Experts multimodal (pipeline image-text-to-text) de la familia Qwen4, con 35.038B parametros logicos en el modelo de lenguaje y 0.447B en la torre de vision. La cuantizacion resultante almacena 56.823B parametros totales en 59.9 GB de repositorio, con un promedio efectivo de 8.435 bits por peso en el checkpoint completo, o 4.172 bits por peso si se excluye la tabla de embeddings n-gram.

Su relevancia es practica: permite ejecutar un MoE multimodal de la familia Qwen4 en hardware Apple Silicon mediante MLX, con la mayoria de los pesos del transformer a 3 bits y la tabla n-gram intacta en FP16. El autor recomienda esta variante cuando la tabla n-gram se descarga a SSD, ya que preservar su precision original evita degradar la calidad de las predicciones n-gram. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe) con cabezales MTP y tabla de embeddings n-gram (PLE) |
| Parametros totales | 56.823.261.843 (35.038B LM + 20.480B n-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3/4/5/6/8 bits (grupo 64 y 128), FP16 y FP32; promedio 8.435 bits/peso total, 4.172 bits/peso excluyendo n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria MLX (mlx) |
| Tamano del repositorio | 59.9 GB (55.801 GiB) |
| Requiere Trust Remote Code | Si (tokenizer y chat rendering ejecutan codigo Python del repo) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Qwen/Qwen4-35B-A3B, un MoE multimodal de la familia Qwen4. La arquitectura combina un modelo de lenguaje con mezcla de expertos (35.038B parametros logicos), una torre de vision (0.447B) para entrada image-text-to-text, cabezales MTP (multi-token prediction, 0.859B) y una tabla de embeddings n-gram de 20.480B parametros que ocupa 40.961 GB del checkpoint. Esta tabla n-gram se mantiene en FP16 original, no cuantizada, y el autor indica que la cuantizacion incorpora los cabezales MTP actualizados del modelo base (commit c93e56b).

La distribucion de bits es heterogenea: el 56.688% de los pesos logicos (32.212B) se almacena en affine 3-bit con grupo 64, mientras que el 36.083% (20.504B, principalmente la tabla n-gram) permanece en FP16 y un 0.786% (0.447B, la torre de vision) en FP32. El resto se reparte entre affine 4, 5, 6 y 8 bits. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO en el modelo base. La innovacion destacable es la preservacion selectiva de precision en la tabla n-gram y los cabezales MTP, pensada para que la decodificacion especulativa y las predicciones n-gram no pierdan calidad tras la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B (no verificadas en esta ficha).
- Procesamiento de imagen y texto: pipeline image-text-to-text, con torre de vision de 0.447B parametros.
- Prediccion multi-token (MTP): cabezales MTP de 0.859B parametros, utiles para decodificacion especulativa.
- Prediccion n-gram: tabla PLE de 20.480B parametros mantenida en FP16, orientada a mejorar la coherencia local.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten cargar el modelo en equipos con memoria unificada amplia, descargando la tabla n-gram a SSD para reducir la huella en RAM.
- Prototipado multimodal en escritorio: al ser image-text-to-text, sirve para experimentar con tareas de descripcion de imagenes, VQA o extraccion de informacion visual en un entorno local sin GPU dedicada.
- Evaluacion de decodificacion especulativa: los cabezales MTP en precision cuantizada permiten medir el impacto de la cuantizacion en la aceptacion de tokens especulativos frente al modelo base.
- Investigacion sobre cuantizacion selectiva: la preservacion de la tabla n-gram en FP16 lo convierte en un caso de estudio para comparar estrategias de cuantizacion mixta.
- Generacion de texto asistida por n-gram: la tabla PLE intacta resulta adecuada para tareas donde la coherencia local y la repeticion controlada importan, como completado de codigo o plantillas.
- Despliegue de bajo consumo en entornos MLX: util para integrar un MoE multimodal en aplicaciones de escritorio o pipelines de investigacion con presupuesto de memoria limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint completo ocupa 55.801 GiB; el modelo de lenguaje cuantizado ocupa 15.531 GiB y la tabla n-gram 38.148 GiB. Con la tabla n-gram descargada a SSD, la huella en memoria se reduce a unos 17.6 GiB (LM + vision + MTP).
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (memoria unificada); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no confirmado. En Apple Silicon, requiere un equipo con memoria unificada suficiente para alojar el LM cuantizado (~16 GiB) mas overhead.
- Opciones de despliegue: libreria MLX (mlx); herramientas derivadas de oMLX/oQ. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito adicional: Trust Remote Code activado, ya que el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-fp16-ngram-mtp (este) | 56.823B totales (35.038B LM + 20.480B n-gram) | no disponible | Mixta 3-8 bits + FP16/FP32 | Apache 2.0 | safetensors MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B LM (A3B) | no disponible | Original (sin cuantizar) | Apache 2.0 | safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint cuantizado derivado, no un modelo entrenado: la calidad final depende del modelo base y de la estrategia de cuantizacion; no se han publicado evaluaciones que la validen.
- La tabla n-gram en FP16 representa el 68% del tamano del checkpoint (38.148 GiB); sin descarga a SSD, el consumo de memoria es muy elevado.
- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se audita.
- La cuantizacion a 3 bits en el 56.7% de los pesos logicos puede degradar tareas de razonamiento o generacion de codigo; no hay benchmarks que lo cuantifiquen.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado para este checkpoint; aplicable el del modelo base, no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- Solo se documenta soporte en MLX; no hay evidencia de funcionamiento en otros runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-fp16-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de cabezales MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
