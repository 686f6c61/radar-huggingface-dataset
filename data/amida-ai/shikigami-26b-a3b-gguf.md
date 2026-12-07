# Amida-AI/Shikigami-26B-A3B-GGUF

## Resumen

Shikigami-26B-A3B-GGUF es una distribucion no oficial de pesos cuantizados en formato GGUF del modelo Inkling 2 Mini, desarrollado originalmente por Thinking Machines. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26.000 millones de parametros totales y 3.000 millones activos por token, disenado para generacion de texto conversacional con soporte de vision. La relevancia de esta ficha radica en que Amida-AI ofrece compilaciones cuantizadas de muy baja precision que reducen el peso del modelo a entre 5,31 GB y 8,13 GB, permitiendo su despliegue en hardware de consumo y en aceleradores como NVIDIA GB10 o Intel Arc Pro B70.

La innovacion principal de esta distribucion es el esquema de cuantizacion mixta Trellis, que combina precisiones de 1, 1,5 y 2 bits en los expertos MoE manteniendo las capas de atencion y la cabeza de salida en precisiones superiores (Q5_K, Q6_K u Q8_0). Segun la model card, la variante TQ2T conserva entre el 93 % y el 95 % de la calidad del modelo BF16, mientras que TQ1T retiene aproximadamente el 90 %.

