# akamotaco/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw-StrixFold

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw-StrixFold es un paquete complementario precompilado publicado por akamotaco para ejecutar el checkpoint cuantizado DeepSeek-V4.1-Flash-1214 en configuracion tensor-parallel de 2 nodos (TP=2) sobre hardware AMD Strix Halo (iGPU gfx1151, 128 GB de memoria unificada por nodo), sin dependencia de FITQ 1.0 ni de GPU NVIDIA/CUDA.

El paquete no contiene los pesos principales del modelo, sino los artefactos necesarios para el motor StrixFoldQ (rama `feat/dsv41-fitq2`): el drafter MTP DSpark en formato FITQ 2.0 `fq2` (2.00 bpw) para decodificacion especulativa, la torre de vision en BF16 y, de forma opcional, sidecars "Unbound v2" a 3.25 bpw que aplican parcheo en memoria de rangos de bytes, sin coste de VRAM adicional.

Es relevante porque permite servir un modelo de la familia DeepSeek V4.1 a 3.25 bpw efectivos en dos mini-PC con iGPU AMD, con prefill superior a 2.300 tok/s y decodificacion de 62-90 tok/s segun el numero de streams, manteniendo la salida del modelo principal bit-identica respecto a la linea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible para el modelo base (se deduce transformer con MoE por los pesos `experts`, `shared_experts`, `gate`, `wo_b` y torre ViT de 32 capas para vision); paquete complementario con drafter MTP DSpark y torre ViT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la configuracion de referencia usa una pool KV de 1M y `PREFILL_CHUNK=8192` |
| Tipos de cuantizacion | FITQ 2.0 `3.25 bpw` (pesos principales, checkpoint base de AdrienBrault), FITQ 2.0 `fq2` a 2.00 bpw para el drafter MTP, BF16 para la torre de vision (W8A8 en GPU StrixFold) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (torre de vision) y ficheros binarios propios `.bin` de StrixFoldQ para drafter MTP y sidecars Unbound |
| Tamano del repositorio | 16.2 GB (aprox. 15.1 GiB; solo la parte "stock" ocupa aprox. 5.0 GiB) |
| Hardware objetivo | 2 x AMD Strix Halo `gfx1151` (Ryzen AI Max+ 395 / Radeon 8060S), 128 GB cada uno, ROCm/HIP, enlace USB4 sobre RDMA a 80G |
| Motor de ejecucion | StrixFoldQ, rama `feat/dsv41-fitq2` |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuantizado por AdrienBrault a FITQ 2.0 con 3.25 bits por peso. La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos se consideran no disponibles. Los nombres de tensor presentes en el paquete (`mtp.{0,1,2}` con expertos enrutados, `shared_experts.w2`, `wo_b`, `gate.bias`, `Markov` y pesos de confianza, ademas de tablas "Engram") indican una arquitectura de mezcla de expertos con expertos compartidos, una cabeza predictiva multi-token (MTP) al estilo DSpark y mecanismos auxiliares de memoria o enrutado.

Las innovaciones tecnicas destacadas del paquete son tres. En primer lugar, el drafter MTP se re-cuantiza directamente desde BF16 sin perdida a FITQ 2.0 `fq2` (2.00 bpw), lo que reduce el peso cargado en 1.97 GiB por nodo y mejora la aceptacion del borrador (75.18 % en 1 stream, 77.97 % en paralelo de 4 streams) con `pass_ms` de 5.05 ms y 8.00 ms respectivamente, manteniendo la salida del modelo principal 100 % identica en los 8 prompts de la prueba A/B. En segundo lugar, los sidecars "Unbound v2" a 3.25 bpw emplean LDLQ Kronecker de dos lados con `beta=2000` sobre `wo_b`, `shared_experts.w2`, `gate.bias` y 29x64 expertos enrutados, aplicandose mediante parcheo de rangos de bytes en desplazamiento variable durante la carga en cache, lo que supone un sobrecoste medido del 0.00 % en velocidad y 0 MiB extra de VRAM. En tercer lugar, el paquete incorpora una torre de vision ViT de 32 capas en BF16 lista para servir (`636 MiB` en GPU a W8A8) junto con `gate_bias_vl.safetensors`.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa mediante drafter MTP DSpark incluido.
- Razonamiento y generacion de codigo: la model card reporta 86.7 tok/s en decodificacion de codigo en un stream sobre el sistema de 2 nodos.
- Procesamiento de vision: la torre ViT de 32 capas incluida habilita entradas `text_image`.
- Soporte de contexto largo: la configuracion de referencia reserva una pool KV de 1M y procesa prefill en bloques de 8192 tokens.
- Memoria auxiliar "Engram": tablas de conocimiento con `pin_scales` y cache de filas de 384/512 MiB, con posibilidad de extraer tablas reducidas alineadas a 4K mediante `extract_engram_rank.py`.
- Inferencia en paralelo de multiples streams: se midieron 4 streams simultaneos con unos 90 tok/s agregados.
- Despliegue sin CUDA: ejecucion via ROCm/HIP en iGPU AMD gfx1151.
- Tool calling, function calling, comportamiento de agentes y soporte multilingue: no documentados en la informacion disponible.

