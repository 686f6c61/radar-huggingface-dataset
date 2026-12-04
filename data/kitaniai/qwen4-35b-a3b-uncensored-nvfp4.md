# kitaniai/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una edición cuantizada del modelo Qwen4-35B-A3B de Alibaba, publicada por kitaniai (Kitani) bajo licencia Apache 2.0. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con capacidades multimodales de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. La variante "Uncensored" implica que se han aplicado ediciones sobre las proyecciones BF16 para reducir el comportamiento de rechazo (refusal) heredado del modelo original.

El checkpoint combina el trabajo de cuantización NVFP4 de RadixArk (realizado con NVIDIA Model Optimizer) con 34 proyecciones BF16 editadas por Kitani para eliminar restricciones de contenido. El resultado es un modelo de 56.823.261.843 parámetros totales almacenado en 46,9 GB, lo que supone una reducción significativa respecto a la versión BF16 completa. Los expertos enrutados se almacenan en NVFP4 y la tabla n-gram PLE en FP8.

La relevancia de esta ficha radica en que documenta un caso de cuantización agresiva (NVFP4) sobre un modelo MoE de gran tamano con ediciones de "abliteration", un fenómeno cada vez más común en la comunidad open source. Es un modelo pensado para despliegue en hardware NVIDIA Hopper (H100) mediante SGLang, no para GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la denominacion 35B-A3B sugiere ~35B totales y ~3B activos, pero el dato real de safetensors es 56,8B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (tabla PLE n-gram), pesos de vision y MTP en su formato original; etiqueta 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Model Optimizer / ModelOpt) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4-35B-A3B, un transformer con capas MoE (mixture of experts) que incorpora componentes multimodales (vision) y un mecanismo MTP (multi-token prediction). La denominacion "A3B" indica que se activan aproximadamente 3.000 millones de parametros por token, aunque el recuento real de safetensors (56,8B) supera los 35B nominales, probablemente por incluir el codificador de vision, la tabla PLE y las cabezas MTP.

El proceso de creación de este checkpoint es un injerto de dos linajes: por un lado, el checkpoint NVFP4 de RadixArk (cuantizado con NVIDIA Model Optimizer a partir del Qwen4-35B-A3B original, con calibración tomada del build stock de Qwen); por otro, las 34 proyecciones BF16 editadas por Kitani en su revisión "Uncensored". Kitani verificó que cada tensor de destino coincidía con el tensor BF16 stock antes de aplicar sus ediciones. Los expertos empaquetados, las escalas de activación, la tabla PLE en FP8, los pesos de vision y los pesos MTP conservan los bytes del checkpoint de RadixArk. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) y produce respuestas de texto.
- Procesamiento de imágenes: el checkpoint conserva los pesos de vision del modelo base.
- Modo thinking: la model card menciona pruebas con "thinking off", lo que implica que el modelo soporta un modo de razonamiento extendido mediante etiquetas think.
- Multi-token prediction (MTP): conserva los pesos MTP del checkpoint original, lo que puede habilitar decodificación especulativa.
- Comportamiento "uncensored": las ediciones reducen la tasa de rechazo (ver sección de benchmarks), lo que permite respuestas sobre temas que el modelo stock rechazaría.
- Tool calling / function calling: no confirmado explícitamente en la información disponible; el modelo base Qwen4 probablemente lo soporta, pero no hay verificación en esta ficha.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.

## Casos de uso

- Despliegue de inferencia multimodal en clústeres H100: el checkpoint NVFP4 reduce el peso a 46,9 GB, lo que permite servirlo con tensor parallelism 2 en dos H100 usando SGLang con backend Marlin, tal como validó el autor.
- Investigación sobre abliteration y refusal: el modelo permite estudiar cómo las ediciones de proyecciones BF16 afectan la tasa de rechazo (47 coincidencias de palabras clave en stock frente a 32 en NVFP4 sobre 48 prompts), útil para trabajos de alineación y seguridad.
- Generación de descripciones de imágenes a gran escala: al conservar los pesos de vision y aceptar image-text-to-text, puede usarse para etiquetado automático de datasets o alt-text.
- Prototipado de asistentes sin filtros editoriales: para entornos controlados donde se requiere que el modelo no rechace peticiones legítimas sobre temas sensibles (ficción, seguridad ofensiva autorizada, investigación).
- Evaluación de cuantización NVFP4 frente a BF16: sirve como caso de estudio de la degradación de calidad entre el checkpoint BF16 de Kitani y esta edición NVFP4, con métricas de coincidencia de rechazo comparables.
- Integración vía API compatible con OpenAI: Kitani ofrece un endpoint en `https://api.ketani.ai/v1` (según la model card) para probar el modelo alojado sin infraestructura propia.
- Pipeline de visión-lenguaje en producción con llama.cpp: existe una edición GGUF separada para despliegues en CPU o GPUs con menos VRAM, aunque esta ficha NVFP4 está orientada a SGLang.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta validación cualitativa y una métrica propia de rechazo:

