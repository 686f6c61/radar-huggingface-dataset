# byobChat/Hy4-flash-NVFP4-4.96bpw-GGUF

## Resumen

Hy4-flash NVFP4 4.96 bpw GGUF es una cuantización comunitaria del modelo multimodal Hy4-flash de Tencent, publicada por el usuario byobChat en Hugging Face. El modelo base es un MoE multimodal (image-text-to-text) con 218.938 millones de parámetros totales, y esta variante cuantiza todos los expertos enrutados al formato NVFP4 de NVIDIA, la convención de checkpoints FP4 para las GPUs Blackwell. El objetivo declarado del trabajo es que el modelo completo quepa en una única tarjeta RTX PRO 6000 de 96 GB sin sacrificar calidad de forma apreciable, manteniendo más de 128k tokens de contexto.

El resultado es un checkpoint de 89,8 GiB de pesos en GPU (repositorio de 336 GB, principalmente por la tabla Engram de 62,7 GiB en Q8_0 que reside en RAM del sistema), compatible con la rama principal de llama.cpp tanto para texto como para visión. Según las mediciones de KLD del propio autor frente a los logits exactos del maestro BF16, esta cuantización es aproximadamente el doble de fiel que la cuantización NVFP4 W4A4 publicada por atakans, situándose cerca de la calidad de la cuantización Q4_K_M oficial de Tencent. Es relevante ahora mismo porque permite ejecutar un modelo de más de 200 mil millones de parámetros en hardware de un solo slot, con soporte de imágenes y contexto de hasta 1.048.576 tokens con dos tarjetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados, M-RoPE, capa MTP, tabla Engram) |
| Parametros totales | 218.938.416.717 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (con dos GPUs); 172.032 tokens con `--fit` en una RTX PRO 6000 (solo texto); 46.592 tokens con proyector de visión cargado en una tarjeta |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, W4A8), BF16 (attention, indexer, capa densa 0, proyecciones de routing), Q8_0 (shared experts, embeddings, output head, tabla Engram), F32 (normas y router) |
| Idiomas | no disponibles |
| Licencia | Tencent Hy License 1.0 (basada en Apache 2.0, con términos comerciales adicionales en la sección 10) |
| Formato de pesos | GGUF (4 archivos divididos + mmproj BF16) |

## Arquitectura y entrenamiento

El modelo base, tencent/Hy4-flash, es un transformer de mezcla de expertos (MoE) multimodal con al menos 41 capas MoE, mecanismo de attention con secciones M-RoPE (necesarias en llama.cpp para procesar imágenes), una capa densa inicial, expertos compartidos además de los enrutados, y una tabla Engram (per_layer_token_embd) de 62,7 GiB que se mantiene en RAM del sistema y se lee de forma perezosa (lazy), sin consumir VRAM. Incluye también una capa MTP (multi-token prediction) de Tencent en BF16, que la versión principal de llama.cpp ignora por ahora, y un proyector de visión (mmproj) de unos 1 GiB.

En cuanto a la cuantización, el autor aplicó NVFP4 (E2M1 con escalas de bloque E4M3 por cada 16 elementos y escala F32 por experto) a los pesos gate/up y down de los expertos enrutados. La receta incluye una búsqueda de escalas ponderada por imatrix (usando AtomicChat) seguida de redondeo GPTQ con Hessianos por experto calculados a partir de 98.000 tokens de calibración. Los expertos se ejecutan con activaciones de 8 bits (W4A8, no W4A4), decisión que combinada con GPTQ en gate/up y BF16 en los tensores no-experto produce, según el autor, aproximadamente el doble de mejora que la suma de cada una por separado. La selección de la receta se validó mediante KLD contra los logits exactos del maestro BF16, con conjuntos de validación ciegos de 2K y 8K tokens para confirmar los resultados. No hay información en la ficha sobre el preentrenamiento ni el post-entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional (pipeline image-text-to-text, tag "conversational").
- Comprensión multimodal de imágenes: incluye el proyector de visión BF16 original de Tencent (mmproj), probado con imágenes en llama.cpp.
- Contexto muy largo: hasta 1.048.576 tokens con dos GPUs, 172.032 en una tarjeta solo con texto.
- Compatibilidad con el formato de plantilla Jinja de llama.cpp (`--jinja`), lo que habilita el chat estándar de llama-server.
- Capa MTP de Tencent incluida en una variante del archivo (5,22 bpw), lista para cuando llama.cpp soporte MTP en Hy4-flash, lo que podría acelerar la decodificación.
- No hay información en la ficha sobre tool calling, agentes ni capacidades de razonamiento explícitas.

