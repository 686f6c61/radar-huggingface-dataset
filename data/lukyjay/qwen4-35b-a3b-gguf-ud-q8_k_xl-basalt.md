# lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal desarrollado por el equipo Qwen (Alibaba) con arquitectura MoE (mixture of experts) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. Esta ficha documenta una conversion comunitaria publicada por el usuario lukyjay, que transforma los pesos oficiales en formato GGUF `UD-Q8_K_XL` de Unsloth en un paquete nativo `.basalt` para el motor de inferencia Basalt v0.7.1, incorporando vision y decodificacion especulativa DFlash 2.

El paquete resultante esta orientado a ejecucion en una unica GPU (se menciona una RTX 5060 Ti de 16 GB como referencia del autor) apoyandose en RAM del sistema para los expertos enrutados y la tabla PLE. Incluye el proyector multimodal oficial en BF16 y un drafter de bloques DFlash 2 de RadixArk con 5 capas causales GQA. La licencia es Apache 2.0.

Es relevante porque demuestra un flujo completo de cuantizacion y empaquetado para un modelo MoE hibrido con atencion lineal (Gated DeltaNet) y atencion clasica (QSA), con contexto declarado de hasta 262.144 tokens en la configuracion de ejemplo. No obstante, los datos de rendimiento, idiomas y benchmarks no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 10 grupos de 4 capas (3 Gated DeltaNet + 1 QSA); 40 capas de tronco |
| Parametros totales | 35B (segun nombre del modelo; no disponible desglose exacto) |
| Parametros activos | ~3B (segun sufijo A3B; no confirmado en la informacion) |
| Longitud de contexto | 262.144 tokens en la configuracion de ejemplo; el KV cache admite 524.288 con `int8` |
| Tipos de cuantizacion | `Q8_0` para expertos enrutados y proyecciones densas; tabla PLE/n-gram en `Q8`; proyector vision en BF16; drafter en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete nativo del motor Basalt); origen GGUF `UD-Q8_K_XL` |
| Tamano del repo | 61,9 GB |
| Pipeline | image-text-to-text (vision habilitada) |
| Motor requerido | Basalt v0.7.1 o superior (GPU NVIDIA Blackwell) |
| Decodificacion especulativa | DFlash 2 block drafter (RadixArk), 5 capas GQA, BF16 |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es un transformer MoE hibrido con 40 capas de tronco organizadas en 10 grupos de 4: tres capas Gated DeltaNet (atencion lineal con estado recurrente) y una capa QSA (atencion clasica). Solo 10 de las 40 capas utilizan KV cache, lo que reduce drasticamente el coste de memoria en contextos largos. El modelo incorpora una tabla PLE (probablemente positional/lookup embedding o n-gram) de aproximadamente 20,3 GiB en `Q8`, y los expertos enrutados se mantienen en `Q8_0`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta conversion tampoco detalla innovaciones de entrenamiento; se limita al proceso de empaquetado. La innovacion tecnica destacable en este paquete es la integracion del drafter DFlash 2 para decodificacion especulativa en una sola GPU, junto con la eliminacion de la capa NextN (`blk.40.*`) para que el pack declare exactamente 40 capas de tronco compatibles con Basalt.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo (hasta 262.144 tokens en la configuracion documentada).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector multimodal oficial en BF16.
- Decodificacion especulativa mediante DFlash 2, que acelera la generacion en GPU unica.
- Modo de razonamiento configurable (`reasoning-effort`: high, xhigh) segun la configuracion del motor.
- Soporte de gramatica restringida (`grammar: true`) para salidas estructuradas.
- Cache de conversacion con slots y tamanos configurables.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo asistida: el autor menciona ejecutar QFN para revisiones de codigo junto a este modelo; con 262K de contexto se pueden cargar repositorios completos y mantener conversaciones largas sobre ellos.
- Analisis de documentos extensos con imagenes: al combinar vision y contexto largo, se pueden procesar informes, capturas o diagramas junto con texto de referencia en una sola sesion.
- Asistencia conversacional de contexto largo: la cache de conversacion (8 slots, 8.096 MiB en la configuracion del autor) permite reanudar dialogos sin recalcular el prefijo.
- Generacion estructurada de datos: con `grammar: true` se pueden forzar esquemas JSON o formatos fijos en pipelines de extraccion de informacion.
- Despliegue en estacion de trabajo con GPU de consumo: el paquete esta dimensionado para 16 GB de VRAM con `ple-io: ram`, lo que permite prototipado local sin cluster.
- Evaluacion de decodificacion especulativa: util para medir el impacto de DFlash 2 en latencia y throughput frente a generacion autoregresiva clasica.
- Procesamiento por lotes con contexto medio: con KV cache en `int8` a 512K se puede atender documentacion tecnica muy extensa en una sola GPU de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente aporta cifras de memoria: KV cache de ~2,6 GiB (`int8`) o ~5,2 GiB (`fp16`) a 256K de contexto, y ~5,2 GiB (`int8`) o ~10,3 GiB (`fp16`) a 512K. Para RAM del sistema se estiman ~47-52 GiB para expertos `Q8_0` y ~20,3 GiB para la tabla PLE.

