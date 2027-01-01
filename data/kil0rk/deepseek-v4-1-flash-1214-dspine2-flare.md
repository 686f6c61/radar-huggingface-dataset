# kil0rk/DeepSeek-V4.1-Flash-1214-DSpine2-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-DSpine2-FLARE (rama `gb10-tp4`) es un core de despliegue de inferencia publicado por el usuario `kil0rk` sobre el checkpoint cuantizado `deepseek-ai/DeepSeek-V4.1-Flash-1214`. No es un modelo entrenado de cero, sino un paquete de despliegue para el runtime Hyperflare/Flare que incluye grafos compilados, kernels, pesos objetivo cuantizados y pesos de borrador para especulación DSpine2. El objetivo es servir el modelo en un clúster de 4 nodos NVIDIA DGX Spark con GPU GB10 (`SM121`) mediante paralelismo tensorial `TP=4` sobre RoCEv2 dual-rail ConnectX-7.

El paquete incorpora decodificación especulativa DSpine2 con `K=2` tokens de borrador y anchura de verificación 3, además de un perfil de memoria orientado a contexto muy largo: declara una ventana de `1.048.576` tokens y una capacidad lógica de KV de `16.544.128` tokens por rango, con caché de filas Engram en disco de 16 GiB. Según el autor, en un perfil estándar LIL con las 4 GB10 alcanza 12.648-13.273 tok/s de prefill y hasta 319,8 tok/s de decode con concurrencia 16.

Es relevante porque muestra una receta reproducible de inferencia de gran contexto en hardware de borde de NVIDIA (DGX Spark) con cuantización MXFP4-CSF, además de servir como caso concreto de empaquetado firmado por editor (`publisher.json`) para runtimes de inferencia. La licencia declarada es MIT, aunque la model card indica que Flare puede solicitar aceptar el espacio de nombres del editor y la licencia en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLA (multi-head latent attention) y expertos MoE; inferida de los parámetros de despliegue, no detallada en la model card |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (configuración de despliegue) |
| Tipos de cuantizacion | MXFP4-CSF (compresión de escalas de expertos `csf`) con MLA en BF16; tag `fp8` en metadatos |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors; `model.safetensors` es el descriptor de despliegue Hyperflare (15,2 MB) y `weights/` contiene los pesos cuantizados |

Datos adicionales del perfil de despliegue:

| Parametro | Valor |
|---|---|
| Hardware objetivo | 4× NVIDIA GB10 (`SM121`, DGX Spark / ASUS Ascent GX10), RoCEv2 dual-rail CX7 |
| Paralelismo | `TP=4` con `--row-shard-prefill`, `--row-shard-attention`, `--vocabulary-parallel-sampling` |
| Especulación | DSpine2, `--mtp-draft-tokens 2`, anchura de verificación 3, verificación adaptativa `alpha=0.2`, capacidad de tokens especulativos 256, presupuesto de grafo 80 |
| Cabecera de borrador | `tencent/DeepSeek-V4.1-Flash-1214-DSpine2-b8` (8.335.528.876 bytes de pesos de borrador) |
| Concurrencia y prefill | `--max-concurrency 32`, `--prefill-chunk-size 8192` |
| Capacidad de KV | 16.544.128 tokens lógicos de KV por rango (129.251 páginas), con `--memory-limit=-2GiB` |
| Caché Engram | 16 GiB en disco (17.179.868.704 bytes), 4 workers |
| Core | `gb10-tp4-202612300923`, identidad de exportación `58f136e5ab160a75ac90f65a79ae1df7951e6ace62b7cfbb7104172cb6ba5f5d` |
| Tamaño del repo | 527,7 GB |
| Librería | `flare` (Hyperflare) |

## Arquitectura y entrenamiento

