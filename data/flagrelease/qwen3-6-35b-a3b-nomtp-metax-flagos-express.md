# FlagRelease/Qwen3.6-35B-A3B-nomtp-metax-FlagOS-Express

## Resumen
Qwen3.6-35B-A3B-nomtp-metax-FlagOS-Express es una variante de despliegue del modelo Qwen3.6-35B-A3B-nomtp, un modelo MoE disperso totalmente abierto de 35.951.822.704 parametros totales y aproximadamente 3.000 millones de parametros activos, desarrollado por el proyecto Qwen y adaptado el dia 0 a chips MetaX por la comunidad Zhongzhi FlagOS (repositorio FlagRelease). El modelo original esta pensado para tareas de codigo agentico, razonamiento y percepcion multimodal.

La relevancia de esta publicacion reside en que ofrece una integracion lista para usar sobre el stack FlagOS (FlagTree, FlagGems, FlagCX y vllm-plugin-fl) con un contenedor de inferencia preconfigurado para GPUs MetaX C550 de 64 GB en configuracion de dos tarjetas con tensor-parallel igual a 2, ademas de scripts de servicio compatibles con la API de OpenAI y una guia de integracion con AnythingLLM.

El repositorio contiene los pesos en BF16 repartidos en 21 shards safetensors con un tamano de 71,9 GB, una longitud de contexto configurada de 65.536 tokens y licencia Apache 2.0, con soporte de idiomas declarado para chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (tipo `qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 (~35,95 B) |
| Parametros activos | ~3 B (especificacion del modelo original) |
| Longitud de contexto | 65.536 tokens (valor usado en el script de servicio; maximo nativo no disponible) |
| Tipos de cuantizacion | BF16 (pesos publicados en bfloat16); no se documentan cuantizaciones adicionales |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (21 shards, index total_size 71,90 GB) |
| Tamano del repositorio | 71,9 GB |
| Hardware de referencia | MetaX C550 64 GB x 2 (TP=2) |
| Stack de inferencia | vLLM con vllm-plugin-fl sobre FlagOS (FlagTree 0.7.0+metax3.6, FlagGems, plugin-FL 0.5.0-dev) |
| Compatibilidad de API | Endpoint `/v1/chat/completions` compatible con OpenAI, texto e imagen |
| Fecha de creacion / actualizacion | 2026-04-15 / 2026-12-24 |
| Descargas / likes en el Hub | 37 / 0 |

## Arquitectura y entrenamiento
El modelo base es un MoE disperso (`qwen3_5_moe` en los metadatos del Hub) con unos 35,95 mil millones de parametros totales de los cuales aproximadamente 3 mil millones se activan por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El paquete publicado mantiene los pesos en BF16 sin requantizar y conserva el chat template especifico del modelo (`chat_template.jinja`), cargado de forma explicita por el script de vLLM.

Esta ficha corresponde a la adaptacion de ejecucion para aceleradores MetaX, no al entrenamiento del modelo. La comunidad FlagOS ha realizado una adaptacion «dia 0» cruzada entre chips mediante su stack unificado de software: compilador FlagTree, biblioteca de operadores universales FlagGems, biblioteca de comunicacion FlagCX y el plugin `vllm-plugin-fl` para vLLM, con el framework de entrenamiento e inferencia FlagScale como base. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos detalles corresponden a la model card original de Qwen y no aparecen en la informacion disponible.

## Capacidades
- Generacion de texto en chino e ingles con modo conversacional multi-turno mediante el endpoint compatible con OpenAI.
- Razonamiento de nivel avanzado, con resultados declarados en GPQA Diamond (76,26) y ERQA (59) sobre la variante FlagOS-Metax.
- Capacidades de codigo agentico, segun la model card del modelo original, comparables a las de modelos densos de mayor tamano como Qwen3.5-27B y Gemma4-31B.
- Percepcion multimodal de entrada: el script de invocacion de imagen envia contenido de tipo `image_url` codificado en base64, lo que confirma soporte de entrada de imagen en el servi
- Evaluacion de comprension multimodal en los benchmarks MMBench_en (91,0 frente a 91,6 del baseline NVIDIA) y MMStar (76,47 frente a 78,93).
- Servicio mediante vLLM con configuracion de grafo CUDA capturado para tamanos de lote 8, 16 y 32, lo que sugiere soporte de procesamiento por lotes y despliegue como servidor dedicado.
- Integracion documentada con AnythingLLM como cliente de escritorio para conversacion directa con el modelo servido.
- Tool calling / function calling: no se documenta de forma explicita en la informacion disponible para esta variante.

## Casos de uso
- Atencion al cliente automatizada en chino e ingles: el modelo puede gestionar conversaciones multi-turno con un contexto configurado de 65.536 tokens, suficiente para historicos largos de sesion o documentacion de producto inyectada en el prompt.
- Generacion y revision de codigo en pipelines de desarrollo: la capacidad declarada de codigo agentico y su ventana de contexto permiten procesar repositorios medianos o diffs extensos para revisar cambios y sugerir parches.
- Analisis de documentos con imagenes: el soporte de entrada multimodal permite extraer texto o describir capturas de pantalla, diagramas y fotografias enviadas por el usuario a traves del endpoint `image_url`.
- Despliegue en entornos con aceleradores no NVIDIA: esta variante esta adaptada y validada sobre dos GPUs MetaX C550 de 64 GB y se distribuye como imagen Docker lista, lo que permite poner en marcha el modelo en minutos sin portar manualmente el stack.
- Servidor unificado compatible con OpenAI: cualquier cliente que consuma la API de OpenAI puede apuntar a `http://localhost:8000/v1/chat/completions` y usar el modelo sin reescribir codigo de integracion.
- Asistente de escritorio para uso interno: la guia de AnythingLLM describe una ruta de instalacion y configuracion para dar acceso conversacional al modelo a usuarios no tecnicos dentro de una organizacion.
- Evaluacion y investigacion comparativa: el repositorio incluye resultados de MMBench_en, MMStar, GPQA_Diamond y ERQA comparados con el baseline NVIDIA, lo que facilita validar la consistencia numerica entre stacks.

## Benchmarks y rendimiento

| Benchmark | Qwen3.6-35B-A3B-nomtp-Nvidia-Origin | Qwen3.6-35B-A3B-nomtp-Metax-FlagOS |
|---|---:|---:|
| MMBench_en | 91,6 | 91,0 |
| MMStar | 78,93 | 76,47 |
| GPQA_Diamond | no disponible | 76,26 |
| ERQA | no disponible | 59,0 |

Notas: el baseline NVIDIA procede de FlagEval (https://flageval.baai.ac.cn/#/eval/detail?id=3903). No se publican resultados de HumanEval, GSM8K, MMLU ni de tareas de codigo en la informacion disponible. Las diferencias de 0,6 puntos en MMBench_en y 2,46 puntos en MMStar sugieren una consistencia alta pero no exacta entre stacks.

## Requisitos de hardware
- VRAM estimada: 71,90 GB de pesos en BF16, lo que requiere al menos dos aceleradores de 64 GB (configuracion TP=2 documentada y validada). El script utiliza `--gpu-memory-utilization 0.9`.
- GPU recomendadas: MetaX C550 de 64 GB en par (dos tarjetas en un nodo, TP=2). No se documenta soporte oficial en esta variante para A100, H100 ni RTX 4090; el stack FlagOS y la imagen Docker estan preparados para MetaX.
- Encaje en GPU de consumo: no documentado en la informacion disponible. Con 71,9 GB en BF16, el modelo no cabe en una RTX 4090 de 24 GB sin cuantizacion; los checkpoints cuantizados requeririan generar versiones GGUF, que aqui no se distribuyen.
- Memoria de host y disco: minimo 512 GB de RAM de sistema y al menos 72 GB de disco para los pesos; en NFS el espacio real ocupa alrededor de 134 GB por amplificacion de bloques de 2x.
- Requisitos de servicio adicionales: `--shm-size 64g`, acceso a dispositivos `/dev/dri` y `/dev/mxcd`, y tiempo de arranque con timeouts configurados en 7200 segundos.
- Opciones de despliegue: contenedor `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.6-35b-a3b-nomtp-metax-20261215` con vLLM y el plugin `fl`; descarga de pesos via ModelScope o Hugging Face; cliente AnythingLLM para escritorio.
- Latencia y throughput: no se han publicado medidas de latencia ni de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado en la informacion |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-nomtp-Metax-FlagOS | 35,95 B | ~3 B | 65.536 | Apache 2.0 | Objeto de esta ficha |
| Qwen3.6-35B-A3B-nomtp (Nvidia Original) | 35,95 B | ~3 B | no disponible | Apache 2.0 (heredada) | Referencia de comparacion en benchmarks |
| Qwen3.5-35B-A3B | no disponible | no disponible | no disponible | no disponible | Predecesor citado; el modelo lo supera en codigo agentico |
| Qwen3.5-27B | no disponible | denso | no disponible | no disponible | Modelo denso de referencia citado en la model card |
| Gemma4-31B | no disponible | denso | no disponible | no disponible | Modelo denso de referencia citado en la model card |

La unica alternativa con datos cuantitativos comparables es el baseline NVIDIA, donde la variante FlagOS-Metax mantiene valores muy cercanos en MMBench_en (91,0 frente a 91,6) y algo inferiores en MMStar (76,47 frente a 78,93). Para el resto de los modelos citados no se dispone de parametros, contexto ni licencia en la informacion proporcionada.

## Limitaciones y advertencias
- Alcance de idiomas limitado a chino e ingles segun los metadatos; no se declara soporte de castellano ni de otros idiomas, por lo que su uso en espanol no esta garantizado.
- Los pesos se publican unicamente en BF16, lo que exige al menos dos aceleradores de 64 GB; no hay versiones cuantizadas disponibles en este repositorio.
- El despliegue esta documentado y validado para MetaX C550 con el stack FlagOS. El uso en NVIDIA u otros aceleradores requeriria adaptar el backend y los parametros de vLLM (por ejemplo, las variables `GEMS_VENDOR=metax` o `VLLM_FL_FLAGOS_BLACKLIST`).
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mecanismos de mitigacion especificos en el repositorio.
- Los benchmarks publicados solo cubren razonamiento y multimodalidad; no hay evaluaciones publicadas de seguridad, sesgo o toxicidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la documentacion de las dependencias del stack FlagOS y de la imagen Docker por si incluyen condiciones adicionales no reflejadas en el README.
- Requisitos de infraestructura elevados: 512 GB de RAM del host, 72 GB de disco (134 GB en NFS) y `--shm-size 64g`, lo que excluye entornos de desarrollo convencionales.
- El mode
