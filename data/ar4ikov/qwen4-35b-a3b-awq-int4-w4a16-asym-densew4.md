# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4 es una cuantizacion de tipo AWQ INT4 asimetrica (W4A16) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. El objetivo es permitir que el transformer completo, incluidos los 256 expertos enrutados de cada una de las 40 capas, quepa en una unica GPU de 24 GB (RTX 3090 o RTX 4090) usando la imagen oficial `vllm/vllm-openai:qwen4`, sin necesidad de descargar expertos a RAM.

El modelo base es un MoE multimodal de Qwen con pipeline `image-text-to-text`, licencia Apache 2.0 e idiomas declarados ingles y ruso. Esta variante DenseW4 cuantiza tanto los expertos enrutados como las capas densas (atencion completa, Gated DeltaNet, expertos compartidos y capa MTP) a INT4 asimetrico con grupo 128, dejando en BF16 los routers, normas, torre de vision y proyecciones especiales. La tabla n-gram PLE de 20.500 millones de parametros se almacena en FP8 e4m3 y reside en RAM del host, no en VRAM.

La relevancia de esta ficha es practica: documenta un caso real de despliegue de un MoE grande en hardware de consumo, con mediciones de perplexity, memoria, throughput y decodificacion especulativa MTP sobre una RTX 3090. El autor ofrece una variante DenseW8 de mayor calidad (perplexity 8.220 frente a 8.816, +7,2% en esta build) a cambio de menos cache KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con atencion completa y Gated DeltaNet, expertos enrutados y compartidos, capa MTP, torre de vision, tabla n-gram PLE); tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (dato safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | hasta 32.768 tokens configurados en el ejemplo de despliegue; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | AWQ W4A16 asimetrico grupo 128 en expertos enrutados; INT4 asimetrico grupo 128 en capas densas; BF16 en routers, normas, torre de vision y `embed_tokens`/`lm_head`; tabla PLE en FP8 e4m3; KV cache FP8 |
| Idiomas soportados | en, ru (declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas y 256 expertos enrutados por capa, combinando atencion completa con capas Gated DeltaNet (atencion lineal/SSM hibrida), expertos compartidos, una capa de prediccion multi-token (MTP) para decodificacion especulativa nativa y una tabla n-gram PLE de 20.500 millones de parametros. Incluye torre de vision, coherente con el pipeline `image-text-to-text`. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

Esta publicacion es exclusivamente una cuantizacion: no se ha reentrenado nada. El autor aplica AWQ W4A16 asimetrico con grupo 128 a los expertos enrutados (15,6 GiB en 40 capas x 256 expertos) e INT4 asimetrico con grupo 128, redondeo al mas cercano y busqueda de clipping MSE por grupo, a las capas densas. Los componentes sensibles a la precision (routers, hyper-connections, normas, `in_proj_a`/`in_proj_b`, convoluciones, indexador de atencion dispersa, proyecciones PLE y torre de vision) se mantienen en BF16 tal como se publicaron. El script `build_dense.py` incluido en el repo reproduce la build desde el checkpoint AWQ-ASYM con la opcion `--dense4`.

## Capacidades

- Generacion de texto y razonamiento en ingles y ruso.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), segun la torre de vision incluida en BF16.
- Generacion de codigo, prosa, matematicas y JSON: el autor midio decode con prompts reales de estos dominios.
- Modo de razonamiento configurable mediante `--reasoning-parser qwen4` (etiquetas think gestionadas por vLLM).
- Decodificacion especulativa nativa mediante la cabeza MTP del modelo base.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue de un MoE multimodal en una sola RTX 3090/4090: el modelo ocupa 19,07 GiB de pesos en VRAM y deja espacio para 76.835 tokens de cache KV con FP8, suficiente para atender 2,34 peticiones simultaneas de 32k tokens. Es adecuado para laboratorios con hardware de consumo que quieran evaluar un MoE grande sin cluster.
- Asistente conversacional multi-turno en ingles o ruso: con 32k de contexto y prefix caching activado, puede mantener conversaciones largas con historial extenso en una unica tarjeta.
- Procesamiento de documentos con imagen y texto: al conservar la torre de vision en BF16, puede recibir capturas, diagramas o paginas escaneadas junto con instrucciones textuales.
- Generacion de codigo y JSON estructurado en produccion ligera: el autor valido decode con prompts de codigo y JSON; con 131 tok/s en un solo request y 672 tok/s agregados con 16 peticiones, sirve para tareas de autocompletado o extraccion estructurada a baja escala.
- Prototipado de pipelines RAG: la ventana de 32k y el prefix caching permiten inyectar contexto documental largo sin recompilar el prefijo en cada consulta.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir el compromiso entre velocidad y cache KV; con `num_speculative_tokens=1` se obtiene 192 tok/s en un request (81% de tokens aceptados) a cambio de reducir la cache a 33.760 tokens.
- Servicio por lotes con concurrencia moderada: con 8 peticiones concurrentes alcanza 565 tok/s totales y TTFT p50 de 0,23 s, adecuado para backends internos de baja/media carga.

## Benchmarks y rendimiento

El autor no publica benchmarks academicos (MMLU, HumanEval, GSM8K); solo perplexity y metricas de sistema. No se han publicado resultados de benchmarks estandar en la informacion disponible.

| Metrica | Valor |
|---|---|
| Perplexity wikitext-2 (esta build) | 8,816 |
| Perplexity wikitext-2 (variante DenseW8) | 8,220 (+7,2% en esta build) |

Rendimiento en una RTX 3090 (23,5 GiB utiles, PCIe 4.0 x16, KV cache FP8):

| Metrica | Valor |
|---|---|
| Pesos en GPU | 19,07 GiB |
| Cache KV | 76.835 tokens |
| Prefill 1k / 4k / 16k | 8.700 / 8.400 / 7.700 tok/s (TTFT 0,12 / 0,49 / 2,12 s) |
| Decode 1 request | 131 tok/s (TTFT p50 0,11 s) |
| Decode 4 requests | 97 tok/s por request, 357 tok/s totales |
| Decode 8 requests | 74 tok/s por request, 565 tok/s totales |
| Decode 16 requests | 64 tok/s por request, 672 tok/s totales |
| Decode 32 requests | 63 tok/s por request, 665 tok/s totales (cola por cache llena) |
| MTP=1, contexto 32k | 192 tok/s, 81% aceptados, cache 33.760 tokens |
| MTP=2, contexto 16k | 206 tok/s, 59% aceptados, cache 16.948 tokens |

## Requisitos de hardware

- VRAM estimada: 19,07 GiB de pesos; tras carga y test, 23,3 GiB en total con cache KV FP8 y grafo CUDA.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para una sola tarjeta; el autor no reporta pruebas en A100/H100.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con 24 GB; requiere ~32 GB de RAM del host para la tabla n-gram PLE en FP8 (mas cache de paginas, ~48 GiB medidos tras el test).
- Opciones de despliegue: imagen `vllm/vllm-openai:qwen4` con `--trust-remote-code`, `--language-model-only`, `--max-model-len 32768`, `--max-num-seqs 32`, `--max-num-batched-tokens 2048`, `--gpu-memory-utilization 1.0`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--reasoning-parser qwen4` y, opcionalmente, `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'`. No se mencionan llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: prefill de 8.700 tok/s a 1k y 7.700 tok/s a 16k; decode de 131 tok/s con un usuario y hasta 672 tok/s agregados con 16 peticiones. MTP=3 no cabe en la tarjeta (faltan 0,8 GiB con 0,58 GiB libres).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity wikitext-2 | VRAM en 3090 | Licencia |
|---|---|---|---|---|---|
| Esta build (DenseW4) | 56,8B totales | 32k configurado | 8,816 | 19,07 GiB pesos, 76.835 tokens KV | apache-2.0 |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8 | no disponible | 32k configurado | 8,220 | no disponible (mas que DenseW4) | apache-2.0 |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM (solo expertos) | no disponible | 32k configurado | no disponible | 6 GiB de expertos en RAM; 3.000 tok/s prefill, 58 tok/s decode en 1 GPU; 6.000/114 en TP2 | apache-2.0 |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B-A3B (nominal) | no disponible | no disponible | no cabe en 24 GB | apache-2.0 |

## Limitaciones y advertencias

- Perdida de calidad medible: +7,2% de perplexity frente a la variante DenseW8; para tareas sensibles a la precision conviene usar DenseW8 o el modelo base.
- La cuantizacion INT4 afecta a capas densas de atencion y Gated DeltaNet, no solo a los expertos; el impacto en tareas de razonamiento largo o codigo no esta medido.
- Requiere ~32 GB de RAM del host para la tabla PLE en FP8 (el asignador de memoria fijada de PyTorch redondea los 128 shards a potencias de dos); en maquinas con menos RAM el despliegue falla.
- Dependencia estricta de la imagen `vllm/vllm-openai:qwen4`: los drafts DFlash2 (por ejemplo `RadixArk/Qwen4-35B-A3B-Dflash2`) son rechazados por esta build de vLLM, que solo soporta la cabeza MTP nativa y proponentes n-gram.
- La especulacion n-gram no aporta ganancia: solo el 5% de tokens aceptados en generacion nueva.
- Con 32 peticiones concurrentes la cache KV se llena y las peticiones esperan en cola (TTFT de 15 s); el limite practico es una tarjeta de 24 GB.
- Idiomas declarados solo en y ru; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos del modelo base: no evaluados en la informacion disponible.
- El autor no verifica las variantes BF16 de la tabla n-gram por falta de 64 GB de RAM libre; solo comprobo estructura, indice, config y tamanos.
- Uso comercial permitido por Apache 2.0, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante DenseW8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8
- Variante solo expertos: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM
- Draft DFlash2 (no soportado por esta build): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
