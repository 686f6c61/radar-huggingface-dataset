# jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202

## Resumen

WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202 es un core de despliegue derivado de Qwen/Qwen3.8-Flash-Next, publicado por el usuario jcartu dentro de la coleccion WARMIND de checkpoints locales para GPUs NVIDIA RTX PRO 6000 Blackwell (gb202, sm_120). No es un modelo entrenado desde cero: es un empaquetado de pesos cuantizados en 8 bits (herencia de la ruta NVFP4/MXFP8-CSF-QAD de Local Inference Lab) mas un sidecar de steering de 990.928 bytes que permite aplicar o desactivar la modificacion WARMIND por peticion HTTP mediante `core_parameters`.

Su interes tecnico esta en la infraestructura de servicio, no en una mejora de capacidades del modelo base. El core se exporta con el runtime Flare (NVIDIA hyperflare-inference, main posterior a v0.5.3) y las recetas hyperflare-recipes, e incluye tres variantes de tensor parallelism (TP1, TP2 y TP4) con concurrencia maxima nominal de 16, 16 y 32 peticiones respectivamente. Ademas incorpora un kernel Triton fusionado para el steering, compresion de KV en GPU sin perdida (codec GKV1) y kernels de prefill especificos para SM120.

El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal, aunque la model card no detalla las capacidades de vision. El repositorio ocupa 379,4 GB, un tamano que refleja el almacenamiento de pesos canonicos TP1 mas derivaciones y excepciones de pesos para TP2/TP4, no el modelo en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-Flash-Next; el repositorio describe el runtime Flare, no la arquitectura interna) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit; pesos derivados de NVFP4/MXFP8-CSF-QAD (formato CSF) |
| Idiomas soportados | no disponibles |
| Licencia | lil-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors; runtime Flare con `initial-state`, `flare.derivations` y `weights/exceptions/gb202-tp{2,4}` |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura, datos de entrenamiento, numero de tokens ni proceso de alineacion (RLHF/DPO) del modelo base. Lo que describe es la capa de despliegue: un core Flare exportado desde `main` (`17961ccd`, posterior a v0.5.3) combinado con recetas `hyperflare-recipes` `main` (`d248db65`). El core almacena los pesos canonicos TP1 y genera bajo demanda los payloads TP2 y TP4 mediante `flare.derivations` (34.187.932 bytes, 294 recetas) y el directorio `weights/exceptions/gb202-tp{2,4}`; `flare download` y `flare run` materializan esas variantes en la cache del core durante la adquisicion.

Las innovaciones tecnicas documentadas son de inferencia: prefill reescrito para SM120 con DMA por filas solapado, ultima capa QSA no terminal solo en cache, cola post-atencion de fila unica en prefill terminal no puntuado y kernels Triton fusionados para PLE, `combine_norm` y down-proj/gate de hyperconnection; compresion de KV en GPU sin perdida (`kv_codec_gpu.cubin`, flag `--lossless-kv-compression gpu`) en la frontera entre VRAM y cache de prefijo en DRAM; y un kernel Triton fusionado de steering que sustituye la ruta PyTorch FP32 anterior, con passthrough bit-exacto en `0.0` sin carga de bases y sin colectivos TP adicionales en la ruta de steering. El runtime incluye `AsyncTransfer`, muestreo `PreparedSampling` en un solo lanzamiento con FlashInfer y eviccion de cache de prefijo con doble turnover.

## Capacidades

