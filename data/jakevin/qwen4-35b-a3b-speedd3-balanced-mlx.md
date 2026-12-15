# Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Balanced-MLX es una cuantización mixta en formato MLX del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario Jakevin. El modelo base tiene 35.000 millones de parámetros totales con 3.000 millones activos por token (de ahí el sufijo A3B), y esta variante aplica una receta de precisión mixta denominada Speed-D3 orientada a reducir el ancho de banda de memoria y el tamaño en disco manteniendo la fidelidad respecto a los pesos BF16 originales.

El repositorio ocupa 29,6 GB e incluye, además de los pesos cuantizados, un solver adaptativo de tres marchas para preguntas de opción múltiple y un filtro de bloqueo de chino simplificado. Está pensado para ejecutarse en Apple Silicon mediante la librería `mlx` y `mlx-lm`, con métricas medidas en un Apple M4 Pro.

Su relevancia radica en que demuestra que una cuantización agresiva (expertos enrutados a 4 bits, tabla PLE de 20.000 millones de parámetros a 3 bits) puede mantener una perplejidad de 7,4288 frente a la referencia Q8_0 de 7,2608, con un 87,71 % de coincidencia en top-1, lo que permite desplegar un modelo MoE de 35B en memoria unificada de 30,61 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con Gated DeltaNet, QSA, Hyper-Connections y tabla PLE de n-gramas de 20B |
| Parametros totales | 35B (según nombre del modelo base; no verificado) |
| Parametros activos | 3B (según nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible (se verificó decodificación con presupuesto QSA >2048 tokens) |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados y compartidos), 6-bit (DeltaNet, QSA, lm_head), 8-bit (Hyper-Connections, embed_tokens), 3-bit (tabla PLE), BF16/F32 (routers, norms, conv1d, indexer); group_size=64, mode=affine |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos. La model card menciona componentes específicos: capas Gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a`, `in_proj_b`), atención QSA (con `q/k/v/o_proj` e indexer), Hyper-Connections (`hc_*`) y una tabla PLE (probablemente positional language embedding o similar) de n-gramas de 20B parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Esta variante Speed-D3 no es un reentrenamiento: es una cuantización mixta construida directamente desde los pesos BF16 oficiales, sin torre de visión ni MTP (multi-token prediction). La receta asigna precisión según la sensibilidad de cada componente: los expertos enrutados y compartidos a 4 bits, las capas DeltaNet y QSA y `lm_head` a 6 bits, Hyper-Connections y `embed_tokens` a 8 bits, la tabla PLE a 3 bits (8,96 GB frente a 11,52 GB a 4 bits) y routers, norms, conv1d e indexer en BF16/F32. El autor reporta además un solver adaptativo de tres marchas (`--auto-gear`) y un bloqueo de chino tradicional (`--tw-lock`) empaquetados en `tw_filter/`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y resolución de preguntas de opción múltiple mediante el solver adaptativo de tres marchas (respuesta de 1 token con permutación cíclica de opciones, CoT corto y razonamiento profundo con etiquetas think para ítems disputados).
- Capacidad de cálculo y lógica reforzada por el solver (el autor reporta Hard-8 STEM de 57,5 % a 93,8 % en GGUF v2 y de 62,5 % a 92,5 % en MLX v2).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el solver de tres marchas implica razonamiento multi-paso acotado.
- Capacidades multilingües limitadas a inglés y chino; bloqueo opcional de chino simplificado para forzar salida en chino tradicional.
- Capacidad de visión: no en esta variante (existe una variante VL separada con codificador visual BF16 de 0,89 GB).
- Capacidad de MTP (multi-token prediction): no en esta variante MLX (sí en las variantes GGUF y MLX v2 de 16 GB).

## Casos de uso

- Evaluación de modelos en Apple Silicon: el modelo está cuantizado específicamente para MLX y se ejecuta con `mlx-lm` en Macs con memoria unificada; con 30,61 GB de pico de memoria es adecuado para un Mac Studio o MacBook Pro de 32 GB o más para probar un MoE de 35B en local.
- Preguntas de opción múltiple y benchmarks tipo MMLU: el solver `smart_mc_mlx_lm.py` enruta automáticamente preguntas A/B/C/D por tres marchas según incertidumbre, lo que permite obtener resultados de evaluación más fiables sin reentrenar.
- Generación de texto en inglés y chino tradicional: el filtro `--tw-lock` enmascara 27.835 tokens estrictamente simplificados en el logit processor, útil para aplicaciones dirigidas a Taiwán, Hong Kong o comunidades que exigen chino tradicional sin fuga de simplificado.
- Prototipado de asistentes conversacionales en local: con 43,67 tok/s de decodificación en M4 Pro y 656,37 tok/s de prefill, es viable para demos interactivas y pruebas de concepto de chat en escritorio.
- Investigación sobre cuantización mixta: la receta Speed-D3 y las métricas publicadas (PPL 7,4288 frente a 7,2608 de referencia, KL medio 0,097781) sirven como caso de estudio reproducible para comparar estrategias de cuantización por componente.
- Despliegue en entornos sin GPU NVIDIA: al depender de MLX, permite ejecutar un MoE de 35B en hardware Apple sin CUDA, útil en equipos de desarrollo con Mac.
- Razonamiento con cadena de pensamiento controlada: el solver escala a CoT corto o etiquetas think solo en el 6,3 % de ítems disputados, lo que reduce coste computacional frente a generar CoT en todos los casos.

## Benchmarks y rendimiento

Métricas medidas por el autor en Apple M4 Pro con `mlx-lm` estándar, sobre WikiText-2 (chunks 0-19, c=512, 5.100 tokens puntuados) frente a la referencia Q8_0 GGUF original (`ppl_ref=7.2608`):

| Metrica | Valor |
|---|---|
| Tamano en disco | 29,610 GB (29.609.639.624 bytes) |
| Bytes activos por token | 2.555,7 MB |
| Memoria MLX pico | 30,61 GB |
| Tiempo de primera carga | 8,51 s |
| Perplejidad (PPL) | 7,4288 |
| KL medio vs referencia | 0,097781 |
| Coincidencia top-1 | 87,71 % |
| Prefill (512 tokens) | 656,37 tok/s |
| Decodificacion (128 tokens) | 43,67 tok/s |
| Prueba de contexto largo | Superada (decodificacion con presupuesto QSA >2048 verificada) |

Resultados de MMLU-570 reportados por el autor para la familia Speed-D3 (no específicos de esta variante MLX, sino de las variantes GGUF y MLX v2):

| Configuracion | MMLU-570 | Hard-8 STEM |
|---|---|---|
| GGUF v2 <16 GB, sin solver | 75,09 % | 57,5 % |
| GGUF v2 <16 GB, con `--auto-gear` | 88,95 % | 93,8 % |
| MLX v2 <16 GB, sin solver | 78,60 % | 62,5 % |
| MLX v2 <16 GB, con `--auto-gear` | 87,02 % | 92,5 % |

No se han publicado resultados de benchmarks específicos de esta variante Balanced-MLX de 29,6 GB más allá de las métricas de perplejidad y velocidad anteriores.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 30,61 GB de pico en MLX según medición del autor; 2.555,7 MB de bytes activos por token.
- GPU recomendadas: Apple Silicon (medido en Apple M4 Pro); no está pensado para GPU NVIDIA porque el formato es MLX.
- Cabe en consumer GPU: sí en Macs con memoria unificada de 32 GB o más; no cabe en GPUs de consumo NVIDIA de 24 GB por tamaño de pesos (29,6 GB).
- Opciones de despliegue: `mlx-lm` (librería declarada), con el script `tw_filter/smart_mc_mlx_lm.py` para el solver y el bloqueo de chino tradicional. vLLM, llama.cpp, Ollama y TGI no son aplicables a este formato MLX; el autor ofrece variantes GGUF separadas para llama.cpp.
- Latencia y throughput estimados: prefill de 656,37 tok/s y decodificación de 43,67 tok/s en Apple M4 Pro; primera carga en 8,51 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX (este) | 35B totales / 3B activos | No disponible (>2048 verificado) | MLX safetensors | Apache-2.0 | 29,6 GB, PPL 7,4288, 43,67 tok/s decodificación en M4 Pro |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | 35B / 3B | No disponible | GGUF | Apache-2.0 | 19,52 GB + 0,90 GB mmproj, visión, MTP, 55,8 tok/s, PPL 7,81 |
| Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX | 35B / 3B | No disponible | MLX | Apache-2.0 | 15,83 GB RAM + PLE en SSD, MTP adaptativo ~63 tok/s, PPL 7,58 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | No disponible | BF16 safetensors | Apache-2.0 | Pesos originales sin cuantizar; referencia de calidad |

## Limitaciones y advertencias

- Solo inglés y chino: no hay soporte declarado para castellano ni otros idiomas.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo base y no está verificado en la model card; no debe inferirse VRAM a partir de él.
- El modelo es una cuantización agresiva: los expertos enrutados están a 4 bits y la tabla PLE a 3 bits, lo que introduce degradación medible (PPL 7,4288 frente a 7,2608 de referencia; 87,71 % de coincidencia top-1).
- No incluye torre de visión ni MTP en esta variante; para visión hay que usar la variante VL separada.
- El solver de tres marchas y las métricas MMLU reportadas corresponden principalmente a variantes GGUF y MLX v2 de 16 GB; no hay benchmarks MMLU específicos de esta variante Balanced de 29,6 GB.
- El bloqueo de chino tradicional (`--tw-lock`) enmascara 27.835 tokens simplificados, lo que puede afectar a contextos donde se mezclen deliberadamente ambos sistemas de escritura.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos y riesgos de Qwen/Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El formato MLX limita el despliegue a hardware Apple; para otros entornos hay que recurrir a las variantes GGUF del mismo autor.
- La model card incluye afirmaciones de rendimiento del autor (por ejemplo, +13,86 pp en MMLU-570) que no han sido verificadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con visión: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Colección de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF v2 <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF v2 <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX v2 <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Variante MLX v2 <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
