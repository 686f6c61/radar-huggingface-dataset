# Fernanda24/DeepSeek-V4.1-Flash-1017-DP4-EP4-C1024-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-DP4-EP4-C1024-FLARE es un paquete de despliegue ("runtime core") publicado por el usuario Fernanda24 sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. No es un modelo entrenado desde cero, sino una preparación específica de pesos cuantizados MXFP4/CSF, kernels CUDA compilados para SM120 (gb202) y grafos de ejecución capturados, orientada a servir el modelo en un host con 4 GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB en modo DP4-EP4 con catálogo dual y 1.024 slots de peticiones en flota.

El paquete incluye 185 ficheros firmados que suman 538,65 GB (501,66 GiB), con tablas Engram deduplicadas en host (~188,8 GiB) y un pool de caché KV de 12,50 GiB por GPU (110.085 páginas por GPU, 56,36 M tokens en flota). Soporta texto y visión con una ventana de contexto de 1.048.576 tokens por petición, junto con decodificación especulativa MTP (split W6/D5) y máscaras de gramática empaquetadas.

Su relevancia es acotada pero clara: documenta una receta reproducible de serving a gran escala para un modelo multimodal de contexto extremo sobre hardware Blackwell de estación de trabajo, con runbook, commits fijados y digests verificables. La contrapartida es que los ficheros solo son cargables con una build concreta de Flare y no funcionan con Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base DeepSeek-V4.1-Flash; el paquete usa cuantización MXFP4/CSF y decodificación especulativa MTP) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens por petición |
| Tipos de cuantizacion | MXFP4 / CSF (pesos preparados); no se documentan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Mixta: MIT, Apache, BSD y NVIDIA CUDA (fichero NOTICE del repositorio) |
| Formato de pesos | Safetensors (pesos y tablas Engram), más artefactos propietarios de Flare (grafos capturados, kernels SM120) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base ni sus datos de entrenamiento: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí detalla es la capa de serving: cuantización MXFP4/CSF, tablas Engram deduplicadas en host (~188,8 GiB), kernels CUDA compilados para SM120 (gb202) mediante un fork de FlashInfer (`b12x`), y 212 grafos de ejecución capturados por rank (147 Wide y 65 Narrow), incluyendo prefill empaquetado ancho con formas b8-w256, b4-w512 y b2-w1024.