- Generacion de texto y de imagen-a-texto segun el pipeline declarado (`image-text-to-text`); el detalle de capacidades de vision no esta documentado en la informacion disponible.
- Steering por peticion: el valor `0.0` sirve el modelo base sin modificar y `1.0` aplica el steering WARMIND completo, conmutables en cada peticion HTTP via `core_parameters` sin reiniciar Flare ni duplicar el modelo en disco.
- Variante "abliterated" y "uncensored" segun las etiquetas del repositorio, es decir, pesos con las direcciones de rechazo suprimidas.
- Despliegue multi-GPU con tensor parallelism TP1, TP2 y TP4 sobre NVIDIA RTX PRO 6000 Blackwell (gb202, sm_120).
- Concurrencia maxima nominal de 16 peticiones en TP1 y TP2, y 32 en TP4.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues y modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en GPU Blackwell: el core esta optimizado para sm_120 con kernels de prefill Triton especificos, por lo que resulta adecuado para desplegar el modelo base en RTX PRO 6000 con `flare run` y alias de modelo `Qwen3.8-Flash-Next`.
- A/B testing de comportamiento en produccion: al poder alternar steering `0.0` y `1.0` por peticion HTTP, se pueden comparar respuestas con y sin la modificacion WARMIND sobre el mismo trafico sin levantar dos instancias ni duplicar el almacenamiento de pesos.
- Escalado horizontal por tensor parallelism: las ramas `gb202-tp2` y `gb202-tp4` permiten repartir el modelo entre 2 y 4 GPUs SM120, util cuando la concurrencia requerida supera las 16 peticiones simultaneas del despliegue TP1.
- Pipelines con contexto largo y cache de prefijo: la compresion KV en GPU sin perdida (`--lossless-kv-compression gpu`) reduce el consumo de VRAM en la frontera con la cache de prefijo en DRAM, util en cargas con prefijos compartidos repetidos.
- Inferencia con cuantizacion de 8 bits en memoria: al derivar de pesos NVFP4/MXFP8-CSF-QAD, el core reduce la huella de memoria frente a pesos de mayor precision, aunque el tamano exacto en VRAM no esta documentado.
- Evaluacion de modelos sin filtros de rechazo: las etiquetas "abliterated" y "uncensored" indican que el checkpoint esta pensado para investigacion sobre comportamiento de rechazo y alineacion, no para despliegues comerciales orientados al publico general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA RTX PRO 6000 Blackwell (gb202, sm_120). Las variantes TP1, TP2 y TP4 requieren 1, 2 y 4 GPUs SM120 respectivamente (`--gpus 0`, `--gpus 0,1`, `--gpus 0,1,2,3`).
- VRAM estimada: no disponible. El repositorio ocupa 379,4 GB en disco, pero ese tamano incluye pesos canonicos TP1, derivaciones y excepciones de pesos, y no equivale a la VRAM necesaria en inferencia.
- Compatibilidad con GPU de consumo: no disponible. El core esta construido para sm_120 y kernels Triton especificos de esa arquitectura; no se documenta soporte para A100, H100 ni RTX 4090.
- Despliegue: runtime Flare (`flare download`, `flare run`, `flare inspect --tensor-parallel 2/4`), con FlashInfer (`5a8ceed8` y `local-inference-lab/flashinfer#206`) y kernels cubin embebidos (`kv_codec_gpu.cubin`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia maxima nominal: 16 peticiones en TP1 y TP2, 32 en TP4.
- Latencia y throughput: no disponibles. La model card menciona smokes en vivo sobre SM120, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202 | no disponible | no disponible | lil-license-1.0 | Hugging Face, 0 descargas, 2 likes | Core Flare para sm_120 con steering por peticion |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Hugging Face (modelo base) | Modelo original sin cuantizar ni steering |
| local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD | no disponible | no disponible | Local Inference Lab License 1.0 | Hugging Face | Base cuantizada NVFP4/MXFP8-CSF-QAD sobre la que se construye este core |
| jcartu/WARMIND-1017-DUO-FLARE-gb202 | no disponible | no disponible | no disponible | Hugging Face | Otro core DUO de la misma coleccion WARMIND |

Los datos de parametros, contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: `lil-license-1.0` (Local Inference Lab License 1.0) con obligacion de atribucion a Local Inference Lab, Inc.; las condiciones exactas de uso comercial deben consultarse en el fichero LICENSE del repositorio.
- El modelo esta marcado como "abliterated" y "uncensored": los pesos tienen suprimidas las direcciones de rechazo, lo que aumenta el riesgo de generar contenido inapropiado y lo hace inadecuado para productos expuestos a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una cuantizacion de 8 bits de un modelo base, puede degradar la fidelidad respecto al original, aunque no se publican evaluaciones.
- Acoplamiento de hardware: el core depende de sm_120 (RTX PRO 6000 Blackwell) y de kernels Triton y cubin especificos; no hay evidencia de funcionamiento en otras arquitecturas.
- La vista combinada `@gb202`/`@main` solo se sirvio en vivo con TP1 en esta release; la evidencia de TP2 y TP4 proviene de las ramas independientes.
- `flare inspect --tensor-parallel 2/4` sobre el directorio crudo informa de ubicaciones de payload ausentes por diseno, ya que los payloads TP2/TP4 se materializan durante la adquisicion.
- Cambio de alias rompedor: el id de modelo servido por defecto es ahora `Qwen3.8-Flash-Next`; los clientes que pidan `WARMIND-Qwen3.8-Flash-Next-DUO` deben ajustar su configuracion.
- Idiomas soportados no documentados; el comportamiento multilingue no puede evaluarse con la informacion disponible.
- Repositorio con 0 descargas y 2 likes: no hay evidencia de uso en produccion ni de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base cuantizada: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- Coleccion WARMIND SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Steering Sidecar: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar
- WARMIND 1.3 DUO: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Recetas Flare: https://github.com/local-inference-lab/hyperflare-recipes
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
