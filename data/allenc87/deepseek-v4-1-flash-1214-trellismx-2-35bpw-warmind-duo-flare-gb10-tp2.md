# allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-WARMIND-DUO-FLARE-GB10-TP2

## Resumen

Este repositorio contiene un núcleo de ejecución (runtime core) firmado para NVIDIA Hyperflare/Flare, empaquetado en formato `TP=2` y optimizado para dos nodos NVIDIA DGX Spark con GPU GB10 (arquitectura SM121, 128 GB de memoria unificada) conectados mediante ConnectX-7 RoCEv2. No es un modelo entrenado desde cero, sino una cuantización y un conjunto de artefactos de despliegue derivados de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un modelo multimodal de DeepSeek con arquitectura MoE y capacidades de visión (pipeline `image-text-to-text`).

El paquete aplica una cuantización híbrida TrellisMX de 2,35 bits por peso (bpw) con esquema QAD `v5` de 201,3 millones de tokens y un sidecar de steering denominado WARMIND-1214 DUO, que permite alternar por petición HTTP entre el modelo base sin modificaciones (`steering_scale = 0.0`) y una versión con dirección conductual aplicada (`steering_scale = 1.0`). La relevancia de esta ficha radica en que documenta un caso real de despliegue de un modelo grande cuantizado agresivamente sobre hardware de escritorio de gama alta (DGX Spark), con cifras verificadas de rendimiento, huella de memoria y capacidad de caché KV.

El repositorio tiene un tamaño de 394,9 GB, no registra descargas ni likes en el momento de la consulta, y su licencia declarada es MIT. La información disponible procede íntegramente de la model card del autor y de los metadatos de Hugging Face; no se han publicado resultados de benchmarks independientes del modelo base en esta información.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (base DeepSeek-V4.1-Flash-1214), con cabezal de borrador NVFP4, cabezal Markov FP8 y MLA en BF16 |
| Parámetros totales | No disponible (el recuento del repositorio no está verificado y el autor advierte de no inferir tamaño a partir de él) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (`--packed-prefill` desactivado) |
| Tipos de cuantización | TrellisMX híbrido 2,35 bpw (`k2=10.781`, `k3=3.782`, `k4=797`, `p25=0`), escalas de experto CSF, NVFP4 en cabezal de borrador, FP8 en cabezal Markov |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato de runtime `flare`) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con atención multi-cabeza latente (MLA) en BF16 y capacidad de procesamiento conjunto de imagen y texto. Sobre esa base, esta versión aplica una cuantización híbrida TrellisMX de 2,35 bpw con asignación pura de `{k2, k3, k4}` y compresión de escalas de experto CSF, más cabezales auxiliares en precisión reducida (NVFP4 para el borrador y FP8 para el Markov). El checkpoint procede de una pasada QAD `v5` de 201,3 millones de tokens sobre la revisión `gb202` `41a528b85c6770efbc7ac4ad46d53ba7a280fc6c`, idéntica en pesos a la revisión `source` `23b45ac9c3e82fab8c69a1d85bab3b3845d60cc4`.

