# 9meo/Qwen4-35B-A3B-TH-FP8

## Resumen

Qwen4-35B-A3B-TH-FP8 es un ajuste fino del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario 9meo. No se trata de un reentrenamiento completo ni de un LoRA: es una modificación quirúrgica del tensor `lm_head.weight` que elimina la fuga de caracteres de escrituras extranjeras (chino, cirílico, árabe, etc.) en las respuestas en tailandés. El problema que resuelve es concreto y medible: el modelo base filtraba caracteres CJK y de otros alfabetos en el 83% de las respuestas tailandesas generadas en las pruebas del autor.

La arquitectura subyacente es un transformer MoE con 56.823.261.843 parámetros totales en safetensors (denominación comercial 35B-A3B, es decir, aproximadamente 3B parámetros activos por token). El checkpoint se distribuye en FP8 con la cabeza de salida en BF16, ocupa 60,2 GB y se carga en vLLM y Transformers exactamente igual que el modelo base, sin adaptadores ni latencia adicional.

La relevancia es doble: por un lado, demuestra una técnica de edición de pesos en espacio de pesos (Weight-Space Programming, Wisp) aplicada a un checkpoint FP8 de producción; por otro, ofrece una solución práctica para despliegues en tailandés donde la contaminación de escrituras ajenas era un defecto visible. La licencia es Apache 2.0 y los idiomas declarados son tailandés, inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (tronco) y BF16 (cabeza de salida); el modelo base ofrece GGUF Q4_K_M en el repositorio de Centillex |
| Idiomas soportados | tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards; `lm_head.weight` en `model-00032-of-00033.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial Qwen4-35B-A3B-FP8 (revision `4d35041fcd017a5608bd83bb65388757919d029c`) y solo modifica `lm_head.weight`, un tensor BF16 de forma `[248320, 2048]`. Los otros 32 shards, así como todos los ficheros de configuración, tokenizer y processor, son idénticos byte a byte al modelo base. La edición consiste en una actualización de rango 3 `W' = W + B·A` fusionada en los pesos: `A` es una matriz `[3, 2048]` que actúa como detector ridge de forma cerrada (lambda = 16000) sobre el estado oculto final, y `B` es una matriz `[248320, 3]` que aplica una máscara por token construida decodificando cada token BPE. El detector distingue tres situaciones: prosa tailandesa, glosa bilingüe intencional y respuesta recién iniciada tras las etiquetas think.

La máscara penaliza hanzi, otras escrituras extranjeras, subpalabras ASCII pegadas y prosa inglesa suelta cuando el contexto es tailandés, y refuerza ligeramente tokens tailandeses con norma baja. Se modifican 233.785 de las 248.320 filas de la cabeza, con un cambio relativo `||dW|| / ||W|| = 0.222`. Respecto a la versión de Centillex v3.3 (solo GGUF Q4_K_M para llama.cpp), este repositorio aplica el mismo programa Wisp al checkpoint FP8 oficial, cambia la salida a BF16 y amplía la máscara con rangos CJK y puntuación de ancho completo (U+3000–303F excepto `々`, U+FE30–FE6F y los rangos de puntuación y signos de U+FF00–FFEF), 183 tokens adicionales. Las activaciones de calibración se reutilizan sin cambios desde el build GGUF de Centillex (`qwen4_thai_activations.gguf`, SHA-256 `ced875a0…a723ff`). No se realizó RLHF ni DPO; la intervención es puramente de edición de pesos.

## Capacidades

- Generación de texto en tailandés, inglés y chino, con razonamiento extendido (thinking mode).
- Entrada multimodal image-text-to-text heredada del modelo base; la ruta de visión no se ha reverificado en este checkpoint.
- Tool calling y function calling, con parser `qwen4` en vLLM y auto-tool-choice.
- Razonamiento multi-paso y uso como agente, con parser de razonamiento `qwen4`.
- Supresión de fugas de escrituras extranjeras en respuestas tailandesas: 0 caracteres filtrados en 383.104 caracteres de respuesta en la evaluación del autor.
- Preservación de contextos bilingües intencionales: tablas de vocabulario chino con pinyin, saludos en japonés y coreano, y bloques de código en inglés dentro de respuestas en tailandés.
- Generación de código en inglés dentro de respuestas tailandesas, verificado en spot checks.

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno sin que aparezcan caracteres chinos o cirílicos en las respuestas, un defecto visible que el modelo base producía en el 83% de las muestras del autor. Adecuado para chatbots de soporte en mercados tailandeses.
- Generación de documentación técnica en tailandés: informes, manuales y artículos donde la presencia de hanzi o puntuación de ancho completo rompería la presentación. La máscara ampliada cubre `《》`, `：` y `」`.
- Asistentes con tool calling en producción: el checkpoint se integra en vLLM con `--tool-call-parser qwen4 --enable-auto-tool-choice`, lo que permite pipelines de agentes que consultan APIs y devuelven respuestas en tailandés limpio.
- Traducción y localización inglés-tailandés: el modelo conserva la capacidad de escribir en inglés cuando el contexto lo requiere y de incluir glosas bilingües intencionales, útil en flujos de traducción con términos técnicos.
- Procesamiento de documentos con imagen y texto: al heredar el pipeline image-text-to-text, puede emplearse en extracción de información de capturas y formularios con salida en tailandés, aunque la ruta de visión no se ha reverificado.
- Despliegue en infraestructura existente sin cambios: al ser un safetensors que carga exactamente como el base, se puede sustituir el checkpoint en un servicio vLLM ya operativo sin adaptadores, sin latencia añadida y sin reconfigurar el tokenizer.
- Educación y generación de material didáctico: explicaciones de ciencia, historia o redes en tailandés con razonamiento visible, aprovechando el modo thinking y la ausencia de fugas de escritura.