## Casos de uso

- Servicio local de asistente de codigo en un cluster de dos mini-PC Strix Halo: el paquete completo con drafter MTP y cache de prompts en disco (64 GiB NVMe) permite atender peticiones repetitivas de contexto de repositorio con reutilizacion de prefijos y unos 86.7 tok/s en un stream de generacion de codigo.
- Analisis de documentos e imagenes en entornos privados: la torre ViT BF16 incluida permite servir entradas `text_image` sin GPU NVIDIA, util para clasificacion documental o extraccion de informacion en infraestructura on-premise con ROCm.
- Laboratorio de investigacion sobre decodificacion especulativa: el drafter MTP a 2.00 bpw y el motor StrixFoldQ permiten reproducir el A/B entre `Q4_0` heredado y `fq2` con metricas de aceptacion y `pass_ms` verificables.
- Replicacion de modelos sin censura en investigacion de seguridad: los sidecars Unbound v2 aplican parcheo en memoria sin coste de VRAM ni ralentizacion, adecuados para estudios comparativos de comportamiento con infraestructura reducida.
- Demos de contexto largo: con la pool KV de 1M y un prefill de 2.353-2.504 tok/s segun limite de potencia (120W frente a 140W boost), es viable indexar y consultar corpus extensos en un unico prompt.
- Plataforma de evaluacion multistream para entornos de desarrollo interno: cuatro sesiones concurrentes sobre el mismo nodo con unos 90 tok/s agregados permiten pruebas comparativas de prompts o evaluacion de calidad en paralelo.
- Cacheado de prefijos entre sesiones: la cache en RAM de 1.0 GiB mas la cache en disco de 64 GiB reduce el coste de system prompts y contextos fijos en aplicaciones de soporte o agentes repetitivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si aporta mediciones de sistema sobre 2 x Beelink GTR9 Pro (Ryzen AI Max+ 395 / Radeon 8060S `gfx1151`, 128 GB por nodo, USB4-over-RDMA a 80G, `POOL=1M`, `PROMPT_CACHE_GIB=1.0`, `PROMPT_DISK_GIB=64`, `INDEX_APPROX=3`, `PREFILL_CHUNK=8192`):

| Metrica | Valor |
|---|---|
| Cold prefill 19.4K / 48.2K a 120W | 2.353 tok/s / 2.380 tok/s |
| Cold prefill 19.4K / 48.2K a 140W boost | 2.456 tok/s / 2.504 tok/s |
| Decodificacion 1 stream (codigo) | 86.7 tok/s |
| Decodificacion 1 stream (media) | 62.6 tok/s |
| Decodificacion 4 streams (agregado) | aprox. 90 tok/s |
| Sobrecoste de sidecars Unbound v2 | 0.00 % en velocidad, 0 MiB extra de VRAM |

Comparativa A/B del drafter MTP (`temperature=0`, 8 prompts / 2.056 tokens, 2 nodos):

