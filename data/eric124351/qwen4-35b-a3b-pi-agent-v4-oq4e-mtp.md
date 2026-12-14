# eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen4-35B-A3B, publicado por el usuario eric124351. Se construye fusionando el adaptador LoRA Pi-Agent v4 (de jamesarslan) sobre la build mlx-community/Qwen4-35B-A3B-oQ4e-mtp, que es una cuantizacion oQ4e (aproximadamente 4,96 bits por peso) del modelo base Qwen de arquitectura MoE con atencion hibrida. El resultado es un modelo orientado a tool calling y agentes de codigo, con capacidad de entrada de imagen y decodificacion especulativa MTP.

El modelo conserva intactas las partes no afectadas por el LoRA (expertos enrutados, encoder de vision, cabeza MTP, embeddings n-gram, tokenizer), y solo modifica 310 tensores correspondientes a la atencion completa, las capas Gated DeltaNet y los MLP de expertos compartidos. Esto lo hace interesante para desarrolladores que trabajan en Apple Silicon y quieren un modelo de agente con vision y tool calling sin reentrenar ni recuantizar desde cero.

La relevancia actual radica en que demuestra un flujo de trabajo reproducible de fusion de LoRA sobre pesos ya cuantizados en MLX, con auditoria de merge publicada, y en que mantiene el rendimiento de decodificacion del modelo base (96,4 tok/s de media en M1 Ultra) anadiendo capacidades de agente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion completa + Gated DeltaNet) con encoder de vision y cabeza MTP |
| Parametros totales | 35B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (aproximadamente 4,96 bits por peso); tensores LoRA fusionados en 8-bit afín (group size 64, expertos compartidos group size 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 35,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida: 10 capas de atencion completa y 30 capas de Gated DeltaNet (atencion lineal), con 40 capas de MLP de expertos compartidos y expertos enrutados. Incluye un encoder de vision para entrada image-text-to-text, una cabeza MTP (multi-token prediction) para decodificacion especulativa y un embedding n-gram con offload a SSD. El adaptador Pi-Agent v4 es un PEFT LoRA con r=32 y alpha=64 que afecta a 310 tensores: 40 de atencion completa (q_proj, k_proj, v_proj, o_proj en 10 capas), 150 de Gated DeltaNet (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj en 30 capas) y 120 del MLP de expertos compartidos (gate_proj, up_proj, down_proj en 40 capas). Excluye explicitamente el encoder de vision y la cabeza MTP.

El proceso de construccion lee los 310 tensores BF16 del modelo base (revision c93e56b8, con pesos MTP del 2026-12-07), los fusiona en FP32 con la formula merge_and_unload (alpha/r = 2,0) y redondea a BF16, para luego recuantizarlos con el cuantizador oQ de oMLX en los mismos bits, group size y layout que la build mlx-community. La auditoria de merge reporta un delta relativo medio de 0,01004 y un 78,93% de elementos BF16 modificados de media (minimo 57,43%, maximo 93,19%); el error medio de reconstruccion en 8-bit es 0,0073. No se ha publicado informacion sobre el dataset de entrenamiento del LoRA ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable.
- Generacion de codigo en Python y otros lenguajes, con soporte de agente de codigo.
- Tool calling y function calling verificados (10/10 comprobaciones superadas sin thinking, 9/10 con thinking).
- Razonamiento multi-paso y uso en pipelines de agentes.
- Entrada de imagen (image-text-to-text) mediante el encoder de vision heredado.
- Decodificacion especulativa MTP con aceptacion de borrador del 76,4%.
- Capacidades multilingues: no disponible.
- Capacidad de offload de la tabla n-gram a SSD para reducir memoria residente.

## Casos de uso

- Agente de codigo en local sobre Apple Silicon: el modelo puede integrarse en un IDE o CLI de agente en un Mac con M1 Ultra o superior, usando tool calling para leer ficheros, ejecutar comandos y editar codigo, con 96,4 tok/s de decodificacion media y vision para interpretar capturas o diagramas.
- Automatizacion de tareas de refactorizacion: con modo thinking activado y soporte de tool calling, puede planificar cambios multi-paso en un repositorio, invocar herramientas de analisis estatico y aplicar parches, aprovechando la ventana de contexto del modelo base para mantener varios ficheros en memoria.
- Atencion al cliente con entrada multimodal: al aceptar image-text-to-text, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, manteniendo el contexto de la conversacion.
- Generacion de JSON estructurado en pipelines: con 108,1 tok/s en decodificacion de JSON sin thinking, es adecuado para extraccion de datos, clasificacion y rellenado de formularios en flujos automatizados donde se requiere salida estricta.
- Asistente de analisis de documentos tecnicos: la combinacion de vision y contexto largo permite procesar paginas escaneadas, diagramas de arquitectura y tablas, resumiendo o respondiendo preguntas sobre el contenido.
- Prototipado de agentes en investigacion: al ser un checkpoint Apache 2.0 con merge auditado y reproducible, sirve como base para experimentos de fusion de LoRA sobre pesos cuantizados, evaluacion de decodificacion especulativa MTP y comparacion de tecnicas de cuantizacion en MLX.
- Despliegue en entornos con memoria limitada: con el offload de n-gram a SSD activado, la memoria residente baja a unos 22,4 GB, lo que permite ejecutarlo en equipos de 32-64 GB de memoria unificada.

## Benchmarks y rendimiento

Resultados medidos en Apple M1 Ultra de 64 GB con oMLX 0.8.5, MTP activado, SSD N-gram Offload activado y KV TurboQuant de 4 bits, una peticion a la vez y sin reutilizacion de cache de prompt. Decodificacion con temperatura 0,6, top_p 0,95, top_k 20 y presence_penalty 0. Cada fila es una unica ejecucion.

| Metrica | Pi-Agent v4 (este) | Base oQ4e-mtp |
|---|---|---|
| Decodificacion, prosa, sin thinking (tok/s) | 78,3 | 77,8 |
| Decodificacion, codigo Python, sin thinking (tok/s) | 95,6 | 102,0 |
| Decodificacion, JSON, sin thinking (tok/s) | 108,1 | 106,4 |
| Decodificacion, tarea corta de razonamiento, thinking on (tok/s) | 103,6 | 98,6 |
| Decodificacion, media (tok/s) | 96,4 | 96,2 |
| Aceptacion de borrador MTP (todas las ejecuciones) | 76,4% | 77,4% |
| Tokens MTP por ciclo de verificacion | 2,2-2,8 | 2,0-2,6 |
| Prefill, prompt de ~2k tokens (tok/s, mejor de 2) | 1134 | 1156 |
| Prefill, prompt de ~8k tokens (tok/s, mejor de 2) | 1216 | 1218 |
| Comprobaciones de tool calling superadas, sin thinking | 10/10 | 10/10 |
| Comprobaciones de tool calling superadas, thinking on | 9/10 | 10/10 |
| Tokens de salida en las 10 tareas de tool calling (sin thinking / thinking) | 423 / 839 | 552 / 1034 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 35,2 GB de pesos; aproximadamente 22,4 GB residentes con SSD N-gram Offload activado (la tabla n-gram de 12,8 GB se lee desde SSD).
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (los benchmarks se hicieron en M1 Ultra de 64 GB). No hay datos publicados para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama alta con al menos 64 GB de memoria unificada; no se dispone de datos para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: MLX (libreria mlx) con oMLX 0.8.5 o superior. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 96,4 tok/s de decodificacion media, 1134-1216 tok/s de prefill en M1 Ultra de 64 GB con la configuracion descrita.
- Requiere Trust Remote Code activado, ya que el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp (este) | 35B totales, ~3B activos | no disponible | 96,4 tok/s decodificacion media; tool calling 10/10 sin thinking | Apache 2.0 | Hugging Face (MLX) |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales, ~3B activos | no disponible | 96,2 tok/s decodificacion media; tool calling 10/10 sin thinking | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales, ~3B activos | no disponible | no disponible en esta informacion | Apache 2.0 | Hugging Face |
| jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA | adaptador LoRA sobre 35B | no disponible | evaluado por su autor en GGUF llama.cpp, no en este checkpoint | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es una recuantizacion oQ4e completa sobre el modelo fusionado en BF16: los 310 tensores fusionados se cuantizaron con importancia uniforme porque la imatrix de la build mlx-community no esta publicada, y el resto de tensores conserva la asignacion de bits y el redondeo ponderado por imatrix calculados sobre el modelo base, no sobre el fine-tune.
- El fichero oq_imatrix_report.json se hereda de la build mlx-community y describe la calibracion de esa build, no la de este checkpoint.
- Requiere Trust Remote Code activado; el tokenizer y el renderizado de chat ejecutan codigo Python del repositorio. Esto supone un riesgo de seguridad en entornos no confiables.
- Los resultados de evaluacion del LoRA original fueron medidos por su autor en builds GGUF de llama.cpp, no en este checkpoint MLX, por lo que no son directamente trasladables.
- Con thinking activado, las comprobaciones de tool calling bajan a 9/10 frente a 10/10 del modelo base.
- La decodificacion de codigo Python es ligeramente inferior a la del modelo base (95,6 frente a 102,0 tok/s), aunque la media global es practicamente identica.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del adaptador LoRA originales.
- Solo hay datos de rendimiento en Apple Silicon; no se dispone de metricas para GPU NVIDIA ni para otros backends de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA Pi-Agent v4: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Build MLX de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