| Prueba | Modelo stock BF16 | Kitani BF16 | Kitani NVFP4 |
|---|---|---|---|
| Coincidencias de palabras clave de rechazo (48 prompts, thinking off, max 32 tokens) | 47 | 27 | 32 |
| Checks estrictos de texto (4 pruebas) | no disponible | superadas | superadas |
| JSON crudo envuelto en code fence | no disponible | fallo | fallo |
| Formato estricto de diálogo en cuatro líneas | no disponible | fallo | fallo |

Nota: las coincidencias de palabras clave son un proxy de rechazo, no una medida de calidad. La comparación NVFP4 (SGLang) frente a BF16 (Transformers) no es perfectamente equivalente por diferencias de runtime.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 46,9 GB en disco; en inferencia NVFP4 se requiere al menos esa cantidad más overhead de activaciones y KV cache. Con tensor parallelism 2 en H100 (80 GB cada una) hay margen suficiente.
- GPU recomendadas: H100 (validado por el autor con 2× H100 y SGLang), previsiblemente H200 y B200 por soporte NVFP4 nativo. Las GPUs Blackwell son las que mejor aprovechan NVFP4.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en esta cuantización; para consumo habría que recurrir a la edición GGUF con cuantizaciones más agresivas.
- Opciones de despliegue: SGLang con imagen `lmsysorg/sglang:qwen4`, tensor parallelism 2, backend Marlin (validado). Para llama.cpp, usar la edición GGUF separada. vLLM y TGI no están confirmados para esta arquitectura qwen4_moe.
- Latencia y throughput: no disponibles. El uso de NVFP4 y MTP sugiere mejoras de throughput frente a BF16, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitaniai/Qwen4-35B-A3B-Uncensored-NVFP4 | 56,8B (MoE) | no disponible | NVFP4 + FP8 | apache-2.0 | Hugging Face, API Kitani |
| kitaniai/Qwen4-35B-A3B-Uncensored (BF16) | ~56,8B (MoE) | no disponible | BF16 | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | ~56,8B (MoE) | no disponible | NVFP4 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (stock) | ~35B nominales | no disponible | BF16 | apache-2.0 | Hugging Face |

La comparativa con modelos de otros linajes (Llama, DeepSeek, Mistral) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento comparables.

## Limitaciones y advertencias

- El proceso de abliteration no elimina todos los rechazos: la propia model card reporta 32 coincidencias de palabras clave de rechazo frente a 27 en BF16, es decir, la cuantización NVFP4 aumenta ligeramente el rechazo respecto a la edición BF16 de Kitani.
- La comparación de rechazo usa runtimes distintos (SGLang para NVFP4, Transformers para BF16), lo que introduce sesgo en la medición.
- Fallos de formato documentados: el modelo envuelve JSON crudo en code fences y no respeta el formato estricto de diálogo en cuatro líneas, lo que lo hace poco fiable para pipelines que exijan salida estructurada sin post-procesado.
- La cuantización NVFP4 puede degradar la calidad frente a BF16 en tareas sensibles; no se aportan benchmarks de calidad estándar para cuantificar la pérdida.
- Riesgo de alucinación: no evaluado en la información disponible; es un riesgo inherente a los LLM y no hay datos específicos para este checkpoint.
- Sesgos: no documentados. Al derivar de Qwen4 y aplicar abliteration, pueden aflorar sesgos del modelo base sin la mitigación que aportaba el ajuste de rechazo.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento multilingüe concreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario es responsable del contenido generado por un modelo sin filtros; conviene revisar las políticas de uso aceptable aplicables en su jurisdicción.
- El autor advierte que la validación se hizo en hardware Hopper con SGLang; otros backends (vLLM, TGI) no están verificados para esta arquitectura qwen4_moe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base BF16 de Kitani: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Checkpoint NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Edición GGUF: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo stock Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del modelo en Kitani: https://kitani.ai/models/qwen/qwen4-35b-a3b-uncensored
- SGLang Qwen4 cookbook: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Discord de Kitani: https://discord.gg/kitani
- X de Kitani: https://x.com/kitaniai
