# lokendra-kushwaha/phonelelo-qwen3.5-4b

## Resumen

Phonelelo-qwen3.5-4b es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario lokendra-kushwaha en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, lo que lo sitúa en la categoria de modelos vision-language. El repositorio contiene pesos en formato safetensors compatibles con transformers y con el ecosistema de despliegue habitual (vLLM, SGLang, KTransformers).

El modelo hereda la arquitectura hibrida del Qwen3.5-4B original: una combinacion de Gated DeltaNet (atencion lineal) y Gated Attention clasica, con 32 capas y una dimension oculta de 2560. Cuenta con 4.659.865.088 parametros totales segun los pesos reales en safetensors, lo que lo hace adecuado para inferencia en GPU de gama alta de consumo con cuantizacion. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000 tokens, una ventana muy amplia para un modelo de este tamano.

La relevancia de esta ficha radica en que el autor no documenta el proceso de ajuste fino ni los datos utilizados, y la model card replica practicamente la del modelo base Qwen3.5-4B sin anadir informacion especifica del finetune. Por tanto, las capacidades descritas corresponden al modelo base, y no hay evidencia publicada sobre que mejora o especializacion aporta este ajuste concreto. Con 32 descargas y 0 likes en el momento de la consulta, es un modelo de nicho y poca traccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; hibrida Gated DeltaNet + Gated Attention |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se especifica si es MoE en la informacion del finetune) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible en la ficha del finetune; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension oculta | 2560 |
| Numero de capas | 32 |
| Layout oculto | 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Dimension FFN intermedia | 9216 |
| Token embedding | 248.320 (padded) |
| Cabezas de atencion lineal (Gated DeltaNet) | 32 para V y 16 para QK, dimension 128 |
| Cabezas de atencion (Gated Attention) | 16 para Q, 4 para KV, dimension 256 |
| Dimension RoPE | 64 |
| MTP | entrenado con multi-pasos |
| Tamano del repo | 9.3 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina dos mecanismos de atencion en un patron repetido: por cada bloque de cuatro subcapas, tres usan Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) y una usa Gated Attention clasica (16 cabezas para Q, 4 para KV, dimension 256, RoPE de 64). Esta mezcla busca alto rendimiento de inferencia con baja latencia y coste reducido, segun la model card del modelo base. El modelo incluye un vision encoder para el procesamiento de imagenes, lo que lo convierte en un modelo image-text-to-text.

Sobre el entrenamiento, la model card del modelo base menciona pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales y aprendizaje por refuerzo escalado en entornos multiagente. Sin embargo, no se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas como RLHF o DPO en el finetune. El autor del finetune no aporta informacion sobre el dataset, el proceso o los hiperparametros empleados para adaptar el modelo base, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto y razonamiento: el modelo base declara paridad con Qwen3 en razonamiento, codigo y agentes, y supera a los modelos Qwen3-VL en benchmarks de comprension visual.
- Procesamiento de imagenes: pipeline image-text-to-text, con vision encoder integrado para tareas de comprension de imagen y texto combinados.
- Codigo: el modelo base reporta resultados competitivos en benchmarks de programacion, aunque no se detallan cifras especificas en la informacion disponible.
- Matematicas y STEM: incluido en los benchmarks de conocimiento y STEM del modelo base (MMLU-Pro, MMLU-Redux).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible para este finetune; el modelo base esta orientado a agentes.
- Soporte de agentes y razonamiento multi-paso: el modelo base menciona entrenamiento con RL en entornos multiagente y MTP (multi-token prediction) entrenado con multi-pasos.
- Capacidades multilingues: el modelo base declara 201 idiomas y dialectos; el finetune no especifica idiomas.
- Capacidades especiales: etiquetas think presentes en el ecosistema Qwen3.5; no se confirma para este finetune.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con entradas de imagen y texto, aprovechando su ventana de 262.144 tokens para mantener contexto de conversaciones largas o historiales de tickets con capturas de pantalla adjuntas.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de facturas, formularios o capturas, combinando el vision encoder con la generacion de texto para producir respuestas estructuradas.
- Asistencia en codigo con capturas de pantalla: el modelo puede recibir una imagen de un error o de un fragmento de codigo y generar explicaciones o correcciones, util en herramientas de soporte tecnico para desarrolladores.
- Generacion de descripciones de producto: a partir de imagenes de catalogo, el modelo puede redactar descripciones y fichas tecnicas en varios idiomas, aprovechando la cobertura linguistica del modelo base.
- Moderacion de contenido visual: clasificacion y resumen de imagenes con texto asociado en pipelines de moderacion, usando la ventana de contexto amplia para procesar lotes de casos en una sola llamada.
- Prototipado de agentes multimodales: integracion en flujos de agente que alternan tool calling y percepcion visual, con despliegue en vLLM o SGLang por su compatibilidad declarada con el modelo base.
- Investigacion academica: experimentacion con arquitecturas hibridas de atencion lineal y vision-language en entornos con recursos limitados, dado el tamano de 4B parametros y la licencia Apache 2.0.

