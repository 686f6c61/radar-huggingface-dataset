# LogicalKeizaiMan/Logi-CoFr-E8

## Resumen

Logi-CoFr-E8 es una versión cuantizada de ultra-bajo bit del modelo Mixture-of-Experts Qwen/Qwen4-35B-A3B, publicada por el usuario LogicalKeizaiMan. Combina rotación de Hadamard, cuantización vectorial en retícula E8 de 8 dimensiones (o trellis de Viterbi de 16 estados en el plan de mayor precisión) y un adaptador de fracción continua residual de profundidad 4 (CoFr) aplicado a las 40 capas MoE del modelo original. El objetivo es reducir el peso de los expertos enrutados a entre 1,94 y 2,92 bits por peso (bpw) manteniendo la precisión del modelo base.

La release incluye además un motor de inferencia CUDA C++ fusionado (`cofr_v8_engine_r40.py`) con grafos CUDA, decodificación especulativa MTP nativa (K=2), atención dispersa QSA y prefill por chunks de 512 tokens. Según las mediciones del autor, alcanza 107-119 tok/s en A100-SXM4-80GB y 26-40 tok/s en L4 en decodificación T=1, y hasta 162-200 tok/s con MTP en A100. El modelo base tiene 35B parámetros totales con 3B activos y arquitectura MoE, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B, con cuantización Hadamard + E8 lattice / trellis + adaptador CoFr-4 |
| Parametros totales | 35B (modelo base); 32,21B en expertos MoE enrutados |
| Parametros activos | 3B (según el nombre del modelo base A3B) |
| Longitud de contexto | No disponible explícitamente; se verifican prompts de 3.477 tokens con QSA |
| Tipos de cuantizacion | Trellis 16 estados (2,92 bpw), E8 VQ m=512 (2,17 bpw), E8 VQ m=448 (1,94 bpw efectivo), núcleo INT8 W8A16, tabla N-gram PLE INT4 |
| Idiomas soportados | Inglés, japonés, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (packs por plan más núcleo INT8 y tabla N-gram INT4) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del Qwen4-35B-A3B original (revisión fijada `c93e56b88723044caa5fb44d752795e41f7a0cc8`). No se ha reentrenado: los pesos del núcleo protegido INT8 se extraen directamente de los pesos sin modificar de Qwen4-35B-A3B. La compresión se aplica a los expertos MoE enrutados mediante rotación de Hadamard seguida de cuantización vectorial: trellis de Viterbi de 16 estados para el plan Flagship (2,92 bpw) o retícula E8 de 8 dimensiones con `m=512` o `m=448` para los planes Balanced y Compact. Sobre las 40 capas MoE se aplica un adaptador residual de fracción continua de profundidad 4 (CoFr-4) que corrige el error de cuantización.

La release separa tres componentes: un pack de expertos MoE cuantizado (en VRAM), un núcleo protegido INT8 compartido (3,01 GiB en disco, ~2,26 GiB en buffers W8A16 más 0,75 GiB en normas y routers BF16) y una tabla N-gram PLE INT4 de 9,84 GiB con 160M filas que reside en RAM de CPU por defecto y se carga con `lazy_alloc` sin copia. Opcionalmente se añade un drafter MTP de 0,80 GiB para decodificación especulativa K=2.

## Capacidades

- Generación de texto en inglés, japonés y chino.
- Razonamiento matemático (evaluado en GSM8K) y generación de código (evaluado en HumanEval).
- Modo de razonamiento explícito con etiquetas think, activable o desactivable (`enable_thinking`).
- Decodificación especulativa nativa mediante MTP con K=2 y rollback de estado en grafos CUDA.
- Atención dispersa QSA para contextos superiores a 2.048 tokens, con doble grafo denso/disperso para evitar el coste de `topk` en prompts cortos.
- Prefill por chunks de 512 tokens.
- Recuperación de información en contexto largo verificada con Needle-in-a-Haystack sobre 3.477 tokens.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en GPU de gama profesional: el plan Compact (1,94 bpw efectivo) ocupa 10,27 GiB de VRAM estática y 13,90 GiB de pico con MTP y QSA de 3,5k tokens en A100, lo que permite desplegar un MoE de 35B en una L4 de 22,5 GiB.
- Servicio de generación de código en producción: el motor CUDA-Graph con MTP alcanza 162-200 tok/s en A100 con HumanEval Pass@1 del 94-98% en la muestra de 50 problemas, adecuado para autocompletado interactivo.
- Resolución de problemas matemáticos: GSM8K con 96-100% de acierto en la muestra de 50 preguntas en modo sin razonamiento explícito, útil para pipelines de verificación numérica.
- Procesamiento de documentos largos: QSA con prefill por chunks permite prompts de más de 3.400 tokens con recuperación exacta de la aguja, aplicable a resumen y extracción sobre contratos o informes.
- Despliegue con presupuesto de VRAM ajustado: la tabla N-gram INT4 en RAM de CPU (9,84 GiB) libera VRAM a costa de 16 GB de RAM de sistema, útil en nodos con GPU limitada y memoria host abundante.
- Experimentación en cuantización extrema: los tres planes (2,92, 2,17 y 1,94 bpw) permiten comparar precisión frente a compresión en un mismo modelo base con pesos públicos en safetensors.
- Evaluación de motores de inferencia alternativos: el script `cofr_v8_engine_r40.py` sirve como referencia para implementar grafos CUDA con rollback de estado en decodificación especulativa.