El modelo base Inkling 2 Mini emplea una arquitectura con 24 capas fisicas y un nucleo de 12 capas recorrido tres veces, lo que equivale funcionalmente a 48 capas. Esta distribucion incluye ademas un proyector de vision y un drafter DFlash2 para decodificacion especulativa, y requiere forks especificos de llama.cpp, ya que las versiones oficiales de llama.cpp, Ollama y LM Studio no lo soportan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo de 12 capas recorrido 3 veces (24 capas fisicas, 48 efectivas) |
| Parametros totales | 26B (segun model card); 494.983.424 en safetensors del repo |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis mixta: TQ2T (expertos 2-bit, atencion/head Q8_0) y TQ1T (expertos 1/1,5/2-bit, atencion Q5_K, vocabulario Q6_K) |
| Idiomas soportados | no disponible (los benchmarks incluyen tareas en ingles `en_sa` y japones `ja_mc`, `ja_sa`) |
| Licencia | Apache-2.0 (sujeta a la Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (con SHA256SUMS por carpeta) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de tipo Mixture of Experts con 26.000 millones de parametros totales y 3.000 millones activos. Su rasgo estructural mas destacado es el uso de 24 capas fisicas con un nucleo central de 12 capas que se recorre tres veces, lo que da lugar a 48 capas efectivas. Esta tecnica de recirculacion de capas (denominada `inkling2_loop` en los tags) reduce el coste de memoria sin reducir la profundidad computacional efectiva.

La distribucion de Amida-AI no reentrena el modelo, sino que aplica cuantizacion mixta Trellis sobre los pesos del modelo base. Los expertos MoE se cuantizan a precisiones muy bajas (1 a 2 bits) mientras que las capas de atencion, la cabeza de salida y el vocabulario se mantienen en Q5_K, Q6_K u Q8_0. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo original, ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion adicional, la distribucion incluye un drafter DFlash2 para decodificacion especulativa y un mecanismo de copia de contexto por busqueda de n-gramas (2 a 5-gram Prompt Lookup) integrado en los motores TensorFold y Yasakani.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas de conocimiento (evaluado con KQA 600).
- Procesamiento de imagenes mediante el proyector de vision `mmproj-F16.gguf` (610 MB) y el flag `--mmproj`.
- Capacidades multilingues parciales: los benchmarks reportados incluyen tareas en ingles y japones.
- Decodificacion especulativa mediante drafter DFlash2, que acelera la generacion en codigo y respuestas con citas.
- Copia de contexto por busqueda de n-gramas integrada en TensorFold y Yasakani, con hasta un 46-52 % de aceleracion en tareas de modificacion de codigo y respuesta con citas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: con 5,31 GB (TQ1T) o 8,13 GB (TQ2T), el modelo cabe en GPUs consumer de 8-12 GB de VRAM, permitiendo ejecutar un MoE de 26B en equipos de escritorio.
- Asistencia conversacional local: el modelo gestiona dialogos multi-turno con calidad cercana al BF16 (93-95 % en TQ2T), adecuado para chatbots privados que no pueden enviar datos a la nube.
- Generacion de codigo asistida: con el drafter DFlash2 se alcanzan 68,6 tok/s en codigo sobre NVIDIA GB10 y hasta 131,1 tok/s en Intel Arc Pro B70, lo que lo hace viable para autocompletado y refactorizacion en IDE.
- Procesamiento de documentos con imagenes: el proyector de vision permite extraer informacion de capturas, diagramas o formularios escaneados en pipelines de digitalizacion.
- Analisis de texto en japones e ingles: los benchmarks `ja_mc` (57,0 % en TQ2T) y `en_sa` (73,5 %) indican un rendimiento aceptable para tareas de comprension lectora y clasificacion en ambos idiomas.
- Inferencia en aceleradores Intel Arc: la rama XeStrata y Yasakani con SYCL permiten ejecutar el modelo en Intel Arc Pro B70 con 58,7-131,1 tok/s, una alternativa a las GPU NVIDIA en entornos con hardware Intel.
- Respuesta con citas y modificacion de codigo en produccion: el mecanismo de Prompt Lookup acelera hasta un 52 % estas tareas sin necesidad de drafter adicional, util para sistemas de documentacion tecnica automatizada.

## Benchmarks y rendimiento

Calidad (relativa al modelo BF16 de referencia):

| Modelo | Val KL (menor es mejor) | WikiText-2 PPL (c=512) | KQA 600 | en_sa | ja_mc | ja_sa |
|---|---|---|---|---|---|---|
| TQ2T (8,13 GB) | 0,0733 | 7,126 | 52,2 % (313/600) | 73,5 % (147) | 57,0 % (114) | 26,0 % (52) |
| TQ1T (5,31 GB) | 0,1187 | 8,509 | 49,5 % (297/600) | 71,5 % (143) | 54,5 % (109) | 22,5 % (45) |
| BF16 (16 GB, referencia) | 0,0000 | 6,734 | 55,0 % (330/600) | 73,5 % (147) | 66,0 % (132) | 25,5 % (51) |

Velocidad de inferencia:

| Hardware | Motor | Configuracion | TQ1T | TQ2T |
|---|---|---|---|---|
| NVIDIA GB10 (1x) | TensorFold (`inkling2-tq-small`) | + DFlash2 (FP8 KV) | 162,9 tok/s | no disponible |
| NVIDIA GB10 (1x) | TensorFold (`inkling2-tq-small`) | solo (FP8 KV) | 58,6 tok/s | no disponible |
| NVIDIA GB10 (1x) | Yasakani (`shikigami-tq`) | + DFlash2 (4-bit RotG4 KV) | 54,9-68,2 tok/s | 68,6 tok/s (codigo) |
| NVIDIA GB10 (1x) | llama.cpp (`ink2v`) | solo (pp512: 1.978 tok/s) | 50,8 tok/s | no disponible |
| NVIDIA GB10 (1x) | Yasakani (`shikigami-tq`) | solo (4-bit RotG4 KV, Web UI) | 41,1 tok/s | no disponible |
| Intel Arc Pro B70 (1x) | Yasakani (`shikigami-tq`) | + DFlash2 (media / max) | 68,7 / 81,5 tok/s | 78,5-131,1 tok/s |
| Intel Arc Pro B70 (1x) | Yasakani (`shikigami-tq`) | solo (copia de contexto, max) | 58,7 tok/s | 66,9 tok/s (97,1) |

## Requisitos de hardware

- VRAM estimada: 5,31 GB para TQ1T y 8,13 GB para TQ2T en pesos; anadir aproximadamente 610 MB para el proyector de vision y 514 MB para el drafter DFlash2 si se usa.
- GPU recomendadas: NVIDIA GB10 (hasta 162,9 tok/s con DFlash2 en TensorFold), Intel Arc Pro B70 (hasta 131,1 tok/s en TQ2T con DFlash2).
- Cabe en GPU consumer: si, con 8 GB de VRAM o mas para TQ1T y 10-12 GB para TQ2T, aunque la model card solo reporta mediciones en GB10 y Arc Pro B70.
- Opciones de despliegue: exclusivamente forks de Amida-AI (TensorFold, Yasakani, llama.cpp `ink2v`, Strata, XeStrata). Las versiones oficiales de llama.cpp, Ollama y LM Studio no son compatibles.
- Latencia y throughput: 41,1-162,9 tok/s en NVIDIA GB10 segun motor y configuracion; 58,7-131,1 tok/s en Intel Arc Pro B70. El prefill en llama.cpp alcanza 1.978 tok/s (pp512).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shikigami-26B-A3B TQ2T | 26B totales / 3B activos | no disponible | 93-95 % vs BF16 | Apache-2.0 | GGUF en HF |
| Shikigami-26B-A3B TQ1T | 26B totales / 3B activos | no disponible | 90 % vs BF16 | Apache-2.0 | GGUF en HF |
| Inkling 2 Mini BF16 (base) | 26B totales / 3B activos | no disponible | 100 % (referencia) | Apache-2.0 | safetensors en HF |
| Modelos MoE cuantizados de 20-30B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no proporciona comparaciones con otros modelos de la misma categoria distintos del modelo base. No se dispone de datos de MMLU, HumanEval o GSM8K para esta distribucion.

## Limitaciones y advertencias

- Distribucion no oficial: no esta publicada por Thinking Machines, sino por Amida-AI como derivado cuantizado. El uso esta sujeto a la Acceptable Use Policy de Thinking Machines ademas de la licencia Apache-2.0.
- Compatibilidad restringida: requiere forks especificos de llama.cpp (TensorFold, Yasakani, `ink2v`, Strata, XeStrata). No funciona en llama.cpp, Ollama ni LM Studio oficiales.
- Perdida de calidad medible: TQ1T presenta un Val KL de 0,1187 frente al 0,0733 de TQ2T y el 0,0000 del BF16; la precision en KQA cae del 55,0 % (BF16) al 49,5 % (TQ1T).
- Rendimiento en japones limitado: `ja_sa` cae al 22,5 % en TQ1T y al 26,0 % en TQ2T, frente al 25,5 % del BF16, lo que indica una degradacion notable en tareas de respuesta corta en japones.
- Idiomas no declarados oficialmente: la model card no especifica la lista completa de idiomas soportados.
- Longitud de contexto no documentada: no se indica la ventana de contexto maxima, lo que dificulta planificar despliegues con documentos largos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion agresiva a 1-2 bits en los expertos puede incrementar la tasa de errores facticos respecto al BF16.
- Sesgos: no documentados en la model card.
- Requiere hardware especifico para maximo rendimiento: las mediciones de velocidad se limitan a NVIDIA GB10 e Intel Arc Pro B70; no hay datos para A100, H100 o RTX 4090.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amida-AI/Shikigami-26B-A3B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Motor TensorFold (rama `inkling2-tq-small`): https://github.com/Amida-AI/TensorFold/tree/inkling2-tq-small
- Motor Yasakani (rama `shikigami-tq`): https://github.com/Amida-AI/yasakani/tree/shikigami-tq
- Fork llama.cpp (rama `ink2v`): https://github.com/Amida-AI/llama.cpp/tree/ink2v
- Motor Strata (rama `inkling2-tq-cuda`): https://github.com/Amida-AI/Strata/tree/inkling2-tq-cuda
- Motor XeStrata (rama `b70-local`): https://github.com/Amida-AI/XeStrata/tree/b70-local
