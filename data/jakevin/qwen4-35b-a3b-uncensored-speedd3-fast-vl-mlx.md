# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX es una distribucion cuantizada y modificada del modelo Qwen4-35B-A3B, publicada por el usuario Jakevin en Hugging Face. Se trata de una variante vision-language (imagen y texto) en formato MLX, pensada para ejecutarse en hardware Apple Silicon, que combina los pesos de lenguaje optimizados en precision mixta de la receta Speed-D3 con un codificador visual BF16 completo. El modelo base es Jakevin/Qwen4-35B-A3B-uncensored-MLX, a su vez derivado del Qwen/Qwen4-35B-A3B original.

La modificacion principal es la ablacion de rechazos de seguridad (abliteration) mediante una superposicion BF16 con alpha=1.5 en la capa L20, que reduce las negativas del modelo ante peticiones consideradas daninas. El autor declara una tasa de rechazo de 1 sobre 32 en una prueba de verificacion con 32 prompts, modo thinking desactivado y decodificacion greedy. El codificador visual no se ha modificado.

El modelo tiene 55.964.573.296 parametros totales segun los safetensors, aunque el nombre comercial indica 35B-A3B, lo que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 3B parametros activos por token. El repositorio ocupa 27,6 GB en 7 shards, con pesos en 4 bits para la mayoria de componentes y un codificador visual en BF16. Esta pensado para investigacion y requiere la version mlx-lm#2141 para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + QSA) y vision tower |
| Parametros totales | 55.964.573.296 |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (expertos enrutados, Gated DeltaNet, QSA, expertos compartidos), 6-bit (lm_head), 8-bit (hyper-connections, DeltaNet in_proj_a/b, embed_tokens), 2-bit (tabla n-gram PLE de 20B), BF16/F32 (routers, norms, conv1d, indexer QSA), BF16 (vision tower) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 27.619.679.254 bytes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B, descrita en la model card como un MoE con componentes de atencion hibrida: Gated DeltaNet (con proyecciones in_proj_qkv, in_proj_z, out_proj, in_proj_a/b) y QSA (con proyecciones q/k/v/o y un indexer). Incluye ademas hyper-connections (hc_*) y una tabla n-gram PLE de 20B parametros, cuantizada a 2 bits para reducir su huella de 11,52 GB a 6,40 GB. El codificador visual (model.vision_tower.*) consta de 333 tensores en BF16 sin cuantizar, con un peso de aproximadamente 0,89 GB.