La información disponible describe un runtime, no un proceso de entrenamiento. El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, y el repositorio deriva también de `tencent/DeepSeek-V4.1-Flash-1214-DSpine2-b8` (revisión `2cb6d68d0533f9c227490f6c9a4f9cbe1023f364`). Los parámetros de despliegue confirman atención MLA en BF16 y capas de expertos cuantizadas en MXFP4 con compresión CSF de escalas; el pipeline declarado es `image-text-to-text`, por lo que el modelo base acepta entrada de imagen y texto. No se detallan número de parámetros, composición del dataset, tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación principal del paquete es la integración de DSpine2 como método de decodificación especulativa, seleccionado con `--speculative-method dspine2` en lugar de DSpark o una cabecera Markov MTP. El core incluye cabecera de borrador propia y rechaza `--no-mtp-adaptive-verification`: la verificación adaptativa con `alpha=0.2` es obligatoria en esta receta. Además, el paquete precompila grafos y kernels para GB10 TP=4, lo que evita recompilación en el arranque, y el repositorio está firmado en la rama `gb10-tp4` mediante `publisher.json`. No se utiliza sidecar de steering (WARMIND) y los pesos objetivo son el checkpoint cuantizado estándar sin modificaciones.

## Capacidades

- Generación de texto y razonamiento de propósito general con ventana de hasta 1.048.576 tokens según la configuración de despliegue.
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Procesamiento de contexto largo con capacidad lógica de KV de 16,5 millones de tokens por rango en el perfil con caché Engram de 16 GiB.
- Decodificación especulativa DSpine2 con verificación adaptativa, orientada a reducir latencia por token en decodificación.
- Servicio concurrente: hasta 32 peticiones simultáneas con troceado de prefill de 8192 tokens.
- Soporte de tool calling y agentes: el autor reporta 93/100 en `tool-eval-bench v3.2.0` en modo hardmode, lo que implica uso de herramientas en tareas de múltiples pasos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking explícito ni soporte de audio.

## Casos de uso

- Atención al cliente con contexto largo: con 1.048.576 tokens de ventana y una capacidad lógica de KV de 16,5 millones de tokens por rango, el modelo puede mantener historiales extensos de conversaciones o documentación de producto sin truncar.
- Asistentes sobre repositorios de documentación: el prefill de 12.648-13.273 tok/s a 32K/128K permite indexar pasajes largos en segundos (TTFT de 2,591 s a 32K y 9,875 s a 128K) y responder preguntas sobre manuales extensos.
- Agentes con uso de herramientas: la puntuación de 93/100 en `tool-eval-bench v3.2.0` hardmode y el soporte de concurrencia 32 lo hacen adecuado para flujos de automatización con llamadas a funciones en servidores de borde.
- Análisis de imagen y texto en despliegues locales: al ser un modelo `image-text-to-text` empaquetado para DGX Spark, puede procesar capturas, diagramas o documentos escaneados junto a texto sin salir del clúster.
- Generación de código asistida en entornos aislados: un clúster de 4 GB10 con 128 GiB de memoria combinada permite servir el modelo en redes internas para autocompletado y revisión de código sin conexión a la nube.
- Razonamiento sobre trazas y logs extensos: la combinación de contexto de 1M tokens y caché de prefijo en memoria permite reutilizar prompts largos entre peticiones relacionadas.
- Evaluación de modelos y reproducibilidad de inferencia: el paquete incluye grafos compilados, kernels, metadatos de verificación `.flare-verified.json` y una identidad de exportación verificable, útil para comparar perfiles de cuantización y especulación bajo condiciones controladas.

## Benchmarks y rendimiento

Resultados medidos por el autor el 2026-12-31 en 4× GB10 con `TP=4`, perfil LIL estándar y caché Engram de 16 GiB:

| Metrica | Resultado |
|---|---:|
| Prefill 32K | 12.648 tok/s (TTFT 2,591 s) |
| Prefill 128K | 13.273 tok/s (TTFT 9,875 s) |
| Decode C=1 @ 0 | 65,4 tok/s |
| Decode C=8 @ 0 | 229,8 tok/s |
| Decode C=16 @ 0 | 319,8 tok/s |
| Decode C=8 @ 64K / 128K | 222,5 / 218,0 tok/s |
| Decode C=16 @ 64K / 128K | 318,5 / 316,7 tok/s |
| Calidad `tool-eval-bench v3.2.0` (seed 42, hardmode, T=0) | 93 / 100 |

No hay resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la información disponible. El autor indica que los relojes de GPU se mantuvieron en estado `ok` y los enlaces PCIe limpios bajo carga, pero no publica latencia p99 ni datos de consumo energético.

## Requisitos de hardware

