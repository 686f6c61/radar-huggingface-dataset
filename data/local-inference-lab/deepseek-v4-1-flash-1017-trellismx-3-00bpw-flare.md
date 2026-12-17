# local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE es un paquete de ejecución multimodal publicado por local-inference-lab sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. No se distribuyen los pesos cuantizados en bruto, sino un núcleo de runtime firmado y empaquetado para el motor de inferencia Flare (Hyperflare), el runtime nativo en Rust de NVIDIA para GPUs Blackwell. El paquete comprime el modelo a 3.000 bits por peso (bpw) en formato Hybrid TrellisMX (3.039 bpw con escalas CSF en línea sin pérdida), preservando los 384 expertos enrutados por capa (sin poda) y la visión multimodal completa en un único núcleo `gb202` de 434,17 GiB.

La relevancia del paquete reside en su enfoque de despliegue: un mismo conjunto de pesos compartidos (LCM=6) sirve para configuraciones TP=1, TP=2 y TP=3 sin duplicación, con modos de descarga en cascada (tiered offload) hacia RAM del host y NVMe. Esto permite ejecutar un modelo MoE multimodal de gran tamaño en estaciones de trabajo con 1, 2 o 3 GPUs de 96 GB (por ejemplo, RTX PRO 6000 Blackwell), con soporte de hasta 32 peticiones concurrentes y caché KV de decenas de millones de tokens.

Es importante señalar que este repositorio no es un checkpoint estándar: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo. Solo es utilizable con el runtime Flare en su versión `v0.7.4` o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text); número de capas y dimensión no disponibles |
| Parametros totales | No disponible (pesos empaquetados: 434,17 GiB a 3,000 bpw; expertos MoE ~190 GiB) |
| Parametros activos | No disponible (384 expertos enrutados por capa, sin poda) |
| Longitud de contexto | No disponible de forma explícita; el runtime reporta cachés KV de hasta 28,69M tokens y prefill de 128K tokens |
| Tipos de cuantizacion | Hybrid TrellisMX 3.000 bpw (3.039 bpw con escalas CSF); formatos referenciados: e2m1, e4m3, mxfp8, nvfp4, fp8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Núcleo de runtime Flare firmado (revisión `gb202`); no compatible con safetensors/GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek (familia V4.1-Flash) con 384 expertos enrutados por capa, todos ellos preservados tras la cuantización. El paquete aplica una destilación consciente de cuantización de rango completo (QAD-v5) para mantener la calidad tras comprimir a 3.000 bpw con el esquema Hybrid TrellisMX, que combina formatos de baja precisión (e2m1, e4m3, mxfp8, nvfp4) con escalas CSF en línea sin pérdida.

La innovación principal del paquete no está en el entrenamiento sino en el runtime: un núcleo único `gb202` con pesos canónicos compartidos (LCM=6) que sirve para TP=1, TP=2 y TP=3 sin duplicación, con offload en dos niveles (VRAM → RAM del host → NVMe), colocación disjunta de expertos en RAM para eliminar el thrashing de NVMe en hosts de 128–192 GiB, y kernels SM120 optimizados (referencias flashinfer #444, #476–#480, #381). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala (384 expertos por capa).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`); la model card reporta Vision 12/12 PASS en las pruebas del runtime.
- Inferencia de alta concurrencia: hasta `--max-concurrency 32` con chunks de prefill de 12.288 tokens y muestreo paralelo de vocabulario.
- Contexto largo: cachés KV de hasta 28,69M tokens (71,5 GiB) en TP=3 con pool, y prefill de 128K tokens.
- Despliegue multi-GPU con tensor parallelism (TP=1, TP=2, TP=3) y offload jerárquico a RAM del host.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking, audio ni multilingüismo explícito.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imagen y texto y mantiene cachés KV de millones de tokens, lo que permite conversaciones multi-turno muy largas con historial extenso y adjuntos visuales en un solo servidor.
- Procesamiento documental con imágenes: extracción y razonamiento sobre documentos escaneados o capturas, aprovechando el pipeline image-text-to-text y el prefill de 128K tokens para páginas largas.
- Servicio de inferencia de alto rendimiento: con TP=3 residente en 3× 96 GB se alcanzan 2.094–2.166 tok/s sostenidos a C=32, adecuado para APIs internas con decenas de usuarios concurrentes.
- Despliegue en estaciones de trabajo de 128–192 GiB de RAM: el modo TP=2 con offload disjunto ejecuta el modelo completo (expertos en VRAM + RAM, 0 GB de lecturas MoE en NVMe) con 829–922 tok/s a C=16, útil para equipos sin clúster dedicado.
- Análisis de contexto masivo: la caché KV de 28,69M tokens en TP=3 pool permite indexar y consultar corpus muy grandes (miles de snapshots) sin reiniciar el servidor.
- Evaluación de cuantización extrema: investigadores que estudian el impacto de 3 bpw con QAD en modelos MoE pueden comparar el paquete frente al modelo base en tareas de visión y texto.
- Prototipado con una sola GPU de 96 GB: el modo TP=1 con offload en RAM ofrece 5,80M tokens de KV y 150–180 tok/s a C=16, suficiente para desarrollo y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de runtime del propio paquete:

| Configuracion | KV cache | Prefill 128K | Decode C=1 | Decode C=16 | Decode C=32 |
|---|---|---|---|---|---|
| TP=3 residente (3× 96 GB) | 51,1 GiB (20,45M tokens) | 51,4K tok/s | 323 tok/s | 1.510 tok/s | 2.094–2.166 tok/s |
| TP=3 pool (`--pool-vram 60G`) | 71,5 GiB (28,69M tokens) | 24,6K tok/s | 314,7 tok/s | 1.257–1.290 tok/s | no disponible |
| TP=2 pool (2× 96 GB, 128 GiB RAM) | 13,8 GiB (8,27M tokens) | 19,9K tok/s | 201,4 tok/s | 840,9 tok/s | no disponible |
| TP=2 pool (2× 96 GB, 192 GiB RAM) | 13,6 GiB (8,13M tokens) | 20,0K tok/s | 199,8 tok/s | 829,4 tok/s | no disponible |
| TP=1 pool (1× 96 GB) | 4,9 GiB (5,80M tokens) | 11,2K tok/s | no disponible | 150–180 tok/s | no disponible |

## Requisitos de hardware

- VRAM: el núcleo completo ocupa 434,17 GiB; con TP=3 residente se reparte en 3 GPUs de 96 GB. En modos pool, el VRAM fijo es de 12,72 GiB/GPU (TP=2), 9,53 GiB/GPU (TP=3) y 20,49 GiB (TP=1), más el pool configurable.
- GPUs recomendadas: GPUs Blackwell SM120 de 96 GB (RTX PRO 6000 Blackwell); el runtime está etiquetado para `gb202`. No se documenta soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo; el requisito mínimo documentado es 1× 96 GB con offload a RAM del host.
- RAM del host: 128 GiB o 192 GiB para TP=2 con `--pool-ram 60G`/`120G`; 256+ GiB para el modo RAM Engram.
- Opciones de despliegue: exclusivamente el runtime Flare (`ghcr.io/local-inference-lab/flare:release` v0.7.4). No compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni SGLang.
- Latencia y throughput: ver tabla de benchmarks; el modo TP=3 residente supera 2.100 tok/s a C=32 incluso con contexto de 128K.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE multimodal de gran escala cuantizado a ~3 bpw) ni resultados que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Formato propietario: solo carga en el runtime Flare; no es un checkpoint estándar y no se publican los pesos cuantizados en bruto ni los scripts de cuantización.
- Licencia MIT del paquete, pero el uso comercial efectivo depende del runtime Flare y de la licencia del modelo base DeepSeek-V4.1-Flash-1017, no detallada aquí.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay benchmarks de calidad publicados para este paquete cuantizado que permitan acotarlo.
- La cuantización a 3 bpw con QAD puede degradar tareas sensibles a precisión; la model card solo reporta Vision 12/12 PASS.
- Requisitos de hardware muy específicos (Blackwell SM120 de 96 GB); no hay soporte documentado para generaciones anteriores.
- Los datos de rendimiento provienen del autor y no han sido verificados de forma independiente.
- El repositorio ocupa 466,2 GB; la descarga y el despliegue requieren infraestructura significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE
- Revisión `gb202`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pull request de recetas Hyperflare #385: https://github.com/local-inference-lab/hyperflare-recipes/pull/385
- Imagen del runtime Flare: ghcr.io/local-inference-lab/flare:release (v0.7.4)
