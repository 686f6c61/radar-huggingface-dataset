# alperen-albayrak/Qwen4-35B-A3B-Quark-MXFP4

## Resumen

Qwen4-35B-A3B-Quark-MXFP4 es una cuantizacion del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el usuario alperen-albayrak. Se trata de una version del modelo base convertida de BF16 a OCP MXFP4 (formato de 4 bits con escala compartida por grupo) mediante AMD Quark, siguiendo la receta oficial de AMD para modelos Qwen4 en MXFP4. El objetivo es reducir el peso del backbone MoE para hacer viable su despliegue en hardware con memoria limitada, en particular GPUs AMD Radeon (R9700) a traves de runtimes de inferencia especializados.

El modelo base es un transformer MoE multimodal con arquitectura qwen4_moe: 40 capas de lenguaje, 256 expertos enrutados mas un experto compartido, atencion hibrida (self-attention con indexador disperso Qwen Sparse Attention y linear attention tipo Gated DeltaNet), mecanismo de hyper-connections, embeddings n-gram por capa (PLE) y una cabeza de prediccion multi-token (MTP). El checkpoint cuantizado conserva en BF16 los componentes sensibles a la precision (atencion, router, gates, PLE, MTP, torre visual y lm_head) y solo cuantiza los pesos de los expertos MoE.

El checkpoint total ocupa aproximadamente 62 GiB, de los cuales unos 20-22 GB corresponden al backbone MoE en MXFP4, unos 40 GB a la tabla BF16 de PLE (128 shards, 20B parametros, pensada para offload a RAM anfitriona via mmap) y unos 4 GB a la cabeza MTP en BF16. Es relevante ahora porque demuestra una via practica de servir un MoE de ~40.000 millones de parametros totales con solo ~3.000 millones activos en GPUs de consumo profesional, manteniendo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe): 40 capas, 256 expertos enrutados + experto compartido, atencion hibrida (self-attention con indexador disperso + linear attention Gated DeltaNet), hyper-connections, PLE, MTP, torre visual |
| Parametros totales | 40.654.219.923 (~40,65B) |
| Parametros activos | ~3B (denominacion A3B; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (fp4, per_group, group_size=32, escala e8m0, round half_even, static, pack reorder) para pesos de expertos; activaciones MXFP4 dinamicas; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de lenguaje y 256 expertos enrutados mas un experto compartido, con aproximadamente 3.000 millones de parametros activos por token sobre 40.650 millones totales. Incorpora atencion hibrida: self-attention con un indexador de Qwen Sparse Attention (proyeccion index_qk_proj) y capas de linear attention basadas en Gated DeltaNet. Ademas incluye hyper-connection mixers, Per-Layer N-gram Embeddings (PLE) de 20.000 millones de parametros distribuidos en 128 shards en la capa 1, una cabeza de Multi-Token Prediction (MTP) y una torre visual para entrada image-text-to-text.

Esta version no entrena el modelo: solo aplica cuantizacion post-entrenamiento con AMD Quark. El proceso sigue la receta oficial de AMD para Qwen4 en MXFP4 (equivalente a amd/Qwen3.8-Flash-Next-Quark-MXFP4). Se cuantizan los pesos de los 256 expertos enrutados y del experto compartido en las 40 capas a OCP MXFP4 con grupo de 32 y escala e8m0, mientras que las activaciones se cuantizan dinamicamente en el mismo formato. Quedan excluidos de la cuantizacion: self-attention (incluido el indexador), linear attention, router y gates del experto compartido, hyper-connections, PLE, MTP, torre visual y lm_head. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text, admite entradas de imagen y texto.
- Razonamiento multi-paso y modo de pensamiento: la arquitectura incorpora cabeza MTP y el modelo base pertenece a la familia Qwen4, aunque la model card no detalla el modo thinking.
- Codigo y matematicas: capacidades esperables del modelo base Qwen4, sin datos especificos publicados en esta ficha.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta rellenado).
- Capacidades especiales: atencion dispersa, linear attention, PLE con offload a RAM y prediccion multi-token para decodificacion acelerada.

## Casos de uso

