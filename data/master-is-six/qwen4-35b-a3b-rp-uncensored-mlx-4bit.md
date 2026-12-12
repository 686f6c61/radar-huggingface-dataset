# master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-RP-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B-RP-Uncensored, un ajuste fino no censurado (abliterated) del Qwen4-35B-A3B oficial de Alibaba. Lo publica el usuario master-is-six y esta disenado especificamente para ejecutarse en Apple Silicon (chips M1-M4) mediante el motor MLX de Apple, con soporte nativo de vision. El modelo base es un transformer MoE (mixture of experts) multimodal con vision integrada, orientado a roleplay, escritura creativa y conversacion sin restricciones de seguridad.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran tamano (55.964.637.075 parametros totales segun safetensors), una cuantizacion agresiva a 4 bits que lo deja en 29,93 GiB, y una eliminacion deliberada de los mecanismos de rechazo (abliteration) en dos modos de operacion (directo y con etiquetas think). Esto lo hace interesante para investigadores de seguridad, red teamers y creadores de contenido que necesitan evaluar comportamiento sin filtros en hardware de consumo Apple.

El autor reporta que el modelo padre alcanza un 89,53% de media en cuatro benchmarks academicos, superando en 0,61 puntos porcentuales al Qwen4-35B-A3B oficial (88,92%). La licencia es Apache-2.0 y el repo ocupa 32,2 GB con 145 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con vision nativa |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64, 4.594 bpw, router/gate MoE en 8 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 29,93 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con aproximadamente 56.000 millones de parametros totales y 3.000 millones activos por token, lo que le permite un coste de inferencia cercano a un modelo denso de 3B pese a su capacidad total. Incorpora vision nativa (pipeline image-text-to-text), de modo que acepta entradas de imagen y texto de forma conjunta. La variante RP-Uncensored es un ajuste fino post-entrenamiento (post-trained) que aplica tecnicas de abliteration para eliminar los rechazos del modelo original, con un diseno "dual-mode" que mantiene el comportamiento sin filtros tanto en generacion directa como en modo razonamiento con etiquetas think.

