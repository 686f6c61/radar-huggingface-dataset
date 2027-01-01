# androidli/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-WARMIND-DUO-FLARE-GB10-TP2

## Resumen

DeepSeek-V4.1-Flash-1214 TrellisMX 2.35bpw WARMIND DUO FLARE GB10 TP2 es un paquete de despliegue y cuantización publicado por el usuario androidli sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo entrenado desde cero, sino un checkpoint cuantizado a 2,35 bits por peso mediante Hybrid TrellisMX (QAD v5 con bloques k2/k3/k4) y empaquetado como núcleo de runtime firmado para el motor NVIDIA Hyperflare/Flare en modo tensor-parallel de dos vías (TP=2).

El paquete está diseñado específicamente para ejecutarse en dos nodos NVIDIA DGX Spark / GB10 (arquitectura SM121, 128 GB de memoria unificada por nodo) conectados por ConnectX-7 RoCEv2 de doble carril. Incluye un sidecar de "steering" (WARMIND-1214, 668,1 KiB, 33 capas L4..L36) que permite alternar por petición HTTP entre el modelo base sin deriva y una variante con dirección de activación modificada, manteniendo el mismo lote de decodificación en GPU.

Su relevancia radica en que demuestra inferencia multimodal (image-text-to-text) de un modelo DeepSeek de gran tamaño en hardware de escritorio/edge de 256 GB agregados, con 1.048.576 tokens de contexto, 91,48 GiB de huella fija por rango y 284,5 tok/s en concurrencia mixta C=16, todo con runtime oficial sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con MLA (BF16), cabezal Markov FP8 y cabezal draft NVFP4; cuantización Hybrid TrellisMX |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (`--packed-prefill` desactivado) |
| Tipos de cuantizacion | QAD v5 pure {k2, k3, k4} Hybrid TrellisMX a 2,35 bpw (k2=10.781, p25=0, k3=3.782, k4=797); escalas de experto CSF; NVFP4 en draft head; FP8 en Markov head; BF16 en MLA |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime Flare) |

## Arquitectura y entrenamiento

El checkpoint deriva de deepseek-ai/DeepSeek-V4.1-Flash-1214 y se cuantiza con QAD v5 sobre un esquema Hybrid TrellisMX puro con bloques k2, k3 y k4 a una tasa media de 2,35 bits por peso. Según la model card, el checkpoint cuantizado es idéntico en pesos a la revisión `source` 23b45ac9c3e82fab8c69a1d85bab3b3845d60cc4 del repositorio local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE. El paquete añade escalas de experto comprimidas con CSF, un draft head en NVFP4 para especulación MTP (DSpark, 5 tokens draft, capacidad 96, presupuesto de grafo 64, verificación adaptativa) y un cabezal Markov en FP8, mientras que la atención MLA se mantiene en BF16.