La receta de cuantizacion Speed-D3 Fast aplica precision mixta con group_size=64 y modo affine sobre los expertos enrutados, priorizando el ancho de banda de memoria (2232,6 MB de bytes activos por token en decodificacion de texto). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La ablacion de rechazos se aplico mediante una superposicion BF16 en la capa L20 con alpha=1.5, reutilizada del repositorio Jakevin/Qwen4-35B-A3B-uncensored-MLX, sin tocar los pesos del codificador visual. No se incluyen pesos MTP (multi-token prediction).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), con soporte de prompts multimodales mediante las etiquetas vision_start, image_pad y vision_end.
- Razonamiento de multiples pasos y modo thinking (desactivable; las pruebas del autor usan thinking off).
- Comprension de imagenes: el codificador visual BF16 reconoce formas y texto en imagenes de prueba, segun la verificacion del autor.
- Compatibilidad con mlx-lm estandar en modo solo texto (ignora el vision tower) y con mlx-lm#2141 para imagen y texto.
- No requiere trust_remote_code.
- Reduccion de rechazos de seguridad declarada por el autor (1/32 en prueba de spot-check).

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede recibir una imagen y un prompt de texto para generar descripciones, extrayendo texto o identificando formas, gracias al codificador visual BF16 sin cuantizar y a la ventana de contexto del modelo base (longitud no confirmada).
- Asistente conversacional multimodal en Mac: integrable en aplicaciones de escritorio para Apple Silicon mediante mlx-lm, permitiendo conversaciones multi-turno que alternan texto e imagenes sin conexion a la nube.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo ante peticiones que el original rechazaria, comparando tasas de rechazo y calidad de respuesta frente al modelo base.
- Prototipado rapido de pipelines vision-language: con 27,6 GB y 47 tok/s de decodificacion en M4 Pro, sirve para validar flujos de image-text-to-text antes de desplegar versiones mayores o en la nube.
- Procesamiento de documentos con imagenes en ingles o chino: el modelo puede transcribir o resumir contenido visual en estos dos idiomas, adecuado para entornos donde no se requiere soporte de castellano.
- Evaluacion comparativa de recetas de cuantizacion: al existir variantes Balanced (30,53 GB, PPL 7,52) y Fast (27,64 GB, PPL 7,79) del mismo modelo, permite medir el compromiso entre calidad y velocidad en hardware Apple.
- Generacion de codigo asistida por capturas de pantalla: aunque no se confirma entrenamiento especifico en codigo, la combinacion de vision y texto permite interpretar diagramas o fragmentos de codigo en imagen y generar explicaciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (WikiText-2, chunks 0-19, c=512, 5.100 tokens) | 7,7882 |
| KL media frente a referencia | 0,176094 |
| Same Top-1 | 83,35% |
| Prefill (512 tokens de texto) | 657,31 tok/s |
| Decodificacion (128 tokens de texto) | 47,02 tok/s |
| Bytes activos por token (decodificacion de texto) | 2232,6 MB |
| Verificacion VL (mlx-lm#2141) | Carga estricta en 7,97 s; 232 tokens de prompt a 444,86 tok/s; decodificacion 58,35 tok/s; memoria MLX pico 28,548 GB |
| Tasa de rechazo (32 prompts, thinking off, greedy) | 1/32 (3,1%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones del autor en Apple M4 Pro.

## Requisitos de hardware

- VRAM/unificada estimada: 28,548 GB de memoria MLX pico en la verificacion VL; el payload de safetensors es de 27,620 GB, por lo que se recomienda al menos 32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX; el autor reporta mediciones en Apple M4 Pro.
- No cabe en GPUs consumer de 24 GB ni en configuraciones de 16 GB; requiere equipos con 32 GB o mas de memoria unificada.
- Despliegue: mlx-lm (version estandar para solo texto; mlx-lm#2141 para imagen y texto). No es compatible con vLLM, llama.cpp ni Ollama en este formato; para esos entornos existen variantes GGUF de la misma familia.
- Latencia y throughput medidos: 47,02 tok/s en decodificacion de texto y 657,31 tok/s en prefill (512 tokens) en M4 Pro; 58,35 tok/s en decodificacion multimodal.
- Alternativas de menor huella en la familia: variante GGUF de 19,52 GB (+0,90 GB mmproj) y variante GGUF IQ2XXS de 11,03 GB solo texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | PPL (WikiText-2) | Decodificacion | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Este modelo (Fast-VL-MLX, uncensored) | 55,96B totales / ~3B activos | No disponible | Si (BF16) | 7,79 | 47,0 tok/s (M4 Pro) | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX | 55,96B totales / ~3B activos | No disponible | Si (BF16) | 7,52 | 43,8 tok/s (M4 Pro) | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX (original) | 55,96B totales / ~3B activos | No disponible | Si (BF16) | 7,70 | 46,9 tok/s (M4 Pro) | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 55,96B totales / ~3B activos | No disponible | Si (mmproj) | 7,79 | 55,6 tok/s | Apache-2.0 | GGUF |

La comparativa se limita a variantes de la misma familia publicadas por el mismo autor; no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la reduccion de rechazos implica que puede generar contenido danino, ofensivo o inseguro; el autor lo restringe a uso de investigacion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad factual.
- Soporte linguistico limitado a ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada en la informacion disponible.
- Perplejidad superior a la referencia (7,79 frente a 7,28 del Q8_0 near-lossless) y same top-1 del 83,35%, lo que indica degradacion por cuantizacion.
- Requiere mlx-lm#2141 para funcionalidad de imagen; la version estandar de mlx-lm solo procesa texto e ignora el vision tower.
- Exclusivo de Apple Silicon con MLX; no desplegable en CUDA sin conversion a otro formato.
- No incluye pesos MTP, por lo que no se beneficia de decodificacion especulativa multi-token.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza abliterated puede incumplir politicas de plataformas o terminos de servicio de terceros.
- El modelo base Qwen4-35B-A3B y sus condiciones originales deben verificarse en el repositorio oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Hermano solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX
- Variante Balanced VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante original Fast VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Referencia GGUF Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Pull request mlx-lm#2141: https://github.com/ml-explore/mlx-lm/pull/2141
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