## Benchmarks y rendimiento

Mediciones del autor con `cofr_v8_engine_r40.py` sin `causal_conv1d` ni `flash-linear-attention` instalados.

NVIDIA A100-SXM4-80GB (sm_80, 2.039 GB/s):

| Plan | Code-256 T=1 (Think ON/OFF) | Code-256 MTP K=2 (ON/OFF) | GSM8K 50q (Acc / vel. MTP) | HumanEval 50q (Pass@1 / vel. MTP) | QSA 3.477 tok |
|---|---|---|---|---|---|
| Plan 1 Flagship (2,92 bpw) | 117,65 / 118,76 tok/s | 169,25 / 196,24 tok/s | 49/50 (98,0%) / 200,2 tok/s | 49/50 (98,0%) / 185,0 tok/s | Exacto |
| Plan 3A Balanced (2,17 bpw) | 105,89 / 106,99 tok/s | 129,55 / 162,14 tok/s | 50/50 (100,0%) / 161,6 tok/s | 47/50 (94,0%) / 148,4 tok/s | Exacto |
| Plan 3B Compact (1,94 bpw) | 110,59 / 111,75 tok/s | 150,12 / 175,30 tok/s | 48/50 (96,0%) / 126,8 tok/s* | 49/50 (98,0%) / 151,4 tok/s | Exacto |

\*La velocidad media de GSM8K del Plan 3B incluye warmup en frío de los 10 primeros problemas (75,6 a 126,8 tok/s); en estado caliente alcanza 151-175 tok/s.

NVIDIA L4 (sm_89, 22,5 GiB, 300 GB/s):

| Plan | VRAM pico con MTP (QSA 3,5k) | Code-256 Think-ON T=1 | Code-256 Think-ON MTP K=2 | QSA 3.477 tok |
|---|---|---|---|---|
| Plan 1 Flagship (2,92 bpw) | 17,77 GiB | 28,39 tok/s | 29,68 tok/s (acc 53,7%) | Exacto |

Los resultados de L4 para los planes 3A y 3B no aparecen completos en la información disponible. El autor advierte que las puntuaciones de GSM8K y HumanEval corresponden a un corte de 50 problemas (±2% por ítem) y no a leaderboards de conjunto completo.

## Requisitos de hardware

- VRAM estática (MoE + núcleo): 13,96 GiB (Flagship), 11,14 GiB (Balanced), 10,27 GiB (Compact).
- VRAM pico medida en A100 con MTP y QSA de 3,5k tokens: 18,12 GiB (Flagship), 15,39 GiB (Balanced), 13,90 GiB (Compact).
- VRAM pico medida en L4: 17,77 GiB (Flagship); los tres planes caben en 22,5 GiB de L4 con MTP y QSA.
- RAM de sistema: al menos 16 GB libres para la tabla N-gram PLE INT4 de 9,84 GiB residente en CPU.
- GPU validadas: NVIDIA A100-SXM4-80GB y NVIDIA L4. No se documentan pruebas en RTX 4090 ni en GPU de consumo.
- Despliegue: motor propio `cofr_v8_engine_r40.py` con grafos CUDA; los packs están en safetensors y la librería declarada es transformers, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 107-119 tok/s en A100 (T=1), hasta 162-200 tok/s con MTP K=2; 26-40 tok/s en L4 en T=1 y 30-45 tok/s con MTP según el resumen de la model card.
- Latencia: no disponible de forma explícita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Logi-CoFr-E8 (este) | 35B MoE (3B activos) | QSA >2.048, verificado 3.477 | 1,94-2,92 bpw con motor propio | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | No disponible | BF16/FP16 original | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas de 30-40B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado es el propio modelo base Qwen4-35B-A3B, del que esta release es una cuantización post-entrenamiento. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las evaluaciones de GSM8K y HumanEval se limitan a 50 problemas, con ±2% de error por ítem; no equivalen a resultados de conjunto completo y no deben citarse como cifras de leaderboard.
- El motor de inferencia es un script propio (`cofr_v8_engine_r40.py`) sin integración documentada con vLLM, TGI, llama.cpp u Ollama; su adopción en producción exige mantener código CUDA específico.
- La tabla N-gram PLE INT4 requiere 9,84 GiB de RAM de CPU y al menos 16 GB libres de sistema; en nodos con memoria host limitada puede convertirse en cuello de botella.
- El plan Compact aplica un 12,5% de poda en las capas intermedias de los expertos, por lo que no es una cuantización sin pérdida.
- La decodificación especulativa MTP en L4 muestra una tasa de aceptación del 53,7% en la medición disponible, inferior a la de A100.
- Idiomas soportados limitados a inglés, japonés y chino; no se documenta rendimiento en castellano.
- La model card no detalla sesgos, tasas de alucinación ni comportamiento en dominios sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni validación independiente.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta garantías ni soporte.
- No se documenta soporte de tool calling, visión ni audio, lo que limita su uso en pipelines de agentes con herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LogicalKeizaiMan/Logi-CoFr-E8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión fijada del modelo base: `c93e56b88723044caa5fb44d752795e41f7a0cc8`
- Motor de inferencia citado: `cofr_v8_engine_r40.py` (incluido en el repositorio)
- Packs de pesos citados: `qwen4_35b_a3b_v8_mtp_w8.safetensors`, `qwen4_35b_a3b_v8_core_int8.safetensors`