- Hardware objetivo declarado: 4× NVIDIA GB10 (`SM121`) en formato DGX Spark o ASUS Ascent GX10, conectados por RoCEv2 dual-rail ConnectX-7.
- Memoria del core: 527,7 GB de repositorio, con pesos objetivo y de borrador en `weights/` y grafos compilados en `deployments/`. El despliegue usa `--memory-limit=-2GiB`, por lo que el runtime reserva memoria hasta 2 GiB por debajo del límite del nodo.
- Caché Engram: 16 GiB en disco con 4 workers; el autor midió también una caché de 25 GiB, que mejora el throughput de C16 pero reduce mucho la capacidad de KV.
- No cabe en GPU de consumo: la receta exige 4 nodos GB10 con `TP=4` y enlaces CX7; no se documenta ejecución en RTX 4090, A100 ni H100.
- Opciones de despliegue: Hyperflare/Flare con `flare orbit run`, revisión `gb10-tp4` y fichero `model.safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 12.648-13.273 tok/s de prefill, TTFT de 2,591 s a 32K y 9,875 s a 128K; decode de 65,4 tok/s con C=1 y hasta 319,8 tok/s con C=16, con degradación mínima a 64K y 128K (222,5/218,0 tok/s con C=8).
- Herramienta de exportación: `hyperflare-recipes`, rama `feat/dspine2`, commit `f830c55a`.

## Comparativa con modelos similares

No hay datos de parámetros ni benchmarks de terceros en la información disponible que permitan una comparativa cuantitativa. La única referencia interna es el propio modelo base y la rama de borrador:

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DSpine2-FLARE (gb10-tp4) | Core de despliegue con DSpine2 | No disponible | 1.048.576 tokens (despliegue) | MIT | Hugging Face, repo de 527,7 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base cuantizado | No disponible | No disponible | No disponible | Hugging Face |
| tencent/DeepSeek-V4.1-Flash-1214-DSpine2-b8 | Cabecera de borrador DSpine2 | No disponible (8,34 GB de pesos de borrador) | No aplica | No disponible | Hugging Face |

Para alternativas de la misma categoría (cores de inferencia para DGX Spark, u otros modelos MoE con contexto de 1M tokens) no se han encontrado datos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo independiente: requiere el runtime Hyperflare/Flare y una topología exacta de 4× GB10 con RoCEv2 dual-rail CX7. Los grafos compilados son específicos de `SM121` y no son portables a otras GPU sin reexportación.
- La rama `gb10-tp4` está firmada por el editor `kil0rk` mediante `publisher.json`; Flare puede solicitar aceptar el espacio de nombres y la licencia en el primer uso, lo que introduce un paso de confianza adicional.
- La verificación adaptativa es obligatoria: la receta DSpine2 rechaza `--no-mtp-adaptive-verification`, por lo que no se puede desactivar sin cambiar de método especulativo.
- Los benchmarks publicados son mediciones de un solo autor en una configuración concreta (perfil LIL, seed 42, caché Engram de 16 GiB) y no incluyen latencia p99, estabilidad a largo plazo ni comparación externa.
- El tamaño del repositorio (527,7 GB) y la caché Engram en disco implican requisitos de almacenamiento y E/S considerables; el perfil de 25 GiB de caché reduce drásticamente la capacidad de KV.
- El pipeline declarado es `image-text-to-text`, pero la model card no documenta resolución de imagen, número de tokens visuales ni calidad multimodal; conviene validar el comportamiento multimodal antes de producción.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La licencia MIT se declara en el repositorio, pero la model card advierte de que Flare puede solicitar aceptar la licencia del editor; verificar los términos antes de uso comercial.
- El modelo base `DeepSeek-V4.1-Flash-1214` aparece con su propia licencia y condiciones que este repositorio no detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kil0rk/DeepSeek-V4.1-Flash-1214-DSpine2-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cabecera de borrador DSpine2: https://huggingface.co/tencent/DeepSeek-V4.1-Flash-1214-DSpine2-b8
- Runtime Hyperflare/Flare: https://github.com/NVIDIA/hyperflare-inference
- Herramienta de exportación: `hyperflare-recipes`, rama `feat/dspine2`, commit `f830c55a` (sin URL directa en la información disponible)
- Fichero de publicación: `publisher.json` dentro del repositorio