- Despliegue en GPUs AMD Radeon R9700: la cuantizacion MXFP4 esta pensada para ejecutarse con kutup-inference en una o dos R9700, con decodificacion reportada de 177,7 tok/s en 1 GPU y 221,5 tok/s en 2 GPUs (variante FP8Attn-FP8PLE recomendada).
- Inferencia multimodal de bajo coste: al mantener la torre visual en BF16 y cuantizar solo el backbone MoE, permite servir tareas image-text-to-text con calidad cercana al modelo original reduciendo el peso del backbone a 20-22 GB.
- Servicio de chat multi-turno con contexto largo: el modelo base Qwen4 esta disenado para conversacion; la ventana exacta no esta disponible, por lo que conviene validarla antes de produccion.
- Prototipado en estaciones de trabajo con RAM abundante: la tabla PLE de 40 GB esta pensada para mmap/offload a RAM anfitriona (~19-40 GiB segun variante), lo que permite ejecutar el modelo sin GPU de gran memoria.
- Evaluacion comparativa de cuantizacion MXFP4: util para investigadores que quieran medir la perdida de calidad de MXFP4 frente a BF16 en un MoE multimodal de ~40B.
- Pipelines de generacion asistida por imagen: descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos escaneados, aprovechando la torre visual intacta en BF16.
- Investigacion sobre atencion hibrida: permite estudiar el comportamiento de Qwen Sparse Attention y Gated DeltaNet en un checkpoint cuantizado sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es la velocidad de decodificacion de la variante recomendada FP8Attn-FP8PLE: 221,5 tok/s en 2x R9700 y 177,7 tok/s en 1x R9700.

## Requisitos de hardware

- VRAM estimada: el backbone MoE cuantizado ocupa ~20-22 GB; la tabla PLE BF16 (~40 GB) y la cabeza MTP (~4 GB) requieren offload a RAM anfitriona o memoria unificada. Checkpoint total ~62 GiB.
- RAM anfitriona: ~40 GB para la variante original; ~19 GiB en la variante FP8Attn-FP8PLE recomendada.
- GPU recomendadas: AMD Radeon R9700 (1 o 2 unidades) con kutup-inference; GPUs con al menos 24 GB de VRAM para el backbone, siempre que se haga offload de PLE y MTP.
- GPU de consumo: cabe en GPUs de 24 GB o mas solo con offload de PLE/MTP a RAM; no cabe integramente en una GPU de consumo sin offload.
- Opciones de despliegue: transformers (libreria declarada), kutup-inference (runtime recomendado por el autor); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 177,7 tok/s en 1x R9700 y 221,5 tok/s en 2x R9700 para la variante FP8Attn-FP8PLE; sin datos para esta variante MXFP4 original.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Quark-MXFP4 (este) | 40,65B | ~3B | no disponible | MXFP4 en expertos, BF16 en resto | Apache 2.0 | Hugging Face, 77 descargas |
| Qwen/Qwen4-35B-A3B (base) | 40,65B | ~3B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE | 40,65B (44,4 GB) | ~3B | no disponible | MXFP4 + FP8 attn/PLE | Apache 2.0 | Hugging Face, runtime kutup-inference |
| amd/Qwen3.8-Flash-Next-Quark-MXFP4 | no disponible | no disponible | no disponible | MXFP4 | no disponible | Hugging Face (referencia de receta) |

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de precision en los pesos de los expertos; no se han publicado evaluaciones de degradacion frente al modelo base BF16.
- El checkpoint es grande (~62 GiB) por la tabla PLE en BF16; requiere gestion de offload a RAM y no es un simple "descargar y ejecutar" en GPU de consumo.
- Depende de un runtime especifico (kutup-inference) y de hardware AMD R9700 para el rendimiento reportado; el soporte en otras pilas (vLLM, llama.cpp) no esta confirmado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la cuantizacion.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue sin validacion previa.
- Longitud de contexto no disponible: hay que verificarla antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4; conviene revisar la model card original.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alperen-albayrak/Qwen4-35B-A3B-Quark-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante recomendada FP8Attn-FP8PLE: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE
- Runtime kutup-inference: https://github.com/kutup-project/kutup-inference
- AMD Quark: https://github.com/amd/Quark
- Receta AMD de referencia: https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4
