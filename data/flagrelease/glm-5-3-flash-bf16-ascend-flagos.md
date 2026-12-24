# FlagRelease/GLM-5.3-Flash-BF16-ascend-FlagOS

## Resumen

FlagRelease/GLM-5.3-Flash-BF16-ascend-FlagOS es un paquete de pesos en BF16 del modelo GLM-5.3-Flash, publicado por la comunidad FlagOS y adaptado para su despliegue sobre aceleradores Huawei Ascend 910C. GLM-5.3-Flash es el primer modelo nativamente multimodal de la serie GLM-5 y segun la model card del autor combina 320.000 millones de parametros totales con 18.000 millones activados por token, lo que lo situa en la categoria de modelos MoE de frontera.

El modelo resuelve simultaneamente tareas de texto, codigo y vision, y la model card afirma que supera a GLM-5.2, obtiene 57 puntos en el Artificial Analysis Composite Intelligence Index y que su rendimiento en programacion se equipara al de Claude Opus 4.8 en la evaluacion interna Code-Bench de Z.ai. Esta version concreta del repositorio no es un checkpoint original, sino una adaptacion de dia 0 de FlagOS con validacion de precision y coherencia frente a la pila nativa de NVIDIA.

Su relevancia practica reside en la portabilidad: el repositorio incluye una imagen de contenedor FlagOS-Ascend, scripts de inferencia sobre SGLang 0.5.17 con backend Ascend y un conjunto de variables de entorno probadas sobre 16 NPU Ascend 910C. El repositorio pesa 642,7 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, con soporte declarado de chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE, tag `glm5_next`); multimodalidad nativa |
| Parametros totales | 321.323.031.390 (metadatos del Hub); 320B segun la model card |
| Parametros activos | 18B por token |
| Longitud de contexto | no disponible de forma explicita; el lanzamiento de SGLang usa `--max-total-tokens 344064` y `--chunked-prefill-size 4096` |
| Tipos de cuantizacion | BF16 (weights y KV cache en bfloat16); no se documentan otras precisiones en este repositorio |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (642,7 GB en el repositorio) |

## Arquitectura y entrenamiento

La model card describe GLM-5.3-Flash como un modelo de mezcla de expertos con 320B parametros totales y 18B activos por token, y como el primer modelo nativamente multimodal de la serie GLM-5. El tag del Hub `glm5_next` identifica la familia de arquitectura. El despliegue de referencia utiliza paralelismo tensorial y de expertos (`--tp-size 16 --ep-size 16`) con backend de all-to-all `deepep`, lo que confirma que el modelo se ejecuta como MoE disperso con enrutamiento entre expertos y cache KV en bfloat16.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La evaluacion incluida se limita a dos benchmarks multimodales comparados entre la pila nativa de NVIDIA y la pila FlagOS sobre Ascend. FlagOS declara adaptacion de dia 0, alineamiento de precision y validacion de despliegue para chips de nueve fabricantes: T-Head, NVIDIA, Moore Threads, Ascend, Hygon, MetaX, Tsingmicro, Kunlunxin y Sunrise.

## Capacidades

- Generacion de texto en chino e ingles.
- Procesamiento multimodal nativo, con evaluacion publicada en benchmarks de vision-lenguaje (MMBench en y MMStar).
- Razonamiento y generacion de codigo; la model card menciona paridad con Claude Opus 4.8 en la evaluacion interna Code-Bench de Z.ai.
- Capacidades agenticas y de razonamiento multi-paso segun la model card del autor.
- Inferencia servida mediante API compatible con OpenAI (`/v1/chat/completions`), lo que permite integrar tool calling del lado del cliente.
- No se documenta en la informacion disponible soporte explicito de audio, ni modos de pensamiento con etiquetas think.

## Casos de uso

- Despliegue en infraestructura Huawei Ascend: el repositorio ofrece una imagen de contenedor probada y scripts de arranque para 16 NPU Ascend 910C, lo que permite pasar de la descarga al servidor en minutos sin recompilar kernels.
- Inferencia multimodal en entornos con restricciones de proveedor: al estar validado sobre Ascend con la pila FlagOS, es adecuado para organizaciones que no pueden depender de GPU NVIDIA.
- Servicio de chat multiusuario: la configuracion de referencia admite 64 peticiones concurrentes, tamanos de lote de grafo CUDA de 64 y prefill fragmentado en bloques de 4096 tokens.
- Evaluacion comparativa de precisión entre pilas: el repositorio incluye metricas de consistencia frente al baseline NVIDIA, util para auditar la fidelidad numerica de la adaptacion antes de mover cargas de trabajo a produccion.
- Asistentes de codigo y generacion de software: el modelo declara rendimiento de frontera en programacion, orientado a tareas de autocompletado, refactorizacion y generacion de tests.
- Investigacion en modelos multimodales: los pesos en BF16 y la licencia Apache 2.0 facilitan experimentacion academica sobre benchmarks de vision-lenguaje.
- Analisis de documentos mixtos texto-imagen en chino e ingles, aprovechando la combinacion de contexto largo y capacidad visual.

## Benchmarks y rendimiento

Los unicos resultados disponibles en la informacion proporcionada son los de la model card del autor, que comparan la pila nativa de NVIDIA con la adaptacion de FlagOS sobre Ascend:

| Metrica | GLM-5.3-Flash-Nvidia-Origin | GLM-5.3-Flash-Ascend-FlagOS |
|---|---:|---:|
| MMBench_en | 92,6 | 92,0 |
| MMStar | 73,0 | 71,33 |

La model card afirma ademas 57 puntos en el Artificial Analysis Composite Intelligence Index. No se publican en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto o codigo.

## Requisitos de hardware

- VRAM/NPU equivalente para inferencia: en BF16, 321.323 millones de parametros implican aproximadamente 642 GB solo en pesos, mas cache KV; el repositorio ocupa 642,7 GB.
- Configuracion de referencia: 16 x Huawei Ascend 910C en paralelo, con `--tp-size 16 --ep-size 16`, `--mem-fraction-static 0.76`, `--max-total-tokens 344064` y `--max-running-requests 64`.
- No cabe en GPU de consumo: el peso en BF16 excede con holgura la memoria de una RTX 4090 (24 GB) o cualquier GPU consumer de 48 GB. Se requeririan cuantizaciones no publicadas en este repositorio para reducir el requisito.
- Opciones de despliegue documentadas: SGLang 0.5.17 con los componentes FlagTree 0.6.1, FlagGems 5.3.4 y sglang-fl 0.1.0 sobre CANN 9.0, driver 25.5.0 y openEuler 22.03 (LTS-SP4); la model card cita tambien vLLM como opcion general de la familia, pero la imagen publicada usa SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM-5.3-Flash (esta ficha) | 320B / 18B | no disponible | Apache 2.0 | Multimodal nativo; 57 en AA Composite Intelligence Index segun la model card |
| GLM-5.2 | no disponible | no disponible | no disponible | Segun la model card, superado por GLM-5.3-Flash |
| Claude Opus 4.8 | no disponible (propietario) | no disponible | propietaria | Referencia propietaria con la que la model card compara a GLM-5.3-Flash; homologa en AA Composite Intelligence Index (57) y en Code-Bench interno |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; el rendimiento en castellano u otros idiomas no esta validado en la informacion disponible.
- Los datos de benchmarks proceden de la model card del autor y de una evaluacion interna de Z.ai; no se ofrece reproducibilidad externa en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, aunque es un riesgo general en modelos de este tamano.
- Sesgos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion; el repositorio no anade clausulas adicionales visibles.
- Caveat de despliegue: esta version es especifica para Ascend 910C y la combinacion exacta de software (CANN 9.0, SGLang 0.5.17, FlagGems 5.3.4). Ejecutar con otras versiones de driver o SDK no esta garantizado.
- La configuracion de lanzamiento desactiva `radix-cache` y la reduccion de all-reduce personalizada, lo que puede limitar el rendimiento potencial en carga compartida.
- La lista de exclusion de operadores `SGLANG_FL_FLAGOS_BLACKLIST` contiene decenas de operadores que se ejecutan fuera de FlagGems; es una fuente potencial de divergencias numericas entre entornos.
- Alineamiento de precision: FlagOS reporta una ligera perdida frente al baseline NVIDIA en las dos metricas publicadas (0,6 puntos en MMBench_en y 1,67 en MMStar).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/GLM-5.3-Flash-BF16-ascend-FlagOS
- Baseline NVIDIA en FlagEval: https://flageval.baai.ac.cn/#/eval/detail?id=4078
- Descarga de pesos via ModelScope: `modelscope download --model FlagRelease/GLM-5.3-Flash-BF16-ascend-FlagOS --local_dir /public-flash/models/GLM-5.3-Flash-BF16`
- Imagen de contenedor FlagOS-Ascend: `harbor.baai.ac.cn/flagrelease-public/glm-5.3-flash-bf16-ascend001-gems5.3.4-tree0.6.1-cxnone-pluginnone-vllmnone-sglang0.5.17-sglangfl0.1.0-cp311-ptnpu210-cann90-a64-25.5.0:202608281251`
- No se proporcionan enlaces adicionales a papers, blogs o repositorios en la informacion disponible.
