# llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-NVFP4

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-NVFP4 es una cuantización en NVFP4 (4 bits, formato de coma flotante de precisión mixta de NVIDIA) del modelo llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-v1, que a su vez es una versión "decensored" (abliterated) del hipotético Qwen/Qwen3.8-27B. Lo publica el contribuidor independiente llmfan46, conocido en Hugging Face por distribuir variantes sin censura de modelos abiertos.

El modelo pertenece a la familia Qwen3.5 (tag `qwen3_5`), con pipeline `image-text-to-text`, lo que indica que es multimodal (acepta imagen y texto como entrada). Cuenta con 27.356.728.560 parámetros totales (unos 27,36 mil millones) y conserva intactos los 15 tensores MTP (Multi-Token Prediction) del modelo original, lo que habilita decodificación especulativa nativa. El repo ocupa 20,6 GB gracias a la cuantización de 4 bits.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: cuantización NVFP4 optimizada para hardware Blackwell, preservación de las cabezas MTP para acelerar la inferencia, y una ablación de rechazos que, según el autor, reduce las negativas del 91/100 al 3/100 con una divergencia KL de solo 0,0244 respecto al original. Está pensado para despliegues que necesitan un modelo de ~27B multimodal con la menor huella de memoria posible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con cabezas MTP (Multi-Token Prediction); detalles de capas y atención no disponibles |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato float de precisión mixta de NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; tag `modelopt`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con capacidad multimodal (pipeline `image-text-to-text`), es decir, integra un codificador visual y un decodificador de lenguaje. La variante aquí publicada conserva los 15 tensores MTP del modelo original (`mtp.fc`, `mtp.layers.0.*`, `mtp.norm`, `mtp.pre_fc_norm_embedding`, `mtp.pre_fc_norm_hidden`), lo que permite decodificación especulativa con predicción de varios tokens por paso y, en teoría, mayor throughput sin cambiar la distribución de salida.

El proceso de "decensoring" se realizó con Heretic v2.0.0.dev0 aplicando una variante del método Magnitude-Preserving Orthogonal Ablation (MPOA). La ablación actúa sobre `attn.o_proj`, `attn.out_proj` y `mlp.down_proj`, con pesos de dirección e intervalos por capa documentados en la model card (por ejemplo, `direction_index` 34,80; `attn.out_proj.max_weight` 1,95 en la posición 39,33). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La cuantización NVFP4 se generó presumiblemente con NVIDIA ModelOpt (tag `modelopt`).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto combinados (image-text-to-text), lo que permite descripción de imágenes, VQA y razonamiento sobre contenido visual.
- Decodificación especulativa nativa mediante las 15 cabezas MTP preservadas.
- Respuestas con muy baja tasa de rechazo (3/100 en la evaluación del autor frente a 91/100 del original), orientado a contenido sin restricciones temáticas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo con la ablación de rechazos aplicada y medir el impacto en sesgos y toxicidad con una divergencia KL baja (0,0244) respecto al original.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa adulta donde los modelos alineados suelen rechazar peticiones; el modelo mantiene el 83,42% de MMLU del original, por lo que conserva coherencia general.
- Análisis de imágenes en entornos de investigación: al ser image-text-to-text, puede emplearse para describir o razonar sobre imágenes en pipelines de anotación o datasets visuales.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de NVFP4 frente a BF16 en tareas de razonamiento, gracias a los resultados MMLU publicados por el autor.
- Despliegue en GPUs con poca memoria: con 20,6 GB de pesos, cabe en una RTX 4090 (24 GB) o en GPUs profesionales de 24-48 GB, lo que lo hace útil para prototipos locales de un modelo de 27B multimodal.
- Servicio de inferencia de alto throughput: las cabezas MTP permiten decodificación especulativa, adecuada para servidores que priorizan tokens por segundo sobre latencia por petición.
- Red teaming y pruebas de robustez: útil para generar prompts adversarios y evaluar filtros de moderación en sistemas downstream.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Qwen/Qwen3.8-27B) |
|---|---|---|
| Divergencia KL | 0,0244 | 0 (por definición) |
| Rechazos | 3/100 | 91/100 |
| MMLU (accuracy global) | no disponible para esta cuantización NVFP4 | 0,8342 (5857/7021) |

Desglose MMLU del modelo original (no del cuantizado): professional_law 0,7261; moral_scenarios 0,7127; miscellaneous 0,9008; professional_psychology 0,8956; high_school_psychology 0,9667; high_school_macroeconomics 0,9036; elementary_mathematics 0,8152; moral_disputes 0,8391; prehistory 0,8837; philosophy 0,8553; high_school_biology 0,9539; professional_accounting 0,7133; clinical_knowledge 0,9000; high_school_microeconomics 0,9485; nutrition 0,8815; professional_medicine 0,8881; conceptual_physics 0,8906; high_school_mathematics 0,5827. No se han publicado resultados de benchmarks específicos de la versión NVFP4 en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~20,6 GB solo para pesos; con overhead de KV cache y activaciones, se recomienda al menos 24 GB para contextos cortos y 32-48 GB para contextos largos.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 5090, RTX PRO 6000) para aprovechar las instrucciones nativas NVFP4; también funciona en Ada Lovelace (RTX 4090, L40S) y Hopper (H100, H200) mediante kernels emulados o deconversión, con menor eficiencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 5090 (32 GB) con cuantización NVFP4 y contexto moderado.
- Opciones de despliegue: transformers con ModelOpt, TensorRT-LLM (soporte nativo NVFP4), vLLM (soporte NVFP4 en versiones recientes); llama.cpp y Ollama no soportan NVFP4 de forma nativa, por lo que requerirían reconversión a GGUF.
- Latencia y throughput: no disponibles; la decodificación especulativa vía MTP debería mejorar el throughput respecto a la decodificación autoregresiva estándar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (NVFP4) | 27,36B | no disponible | Apache 2.0 | safetensors NVFP4 | Multimodal, MTP preservado, sin censura |
| llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-v1 | 27,36B | no disponible | Apache 2.0 | safetensors (BF16 presumiblemente) | Mismo modelo sin cuantizar; mayor VRAM |
| Qwen/Qwen3.8-27B | 27,36B | no disponible | Apache 2.0 | safetensors | Modelo original alineado; 91/100 rechazos, MMLU 83,42% |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La ablación de rechazos elimina gran parte de las salvaguardas del modelo original: puede generar contenido dañino, ilegal o sexualmente explícito sin advertir. No es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación y de afirmaciones no verificadas, agravado por la cuantización a 4 bits, que puede degradar tareas de razonamiento fino (el MMLU de la versión NVFP4 no está publicado).
- La cuantización NVFP4 requiere hardware compatible o kernels específicos; en GPUs sin soporte nativo el rendimiento puede ser inferior al de una cuantización GGUF Q4_K_M.
- No se documentan los idiomas soportados; el comportamiento multilingüe es incierto.
- No se documenta la longitud de contexto; asumir contextos muy largos puede provocar degradación o errores de memoria.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre el cumplimiento normativo (por ejemplo, en la UE respecto al AI Act).
- El repositorio depende de la continuidad del alojamiento del autor, que advierte sobre límites de almacenamiento gratuito en Hugging Face; conviene replicar los pesos.
- El modelo base es una variante no oficial de Qwen; no está respaldado por Alibaba.

## Enlaces

- Hugging Face: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-NVFP4
- Modelo base no cuantizado: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic: https://heretic-project.org/
- Blog sobre MPOA / biproyected abliteration: https://huggingface.co/blog/grimjim/norm-preserving-biprojected-abliteration
- Apoyo al autor: https://ko-fi.com/llmfan46