## Benchmarks y rendimiento

Los datos disponibles provienen de una evaluación interna del autor, no de un benchmark estándar. Medición en vLLM con thinking activado, `temperature = 1.0`, `top_p = 0.95`, `top_k = 20`, `presence_penalty = 0.0`, `max_tokens = 4096`, sobre 12 prompts abiertos en tailandés (ciencia, historia, redes, viajes, cocina, impuestos, ficción, correo formal), con varias muestras por prompt.

| Metrica | Base FP8 | Este modelo |
|---|---:|---:|
| Respuestas muestreadas | 36 | 96 |
| Respuestas con algun caracter filtrado | 30 (83%) | 0 |
| Caracteres filtrados en respuestas | 2.585 de 147.775 | 0 de 383.104 |
| Caracteres filtrados en thinking | 5.945 de 188.788 | 10 de 456.268 |

No se han ejecutado MT-Bench-Thai, OpenThaiEval ni benchmarks de capacidad general sobre este checkpoint. Las cifras de benchmark de la model card de Centillex corresponden a su build GGUF y no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 60,2 GB en FP8, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargar el checkpoint completo sin cuantización adicional. Con cuantización a 4 bits el requisito bajaría aproximadamente a 30-35 GB, pero no se distribuye un GGUF de este checkpoint concreto.
- GPU recomendadas: A100 80GB, H100 80GB, H200. Para despliegues multi-GPU, tensor parallelism sobre 2×A100 40GB o 2×RTX 4090 24GB es viable solo con cuantización adicional no incluida en el repositorio.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) en FP8 sin cuantizar. No se ha publicado una versión GGUF de este checkpoint; el build GGUF Q4_K_M equivalente es el de Centillex.
- Opciones de despliegue: vLLM (recomendado, con `--trust-remote-code`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--kv-cache-dtype fp8`, `--attention-config.indexer_kv_dtype fp8`) y Transformers. llama.cpp y Ollama no aplican a este checkpoint safetensors, aunque sí al GGUF de Centillex.
- Latencia y throughput: no disponibles. El autor indica que la edición de la cabeza no añade latencia porque no hay adaptador en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| 9meo/Qwen4-35B-A3B-TH-FP8 | 56,8B totales, ~3B activos | no disponible | th, en, zh | Apache 2.0 | safetensors FP8/BF16 | Cabeza reparada para tailandés; vLLM y Transformers |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8B totales, ~3B activos | no disponible | th, en, zh | Apache 2.0 | safetensors FP8 | Filtra caracteres extranjeros en el 83% de respuestas tailandesas |
| centillex/Qwen4-35B-A3B-TH-GGUF | 56,8B totales, ~3B activos | no disponible | th, en, zh | Apache 2.0 (heredada) | GGUF Q4_K_M, cabeza Q8_0 | Misma corrección Wisp v3.3; solo llama.cpp |

## Limitaciones y advertencias

- La evaluación es una prueba interna pequeña (12 prompts, 96 muestras), no un benchmark. No hay datos de MT-Bench-Thai, OpenThaiEval ni capacidades generales sobre este checkpoint.
- La máscara suprime también algunos tokens ingleses en contexto tailandés: subpalabras en minúscula sueltas, fragmentos camelCase y palabras funcionales inglesas comunes. El texto tailandés con mucho inglés sin etiquetar, fuera de bloques de código y paréntesis, puede salir más tailandizado de lo que el modelo base escribiría. Este efecto no se ha medido.
- Persisten algunos caracteres extranjeros en el razonamiento interno: aproximadamente 0,2 por cada 10.000 caracteres en la prueba del autor (10 de 456.268).
- Solo se probó generación de texto. La ruta de visión está intacta pero no se reverificó.
- Riesgo de alucinación y sesgos: no evaluado en este checkpoint; se heredan los del modelo base Qwen4-35B-A3B-FP8.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las activaciones de calibración de Centillex deben verificarse por separado si se redistribuye.
- El repositorio depende de `--trust-remote-code` en vLLM, lo que implica ejecutar código del autor; conviene auditar los ficheros antes de desplegar en producción.
- No hay versión GGUF de este checkpoint FP8; para llama.cpp u Ollama hay que usar el build de Centillex, con otra cuantización y otra cabeza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/9meo/Qwen4-35B-A3B-TH-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Build GGUF de referencia (Centillex): https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Repositorio Wisp: https://github.com/centillex-labs/wisp
