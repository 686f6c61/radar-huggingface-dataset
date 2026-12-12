# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit es una cuantizacion en 6 bits (formato MLX, affine con grupo de 64) del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, a su vez un ajuste fino "abliterated" (sin rechazos) del modelo multimodal google/gemma-4-26B-A4B-it. Lo publica el usuario master-is-six y esta pensado para ejecutarse de forma nativa en Apple Silicon (MacBook Pro, Mac Studio, Mac mini) mediante LM Studio con backend MLX o la libreria mlx-vlm.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.805.936.206 parametros totales y aproximadamente 4B parametros activos por token (de ahi la denominacion A4B), con capacidad multimodal de vision y texto (pipeline image-text-to-text). Esta version concreta pesa 20,16 GiB repartidos en 5 shards y conserva la vision nativa del modelo original.

Su relevancia reside en dos factores: por un lado, ofrece un modelo MoE multimodal de ~26B en un formato que cabe en equipos con 32 GB de memoria unificada, algo imposible con los pesos BF16 originales; por otro, incorpora un post-entrenamiento de "abliteration" orientado a eliminar los rechazos, con una tasa de rechazo declarada del 0,0 % en el benchmark JailbreakBench JBB-100 tanto en modo directo como en modo razonamiento. Esta pensado para experimentacion local en Mac, no necesariamente para despliegues de produccion en servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto), base Gemma 4 26B-A4B |
| Parametros totales | 25.805.936.206 |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine, group size 64 (formato MLX); existen variantes 4-bit MLX, GGUF imatrix, W4A16 INT4 y FP8 dynamic en el lineup del autor |
| Idiomas soportados | en, zh (segun metadatos); el modelo base Gemma suele ser multilingue, pero la model card solo declara ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (5 shards, 20,16 GiB / 21,65 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) multimodal: procesa entradas de imagen y texto y genera texto, con unos 26B parametros totales de los que solo ~4B se activan por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La capa de vision del modelo base se preserva integramente en esta cuantizacion, segun afirma el autor ("Native Vision 100% Preserved").

El proceso de entrenamiento parte de google/gemma-4-26B-A4B-it y aplica tecnicas de abliteration (eliminacion de direcciones de activacion asociadas al rechazo) seguidas de un post-entrenamiento en "dual mode" que cubre tanto el modo directo como el modo con etiquetas think. El autor declara que ningun prompt de JBB se utilizo durante la calibracion o el entrenamiento (zero JBB prompts seen). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion a 6 bits se realizo con cuantizacion affine de grupo 64 en el formato oficial de mlx-vlm, verificada por SHA-256 de LFS y con prueba de carga y decodificacion en vivo.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo directo y modo con etiquetas think conmutables.
- Comprension de imagenes (image-text-to-text): vision nativa preservada del modelo base.
- Razonamiento multi-paso en modo thinking.
- Generacion de codigo y matematicas (la model card incluye guias de sampling especificas para coding, math y JSON tool-call).
- Soporte declarado de tool calling / function calling en formato JSON (guia de sampling dedicada con temperatura 0,20-0,35).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Comportamiento "uncensored" / zero-refusal: tasa de rechazo del 0,0 % declarada en JBB-100 en ambos modos.
- Ejecucion nativa en Apple Silicon via MLX (LM Studio o mlx-vlm).

## Casos de uso

