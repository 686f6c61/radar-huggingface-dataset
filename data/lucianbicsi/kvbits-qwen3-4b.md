# lucianbicsi/kvbits-qwen3-4b

## Resumen

KVBits para Qwen3-4B es un códec de compresión de caché KV entrenado y autocontenido, desarrollado por Lucian Bicsi (hashgrid-labs), que se aplica sobre el modelo base Qwen/Qwen3-4B sin modificar sus pesos. Su función es reducir el coste de memoria de la caché KV en inferencia de contexto largo: pasa de 147.456 B/token en `bf16` a 2.048 B/token en códigos `int4` (compresión bruta de 72x, y 56x de huella total con contexto de 32k).

La innovación técnica es un códec plegado entre capas: las 36 capas comparten un espacio de 4.096 coordenadas `int4`, y cada capa lee solo 1.536 (256 globales más 1.280 de un sector cíclico de ring-buffer). Durante la decodificación, un kernel de Triton atiende directamente sobre los códigos `int4` compartidos sin materializar claves ni valores en `bf16`.

Es relevante porque habilita contextos de 32k y lotes grandes (hasta 2,05 millones de tokens en caché con 19 GB) en una única GPU de 24 GB, y lo hace con pérdida mínima de precisión: 56,92 frente a 57,31 en la media de 8 tareas de LongBench (99,32 % del `bf16` exacto).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Códec de caché KV plegado entre capas sobre transformer Qwen3-4B; atención con kernel Triton sobre códigos `int4` compartidos |
| Parámetros totales | No disponible para el códec; el modelo base Qwen3-4B tiene 4B (dato de referencia) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en los benchmarks; caché configurable vía `max_len` |
| Tipos de cuantización | `int4` con 16 niveles impares (`-15` a `15`), 4.096 coordenadas compartidas, ventana exacta `sinks=4`, `window=128`, `block=16` |
| Idiomas soportados | No disponibles |
| Licencia | MIT + NO CLAUDE (MITNC-1.0) |
| Formato de pesos | Checkpoint `.pt` (`kvbits_qwen3-4b_sector1536_r4096_folded.pt`, 453,8 MB) |

Geometría del códec: `r = 4096` coordenadas `int4`, `r_layer = 1536` por capa (`g = 256` globales + 1.280 cíclicas locales), 2.048 bytes/token.

## Arquitectura y entrenamiento

El códec se apoya en el transformer Qwen3-4B (36 capas) y sustituye la caché KV estándar por un código compartido entre capas. Cada token se representa con 4.096 coordenadas `int4` cuantizadas en 16 niveles impares; cada capa atiende sobre un subconjunto de 1.536 coordenadas (256 globales más 1.280 procedentes de un sector cíclico de ring-buffer), lo que reduce el tráfico HBM por capa 2,67 veces por debajo del `bf16`. La atención se ejecuta con un kernel Triton que no materializa claves ni valores descomprimidos ("zero-materialization").

El entrenamiento es offline y no toca los pesos del modelo base, que permanecen 100 % congelados. Se realizó un proceso de self-distillation con pérdida KL ("KL healing") de 3.600 pasos, aproximadamente 4-6 horas en una sola NVIDIA L4 de 24 GB. El artículo de referencia es arXiv:2612.40502, "The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache".

## Capacidades

- Compresión de caché KV a 2.048 B/token (`int4`, 72x respecto a `bf16`) manteniendo el 99,32 % de la precisión media de LongBench del modelo exacto.
- Decodificación Triton sin materialización, compatible con CUDA Graph, que incluye el coste de codificación.
- Integración directa en `transformers` mediante `kvbits.KVBitsCache`, `attn_implementation="kvbits"` y `past_key_values`, además de CLI `kvbits generate`.
- Soporte de lotes grandes mediante sector sharding global y cíclico (hasta B=64 en 19 GB con 32k de contexto).
- Ventana exacta de atención (`sinks=4`, `window=128`, `block=16`) combinada con la compresión para mantener el recall en el contexto largo (100 % NIAH en 32k RULER).
- Combinable con estrategias de poda de tokens como SnapKV al 50 %, alcanzando 1.024 B/token (144x) con 56,95 de media en LongBench.
- Capacidades heredadas del modelo base Qwen3-4B (generación de texto, razonamiento, código, etiquetas think, tool calling): no detalladas en la información disponible para este códec.

## Casos de uso

- Atención sobre documentos largos en una única GPU de 24 GB: con 2.048 B/token, un contexto de 32k ocupa unos 64 MB de caché por secuencia, lo que permite procesar informes, contratos o expedientes completos sin trocear.
- Servicio de chat con lotes grandes: los benchmarks muestran B=64 con 66,6 tok/s y 2,05M de tokens en caché dentro de 19 GB, adecuado para entornos multiinquilino con presupuesto de VRAM limitado.
- RAG con ventana amplia: la ventana exacta más el códec mantienen 99,32 % de LongBench, por lo que se puede inyectar más evidencia recuperada por consulta sin degradar la fidelidad.
- Análisis de código en repositorios completos: el contexto de 32k con 100 % NIAH en 32k RULER permite localizar definiciones cruzadas entre ficheros sin recuperación externa costosa.
- Experimentación en investigación: el códec se entrena en una L4 de 24 GB en 4-6 horas y el checkpoint ocupa 453,8 MB, lo que facilita reproducir el método con presupuesto reducido.
- Evaluación de estrategias híbridas de compresión: combinable con SnapKV (50 %) para llegar a 1.024 B/token y 144x con 56,95 de media, útil para comparar trade-offs de memoria y precisión.
- Despliegue en inferencia de baja latencia por lote: con CUDA Graph y codificación incluida, B=1 da 20,2 tok/s frente a 18,6 tok/s del `bf16` exacto, es decir, no solo ahorra memoria sino que mejora el throughput.