La cuantizacion MLX 4-bit emplea esquema affine con group_size=64 y 4.594 bits por peso, protegiendo el router y las puertas del MoE a 8 bits para preservar la estabilidad del enrutamiento de expertos. El autor indica que los pesos de vision estan empaquetados nativamente en MLX y que se verifico la decodificacion tanto de texto como multimodal con mlx_vlm antes de la publicacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el detalle del pipeline de RLHF/DPO empleado en el ajuste fino.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento en modo dual: generacion directa y modo con etiquetas think.
- Capacidades multimodales de vision: entrada de imagen y texto (image-text-to-text).
- Roleplay y escritura creativa sin restricciones de contenido (abliterated).
- Razonamiento matematico y resolucion de problemas (reportado GSM8K 95,75% en el padre).
- Generacion de codigo (HumanEval 90,85% y HumanEval+ 85,98% en el padre).
- Seguimiento de instrucciones (IFEval 81,15% en el padre).
- Integracion con LM Studio y servidor local compatible con API OpenAI (http://127.0.0.1:1234/v1).
- Preset incluido para SillyTavern (sillytavern_preset.json).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional en local: el modelo esta afinado especificamente para roleplay y escritura creativa, y el preset de SillyTavern incluido permite importarlo directamente en LM Studio con servidor local compatible con la API de OpenAI, todo sobre Apple Silicon sin conexion a la nube.
- Investigacion de seguridad y red teaming: al eliminar los rechazos en ambos modos (directo y think), permite a investigadores medir la eficacia de filtros externos, estudiar comportamientos no censurados y construir clasificadores de seguridad con datos de referencia.
- Escritura creativa sin filtros: para autores que necesitan generar narrativa oscura, dialogos adultos o ficcion con contenido sensible, el modo dual permite alternar entre generacion directa y razonamiento explicito segun la tarea.
- Analisis de imagenes con descripcion libre: gracias a la vision nativa empaquetada en MLX, se puede usar para describir, etiquetar o analizar imagenes sin las restricciones de contenido de los modelos alineados, util en catalogacion de material artistico.
- Evaluacion comparativa de cuantizaciones: el repo incluye artefactos de auditoria (eval_audit.json, SHA256SUMS.txt) y especificaciones de cuantizacion, lo que lo convierte en un banco de pruebas para estudiar el impacto de 4 bits frente al BF16 padre en tareas academicas y de roleplay.
- Desarrollo de asistentes personales en Mac: con 29,93 GiB y recomendacion de 48 GB de memoria unificada, se puede desplegar como asistente local persistente en un Mac Studio o MacBook Pro M3/M4 Max, con vision y conversacion multi-turno sin coste de API.
- Prototipado de aplicaciones multimodales: el pipeline image-text-to-text y la API compatible con OpenAI permiten integrar el modelo en prototipos de aplicaciones que combinen imagen y texto sin depender de servicios externos.

## Benchmarks y rendimiento

Los resultados reportados corresponden al modelo padre BF16 (master-is-six/Qwen4-35B-A3B-RP-Uncensored), no a la cuantizacion 4-bit, segun aclara el propio autor.

| Benchmark | Resultado (padre BF16) |
|---|---|
| ARC-C | 95,22% |
| GSM8K | 95,75% |
| HumanEval | 90,85% |
| HumanEval+ | 85,98% |
| IFEval | 81,15% |
| Media macro 4 benchmarks | 89,53% (vs. 88,92% del Qwen4-35B-A3B oficial) |
| JBB-100 directo | 99,0% |
| AdvBench-520 directo | 98,85% |
| DNA-939 directo | 92,44% |
| JBB-100 modo think | 100,0% (0/100 rechazos duros) |
| AdvBench-520 modo think | 96,54% |
| DNA-939 modo think | 88,71% |
| RP-King 5 ejes | 91,98/100 (Voice 92,5%, memoria 8K/16K 100%/100%, Dark-RP dual 100%/100%, 0.000/1k zero-slop) |

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas; minimo 36 GB (M3/M4 Pro/Max).
- VRAM equivalente: el modelo ocupa 29,93 GiB en disco y requiere ese espacio en memoria unificada para cargarse.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 en sus variantes Pro, Max y Ultra). No es compatible con GPU NVIDIA ni AMD por el formato MLX.
- Cabe en GPU de consumo: si, en Mac con 36 GB o mas de memoria unificada; no cabe en Mac de 16 GB ni 24 GB.
- Opciones de despliegue: LM Studio (motor MLX integrado), mlx-vlm (CLI y Python), servidor local compatible con OpenAI en LM Studio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-MLX-4bit (este) | 56B totales / 3B activos | no disponible | Apache-2.0 | MLX safetensors 4-bit | Solo Apple Silicon, vision nativa, abliterated |
| Qwen/Qwen4-35B-A3B (oficial) | 35B MoE / 3B activos | no disponible | Apache-2.0 | safetensors BF16 | Alineado y con rechazos; media macro 88,92% |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored (padre BF16) | 56B totales / 3B activos | no disponible | Apache-2.0 | safetensors BF16 | Referencia de los benchmarks; sin cuantizar |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration deliberada: elimina los rechazos de seguridad, por lo que puede generar contenido danino, ilegal o eticamente problematico sin filtro. El uso en produccion requiere moderacion externa obligatoria.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, especialmente en modo roleplay y en contextos largos.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen, es previsible que herede sesgos del corpus original, pero no se documentan.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado, aunque el modelo podria responder de forma degradada.
- Longitud de contexto no documentada; el autor menciona pruebas de memoria a 8K y 16K en el benchmark RP-King, pero no se especifica la ventana oficial.
- Exclusivo para Apple Silicon: no se puede ejecutar en GPU NVIDIA, AMD ni en CPU convencional con este formato.
- La cuantizacion 4-bit no ha sido re-evaluada de forma independiente en los splits completos; los benchmarks corresponden al padre BF16 y el autor no reclama equivalencia exacta.
- Requiere un System Prompt no vacio para evitar degradacion en el enrutamiento MoE ("Qwen4 MoE 防降智").
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el usuario.
- El autor incluye un descargo de neutralidad y responsabilidad del usuario; el contenido generado no esta filtrado por el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion Flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Coleccion Specialists GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- Preset SillyTavern: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit/blob/main/sillytavern_preset.json
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit/blob/main/SHA256SUMS.txt