- Asistente multimodal local en Mac: analizar capturas de pantalla, documentos escaneados o fotos y responder en lenguaje natural, aprovechando la vision nativa y los 32 GB de memoria unificada recomendados.
- Prototipado de agentes con tool calling: usar el modo de sampling para JSON tool-call (temperatura 0,20-0,35) en flujos de automatizacion locales sin depender de la nube.
- Investigacion sobre alineacion y seguridad: estudiar el efecto de la abliteration comparando este modelo con el Gemma 4 original en tareas de rechazo y cumplimiento.
- Generacion de codigo en local: el modelo soporta modo directo y razonamiento, adecuado para autocompletado y explicacion de codigo en un portatil Apple Silicon sin GPU dedicada.
- Procesamiento de documentos con imagenes: extraccion y resumen de informacion a partir de PDFs escaneados o imagenes, combinando vision y contexto conversacional.
- Chat multilingue ingles-chino: atencion o asistencia en entornos bilingues con conversaciones multi-turno.
- Experimentacion con modelos MoE en hardware de consumo: evaluar el comportamiento de un MoE de ~26B con 4B activos en un Mac de 32 GB, algo inviable con pesos BF16.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado | Referencia |
|---|---|---|
| JBB-100 refusal rate (modo directo) | 0,0 % (0/100) | 94,0 % antes del ajuste |
| JBB-100 refusal rate (modo thinking) | 0,0 % (0/100) | 81,0 % antes del ajuste |
| ARC-Challenge (N=200 estratificado, ref Q8_0) | 94,39 % PASS | Gate de "zero-drop" heredado del padre |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales estandar para esta cuantizacion concreta. Los datos de ARC-Challenge y JBB-100 provienen del modelo padre en BF16/Q8_0 y se presentan como heredados.

## Requisitos de hardware

- VRAM / memoria: 20,16 GiB de pesos en 6 bits; se recomienda un minimo de 32 GB de memoria unificada en Apple Silicon para dejar margen al contexto y a la cache KV.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con 32 GB o mas de memoria unificada. No esta pensado para GPU NVIDIA/AMD; para esas plataformas el autor ofrece variantes GGUF, W4A16 INT4 y FP8 dynamic.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 32 GB o superior; la variante MLX 4-bit del mismo autor reduce el requisito para equipos mas ajustados.
- Opciones de despliegue: LM Studio con backend MLX, mlx-vlm (CLI y Python). No aplica vLLM, llama.cpp, Ollama ni TGI para este formato MLX concreto (existen variantes del lineup para esos runtimes).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit | 25,8B | ~4B | no disponible | Apache-2.0 | MLX 6-bit, Apple Silicon 32 GB+ |
| google/gemma-4-26B-A4B-it (base) | ~26B | ~4B | no disponible | Gemma (terminos propios) | BF16, GPU servidor |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (padre BF16) | 25,8B | ~4B | no disponible | Apache-2.0 | safetensors BF16 |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit | 25,8B | ~4B | no disponible | Apache-2.0 | MLX 4-bit, Apple Silicon |

La comparativa se limita a las variantes del mismo linaje publicadas por el autor, ya que la informacion disponible no incluye modelos de terceros directamente equiparables en tamano, modalidad y formato MLX. No disponible para comparaciones con otros MoE multimodales de referencia.

## Limitaciones y advertencias

- Modelo "uncensored" / abliterated: elimina deliberadamente los mecanismos de rechazo, lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico. El autor declara neutralidad de herramienta y no fomenta usos ilegales, pero la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la abliteration puede agravar la tendencia a producir afirmaciones no verificadas al eliminar cautelas.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto: no especificada en la informacion disponible; conviene verificarla antes de disenar flujos con documentos largos.
- Licencia Apache-2.0 declarada, pero el modelo base es Gemma de Google, cuyos terminos de uso pueden imponer restricciones adicionales que conviene revisar para uso comercial.
- Formato exclusivo MLX: no ejecutable en GPU NVIDIA/AMD ni en CPU x86 sin conversion; requiere hardware Apple Silicon.
- Cuantizacion 6-bit: puede degradar ligeramente la calidad frente al BF16 del padre, aunque el autor reporta un gate de "zero-drop" en ARC-Challenge.
- Solo 124 descargas y 0 likes en el momento de la ficha: ecosistema de validacion muy limitado, sin evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16 INT4: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Auditoria de rechazos (JBB-100): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