## Casos de uso

- Chatbot multimodal en una sola GPU: despliegue de un asistente que acepta imágenes y texto en una RTX PRO 6000 de 96 GB, sin necesidad de clústeres, gracias a los 89,8 GiB de pesos en VRAM.
- Análisis de documentos extensos con imágenes: con `--swa-full` y dos tarjetas se alcanza el contexto completo de 1.048.576 tokens, adecuado para procesar informes, contratos o PDFs escaneados de gran volumen.
- Indexación y resumen de corpus largos solo con texto: la opción `--fit` configura automáticamente 172.032 tokens de contexto en una tarjeta, útil para resumir transcripciones o bases de código grandes.
- Experimentación con cuantización FP4 en Blackwell: la receta documentada (imatrix + GPTQ por experto, KLD contra logits BF16) sirve de referencia reproducible para quien desarrolle cuantizaciones propias.
- Servidor local de inferencia con llama.cpp: el checkpoint funciona en la rama principal de llama.cpp sin parches, ideal para integraciones con llama-server y clientes OpenAI-compatibles.
- Preparación para decodificación especulativa: la variante MTP (5,22 bpw) permite adoptar la capa multi-token prediction de Tencent en cuanto llama.cpp la soporte, mejorando el throughput futuro.

## Benchmarks y rendimiento

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta cuantización. La model card sí publica mediciones de KLD (divergencia de Kullback-Leibler) contra los logits exactos del maestro BF16, donde menor es mejor:

| Modelo | Pesos en GPU | KLD opt | KLD 2K | KLD 8K | Top-1 opt / 2K / 8K |
|---|---|---|---|---|---|
| **Esta cuantización (NVFP4, 4,96 bpw)** | 89,8 GiB | 0,2470 | 0,2822 | 0,3716 | 87,8 / 89,7 / 85,0 % |
| atakans/Hy4-flash-NVFP4 (W4A4) | 85,7 GiB | no disponible | 0,5140 | 0,6600 | - / 84,7 / 78,8 % |
| Baseline NVFP4 del autor (imatrix simple) | 84,9 GiB | 0,2647 | 0,2874 | 0,3927 | no disponible |
| Variante any-types hermana (4,96 bpw) | 89,9 GiB | 0,2216 | 0,2507 | 0,3476 | 88,6 / 90,2 / 85,6 % |
| Q4_K_M oficial de Tencent | 90,8 GiB + 7,0 MTP | 0,2354 | 0,2566 | 0,3613 | 88,3 / 89,7 / 85,9 % |
| Q8_0 (referencia) | 155 GiB | no disponible | 0,2027 | 0,2425 | - / 92,2 / 89,1 % |

El conjunto `opt` (131k tokens) se usó para elegir la receta; los conjuntos 2K y 8K son de validación ciega. El error estimado es de ±0,003 (opt) y ±0,010 (2K, 8K). El autor advierte que incluso Q8_0 puntúa alrededor de 0,2 en esta métrica, porque pequeños cambios numéricos alteran las selecciones top-16 del router en las 41 capas MoE, de modo que hay que tratar Q8_0 como el suelo de calidad.

## Requisitos de hardware

- VRAM para inferencia: 89,8 GiB de pesos en GPU (4,96 bpw), más KV cache y activaciones. Una tarjeta de 96 GB (RTX PRO 6000, 95,6 GiB) es suficiente con `--fit`.
- Con el proyector de visión cargado y `--swa-full`, una tarjeta deja 46.592 tokens de contexto; dos tarjetas alcanzan el contexto completo de 1.048.576 tokens (ambas configuraciones probadas con imágenes).
- La tabla Engram (62,7 GiB en Q8_0) no consume VRAM: reside en RAM del sistema o page cache y se lee de forma perezosa, por lo que se recomienda disponer de al menos 64 GB de RAM del sistema.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) como objetivo principal del checkpoint; dos unidades de la misma para contexto completo. No hay datos sobre GPUs Ampere/Hopper, aunque el formato NVFP4 está pensado para Blackwell.
- Despliegue: llama.cpp (rama principal, probado en c1d3746, 2026-12-03) con `llama-server`, `--jinja` y `--mmproj`. No hay menciones a vLLM, TGI ni Ollama.
- Comandos: solo texto, `llama-server -m Hy4-flash-NVFP4-4.96bpw-00001-of-00004.gguf --jinja`; con imágenes, añadir `--mmproj mmproj-Hy4-flash-bf16.gguf --swa-full`.
- Latencia y throughput: no disponibles. La capa MTP incluida podría acelerar la decodificación cuando llama.cpp la soporte.

