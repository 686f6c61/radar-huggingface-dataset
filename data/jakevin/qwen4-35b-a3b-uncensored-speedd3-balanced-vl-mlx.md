# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX es una distribucion cuantizada y modificada del modelo Qwen4-35B-A3B, publicada por el usuario Jakevin en Hugging Face. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con capacidades de vision-lenguaje, es decir, acepta entradas de texto e imagen y genera texto. La modificacion principal consiste en una receta de cuantizacion mixta bautizada como Speed-D3, orientada a reducir el ancho de banda de memoria durante la decodificacion en hardware Apple Silicon, junto con un proceso de abliteration que reduce las negativas de seguridad del modelo.

El modelo esta disenado para ejecutarse con la libreria MLX de Apple mediante mlx-lm, y su repo ocupa 30,5 GB en 8 shards de safetensors. Los pesos de lenguaje estan cuantizados en precision mixta (expertos en 4 bits, ciertas proyecciones en 6 y 8 bits, tabla n-gram PLE en 3 bits), mientras que el encoder de vision se mantiene integro en BF16. El autor reporta metricas de rendimiento medidas en un Apple M4 Pro, con 43,75 tok/s en decodificacion de texto y 53,78 tok/s en decodificacion vision-lenguaje.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion agresiva para modelos MoE con atencion hibrida en MLX; por otro, advierte de que se trata de un modelo abliterated, sin filtros de seguridad efectivos, publicado como "research use only" y con licencia Apache-2.0 heredada del modelo base Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (Gated DeltaNet + QSA), vision encoder BF16 y tabla n-gram PLE |
| Parametros totales | 55.964.573.296 (55,96 mil millones) |
| Parametros activos | A3B (aproximadamente 3 mil millones activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: expertos enrutados 4 bits (gs64 affine), proyecciones DeltaNet y QSA y lm_head en 6 bits, hyper-connections y embed_tokens en 8 bits, tabla PLE en 3 bits, routers/norms/conv1d en BF16/F32, vision encoder en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (8 shards, 30,5 GB), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 55,96 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. La arquitectura incorpora mecanismos de atencion hibrida: Gated DeltaNet (una variante de atencion lineal con estado recurrente) y QSA, ademas de modulos de hyper-connections y una tabla n-gram PLE (probablemente un mecanismo de embedding posicional o de lookup) de 20 mil millones de parametros almacenada en 3 bits. El modelo integra un vision tower completo en BF16 con 333 tensores.

Sobre el entrenamiento original de Qwen4-35B-A3B no se proporciona informacion en la model card: no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La intervencion de Jakevin consiste en una cuantizacion post-entrenamiento con receta Speed-D3 (group_size=64, mode=affine) y en una abliteration aplicada como overlay BF16 en la capa L20 con alpha=1.5, que reduce las negativas de seguridad. El autor declara que los pesos del vision encoder no fueron modificados. No se incluyen pesos MTP (multi-token prediction). El modelo no requiere trust_remote_code.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y respuesta texto-imagen (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales.
- Razonamiento multi-paso y generacion de codigo, heredados del modelo base (no verificado de forma independiente en esta distribucion).
- Soporte de modo thinking (etiquetas think) segun la nomenclatura del modelo base; el autor menciona pruebas con "thinking off".
- Compatibilidad con mlx-lm estandar para uso solo texto (ignora el vision tower) y con mlx-lm#2141 para uso multimodal.
- Reduccion de negativas de seguridad: el autor reporta 0 de 32 negativas en una prueba de prompts daninos con pesos de texto identicos.

## Casos de uso

- Procesamiento de documentos escaneados en local: el modelo puede recibir una imagen de un documento y extraer o resumir su contenido textual, ejecutandose integramente en un Mac con Apple Silicon sin enviar datos a la nube.
- Descripcion automatica de imagenes para accesibilidad: generar texto alternativo para catalogos de imagenes en ingles o chino, aprovechando el vision encoder BF16 sin cuantizar.
- Asistente conversacional local para investigacion: entornos de laboratorio que necesitan un modelo sin filtros de seguridad para estudiar comportamiento, sesgos o robustness, con la advertencia de uso exclusivamente investigador.
- Prototipado de pipelines multimodales en MLX: desarrolladores que quieran validar una arquitectura MoE con atencion hibrida y vision en Apple Silicon antes de desplegar en otros entornos.
- Analisis de imagenes tecnicas en ingles o chino: inspeccion de capturas, diagramas o graficos con preguntas en lenguaje natural, con contexto suficiente para conversaciones multi-turno (longitud exacta no disponible).
- Experimentacion con cuantizacion mixta: servir como referencia reproducible de la receta Speed-D3 para comparar perplejidad y throughput frente a cuantizaciones uniformes de 4 bits.
- Generacion de codigo en local: uso como asistente de programacion en un Mac, aunque el soporte de tool calling no esta documentado en esta distribucion.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones del autor en un Apple M4 Pro con mlx-lm. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Carga estricta VL (mlx-lm#2141) | 8,74 s |
| Decodificacion VL | 53,78 tok/s |
| Memoria MLX pico VL | 31,431 GB |
| Carga texto (mlx-lm estandar) | 8,57 s |
| Decodificacion texto (mlx-lm estandar) | 47,27 tok/s |
| Memoria MLX pico texto | 29,852 GB |
| Payload safetensors | 30,503 GB (30.502.821.110 bytes, 8 shards) |
| Bytes activos por token (decodificacion texto) | 2555,7 MB |
| Perplejidad (WikiText-2, chunks 0-19, c=512, 5.100 tokens) | 7,5229 (referencia 7,2751) |
| KL medio vs referencia | 0,101258 |
| Same Top-1 | 86,39% |
| Prefill (512 tokens de texto) | 656,11 tok/s |
| Decodificacion (128 tokens de texto) | 43,75 tok/s |

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 30,5 GB de pesos mas overhead; el autor mide picos de 29,85 GB (texto) y 31,43 GB (vision) en MLX.
- Hardware objetivo: Apple Silicon con al menos 32 GB de memoria unificada; el autor lo prueba en un M4 Pro. No cabe en Macs de 16 GB ni en GPUs consumer de 24 GB sin reducir la cuantizacion.
- GPU recomendadas: no aplica de forma nativa, ya que el formato es MLX (Apple Silicon). Para CUDA seria necesario reconvertir los pesos.
- Despliegue: mlx-lm estandar (solo texto) o mlx-lm#2141 (texto e imagen). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 43,75 tok/s en decodificacion de texto y 53,78 tok/s en decodificacion VL en M4 Pro; prefill de 656,11 tok/s para 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX) | 55,96 B totales, ~3 B activos | no disponible | Apache-2.0 | MLX, Apple Silicon | Cuantizacion mixta Speed-D3, abliterated, vision BF16 |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX | 55,96 B totales, ~3 B activos | no disponible | Apache-2.0 | MLX, Apple Silicon | Hermano solo texto, mismos pesos de lenguaje |
| Jakevin/Qwen4-35B-A3B-uncensored-MLX | 55,96 B totales, ~3 B activos | no disponible | Apache-2.0 | MLX, Apple Silicon | Version abliterated sin receta Speed-D3 |
| Qwen/Qwen4-35B-A3B (modelo base) | 55,96 B totales, ~3 B activos | no disponible | Apache-2.0 | Multiples formatos | Modelo original sin abliteration ni cuantizacion Speed-D3 |

## Limitaciones y advertencias

- Modelo abliterated: las negativas de seguridad han sido reducidas deliberadamente (0 de 32 en la prueba del autor). No es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Uso declarado como "research use only" por el autor, aunque la licencia sea Apache-2.0.
- Riesgo elevado de alucinacion, comun en modelos de lenguaje y agravado por la cuantizacion agresiva (perplejidad 7,5229 frente a 7,2751 de referencia).
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano.
- Longitud de contexto no documentada en la informacion disponible.
- Solo funciona de forma nativa en Apple Silicon con MLX; el soporte multimodal requiere la PR mlx-lm#2141, no una version estable.
- No se incluyen pesos MTP, lo que puede afectar a tecnicas de decodificacion especulativa.
- La cuantizacion mixta puede degradar tareas de razonamiento o codigo frente al modelo base en BF16; no hay benchmarks academicos que lo verifiquen.
- El vision encoder esta intacto en BF16, pero el resto de la cadena multimodal puede verse afectado por la cuantizacion del lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Hermano solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm para soporte multimodal: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