La innovación técnica destacable está en el plano del despliegue: paralelismo DP4-EP4 con catálogo dual (1.024 slots de flota, 256 por rank; catálogo Narrow limitado a 32 en flota con `ep_hetero_recv_tokens = 12.288` y `ep_max_local_tokens = 4.096`), decodificación especulativa MTP con split W6/D5 (`--mtp-draft-tokens 5`, capacidad 1.536, máscara de gramática empaquetada de ancho 6), páginas KV intercaladas de 128 tokens (slab contiguo de 113.920 B) y 32 filas de transferencia dedicadas por GPU para snapshots de host sin alias con la caché KV.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline `image-text-to-text` con visión habilitada (`vision576..9216`, hasta 1.024 tokens de imagen por imagen).
- Contexto extremo: 1.048.576 tokens por petición, con 56,36 M tokens de capacidad KV en flota (14,09 M por GPU).
- Decodificación especulativa MTP con borradores de 5 tokens y máscaras de gramática empaquetadas para salidas restringidas.
- Serving de alta concurrencia: 1.024 slots de peticiones en flota (256 por rank) en modo DP4-EP4.
- Catálogo dual (Wide y Narrow) para equilibrar latencia y throughput según el tamaño de la petición.
- Muestreo configurado por defecto con `temperature = 1.0`, `top_p = 1.0`, `top_k = -1` y `repetition_penalty` en [1.0, 1.1].
- Tokenizer embebido en los activos firmados del core.
- Tool calling, function calling, modo de razonamiento explícito y otros idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo admite hasta 1.048.576 tokens por petición y visión con hasta 1.024 tokens por imagen, lo que permite procesar informes extensos, contratos o expedientes con figuras adjuntas en una sola pasada sin troceado.
- Atención al cliente de alta concurrencia: el modo DP4-EP4 con 1.024 slots de flota (256 por rank) está pensado para servir muchas conversaciones simultáneas con contexto largo y presupuesto KV acotado (12,50 GiB por GPU).
- Generación restringida por gramática: las máscaras de gramática empaquetadas (`packed_grammar_width = 6`) permiten forzar salidas JSON o formatos estructurados en pipelines de extracción de datos.
- Evaluación de modelos de contexto extremo: el paquete sirve como banco de pruebas reproducible (commits y digests fijados) para medir latencia y throughput de un modelo multimodal con ventana de 1 M tokens sobre Blackwell.
- Investigación en serving distribuido: la combinación DP4-EP4, catálogo dual y kernels SM120 de FlashInfer es útil para estudiar paralelismo experto y planificación de peticiones heterogéneas.
- Despliegue on-premise con hardware de estación de trabajo: 4 GPU RTX PRO 6000 Blackwell de 96 GB en un único host Linux x86-64, sin necesidad de nodos adicionales, para entornos con requisitos de soberanía de datos.
- Benchmarking de decodificación especulativa: el split W6/D5 con 5 tokens de borrador y capacidad 1.536 permite medir ganancias de MTP frente a decodificación estándar en cargas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU: 4× NVIDIA RTX PRO 6000 Blackwell Workstation Edition de 96 GB GDDR7 cada una (SM120 / gb202), en un único host Linux x86-64 con P2P PCIe operativo (probado con driver 615.71.09; `flare doctor --gpus 0,1,2,3` limpio).
- VRAM: 81,95 GiB cargados por GPU más 12,50 GiB de presupuesto KV por GPU (50,0 GiB en flota); 110.085 páginas KV por GPU.
- Almacenamiento: ~540 GB (502 GiB) libres en NVMe local para el directorio del core; los ficheros mayores son `weights/engram-{0,1}-weights.safetensors` (~98,31 GB cada uno).
- RAM de host: no se especifica cifra concreta; se menciona la opción de tablas Engram en RAM o respaldadas en disco (~188,8 GiB).
- Descriptores de fichero: `ulimit -n 16384` o superior en servidor y cliente para C1024.
- No cabe en GPU de consumo: el paquete exige 4 GPU de 96 GB con arquitectura SM120.
- Despliegue: exclusivamente mediante Flare, compilado desde la rama `fernandaspets/hyperflare-inference@dp4-ep4-c1024-20261213` (commit `a860571e82ee5b1f7c28da31f2e08781410d35f1`), no desde `flare:release`. No es cargable con Transformers, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-DP4-EP4-C1024-FLARE (este) | No disponible | 1.048.576 tokens | Mixta MIT/Apache/BSD/NVIDIA CUDA | Solo con Flare en 4× RTX PRO 6000 Blackwell 96 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | No disponible | No disponible | MIT | Pesos estándar en Hugging Face, cargables con runtimes convencionales |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia total de Flare: los ficheros no se pueden cargar con Transformers, vLLM, SGLang ni llama.cpp, y requieren una build concreta de una rama no upstream (`dp4-ep4-c1024-20261213`), no `flare:release`.
- Hardware muy específico: solo 4× RTX PRO 6000 Blackwell 96 GB (SM120 / gb202) en un host Linux x86-64 con P2P PCIe; no hay soporte documentado para otras GPU.
- Licencia mixta (MIT, Apache, BSD y NVIDIA CUDA) con NOTICE propio: hay que revisar las condiciones antes de cualquier uso comercial, especialmente las cláusulas de NVIDIA CUDA.
- Idiomas soportados no documentados, por lo que no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no hay información publicada sobre evaluación de sesgos ni de fiabilidad del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación externa.
- La información disponible no detalla el número de parámetros ni los datos de entrenamiento, lo que dificulta estimar costes y comparar con alternativas.
- El tamaño del paquete (538,65 GB) y la necesidad de ~540 GB de NVMe local y 16.384 descriptores de fichero imponen requisitos operativos altos.

## Enlaces

- Hugging Face: https://huggingface.co/Fernanda24/DeepSeek-V4.1-Flash-1017-DP4-EP4-C1024-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de inferencia (rama dp4-ep4-c1024-20261213): https://github.com/fernandaspets/hyperflare-inference/tree/dp4-ep4-c1024-20261213
- Repositorio de recetas (rama dp4-ep4-c1024-20261213): https://github.com/fernandaspets/hyperflare-recipes/tree/dp4-ep4-c1024-20261213
- Runbook de build y benchmark: https://github.com/fernandaspets/hyperflare-recipes/blob/dp4-ep4-c1024-20261213/docs/dp4-ep4-c1024-runbook-20261213.md
- Fork de FlashInfer (kernels SM120): https://github.com/fernandaspets/flashinfer/tree/dp4-ep4-c1024-20261213
- NOTICE de licencias: https://huggingface.co/Fernanda24/DeepSeek-V4.1-Flash-1017-DP4-EP4-C1024-FLARE/blob/main/NOTICE