## Benchmarks y rendimiento

Los unicos datos de benchmarks disponibles corresponden al modelo base Qwen3.5-4B, no al finetune. Se presentan a continuacion los valores publicados en la model card del modelo base para el Qwen3.5-4B, comparados con modelos de referencia:

| Benchmark | Qwen3.5-4B | Qwen3.5-9B | Qwen3-30BA3B-Thinking-2507 | GPT-OSS-20B |
|---|---|---|---|---|
| MMLU-Pro | 79.1 | 82.5 | 80.9 | 74.8 |
| MMLU-Redux | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks especificos del finetune phonelelo-qwen3.5-4b en la informacion disponible. Los datos del modelo base no deben atribuirse al finetune sin verificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.659.865.088 parametros, en precision completa (fp16/bf16) se requieren aproximadamente 9.3 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, unos 4.7 GB; en 4 bits, unos 2.4 GB. Estas estimaciones son orientativas y no estan publicadas por el autor.
- GPU recomendadas: para fp16, una GPU con 16 GB o mas (RTX 4090, A100 40GB, H100); para cuantizacion 4 bits, una GPU de 8-12 GB puede ser suficiente para los pesos, aunque la ventana de contexto larga incrementa la memoria de cache KV.
- Cabe en consumer GPU: si, en GPUs como RTX 4090 (24 GB) en fp16, y en GPUs de 8-12 GB con cuantizacion, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (segun la model card del modelo base). No se confirma soporte de llama.cpp u Ollama para este finetune, ya que el repo solo contiene safetensors.
- Latencia y throughput: no disponibles. La arquitectura hibrida con Gated DeltaNet esta disenada para alto throughput y baja latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| phonelelo-qwen3.5-4b | 4.66B | 262.144 (ext. 1.010.000) | Apache 2.0 | Si (image-text-to-text) | Hugging Face, 32 descargas |
| Qwen3.5-4B (base) | 4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Si | Hugging Face, ampliamente disponible |
| Qwen3.5-9B | 9B | no disponible en el extracto | Apache 2.0 | Si | Hugging Face |
| GPT-OSS-20B | 20B | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

La comparativa se limita a los datos publicados en la model card del modelo base. No hay informacion sobre rendimiento diferencial del finetune frente al base.

## Limitaciones y advertencias

- El autor no documenta el dataset, el proceso de entrenamiento ni los objetivos del finetune, por lo que se desconoce que especializacion aporta frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas del finetune que cuantifiquen este riesgo.
- Sesgos conocidos: no disponibles para el finetune; el modelo base no detalla sesgos en el extracto proporcionado.
- Limitaciones de contexto o idioma: aunque el modelo base declara 201 idiomas, el finetune no especifica idiomas soportados; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no aporta garantias ni soporte; conviene revisar la licencia del modelo base enlazada.
- Caveat para produccion: con 32 descargas y 0 likes, el modelo carece de validacion comunitaria; no se recomienda su uso en produccion sin evaluacion propia.
- El repo solo contiene safetensors; no hay variantes GGUF ni cuantizadas publicadas, lo que limita el despliegue en entornos de bajos recursos sin conversion manual.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/lokendra-kushwaha/phonelelo-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