La innovación principal no está en el entrenamiento del modelo base (no se documentan datos de preentrenamiento, tokens vistos ni fases de RLHF/DPO en la información disponible), sino en el empaquetado de inferencia: un núcleo firmado con Ed25519 por el editor `allenc87` que integra el sidecar de steering WARMIND-1214 (668,1 KiB, capas L4..L36, SHA-256 eef3a7cb…21b3f). Con `core_parameters.steering_scale = 0.0` (valor por defecto si se omite) se sirve el modelo base con deriva de logprob de 0,000000; con `1.0` se activa el modo steered. El cambio es seleccionable por petición HTTP dentro del mismo lote de decodificación en GPU, con aislamiento de caché de prefijo mediante sal paramétrica y un clamp 1,5 → 1,0 (hit=3058 en verificación).

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline image-text-to-text con etiqueta `vision` y `multimodal`.
- Soporte de contexto largo: hasta 1.048.576 tokens con caché KV de 9.014.784 tokens (70.428 páginas) y caché de filas Engram respaldada en disco de 2 GB.
- Decodificación especulativa MTP-only (DSpark) con verificación adaptativa.
- Concurrencia: hasta 16 peticiones simultáneas (`--max-concurrency 16`), chunk de prefill de 8.192 tokens, concurrencia de imagen de 4.
- Doble modo de comportamiento por petición: base sin deriva (`steering_scale=0.0`) o dirigido (`1.0`), con paridad de top-logprob verificada en 8/8 peticiones intercaladas concurrentes.
- Logprobs de prompt habilitados: 4 grafos `scored_prefill` para `/v1/completions` con `echo=true, logprobs=1`.
- Llamada a herramientas y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio de inferencia multimodal en clúster de dos DGX Spark: desplegar el modelo con `flare orbit run --cluster sparks` para atender peticiones image-text-to-text con contexto de hasta 1M tokens, aprovechando los 128 GB de memoria unificada por nodo y la huella fija de 91,48 GiB por rango.
- Alternancia por petición de estilos o comportamientos: usar `steering_scale=0.0` para tareas que exigen fidelidad exacta al modelo base (deriva 0,000000) y `steering_scale=1.0` para perfiles dirigidos, dentro del mismo lote de decodificación y con aislamiento de caché de prefijo por sal.
- Evaluación reproducible de cuantizaciones: servir el checkpoint TrellisMX 2,35 bpw con logprobs de prompt (`echo=true, logprobs=1`) para comparar distribuciones frente al modelo en BF16 y validar perplejidad o deriva por capa.
- Procesamiento de documentos extensos con imágenes: análisis de informes, manuales técnicos o expedientes de hasta 1M tokens que combinan texto e imágenes, con concurrencia de imagen 4 y prefill en bloques de 8.192 tokens.
- Inferencia por lotes de alta concurrencia en edge: servir hasta 16 peticiones simultáneas (8 con `steering_scale=0.0` y 8 con `1.0`) a 284,5 tok/s en modo mixto C=16, por ejemplo para pipelines de extracción estructurada o clasificación multimodal.
- Gateway con control de parámetros: usar el alias `warmind-gateway` verificado con oráculo de sal para exponer el modo steered solo a clientes autorizados, devolviendo HTTP 400 ante parámetros no declarados.
- Punto de partida para adaptación a hardware GB10: reproducir el perfil de compilación (116 grafos, 8.572 kernels en 3.453 módulos, arranque en caché caliente en ~33 s entre dos nodos) como referencia para desplegar otros modelos DeepSeek cuantizados en SM121.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| SparkModelBench (TP=2 · 256 GB Class) | #1, SparkIndex 76,50 | Fidelidad 20,0/20,0; sin insignias de pérdida o incompletitud |
| WARMIND `tools/verify.py --expect-duo` | 5/5 PASS | Deriva de repetibilidad 0,000000 en `0.0`; clamp 1,5 → 1,0; sal de caché de prefijo |
| Paridad de top-logprob concurrente | 8/8 PASS | Peticiones intercaladas `0.0`/`1.0` en el mismo lote |
| Concurrencia mixta C=16 | 284,5 tok/s | 8 peticiones con `0.0` + 8 con `1.0` |
| `04_verify_server.py` | ALL PASS | Verificación del servidor |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: 2× NVIDIA GB10 (SM121), DGX Spark o ASUS Ascent GX10, con 128 GB de memoria unificada cada uno y conexión dual-rail ConnectX-7 RoCEv2 con MTU 9000.
- Huella fija en GPU: 91,48 GiB por rango; 385,1 MiB de memoria host mapeada; 116 grafos y 8.572 kernels en 3.453 módulos.
- Memoria total del clúster: 256 GB unificados entre los dos nodos; no cabe en una GPU consumer individual ni en tarjetas de 24-80 GB.
- Capacidad de caché KV: 9.014.784 tokens (70.428 páginas) con `--memory-limit=-6GiB` y caché de filas Engram de 2 GB en disco.
- Paralelismo: TP=2 con `--row-shard-prefill --row-shard-attention --vocabulary-parallel-sampling`.
- Runtime mínimo: Flare oficial ≥ v0.7.5 en ambos nodos, sin compilación personalizada; pila verificada con hyperflare-inference `a0df39ba`, hyperflare-recipes `ba577682`, flashinfer `2a609f33da`, torch 2.14.1+cu132, triton 3.8.0 y CUDA 13.2.
- Arranque con caché caliente: aproximadamente 33 s entre dos nodos.
- Throughput: 284,5 tok/s en concurrencia mixta C=16; el resto de cifras de latencia, no disponibles.
- Opciones de despliegue: Flare con `flare orbit run --cluster sparks`; vLLM, llama.cpp, Ollama o TGI no están soportados según la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (DeepSeek-V4.1-Flash-1214 TrellisMX 2,35 bpw WARMIND DUO GB10 TP2) | No disponible | 1.048.576 | SparkIndex 76,50 (#1 en TP=2 · 256 GB); 284,5 tok/s en C=16 | MIT | Hugging Face, runtime Flare ≥ v0.7.5 |
| local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint cuantizado de origen, sin sidecar WARMIND ni TP=2) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base sin cuantizar) |

No hay datos suficientes en la información proporcionada para comparar con modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- El paquete está acoplado a un hardware y runtime muy concretos: 2× GB10 con SM121, ConnectX-7 RoCEv2 y Flare ≥ v0.7.5. No es portable a GPUs consumer ni a servidores x86 estándar, y los runtimes habituales (vLLM, llama.cpp, Ollama, TGI) no aparecen soportados.
- La cuantización a 2,35 bpw con bloques k2/k3/k4 por debajo de 3 bits implica riesgo de degradación en tareas sensibles a precisión; la model card solo reporta fidelidad de SparkModelBench, no perplejidad ni benchmarks académicos.
- La activación del modo steered (`steering_scale=1.0`) modifica el comportamiento del modelo; para producción conviene mantener `0.0` salvo evaluación previa. El gateway devuelve HTTP 400 ante parámetros no declarados, lo que puede romper clientes mal configurados.
- Sesgos conocidos: no se documentan sesgos demográficos, culturales o lingüísticos del modelo base, y los idiomas soportados no están disponibles; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se publican tasas de alucinación ni evaluaciones de calibración salvo la deriva de logprob 0,000000 en modo base.
- La verificación funcional (5/5, paridad de logprob, servidor) la ha realizado el propio editor `allenc87`; no hay evaluación independiente más allá de SparkModelBench.
- El tamaño del repositorio (394,9 GB) exige almacenamiento considerable y el despliegue requiere dos nodos sincronizados con firmware y driver compatibles con CUDA 13.2.
- Advertencia sobre la fuente: no se ha publicado información sobre uso comercial más allá de la licencia MIT declarada; conviene verificar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de desplegar en producción.

## Enlaces

- Página en Hugging Face: https://huggingface.co/androidli/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-WARMIND-DUO-FLARE-GB10-TP2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint cuantizado de origen: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Motor de inferencia Hyperflare/Flare: https://github.com/NVIDIA/hyperflare-inference
- SparkModelBench: https://enntity.github.io/sparkmodelbench/
- Pull request de flashinfer #540: https://github.com/local-inference-lab/flashinfer/pull/540
- Pull request de flashinfer #556: https://github.com/local-inference-lab/flashinfer/pull/556
- Pull request de hyperflare-inference #1146: https://github.com/NVIDIA/hyperflare-inference/pull/1146
- Pull requests de hyperflare-recipes #459, #475, #476, #478, #483 y #516: https://github.com/local-inference-lab/hyperflare-recipes/pull/459
