# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus es una versión cuantizada de la cuantización mixta a 3,125 bits por peso (bpw) del modelo MoE DeepSeek-V4.1-Flash-1214, publicada por el usuario hstolte. Se trata de un checkpoint de 549B de parámetros totales empaquetado en formato propietario HTR-W1.1 (`K3Plus`) con safetensors de precisión asimétrica `K3.00`/`K4.00`, orientado a ejecutarse en un único nodo AMD Strix Halo con 128 GB de memoria unificada y streaming de expertos desde NVMe.

El problema que resuelve es la imposibilidad de cargar un MoE de ese tamaño en memoria unificada convencional: el runtime propietario HTR-Loom-Serve-DeepSeek mantiene el tronco denso, los expertos compartidos, el `lm_head`, el borrador especulativo DSpark-5 y la caché KV en una arena UMA, mientras que el tráfico frío de expertos enrutados se sirve desde 1 o 2 SSD Gen4 mediante `io_uring` y `O_DIRECT`. Con ello se logra una fidelidad declarada del 96,47 % (QuantMark), una perplejidad de 3,668 frente a 3,664 del profesor FP8/FP4 y un throughput estimado de 24,0 tok/s en decodificación y 1.296 tok/s en prefill.

Es relevante ahora porque demuestra que un MoE de 549B con 196,6B en Engram puede servirse en hardware de consumo profesional (Radeon 8060S / gfx1151) sin multi-GPU, sacrificando soporte de ecosistema: no es compatible con llama.cpp, vLLM ni Transformers. La licencia declarada es MIT, lo que facilita la experimentación, pero la dependencia de un runtime propio en C++20 condiciona cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con 384 expertos enrutados, top-6 + 1 compartido); 40 capas; módulos Engram de 196,6B |
| Parametros totales | 549B |
| Parametros activos | no disponible (top-6 de 384 enrutados + 1 compartido; el número exacto de activos no se indica) |
| Longitud de contexto | no disponible (el prefill se evalúa a 4K, 8K y 16K; no se declara la ventana máxima oficial) |
| Tipos de cuantizacion | HTR-W1.1 `K3Plus` a 3,125 bpw: `K3.00` (`k4=12`) uniforme en `w13` (gate+up); `K4.00` (`k4=16`) asimétrico en `w2` (down-projection) de las 15 capas Fisher-hot; `K3.00` en las 25 restantes |
| Idiomas soportados | en, zh, multilingual (según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados HTR-W1.1 (`K3Plus`), no GGUF; no cargables por llama.cpp, vLLM ni Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un MoE con 549B de parámetros totales, 384 expertos enrutados con top-6 más un experto compartido, 40 capas y módulos Engram que suman 196,6B de parámetros. El checkpoint no se entrena: es una cuantización mixta con precisión guiada por la información de Fisher. Cada experto enrutado usa `K3.00` (`k4=12`) en las proyecciones `w13` (gate y up); la proyección `w2` (down) se eleva a `K4.00` (`k4=16`) en las 15 capas de mayor relevancia Fisher (L00, L01, L23, L27 y L29–L39, con 14,0625 MiB por experto en el Pool B) y se mantiene en `K3.00` (`k4=12`) en las 25 restantes (12,65625 MiB por experto en el Pool A). El tamaño total del repo es de 376,6 GB y el payload de pesos incluyendo DSpark-5 es de 208,1 GiB.

No se proporcionan datos sobre el conjunto de entrenamiento del modelo base, el número de tokens consumidos, composición del dataset ni si hubo RLHF/DPO. La innovación destacable de esta ficha está en el plano de la ejecución: núcleos GPU `k3p` sin ramificación para gfx1151 (sin derrames a memoria privada ni operaciones de división vectorial, con concordancias FP64 de coseno 0,999999–1,000000 y 194–227 GB/s de ancho de banda en DRAM fría), prefetch anticipado del `router_topk`, prefill Layer-First Super-Block, restauración de caché tras el prefill y decodificación especulativa DSpark-5 con `--spec-shed`. El modo de visión se ejecuta de forma nativa.

## Capacidades

- Generación de texto y conversación multiturno, con pipeline declarado `image-text-to-text` (visión nativa).
- Razonamiento, matemáticas y generación de código, con puntuaciones de fidelidad propias elevadas: 0,0106 KL y 97,24 % Top-1 en Razonamiento; 0,0235 KL y 97,33 % Top-1 en Código.
- Tool calling nativo en formato `|DSML|`.
- Decodificación especulativa DSpark-5 con borrador asociado y opción de descarte (`--spec-shed`).
- Soporte multilingüe, con inglés, chino y otros idiomas declarados como `multilingual`.
- Servicio vía HTTP/SSE compatible con las APIs de OpenAI y Anthropic.
- Módulos Engram (196,6B) para memoria asociativa de contexto largo, respaldados por NVMe.

## Casos de uso

- Servicio local de razonamiento en un único nodo Strix Halo: el modelo puede atender consultas con contexto largo (prefill validado hasta 16K) sin multi-GPU, aprovechando la caché UMA de ~95–105 GiB para los expertos calientes.
- Asistentes de programación con tool calling: el DSL `|DSML|` y la alta fidelidad en el dominio Código (0,0235 KL) permiten integrar el modelo en agentes que editan ficheros, ejecutan comandos o llaman a APIs de CI/CD, servidos por HTTP compatible con OpenAI y Anthropic.
- Atención al cliente y chat conversacional multilingüe en inglés y chino: los endpoints HTTP/SSE permiten conectarlo a frontends existentes sin adaptadores propietarios.
- Análisis de imágenes y documentos con salida textual: el pipeline `image-text-to-text` y la visión nativa del runtime permiten describir capturas, diagramas o documentos escaneados combinados con texto.
- Evaluación de cuantizaciones en investigación: los repositorios QuantMark y KLD4 ofrecen scripts de reproducción y 46 modelos comparados, útiles para validar metodologías de compresión a ultra-bajo bitwidth sobre MoE de 549B.
- Prototipado con memoria persistente de contexto: los módulos Engram servidos desde NVMe permiten experimentar con recuperación asociativa a gran escala sin un clúster de memoria.
- Laboratorio de inferencia especulativa y streaming SSD: el runtime permite medir impacto de `io_uring`/`O_DIRECT`, prefetch de expertos y especulación DSpark-5 en hardware RDNA 4.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia del profesor |
|---|---|---|
| QuantMark Fidelity (46 modelos) | 96,47 % | no disponible |
| QuantMark Top-1 exacto (fp64) | 92,05 % | no disponible |
| KL token-weighted exacto (fp64) | 0,0390 | no disponible |
| KL macro en 10 dominios | 0,0360 | no disponible |
| KLD4 perplejidad (6 dominios, sin solapamiento) | 3,668 | 3,664 (FP8/FP4 oficial) |
| KLD4 Top-1 | 92,68 % | no disponible |
| KLD4 Top-5 | 99,30 % | no disponible |
| KL en Razonamiento | 0,0106 (Top-1 97,24 %) | no disponible |
| KL en Código | 0,0235 (Top-1 97,33 %) | no disponible |
| Candado de prefill (Layer-First Super-Block) | 604 tok/s @ 8K; 424 tok/s @ 4K; 1.296 tok/s @ 16K | no disponible |
| Decodificación | 24,0 tok/s (unseen C++20); 18,3 tok/s (Python); 20,8 tok/s (límite T=1 en caliente) | no disponible |
| Ancho de banda MoE en caliente | 194–227 GB/s en LPDDR5X-8000; 16,6 ms los 40 capas MoE | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- GPU: AMD Strix Halo con Radeon 8060S (arquitectura RDNA 4 / gfx1151) y 128 GB de memoria unificada. Para este checkpoint, el runtime está especializado explícitamente en gfx1151.
- Memoria: arena UMA de ~95–105 GiB con ~7.400–8.200 expertos calientes como caché persistente (2Q/ARC); el resto del tráfico de expertos enrutados se sirve por streaming desde NVMe.
- Almacenamiento: 1 o 2 SSD NVMe Gen4 obligatorios para el streaming de expertos, con `io_uring` y `O_DIRECT`.
- VRAM en GPU de consumo: no cabe en A100, H100 ni RTX 4090 en una sola tarjeta, tanto por tamaño (208,1 GiB de pesos) como por dependencia de kernels gfx1151.
- Despliegue: exclusivamente `HawgAuto/HTR-Loom-Serve-DeepSeek` (C++20 sin Docker, sin PyTorch ni Python en el camino de servicio). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput conocidos: 24,0 tok/s de decodificación y 1.296 tok/s de prefill a 16K, según los datos del autor.

## Comparativa con modelos similares

No se dispone de fichas de modelos comparables de la misma categoría (MoE de ~549B cuantizado a ~3 bpw) en la información proporcionada. Los repositorios del autor incluyen una comparativa QuantMark de 46 modelos, pero no se detallan aquí sus nombres y métricas; por tanto, la tabla se deja cualitativa con los datos disponibles.

| Criterio | Este modelo | Modelo base DeepSeek-V4.1-Flash-1214 | Alternativas cuantizadas |
|---|---|---|---|
| Parametros | 549B MoE | 549B MoE | no disponible |
| Formato | HTR-W1.1 `K3Plus` (~3,125 bpw) | FP8/FP4 oficial | GGUF, MLX, etc. (no compatibles) |
| Contexto declarado | no disponible | no disponible | no disponible |
| Fidelidad frente al profesor | 96,47 % (QuantMark), PPL 3,668 vs 3,664 | referencia | no disponible |
| Licencia | MIT | según autor original | — |
| Compatibilidad de runtime | solo HTR-Loom-Serve-DeepSeek (gfx1151) | ecosistema estándar | variable |

## Limitaciones y advertencias

- El checkpoint no se carga con llama.cpp, vLLM ni Transformers: el uso industrial exige el runtime propietario HTR-Loom-Serve-DeepSeek.
- Rendimiento fuertemente dependiente de hardware poco común (AMD Strix Halo / Radeon 8060S, gfx1151) y de NVMe Gen4; el throughput no es reproducible en GPUs NVIDIA.
- El streaming desde SSD introduce dependencia de latencia de almacenamiento; las cifras de decodificación (24,0 tok/s) corresponden a una caché UMA del 50 % de expertos calientes.
- Riesgo de alucinación no evaluado en la información proporcionada; no hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) que permitan estimar calidad fuera de los conjuntos QuantMark/KLD4.
- El modelo base no documenta sesgos, datos de entrenamiento ni restricciones de uso más allá de la licencia MIT del checkpoint; debe verificarse la licencia del modelo original antes de uso comercial.
- Soporte multiidioma limitado explícitamente a en, zh y `multilingual`; no se detalla la cobertura de español.
- La cuantización a 3,125 bpw introduce pérdida medible aunque pequeña (PPL 3,668 vs 3,664; 92,05 % Top-1), no recomendada para evaluación académica que requiera referencia de precisión completa.
- Las cifras de latencia y throughput son autoinformadas por el autor y no están contrastadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime de servicio: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Benchmarks de cuantización: https://github.com/HawgAuto/DeepSeek-1214-HTR-Quant-Comparisons
- Framework QuantMark: https://github.com/kindlingai/quantmark