| Metrica | `Q4_0` heredado (4.50 bpw) | `fq2` (2.00 bpw) | Delta |
|---|---|---|---|
| Pesos cargados por nodo | 110.22 GiB | 108.25 GiB | -1.97 GiB/nodo |
| Decodificacion 1 stream (3 prompts) | 62.46 tok/s | 62.64 tok/s | +0.3 % |
| Aceptacion de borrador 1 stream | 74.82 % | 75.18 % | +0.36 pp |
| `pass_ms` del drafter 1 stream | 5.64 ms | 5.05 ms | -10.5 % |
| Aceptacion Par4 / `pass_ms` | 77.49 % / 9.26 ms | 77.97 % / 8.00 ms | +0.48 pp / -13.6 % |
| Salida del modelo principal | linea base (8/8) | 8/8 bit-identica | 0.00 % de perdida de calidad |

## Requisitos de hardware

- VRAM o memoria unificada: el paquete completo indica unos 15.1 GiB en disco; los shards principales del checkpoint FITQ2 3.25 bpw se descargan aparte, excluyendo los shards 00056..00063 (ahorro de 27 GiB). Los pesos cargados por nodo en la configuracion TP=2 medida son 108.25 GiB con el drafter `fq2`.
- Hardware de referencia: 2 x Beelink GTR9 Pro con Ryzen AI Max+ 395 / Radeon 8060S (`gfx1151`), 128 GB de memoria cada uno, enlazados por USB4 sobre RDMA a 80G. Los requisitos minimos exactos no estan documentados.
- GPU NVIDIA: el paquete indica explicitamente que no requiere GPU NVIDIA ni CUDA; el motor es ROCm/HIP para gfx1151. No hay datos de compatibilidad con A100, H100, RTX 4090 u otras GPU.
- Despliegue: motor StrixFoldQ (rama `feat/dsv41-fitq2`), con utilidades `tools/dsv41-hip/build_fitq2_cache.py` y `extract_engram_rank.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2.353-2.504 tok/s, decodificacion de 62.6-86.7 tok/s por stream y unos 90 tok/s agregados en 4 streams, medidos en la configuracion de 2 nodos descrita.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akamotaco/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw-StrixFold | Paquete auxiliar (MTP `fq2`, vision BF16, sidecars Unbound) | 16.2 GB en repo | 2 x AMD Strix Halo gfx1151 | MIT | Hugging Face, 0 descargas |
| AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw | Checkpoint FITQ 2.0 a 3.25 bpw (pesos principales) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Pesos originales (precisamente no disponible) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | Variante sin censura (fuente de los sidecars) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es autonomo: requiere descargar los shards principales del checkpoint `AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw` (excluyendo los shards 00056..00063) y compilar las cache de rango TP=2 con `build_fitq2_cache.py`.
- Validado unicamente sobre 2 x AMD Strix Halo gfx1151 con enlace USB4/RDMA a 80G; no hay datos de rendimiento en otras plataformas ni en GPU NVIDIA.
- Las mediciones de rendimiento provienen de una configuracion concreta (`POOL=1M`, caches de 1.0 GiB en RAM y 64 GiB en disco, `PREFILL_CHUNK=8192`); valores distintos pueden cambiar significativamente el throughput.
- Los sidecars Unbound v2 modifican pesos (orientados a eliminar restricciones de censura) mediante parcheo de rangos de bytes en tiempo de carga; su uso debe evaluarse con cuidado en despliegues de produccion por implicaciones de contenido y trazabilidad.
- No hay informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni calidad de salida fuera de las pruebas A/B con 8 prompts; la ausencia de benchmarks academicos impide comparar calidad con otros modelos.
- El paquete incluye `SHA256SUMS` para verificacion, pero no se documenta un proceso de firma ni auditoria independiente.
- Licencia MIT declarada para el paquete complementario; la licencia de los checkpoints base (DeepSeek y AdrienBrault) no esta indicada en la informacion disponible y debe verificarse antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/akamotaco/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw-StrixFold
- Checkpoint base cuantizado: https://huggingface.co/AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fuente Unbound: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Motor StrixFoldQ (rama `feat/dsv41-fitq2`): https://github.com/akamotaco/StrixFoldQ/tree/feat/dsv41-fitq2