El componente diferencial es el sidecar WARMIND-1214 (`warmind-1214-steering.safetensors`, 668,1 KiB, 33 capas `L4..L36`, SHA-256 `eef3a7cb1d606a58d311ce4ec611592b12ca3ad417dbf4ea783d009582c21b3f`), que introduce un escalado de steering seleccionable por petición. Con `steering_scale = 0.0` se obtiene el modelo base sin deriva (0,000000 de deriva en logprob); con `1.0` se activa la dirección WARMIND. La decodificación especulativa es solo MTP (DSpark) con 5 tokens de borrador, capacidad especulativa de 96 y presupuesto de grafo de 64, con verificación adaptativa `alpha=1.0`. El runtime requiere `flare >= v0.7.5` oficial, sin parches, y se apoya en `hyperflare-inference a0df39ba`, `hyperflare-recipes ba577682`, `flashinfer 2a609f33da` (con la corrección de deadlock `prefill_mg` v24 en SM121), `torch 2.14.1+cu132`, `triton 3.8.0` y `CUDA 13.2`.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imágenes dentro del pipeline `image-text-to-text`.
- Decodificación especulativa MTP con 5 tokens de borrador para acelerar la generación.
- Concurrencia de hasta 16 peticiones (`--max-concurrency 16`) y concurrencia de imagen de 4.
- Aislamiento de caché de prefijo por parámetro, lo que permite mezclar en el mismo lote de decodificación peticiones con `steering_scale = 0.0` y `1.0`.
- Modo de steering conductual seleccionable por petición HTTP (WARMIND-1214 DUO).
- Caché KV de gran capacidad: 9.975.936 tokens KV (77.937 páginas) con `--memory-limit=-6GiB` y 2 GB de caché de filas Engram respaldada en disco; 2.960.640 tokens KV (23.130 páginas) en modo sin swap estricto (`--memory-limit=-10GiB` + 4 GB de caché).
- Prefill empaquetado desactivado por defecto; tamaño de chunk de prefill de 8192.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas, documentos escaneados o fotos junto con texto y mantener conversaciones de hasta 1.048.576 tokens de contexto, suficiente para hilos largos con historial completo e imágenes adjuntas.
- Análisis documental con imágenes: extracción de información de facturas, formularios o informes escaneados en un pipeline `image-text-to-text`, aprovechando la ventana de contexto para procesar lotes de documentos en una misma sesión.
- Despliegue en clúster de escritorio de dos DGX Spark: el paquete está diseñado para ejecutarse en dos nodos GB10 con `TP=2` y ConnectX-7 RoCEv2, lo que permite servir un modelo de gran tamaño en hardware de 128 GB de memoria unificada por nodo sin infraestructura de centro de datos.
- Servicio con perfiles conductuales conmutables: gracias al sidecar WARMIND, un mismo servidor puede atender peticiones con estilo por defecto (`steering_scale = 0.0`) y peticiones con dirección conductual aplicada (`1.0`) en el mismo lote, útil para A/B testing de comportamiento o para separar cargas de producción y evaluación.
- Evaluación de cuantización agresiva: el paquete sirve como referencia reproducible para medir el impacto de 2,35 bpw TrellisMX frente al modelo base, con métricas de deriva de logprob y paridad de top-logprob entre escalas.
- Generación de código y matemáticas en modo servidor: la verificación del autor incluye pruebas de Math, Code y Vision con agujas en frío de 15K a 105K tokens y picos de 7.519 tok/s en prefill, lo que respalda su uso en tareas de código y razonamiento con contexto largo.
- Benchmarking de infraestructura de inferencia: el repositorio incluye resultados de `llm-inference-bench` sobre la matriz 8K–128K × C=1..16, útil para calibrar rendimiento de servidores Flare en GB10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes del modelo base en la información disponible. El autor sí reporta métricas de verificación del runtime, que se recogen a continuación:

| Métrica | Resultado |
|---|---|
| Verificación WARMIND (`tools/verify.py --expect-duo`) | 5/5 PASS |
| Deriva de repetibilidad a `steering_scale = 0.0` | 0,000000 |
| Clamp `1.5 → 1.0` con caché de prefijo por parámetro | hit=3058 |
| Paridad de top-logprob en 8/8 peticiones concurrentes intercaladas 0.0/1.0 | PASS |
| Respuesta HTTP 400 ante parámetro no declarado | PASS |
| `04_verify_server.py` (Math, Code, Vision) | ALL PASS |
| Agujas en frío 15K–105K | hasta 7.519 tok/s |
| Concurrencia mixta C=16 (8× 0.0 + 8× 1.0) | 284,5 tok/s |
| `llm-inference-bench` 8K–128K × C=1..16 | delta medio prefill −0,52 %, delta medio decode −1,59 % frente a `v5` QAD no DUO |
| Pico de codificación | 73,6 med / 74,7 mean / 77,0 max tok/s |
| Tokens CJK | 0 |

## Requisitos de hardware

