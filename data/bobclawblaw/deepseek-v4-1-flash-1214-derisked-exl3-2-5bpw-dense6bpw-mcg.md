# BobClawblaw/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-dense6bpw-mcg es una cuantización EXL3 de precisión mixta publicada por BobClawblaw sobre el checkpoint `Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8`, a su vez derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El objetivo es reducir el peso del modelo de 475,3 GiB a 175,4 GiB manteniendo una degradación de perplejidad del +2,064 % frente al FP8 nativo, para poder ejecutar un modelo de arquitectura MoE con ventana de contexto de 1.048.576 tokens en Apple Silicon de 256/512 GB y en dos NVIDIA DGX Spark en paralelo.

La cuantización emplea un esquema escalonado: 2,5 bpw EXL3 con codebook `mcg_5` y `halves=5` para los 384 expertos enrutados (top-6), 6,0 bpw EXL3 (`mcg_12`) para las proyecciones densas y 8,0 bpw EXL3 (`mcg_16`) para el LM head, dejando sin modificar embeddings, normas, routers, torre de visión y cabezas especulativas DSpark. El modelo se distribuye con licencia MIT y está orientado a despliegue mediante TensorFold (`dsv41_metal` en Metal 4 NAX y `dsv41-serve` en CUDA SM12.1).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutamiento top-6 sobre 384 expertos, más proyecciones densas y cabezas especulativas DSpark (MTP) |
| Parámetros totales | no disponible (el recuento del Hub no está verificado y no se debe inferir tamaño a partir de él) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | EXL3 de precisión mixta: 2,5 bpw (`mcg_5`, `halves=5`) en expertos, 6,0 bpw (`mcg_12`) en densas, 8,0 bpw (`mcg_16`) en LM head; FP8/FP4 nativos sin modificar en vision tower y DSpark |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), repo de 188,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 384 expertos enrutados y activación top-6, proyecciones densas (`attn.*`, `shared_experts.*`, `engram.wkv`) y un bloque de visión con 263 tensores consolidados en el shard 1. Incluye tablas externas Engram en `L1` y `L14` (shards `model-00047`/`model-00048`, ~188 GiB) que se mantienen empaquetadas en SSD sin ocupar RAM cableada, y cabezas especulativas DSpark (`mtp.0..2`) para decodificación especulativa.

La cuantización se generó con Hessians completos en cascada calculados sobre el checkpoint `DERISKED-FP8` con 256 muestras mixtas de prosa, código, matemáticas y razonamiento. El checkpoint DERISKED del que parte aplica una modificación de pesos de dominio pura con `α = 4.0`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking on/off (etiquetas think), con 10/10 en el Logic Gate en ambos modos.
- Generación de código: 95,19 % de Top-1 en el split de código del eval de logits en FP64.
- Matemáticas: 50/50 en GSM8K.
- Conocimiento general: 48-49/57 en MMLU.
- Visión: 6/6 en pruebas con PNG, JPEG y WebP en M5 Ultra.
- Salida estructurada: 18/18 en gramáticas estructuradas en 2x DGX Spark.
- Decodificación especulativa DSpark con paridad bit-exacta 4/4 en ambas plataformas.
- Contexto largo de hasta 1M tokens con KV MLA replicada en configuración TP=2.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1M de contexto se pueden cargar árboles de código extensos y hacer preguntas transversales sin trocear, aprovechando el 95,19 % de Top-1 en código.
- Asistente de código local en Mac Studio: en un M5 Ultra de 512 GB caben 167,3 GiB de pesos más 31,2 GiB de KV para chunks de 8K, lo que permite un asistente privado sin salida a la nube.
- Razonamiento matemático por lotes: el 50/50 en GSM8K y el modo thinking on lo hacen adecuado para pipelines de resolución de problemas con verificación posterior.
- Procesamiento de documentos con visión: la torre de visión intacta y el soporte PNG/JPEG/WebP permiten extraer información de capturas y páginas escaneadas en el mismo modelo que razona sobre el texto.
- Generación con salida estructurada: el 18/18 en gramáticas estructuradas en DGX Spark lo habilita para rellenar JSON o esquemas en integraciones de API.
- Despliegue en clúster pequeño: con 86,7 GiB por rango en 2x DGX Spark y ~18 GiB de margen por rango, es viable servir el modelo en dos nodos con RDMA de 200 GbE.
- Evaluación de cuantizaciones: el repo incluye telemetría y recetas reproducibles, útil para comparar bitrates 2,5/3,0/3,5/4,0 bpw en el mismo hardware.

## Benchmarks y rendimiento

Eval de logits en FP64 sobre 65.472 tokens y vocabulario completo de 129.280 tokens, frente al FP8 DERISKED nativo:

| Split | PPL nativo | PPL 2,5 bpw | ΔPPL | KL FP64 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 7,186 | 7,335 | +2,064 % | 0,0667 | 90,02 % | 99,45 % |
| Code | 2,230 | 2,252 | +0,983 % | 0,0453 | 95,19 % | 99,66 % |
| Technical | 12,527 | 12,727 | +1,601 % | 0,0660 | 88,67 % | 99,50 % |
| Wiki | 7,101 | 7,294 | +2,712 % | 0,0798 | 88,65 % | 99,33 % |
| C4 | 13,447 | 13,847 | +2,972 % | 0,0756 | 87,57 % | 99,31 % |

Pruebas de cualificación en M5 Ultra 512 GB (Wave 5+ `ec9cca41e`, contexto 1M):

| Prueba | Resultado |
|---|---|
| Logic Gate (thinking off) | 10/10, 66,6 tok/s, 0 cortes |
| Logic Gate (thinking on) | 10/10, 52,3 tok/s, 0 cortes |
| GSM8K | 50/50 |
| MMLU | 48-49/57 |
| Visión (PNG/JPEG/WebP) | 6/6 |
| Gramática estructurada (2x DGX Spark) | 18/18 |
| Paridad DSpark bit-exacta | 4/4 en ambas plataformas |

## Requisitos de hardware

- Apple Silicon: 256 GB o 512 GB (M3 Ultra / M5 Ultra). En M5 Ultra 512 GB, residencia cableada de 167,3 GiB de pesos + 5,4 GiB NAX + 31,2 GiB KV para chunks de 8K + 8,1 GiB DSpark.
- 2x NVIDIA DGX Spark (GB10 SM12.1, 128 GB por nodo): 86,7 GiB de pesos por rango, 1,75 GiB de KV MLA FP8 replicada, ~18 GiB de margen por rango, TP=2 sobre RoCE RDMA de 200 GbE.
- No cabe en GPU de consumo estándar (RTX 4090, 24 GB) ni en A100/H100 individuales de 80 GB: el checkpoint completo ocupa 175,4 GiB.
- Despliegue: TensorFold `dsv41_metal` (Metal 4 NAX) en Apple Silicon y TensorFold `dsv41-serve` (CUDA SM12.1) en DGX Spark. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Throughput medido en M5 Ultra: 66,6 tok/s con thinking off y 52,3 tok/s con thinking on.
- Las tablas Engram externas (~188 GiB) residen en SSD y no consumen RAM cableada.

## Comparativa con modelos similares

| Modelo | Bitrate | Tamaño | Contexto | ΔPPL vs FP8 | Licencia |
|---|---|---|---|---|---|
| Este modelo (2,5 bpw mcg) | 2,5 bpw expertos / 6 bpw densas | 175,4 GiB | 1M | +2,064 % | MIT |
| DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg | 3,0 bpw | no disponible | 1M | no disponible | MIT |
| DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg | 3,5 bpw | no disponible | 1M | no disponible | MIT |
| DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-dense6bpw-mcg | 4,0 bpw | no disponible | 1M | no disponible | MIT |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | FP8/FP4 nativo | 475,3 GiB | 1M | referencia | no disponible |

Los hermanos de bitrate superior están publicados por el mismo autor, pero no se dispone de sus métricas de perplejidad en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: +2,972 % de perplejidad en C4 y +2,712 % en Wiki, los splits más afectados.
- El recuento de parámetros del Hub no está verificado; no se debe usar para estimar VRAM.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos.
- El despliegue depende de TensorFold, un runtime específico; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Requiere hardware poco común (Apple Silicon de 256/512 GB o 2x DGX Spark); no es ejecutable en GPU de consumo.
- Las tablas Engram externas (~188 GiB) deben estar disponibles en SSD, por lo que el almacenamiento total necesario supera ampliamente el tamaño del repo.
- El riesgo de alucinación no está cuantificado en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo base y el checkpoint FP8 intermedio no tienen licencia documentada en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-dense6bpw-mcg
- Modelo base FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta turnkey: https://recipes.c21r.com/recipe/deepseek-v41-flash-1214-exl3-m5-ultra/
- Telemetría M5 Ultra: https://recipes.c21r.com/target/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/20261215-155544-quick/
- Telemetría 2x DGX Spark: https://recipes.c21r.com/target/dsv41-1214-derisked-exl3-2p5bpw-mcg-2xspark/20261222-142122-quick/
- Logic Gate M5 Ultra: https://recipes.c21r.com/logic/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/
- Logic Gate 2x DGX Spark: https://recipes.c21r.com/logic/dsv41-1214-derisked-exl3-2p5bpw-mcg-2xspark/
- Repo GitHub de la receta: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- Commit TensorFold: https://github.com/BobClawblaw/TensorFold/commit/ec9cca41e
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
- Hermanos de bitrate: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-dense6bpw-mcg, https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg, https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg, https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg
