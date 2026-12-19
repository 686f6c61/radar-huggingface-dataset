# LuminaryAnalytics/DeepSeek-V4.1-Flash-1214-E8G2

## Resumen

DeepSeek-V4.1-Flash-1214-E8G2 es una cuantizacion agresiva a 2 bits del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por LuminaryAnalytics. El modelo original es un Mixture-of-Experts (MoE) de 552B parametros con 40 capas y capacidad de vision y texto, y esta variante lo comprime a 141,8 GB (140,8 GB de texto y 0,97 GB de torre de vision en BF16) mediante una tecnica propia denominada E8G2, que empaqueta cada 8 pesos en un entero de 16 bits con un codebook universal de 4 KB.

La relevancia de esta ficha radica en que demuestra que un MoE de 552B puede ejecutarse en hardware de consumo (Apple Silicon, en concreto un M3 Ultra) con solo 15 GB de RAM, leyendo pesos directamente desde SSD NVMe sin cachear a traves de un mecanismo de zero-copy hacia Metal. Incluye ademas un drafter de decodificacion especulativa (DSpark) comprimido con el mismo esquema y un sistema de enrutado consciente de cache (GeoTier-CacheDrop) que reduce el trafico de NVMe 4x.

El modelo esta orientado a inferencia local en Mac con la libreria MLX, y su licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto), 40 capas, con drafter DSpark de 3 capas |
| Parametros totales | 552B (543,6B en 15.360 expertos enrutados + 8,4B en backbone) |
| Parametros activos | No disponible (top-k de enrutado: k=6 en modo lossless, top-2/top-3 en CacheDrop) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | E8G2 2-bit (2.000 bpw), Q4 g=64 para backbone, BF16 para torre de vision, MXFP4 para drafter nativo |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repo | 163,2 GB |
| Torre de vision | ViT de 32 capas, 1024 dim, BF16 (0,97 GB) |
| Drafter especulativo | DSpark 3 capas, MXFP4 nativo (7,95 GB) o E8G2+Q4 (3,86 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 40 capas con 15.360 expertos enrutados que suman 543,6B parametros, mas un backbone de 8,4B parametros. La torre de vision es un ViT de 32 capas y 1024 dimensiones con un aligner 3x3, mantenido en BF16 completo para evitar perdida de calidad en tareas visuales. El modelo incluye un drafter especulativo DSpark de 3 capas que acelera la decodificacion.

La innovacion principal de esta variante es la compresion E8G2: cada matriz de pesos de experto se rota mediante una DCT-II firmada por bloques de 256 (con una cache L1 de 256 KB), y despues cada 8 pesos se empaquetan en un entero de 16 bits (8 bits de signo y 8 bits de indice en un codebook FP16 Lloyd-Max universal de 4 KB). No hay codebooks por experto ni codificacion entropica de longitud variable. El backbone se ofrece en dos variantes: FP8/BF16 nativo (9,73 GB) o Q4 con grupo de 64 (4,77 GB). El sistema GeoTier-CacheDrop bloquea los expertos primarios top-2 o top-3 por token, mantiene en cache GPU los expertos top-6 ya residentes y omite los fallos de cola fria, reduciendo el trafico NVMe 4x sin sustituir expertos erroneos. La capa de acceso a disco usa `pread()` en C++17 con `F_NOCACHE=True` y escritura directa a tensores Metal unificados, eliminando copias redundantes de RAM a GPU.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO, ya que esta ficha describe una cuantizacion y no el entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking opcional (etiquetas think).
- Resolucion de problemas matematicos (GSM8K) y generacion de codigo (HumanEval).
- Capacidades multimodales: OCR, matematicas sobre imagenes, conteo de objetos y comparacion de multiples imagenes.
- Soporte de tool calling y function calling (heredado del modelo base, no verificado en la model card).
- Decodificacion especulativa mediante el drafter DSpark, con hasta 3,45 tokens por paso (3,98 en codigo).
- Ejecucion local en Apple Silicon con MLX, incluyendo inferencia desde SSD NVMe sin cachear.
- Enrutado consciente de cache (GeoTier-CacheDrop) para reducir el trafico de disco en entornos con RAM limitada.

## Casos de uso

- Inferencia local de un MoE de 552B en un Mac con 15 GB de RAM: el modelo puede ejecutarse leyendo pesos desde SSD NVMe sin cachear gracias a la compresion E8G2 y al acceso zero-copy a Metal, lo que permite probar modelos de gran escala en hardware de consumo.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden reproducir los benchmarks de GSM8K (96% en modo lossless) y HumanEval (90% Pass@1) para validar la perdida de precision de la cuantizacion a 2 bits.
- Procesamiento de documentos con OCR y matematicas sobre imagenes: la torre de vision en BF16 completo permite extraer texto de imagenes y resolver operaciones aritmeticas sobre contenido visual, como se demuestra con `(17 × 6) + 23 = 125`.
- Comparacion de imagenes multiples: el modelo puede analizar y contrastar varias imagenes en una misma conversacion, util para tareas de control de calidad visual o catalogacion.
- Generacion de codigo en pipelines locales: con 90% Pass@1 en HumanEval y decodificacion especulativa que alcanza 3,98 tokens por paso en codigo, es adecuado para asistencia de programacion en entornos sin conexion.
- Investigacion sobre decodificacion especulativa: el drafter DSpark comprimido a 3,86 GB permite estudiar el impacto de la compresion en la tasa de aceptacion de tokens draft.
- Prototipado de agentes multimodales en Mac: la combinacion de vision, texto y tool calling (heredado) permite construir agentes locales que procesan imagenes y ejecutan acciones.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre slices contiguos de los conjuntos de test de Hugging Face, con `F_NOCACHE=True` y `thinking=False`, en 26,9 GB de RAM:

| Benchmark | Lossless k=6 | GeoTier-CacheDrop (a=3) | DeepSeek-V4.1-Flash oficial |
|---|---|---|---|
| GSM8K (test[0:25], 0-shot) | 24/25 (96,0%) | 22/25 (88,0%) | 93,0% (8-shot) |
| HumanEval (test[0:20], Pass@1) | 18/20 (90,0%) | 18/20 (90,0%) | 79,4% (full 164) |
| Vision + texto (OCR, matematicas, multi-imagen) | 3/3 PASS | 3/3 PASS | Multimodal VL |

Rendimiento de generacion en Apple M3 Ultra:

| Regimen | Backbone + Drafter | RAM activa GPU | RAM total | Tokens/paso | Decode medio | Decode pico |
|---|---|---|---|---|---|---|
| Full-RAM E8G2 (k=6) | FP8/BF16 | 145,6 GB | 145,6 GB | 1,00 | 17,51 tok/s | 17,76 tok/s |
| Full-RAM E8G2 + DSpark | FP8 + MXFP4 | 153,6 GB | 153,6 GB | 3,45 (3,98 codigo) | 23,13 tok/s | 26,68 tok/s |
| SSD baseline v2 (F_NOCACHE) | FP8 (pread Python) | 9,73 GB | 15,4 GB | 1,00 | 3,06 tok/s | 3,07 tok/s |
| SSD + DSpark v3 (zero-copy) | FP8 + MXFP4 | 9,73 GB | 15,04 GB | 1,00 | 11,96–14,12 tok/s | 17,38 tok/s medio / 21,50 pico |

## Requisitos de hardware

- VRAM/RAM estimada: 15,0 GB en modo SSD con CacheDrop; 26,9 GB para benchmarks completos; 145,6 GB en modo full-RAM sin drafter; 153,6 GB en full-RAM con DSpark.
- GPU recomendadas: Apple M3 Ultra (unica plataforma verificada en la model card). No hay datos para NVIDIA A100, H100 o RTX 4090, ya que la libreria es MLX (Apple Silicon).
- Cabe en consumer GPU: si, en Apple Silicon con 16 GB o mas de RAM unificada en modo SSD; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: MLX (libreria nativa del repo), con scripts propios `torus_compress/geotier_nvme.cpp` y `torus_compress/eval_ds41_benchmarks.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,96–14,12 tok/s en 15 GB de RAM; 15,23–19,05 tok/s en 26,9 GB; hasta 21,16 tok/s pico en 30,8 GB; 23,13 tok/s medio en full-RAM con DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 552B MoE | No disponible | GSM8K 93,0% (8-shot), HumanEval 79,4% | No disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-E8G2 (esta ficha) | 552B MoE, 2-bit | No disponible | GSM8K 96,0% (0-shot, k=6), HumanEval 90,0% | MIT | Hugging Face |
| Alternativas de 2 bits comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos de la misma categoria (MoE de ~500B cuantizados a 2 bits para ejecucion local) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce perdida de precision: el modo CacheDrop reduce GSM8K de 96,0% a 88,0%, aunque HumanEval se mantiene en 90,0%.
- Las tablas de n-gramas Engram (197 GB, capas 1 y 14) se omiten en esta variante, lo que puede afectar capacidades dependientes de memoria de n-gramas.
- El rendimiento depende criticamente de la velocidad del SSD NVMe: en modo SSD sin cache, el throughput cae a 3,06 tok/s en el baseline v2, y solo la optimizacion zero-copy recupera 11,96–14,12 tok/s.
- La libreria MLX limita el despliegue a Apple Silicon; no hay soporte verificado para CUDA ni GPUs NVIDIA.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que impide evaluar su adecuacion para produccion multilingue o de contexto largo.
- El modelo base no incluye datos de entrenamiento ni de alineacion (RLHF/DPO) en la informacion disponible, por lo que no se puede evaluar el riesgo de alucinacion mas alla de los benchmarks publicados.
- Los benchmarks se evaluaron sobre slices pequenos (25 y 20 ejemplos), no sobre los conjuntos completos, lo que limita la significancia estadistica de los resultados.
- La licencia MIT permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/DeepSeek-V4.1-Flash-1214-E8G2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper (Zenodo DOI): https://doi.org/10.5281/zenodo.25259531