## Comparativa con modelos similares

| Caracteristica | Esta cuantizacion (NVFP4 4,96 bpw) | Variante any-types hermana (4,96 bpw) | Q4_K_M oficial de Tencent | atakans/Hy4-flash-NVFP4 (W4A4) |
|---|---|---|---|---|
| Parametros base | 218.938 M (total) | 218.938 M (total) | 218.938 M (total) | 218.938 M (total) |
| Pesos en GPU | 89,8 GiB | 89,9 GiB | 90,8 GiB (+7,0 MTP) | 85,7 GiB |
| KLD 2K / 8K | 0,2822 / 0,3716 | 0,2507 / 0,3476 | 0,2566 / 0,3613 | 0,5140 / 0,6600 |
| Formato | GGUF NVFP4 | GGUF tipos mixtos | GGUF Q4_K_M | GGUF NVFP4 W4A4 |
| Licencia | Tencent Hy License 1.0 | Tencent Hy License 1.0 | Tencent Hy License 1.0 | Tencent Hy License 1.0 |
| Disponibilidad | Hugging Face, llama.cpp mainline | Hugging Face, llama.cpp mainline | Hugging Face | Hugging Face |

En calidad pura, la variante any-types hermana del mismo autor supera a esta versión NVFP4 a igual tamaño, y la Q4_K_M oficial de Tencent también puntúa ligeramente mejor; a cambio, esta cuantización usa la convención NVFP4 de NVIDIA, pensada para exprimir el hardware Blackwell. La cuantización W4A4 de atakans es notablemente inferior en fidelidad pese a ocupar menos VRAM.

## Limitaciones y advertencias

- Licencia restrictiva: la Tencent Hy License 1.0 está basada en Apache 2.0 pero incluye términos comerciales adicionales en su sección 10; hay que revisarla antes de cualquier despliegue comercial.
- Sesgos y alucinaciones: no hay información específica en la ficha; como derivado de Hy4-flash, hereda los sesgos y el riesgo de alucinación del modelo base, que no se documentan aquí.
- Requisito de RAM: la tabla Engram de 62,7 GiB debe caber en RAM del sistema; en máquinas con poca memoria el rendimiento puede degradarse por paging.
- Imágenes requieren `--swa-full`: sin ese flag, llama.cpp falla con imágenes de más de unos 1.000 tokens ("Context size has been exceeded"). Con el proyector de visión cargado, el contexto en una sola tarjeta cae a 46.592 tokens.
- Penalización de M-RoPE en texto: al llevar las secciones M-RoPE en el archivo, llama.cpp procesa también el texto por su ruta M-RoPE, lo que cuesta unos 0,015 de KLD a 8K en la variante hermana (efecto no medido en esta variante).
- La capa MTP de la variante de 5,22 bpw se ignora en la rama principal de llama.cpp: ese archivo se ejecuta igual que el de 4,96 bpw hasta que haya soporte.
- Medición de calidad sensible: pequeños cambios numéricos alteran las decisiones del router en las 41 capas MoE, por lo que las diferencias entre cuantizaciones deben interpretarse con cautela (Q8_0 es el suelo de la métrica KLD).
- Requiere GPUs Blackwell para aprovechar NVFP4; el rendimiento en arquitecturas anteriores no está documentado.
- Datos del modelo base (parametros activos, idiomas, tokens de entrenamiento, RLHF/DPO): no disponibles en la información proporcionada.

## Enlaces

- Ficha del modelo cuantizado: https://huggingface.co/byobChat/Hy4-flash-NVFP4-4.96bpw-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Variante hermana any-types: https://huggingface.co/byobChat/Hy4-flash-4.96bpw-GGUF
- Dataset de logits de referencia BF16: https://huggingface.co/datasets/Grawnch/Hy4-Flash-BF16-Reference-Logits
- Cuantización W4A4 alternativa: https://huggingface.co/atakans/Hy4-flash-NVFP4
- Licencia: https://huggingface.co/byobChat/Hy4-flash-NVFP4-4.96bpw-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