- VRAM/unified memory: huella fija de 90,94 GiB por rango, con 385,1 MiB de memoria host mapeada, 112 grafos y 8.378 kernels en 3.353 módulos.
- Hardware objetivo: 2× NVIDIA DGX Spark / GB10 (SM121, 128 GB de memoria unificada) con doble raíl ConnectX-7 RoCEv2, MTU 9000.
- No cabe en GPU de consumo convencional: el requisito de dos nodos GB10 con memoria unificada de 128 GB cada uno descarta RTX 4090, RTX 5090 o similares.
- Despliegue: runtime oficial `flare >= v0.7.5` con `TP=2`, `--row-shard-prefill --row-shard-attention --vocabulary-parallel-sampling`, `--max-concurrency 16`, `--prefill-chunk-size 8192`, `--image-concurrency 4`.
- Arranque en caliente: aproximadamente 33 s en los dos nodos.
- Throughput: 284,5 tok/s en concurrencia mixta C=16; hasta 7.519 tok/s en prefill con agujas de 15K–105K; pico de decodificación de 77,0 tok/s en codificación.
- Caché KV: 9.975.936 tokens KV (77.937 páginas) con `--memory-limit=-6GiB` y 2 GB de caché Engram en disco; 2.960.640 tokens KV (23.130 páginas) en modo sin swap estricto con `--memory-limit=-10GiB` y 4 GB de caché.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (DeepSeek-V4.1-Flash-1214 TrellisMX 2,35 bpw WARMIND DUO) | MoE multimodal cuantizado + sidecar de steering | 1.048.576 | 2,35 bpw TrellisMX híbrido | MIT | Hugging Face, runtime `flare` |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Modelo base multimodal MoE | No disponible en esta información | Pesos originales | No disponible en esta información | Hugging Face |
| `local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE` | Misma cuantización 2,35 bpw sin sidecar | No disponible en esta información | 2,35 bpw TrellisMX híbrido | No disponible en esta información | Hugging Face |
| `jcartu/WARMIND-1214-Steering-Sidecar` | Sidecar de steering (668,1 KiB) | No aplica | safetensors | No disponible en esta información | Hugging Face |

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado y el autor advierte explícitamente de no inferir el tamaño de los pesos ni la VRAM a partir de él.
- La cuantización a 2,35 bpw es agresiva; aunque el autor reporta 0,000000 de deriva en logprob a `steering_scale = 0.0`, no se han publicado evaluaciones independientes de calidad frente al modelo base sin cuantizar.
- El despliegue está restringido a hardware GB10/SM121 con dos nodos y ConnectX-7 RoCEv2; no es portable a otras GPU sin reconstruir el runtime.
- El modo con `steering_scale = 1.0` aplica una dirección conductual sobre 33 capas (`L4..L36`); su efecto sobre sesgos, seguridad o fidelidad factual no está documentado en la información disponible.
- Los idiomas soportados no están declarados; el autor reporta 0 tokens CJK en las pruebas de benchmark, lo que sugiere un enfoque principal en inglés y posiblemente otros idiomas no especificados.
- La licencia MIT se declara para este repositorio, pero la licencia del modelo base y de los artefactos derivados no se detalla en la información disponible; conviene verificar las condiciones del modelo original antes de uso comercial.
- El tamaño del repositorio (394,9 GB) y la huella de 90,94 GiB por rango implican requisitos de almacenamiento y memoria considerables.
- No hay descargas ni likes registrados, lo que indica que el paquete no ha sido validado por la comunidad.
- La información disponible no incluye datos sobre sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-WARMIND-DUO-FLARE-GB10-TP2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización TrellisMX 2,35 bpw FLARE: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- Sidecar WARMIND: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Runtime NVIDIA Hyperflare / Flare: https://github.com/NVIDIA/hyperflare-inference
- Pull request de Hyperflare: https://github.com/NVIDIA/hyperflare-inference/pull/1146
- Pull requests de FlashInfer: https://github.com/local-inference-lab/flashinfer/pull/540 y https://github.com/local-inference-lab/flashinfer/pull/556
- Pull requests de Hyperflare Recipes: https://github.com/local-inference-lab/hyperflare-recipes/pull/459, https://github.com/local-inference-lab/hyperflare-recipes/pull/475, https://github.com/local-inference-lab/hyperflare-recipes/pull/476, https://github.com/local-inference-lab/hyperflare-recipes/pull/478, https://github.com/local-inference-lab/hyperflare-recipes/pull/483, https://github.com/local-inference-lab/hyperflare-recipes/pull/516