## Requisitos de hardware

- VRAM estimada: el paquete esta pensado para 16 GB de VRAM con KV cache `fp16` a 256K (~5,2 GiB) y margen para expertos calientes; a 512K se recomienda `int8` (~5,2 GiB).
- RAM del sistema: ~47-52 GiB para expertos enrutados `Q8_0` mas ~20,3 GiB de tabla PLE con `ple-io: ram`; se recomienda disponer de 64-96 GB libres. Con menos RAM, cambiar `ple-io` a `direct`.
- GPU recomendadas: NVIDIA Blackwell (requisito del motor Basalt v0.7.1); el autor lo ejecuta en una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 16 GB con apoyo de RAM del sistema.
- Opciones de despliegue: Basalt v0.7.1 o superior (unico motor documentado para este paquete). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La model card advierte que los packs autoconvertidos son mas lentos que los oficiales, que no hay kernels MoE planificados por dispositivo para expertos `Q8_0` y que se mueven aproximadamente el doble de bytes por experto enrutado por PCIe frente a NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este pack, Basalt) | 35B totales / ~3B activos | 262.144 (hasta 524.288 con int8) | `.basalt` | Apache 2.0 | Vision + DFlash 2; requiere Basalt y GPU Blackwell |
| Qwen4-35B-A3B `UD-Q8_K_XL` (Unsloth, GGUF) | 35B totales / ~3B activos | no disponible | GGUF | Apache 2.0 | Pesos de origen sin drafter ni empaquetado Basalt |
| Qwen3.8-FN `UD-Q5_K_XL` (Basalt, mencionado por el autor) | no disponible | 262.144 | `.basalt` | no disponible | Usado por el autor para revisiones de codigo; `reasoning-effort: xhigh` |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks, idiomas soportados y capacidades de tool calling no estan documentados; no deben asumirse.
- El pack es una conversion comunitaria, no oficial; el propio autor advierte de menor rendimiento que los packs oficiales de Basalt.
- Requiere GPU NVIDIA Blackwell y el motor Basalt v0.7.1 o superior; no es portable a otros motores sin reconversion.
- El consumo de RAM es elevado (~47-52 GiB para expertos mas ~20,3 GiB de PLE) si se usa `ple-io: ram`.
- La capa NextN fue eliminada (`41 -> 40`), lo que puede afectar a funcionalidades que dependian de ella.
- Los expertos enrutados en `Q8_0` no disponen de kernels MoE planificados por dispositivo, con impacto en latencia.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del drafter DFlash 2 por separado.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta; no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Conversion previa de referencia: https://huggingface.co/samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt
