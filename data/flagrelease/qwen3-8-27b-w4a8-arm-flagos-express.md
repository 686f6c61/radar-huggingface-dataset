# FlagRelease/Qwen3.8-27B-W4A8-arm-FlagOS-Express

## Resumen

Qwen3.8-27B-W4A8-arm-FlagOS-Express es una distribucion cuantizada del modelo vision-lenguaje Qwen3.8-27B de Alibaba, publicada por la comunidad FlagOS (Zhongzhi) bajo el identificador FlagRelease. Su proposito no es presentar un modelo nuevo, sino ofrecer una version de pesos de 4 bits (W4A8) optimizada para inferencia en CPU ARM, concretamente en plataformas Apple Silicon, mediante el runtime FlagOS para macOS. El repositorio contiene unicamente los pesos cuantizados en formato compressed-tensors (GPTQ empaquetado, grupo de 128), mientras que el runtime de inferencia se distribuye por separado a traves de GitHub.

El modelo subyacente es Qwen3.8-27B, un VLM de la familia Qwen3.5, segun el tag `qwen3_5` del repositorio. La ficha tecnica se centra en la variante cuantizada: un checkpoint de 6.240.231.632 parametros almacenados (correspondientes a los pesos empaquetados en 4 bits del modelo de 27B nominales), con un tamano de repositorio de 19,4 GB. La ruta de inferencia validada es exclusivamente texto: vision y MTP (multi-token prediction) estan desactivados en la configuracion publicada.

La relevancia de esta publicacion radica en que extiende la adaptacion de los ultimos modelos Qwen a plataformas ARM de borde, algo que FlagOS presenta como primicia. El runtime empaquetado incluye Python 3.11, PyTorch, vLLM 0.20.2, flagtree-cpu, FlagGems, vLLM-Plugin-FL y libtriton_jit, y ha sido validado en un Apple M5 Pro con 64 GiB de memoria unificada, sin uso de Metal ni offload a GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia Qwen3.5); ruta de inferencia publicada solo texto |
| Parametros totales | 6.240.231.632 (pesos empaquetados W4A8 del modelo Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa `--max-model-len 1024`) |
| Tipos de cuantizacion | GPTQ W4A8, group size 128, formato packed compressed-tensors; activaciones INT8 dinamicas por token; `lm_head` en BF16 (preparado como W8A8 por el runtime) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors, GPTQ packed W4A8 G128) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.8-27B, un modelo vision-lenguaje de la familia Qwen3.5. La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimension oculta, mecanismo de atencion ni configuracion del encoder visual), por lo que esos datos quedan como no disponibles. Lo que si se especifica es la transformacion aplicada: cuantizacion GPTQ de pesos a 4 bits con grupo de 128 y empaquetado en formato compressed-tensors, con activaciones cuantizadas dinamicamente a INT8 por token. El `lm_head` se mantiene en BF16 en el checkpoint y el runtime lo prepara como W8A8.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de esta publicacion no esta en el modelo sino en el stack de despliegue: el runtime FlagOS para macOS ARM ejecuta los kernels de produccion G128 mediante instrucciones Arm SDOT/I8MM, detecta SME2 pero no lo utiliza en los kernels de produccion, y opera exclusivamente en CPU sin Metal, Docker ni maquina virtual. La adaptacion multi-chip de FlagOS cubre 11 aceleradores (T-Head, NVIDIA, Moore Threads, MetaX, Kunlunxin, Ascend, Hygon, Iluvatar CoreX, Tsingmicro, Enflame y Sunrise), con soporte FP8 en NVIDIA y Moore Threads y BF16 en el resto; esta variante ARM es la extension a borde.

## Capacidades

- Generacion de texto y razonamiento en la ruta de inferencia publicada (solo texto; vision y video desactivados mediante `--limit-mm-per-prompt '{"image":0,"video":0}'`).
- Parsing de razonamiento mediante `--reasoning-parser qwen3`, lo que implica soporte de modo de razonamiento con etiquetas think en el modelo base.
- Servido compatible con la API de OpenAI a traves de `vllm serve`, con nombre de modelo configurable (`--served-model-name qwen38`).
- Inferencia en CPU ARM nativa (Apple Silicon) sin aceleracion GPU.
- Capacidades multimodales del modelo base (vision y video) presentes en los pesos pero no habilitadas en esta configuracion de runtime.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles Apple Silicon: el runtime validado en M5 Pro con 64 GiB permite ejecutar un modelo de 27B nominales cuantizado a 4 bits en CPU, sin GPU ni Metal, util para desarrollo offline y prototipado en maquina local.
- Servicio de texto autoalojado con API compatible OpenAI: `vllm serve` expone un endpoint estandar que se puede consumir desde aplicaciones existentes sin cambios de cliente, con el parser de razonamiento qwen3 activado.
- Evaluacion de modelos Qwen en hardware ARM de borde: sirve como banco de pruebas para medir viabilidad de despliegue de modelos grandes cuantizados en plataformas ARM antes de comprometerse con hardware dedicado.
- Procesamiento por lotes de baja concurrencia: con `--max-num-seqs 1` y `--enforce-eager`, el perfil esta pensado para cargas de una sola peticion, adecuado para tareas de generacion de texto secuenciales y no para alta concurrencia.
- Reproduccion de benchmarks de cuantizacion: el repositorio de runtime incluye un directorio de benchmarks con el protocolo y las mediciones retenidas, util para comparar kernels W4A8 en ARM frente a otras implementaciones.
- Base para adaptaciones multi-chip: dado que FlagOS publica adaptaciones para 11 aceleradores, este checkpoint sirve como referencia de precision alineada para validar despliegues en Ascend, Hygon, Kunlunxin u otras plataformas con BF16.
- Integracion en pipelines de CI para validacion de cuantizacion: el instalador con checksums SHA-256 por partes y el build reproducible desde `sources.lock.json` permiten automatizar la verificacion de artefactos en entornos de integracion.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al rendimiento de inferencia del runtime en Apple M5 Pro (18 nucleos de CPU, 64 GiB de memoria unificada, 307 GB/s de ancho de banda), con prompt de 512 tokens y 128 tokens generados, batch size 1:

| Carga de trabajo | Rendimiento |
|---|---:|
| Prefill, pp512 | 74,93 tokens/s |
| Decode, tg128 | 12,73 tokens/s |
| Decode TPOT | 78,55 ms |
| Tiempo extremo a extremo, pp512 + tg128 | 16,81 s |
| Throughput total de la carga, 640 tokens | 38,07 tokens/s |

El throughput total se calcula como 640 tokens divididos por el tiempo extremo a extremo y no equivale a la tasa de decodificacion pura. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuracion validada, que es CPU-only. El repositorio ocupa 19,4 GB, por lo que se necesita al menos ese espacio en disco mas margen para el runtime.
- Memoria del sistema: el entorno validado dispone de 64 GiB de memoria unificada en Apple M5 Pro; no se especifica el minimo requerido.
- GPU recomendadas: ninguna para esta variante; el runtime desactiva Metal y el offload a GPU. Para otras variantes de FlagOS, NVIDIA y Moore Threads soportan despliegue en FP8 y el resto en BF16.
- Cabe en GPU de consumo: la variante ARM no esta pensada para GPU. Para el modelo completo en otras plataformas, no disponible.
- Opciones de despliegue: runtime FlagOS para macOS ARM (instalador prebuilt o build desde fuente), `vllm serve` 0.20.2 con vLLM-Plugin-FL, flagtree-cpu, FlagGems y libtriton_jit. Pesos descargados via ModelScope.
- Latencia y throughput: prefill 74,93 tokens/s, decodificacion 12,73 tokens/s, TPOT 78,55 ms, throughput total 38,07 tokens/s en el entorno validado.
- Restriccion de ruta: el directorio de instalacion no puede contener espacios porque el sampler de CPU de PyTorch Inductor no compila con rutas que incluyan espacios en blanco.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones completas del modelo base que permitan una comparacion rigurosa con alternativas. La informacion proporcionada no incluye resultados frente a otros modelos de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-W4A8-arm-FlagOS-Express | 6.240.231.632 (empaquetados) | no disponible | no disponible | Hugging Face y ModelScope |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ruta de inferencia validada es exclusivamente texto: vision y MTP estan desactivados, por lo que no se pueden usar las capacidades multimodales del modelo base con esta configuracion.
- La configuracion de ejemplo limita `--max-model-len` a 1024 tokens y `--max-num-seqs` a 1; el rendimiento con contextos largos o concurrencia mayor no esta validado.
- El runtime esta validado unicamente en Mac17,9 / Apple M5 Pro / 64 GiB; otros modelos de Apple Silicon no estan cubiertos por la validacion publicada.
- La version del runtime es 0.1.0-alpha.1, una release de desarrollador con posibles inestabilidades.
- El instalador requiere descargar nueve partes verificadas con checksum; la integridad depende de verificar correctamente los SHA-256 antes de ejecutar.
- La ruta de instalacion no puede contener espacios por una limitacion de PyTorch Inductor.
- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen3.8-27B antes de usarlo en produccion.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en la documentacion proporcionada.
- El repositorio tiene 17 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- El identificador del repositorio en ModelScope aparece intencionadamente en blanco en la model card, lo que puede complicar la descarga si no se resuelve desde el propio repositorio de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-27B-W4A8-arm-FlagOS-Express
- Repositorio del runtime FlagOS para macOS: https://github.com/kevinzs2048/flagos-macos-runtime
- Directorio de benchmarks del runtime: https://github.com/kevinzs2048/flagos-macos-runtime/tree/v0.1.0-alpha.1/benchmarks
- Guia de compilacion del runtime: https://github.com/kevinzs2048/flagos-macos-runtime/blob/v0.1.0-alpha.1/BUILDING.md
- Release del instalador: https://github.com/kevinzs2048/flagos-macos-runtime/releases/download/v0.1.0-alpha.1