## Benchmarks y rendimiento

LongContext accuracy (Qwen3-4B, NVIDIA L4 de 24 GB):

| Método | Caché / token | Media LongBench (8 tareas, % `bf16`) | RULER 32k |
|---|---|---|---|
| `bf16` exacto | 147.456 B (1x) | 57,31 (100 %) | 87,5 % |
| StreamingLLM (4+444) | 2.064 B (71x) | 40,19 (70,1 %) | — |
| SnapKV (448 tok, orthog.) | 2.064 B (71x) | 54,87 (95,7 %) | — |
| KIVI-2 (`g=32, W=128`) | 27.648 B (5,3x) | 56,62 (98,8 %) | — |
| KVBits (2 KB/tok) | 2.048 B (72x) | 56,92 (99,32 %) | 85,0 % (100 % NIAH) |
| KVBits + SnapKV (50 %) | 1.024 B (144x) | 56,95 (99,37 %) | — |

Throughput con batching a 32k (CUDA Graph, incluida la codificación, L4 de 24 GB):

| Batch | `bf16` FlashDecoding | KVBits (2 KB/tok) |
|---|---|---|
| B = 1 | 18,6 tok/s | 20,2 tok/s (1,09x) |
| B = 3 | 33,1 tok/s (22,3 GB, máximo antes de OOM) | 37,4 tok/s (1,13x) |
| B = 4 | OOM | 43,9 tok/s |
| B = 64 | OOM | 66,6 tok/s (19,0 GB, 2,05M de tokens en caché, 2,01x pico) |

## Requisitos de hardware

- Los benchmarks se ejecutaron en una única NVIDIA L4 de 24 GB; es el hardware de referencia y el usado para el entrenamiento (3.600 pasos, 4-6 horas).
- Huella de caché: 2.048 B/token, de modo que 32k de contexto ocupan unos 64 MB por secuencia; B=64 con 32k cabe en 19,0 GB.
- Peso del modelo base Qwen3-4B en `bf16`: unos 8 GB, no detallado en la información disponible.
- El checkpoint del códec ocupa 453,8 MB (`.pt`), además del repositorio de 0,5 GB.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.); el kernel Triton y la ruta `attn_implementation="kvbits"` no tienen requisitos adicionales documentados en la información disponible.
- Opciones de despliegue: `kvbits` (integración con `transformers`, `model.generate()` y CLI `kvbits generate`), compatible con CUDA Graph. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: B=1 a 20,2 tok/s, B=3 a 37,4 tok/s, B=4 a 43,9 tok/s y B=64 a 66,6 tok/s en L4 con contexto de 32k.

## Comparativa con modelos similares

Compresión de caché KV sobre Qwen3-4B (datos de los benchmarks del autor):

| Método | Caché / token | LongBench (% `bf16`) | Ventaja principal |
|---|---|---|---|
| KVBits (este códec) | 2.048 B (72x) | 56,92 (99,32 %) | Mayor relación compresión/precisión, decodificación directa sin materializar |
| KIVI-2 (`g=32, W=128`) | 27.648 B (5,3x) | 56,62 (98,8 %) | Menos agresivo en compresión, mayor huella |
| SnapKV (448 tok) | 2.064 B (71x) | 54,87 (95,7 %) | Poda de tokens, pérdida mayor en LongBench |
| StreamingLLM (4+444) | 2.064 B (71x) | 40,19 (70,1 %) | Atención a sinks y ventana reciente, precisión muy inferior |
| `bf16` exacto | 147.456 B (1x) | 57,31 (100 %) | Referencia sin pérdida, inviable en lotes grandes |

## Limitaciones y advertencias

- La licencia MITNC-1.0 (MIT + NO CLAUDE) restringe el uso relacionado con Claude; conviene leer `LICENSE` antes de un despliegue comercial.
- El códec está entrenado específicamente para Qwen/Qwen3-4B: no se documenta transferencia a otros modelos ni a otras arquitecturas.
- Pérdida de precisión medida: 99,32 % en LongBench y 85,0 % en RULER 32k frente a 87,5 % del `bf16` exacto; la degradación no es nula en tareas de recuperación a 32k.
- No hay datos de seguridad, sesgos ni de capacidades multilingües del códec; los idiomas figuran como no disponibles.
- Requiere la librería `kvbits` y un kernel Triton propio; no se documentan servidores estándar (vLLM, TGI, llama.cpp) ni cuantizaciones adicionales (GGUF, AWQ, GPTQ).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no está disponible: es un artefacto reciente (creado el 2026-12-26) sin validación externa publicada.
- El rendimiento puede variar fuera de la NVIDIA L4: no hay mediciones en A100, H100 ni GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/lucianbicsi/kvbits-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper (arXiv): https://arxiv.org/abs/2612.40502
- Paper (HF Papers): https://huggingface.co/papers/2612.40502
- Repositorio GitHub: https://github.com/hashgrid-labs/kvbits
- Licencia: LICENSE del repositorio
