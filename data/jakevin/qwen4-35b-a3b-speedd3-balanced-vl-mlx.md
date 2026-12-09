# Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX es una cuantizacion mixta de precision del modelo vision-language Qwen4-35B-A3B, publicada por el usuario Jakevin en Hugging Face. Se trata de una conversion al formato MLX (Apple Silicon) que combina pesos de lenguaje optimizados en ancho de banda con un codificador visual completo en BF16, partiendo de los pesos oficiales en BF16 de Qwen/Qwen4-35B-A3B. El objetivo es ofrecer una variante de alta calidad (denominada "Balanced") que mantenga una perplejidad cercana a la del modelo original mientras reduce el espacio en disco y el ancho de banda de memoria durante la decodificacion.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original, con atencion hibrida basada en Gated DeltaNet y QSA (Qwen Sparse Attention), ademas de un modulo de vision. La cuantizacion Speed-D3 aplica precisiones distintas por tipo de tensor: 4 bits para expertos enrutados y compartidos, 6 bits para proyecciones DeltaNet/QSA y lm_head, 8 bits para hyper-connections y embeddings, y 3 bits para la tabla PLE de n-gramas de 20B. El codificador visual se mantiene intacto en BF16 con 333 tensores.

Es relevante ahora porque demuestra un enfoque de cuantizacion granular orientado a preservar calidad (PPL 7.4288 frente a 7.2608 de referencia, con un 87,71% de coincidencia en top-1) en hardware Apple, y porque mantiene compatibilidad tanto con la rama de mlx-lm que soporta vision (PR #2141) como con el mlx-lm estandar solo-texto. El repo ocupa 30,5 GB y esta pensado para equipos con memoria unificada amplia (probado en un M4 Pro con pico de 31,4 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + QSA) y modulo de vision |
| Parametros totales | 55.964.573.296 (55,96B) |
| Parametros activos | no disponible (el nombre indica A3B, aproximadamente 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 3-bit (tabla PLE), 4-bit affine gs64 (expertos enrutados y compartidos), 6-bit (DeltaNet in_proj_qkv/in_proj_z/out_proj, QSA q/k/v/o_proj, lm_head), 8-bit (hyper-connections, DeltaNet in_proj_a/b, embed_tokens), BF16/F32 (routers, norms, conv1d, indexador QSA), BF16 (codificador visual completo) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 8 shards, 30.502.821.110 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atencion hibrida que combina Gated DeltaNet y QSA (Qwen Sparse Attention). La ficha del repo de cuantizacion menciona componentes especificos: expertos enrutados y compartidos, proyecciones DeltaNet (in_proj_qkv, in_proj_z, in_proj_a/b, out_proj), proyecciones QSA (q/k/v/o_proj), un indexador QSA, hyper-connections (hc_*) y una tabla PLE de n-gramas de 20B parametros. Ademas incluye un vision tower con 333 tensores.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos corresponden a la model card oficial de Qwen/Qwen4-35B-A3B, que no se ha proporcionado. La innovacion tecnica destacable de esta publicacion es la receta de cuantizacion Speed-D3: una asignacion de precision por tipo de tensor disenada para minimizar el ancho de banda de memoria (2555,7 MB de bytes activos por token en decodificacion de texto) manteniendo la calidad. El codificador visual se deja en BF16 sin cuantizar para no degradar la percepcion de imagen. El repo no incluye pesos MTP.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a instrucciones (modelo base tipo instruct, segun el pipeline conversational).
- Comprension de imagenes y texto combinados (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales.
- Procesamiento de entradas multimodales mediante el codificador visual BF16 y tokens especiales de vision (vision_start, image_pad, vision_end).
- Compatibilidad con mlx-lm estandar en modo solo texto (ignora los tensores del vision tower).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo acepta una imagen y un prompt de texto para generar descripciones, lo que permite construir herramientas de alt-text o catalogacion de imagenes sin enviar datos a la nube, aprovechando el codificador visual BF16.
- Asistente visual en macOS con Apple Silicon: al estar en formato MLX, se puede integrar en aplicaciones nativas que usen memoria unificada, con un pico medido de 31,4 GB en un M4 Pro.
- Procesamiento de documentos escaneados o capturas: combinando entrada de imagen y texto se pueden extraer resumenes o responder preguntas sobre el contenido visual.
- Chat multilingue ingles-chino: el modelo soporta ambos idiomas, adecuado para atencion al cliente o soporte tecnico en esos mercados.
- Prototipado de pipelines vision-language en investigacion: la variante Balanced ofrece un equilibrio medido entre calidad (PPL 7,43) y velocidad (43,7 tok/s de decodificacion en texto), util para experimentos que requieren fidelidad cercana al modelo original.
- Despliegue en entornos con requisitos de privacidad: la inferencia local en MLX evita el envio de imagenes o texto a servicios externos, relevante para datos sensibles.
- Evaluacion comparativa de recetas de cuantizacion: al existir variantes Fast y Balanced del mismo modelo, sirve para medir el impacto de la precision en tareas concretas antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro (no son benchmarks estandar como MMLU o HumanEval, sino metricas de calidad y velocidad de la cuantizacion):

| Metrica | Valor |
|---|---|
| Perplejidad (WikiText-2, chunks 0-19, c=512, 5.100 tokens) | 7,4288 (referencia BF16: 7,2608) |
| KL medio frente a referencia | 0,097781 |
| Coincidencia top-1 | 87,71% |
| Bytes activos por token (decodificacion de texto) | 2555,7 MB |
| Prefill (512 tokens de texto) | 656,37 tok/s |
| Decodificacion (128 tokens de texto) | 43,67 tok/s |
| Verificacion de imagen VL (mlx-lm#2141) | Carga estricta 8,81 s; 232 tokens de prompt a 240,98 tok/s; decodificacion 53,12 tok/s; pico de memoria 31,431 GB |
| Tamano del payload safetensors | 30,503 GB (8 shards) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor reporta un pico de 31,431 GB en MLX durante la verificacion de imagen; el payload en disco es de 30,5 GB, por lo que se recomienda al menos 32 GB de memoria unificada para vision y algo menos para texto.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor midio en un M4 Pro. No se proporcionan datos para A100, H100 o RTX 4090, y al ser formato MLX no esta pensado para CUDA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 32 GB o mas de memoria unificada; no se indica compatibilidad con GPUs NVIDIA consumer.
- Opciones de despliegue: mlx-lm (rama PR #2141 para vision) y mlx-lm estandar para solo texto. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo concreto (existen variantes GGUF en la familia para llama.cpp).
- Latencia y throughput estimados: prefill 656,37 tok/s y decodificacion 43,67 tok/s en texto; 53,12 tok/s de decodificacion en verificacion VL, medidos en M4 Pro.

## Comparativa con modelos similares

Comparacion dentro de la propia familia Speed-D3 del autor (mismo modelo base, distintas recetas):

| Variante | Formato | Tamano | Vision | PPL | Velocidad texto | Licencia |
|---|---|---|---|---|---|---|
| SpeedD3-Balanced-VL-MLX (este repo) | MLX | 30,53 GB | Si (BF16) | 7,43 | 43,7 tok/s | Apache-2.0 |
| SpeedD3-Fast-VL-MLX | MLX | 27,64 GB | Si (BF16) | 7,70 | 46,9 tok/s | Apache-2.0 |
| SpeedD3-GGUF | GGUF | 19,52 GB (+0,90 GB mmproj) | Si | 7,81 | 55,8 tok/s | Apache-2.0 |
| 12GB-IQ2XXS-192E-GGUF | GGUF | 11,03 GB | No | 9,89 (EN) / 12,76 (ZH) | 53,2 tok/s | Apache-2.0 |
| GGUF de referencia (Q8_0) | GGUF | 60,90 GB | Si | 7,28 | no disponible | Apache-2.0 |

No se dispone de datos para comparar con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantizacion introduce degradacion medible: PPL 7,4288 frente a 7,2608 de referencia y un 12,29% de discrepancias en top-1, lo que puede afectar a tareas sensibles a la precision.
- El modelo base puede alucinar; no se documentan mitigaciones especificas en esta publicacion.
- No se incluyen pesos MTP, por lo que no se puede usar decodificacion especulativa con multiples tokens de prediccion.
- Requiere la rama PR #2141 de mlx-lm para vision; con mlx-lm estandar solo funciona en modo texto.
- Esta pensado exclusivamente para el ecosistema MLX (Apple Silicon); no es desplegable directamente en CUDA sin conversion.
- No se dispone de informacion sobre sesgos conocidos del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- La fecha de creacion del repo (2026-12-06) y el nombre del modelo base (Qwen4) no se pueden contrastar con fuentes externas en la informacion disponible.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX
- Variante Fast VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante GGUF de referencia Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- PR de mlx-lm con soporte de vision: https://github.com/ml-explore/mlx-lm/pull/2141
