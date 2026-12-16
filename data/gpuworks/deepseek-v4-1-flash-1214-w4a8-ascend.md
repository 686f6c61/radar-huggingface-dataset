# gpuworks/DeepSeek-V4.1-Flash-1214-w4a8-Ascend

## Resumen

DeepSeek-V4.1-Flash-1214-w4a8-Ascend es un checkpoint cuantizado en formato W4A8 del modelo multimodal DeepSeek-V4.1-Flash-1214, preparado por GPUWorks para su despliegue sobre aceleradores Huawei Ascend NPU. El modelo base combina un backbone MoE de 552.000 millones de parámetros con 196.000 millones adicionales de memoria condicional Engram, una ventana de contexto de 1 millón de tokens, visión nativa y tool calling en paralelo.

La cuantizacion se ha realizado con `msModelSlim` (receta `w4a8-v4.0`) sobre un nodo de 8 tarjetas Ascend 910B3 de 64 GiB de HBM2e, aplicando QuaRot, FlexAWQ-SSZ y FlexSmoothQuant. El resultado ocupa 492,49 GiB (528,81 GB) repartidos en 85 shards de safetensors, con los expertos enrutados en W4A8, la atencion y los expertos compartidos en W8A8 y las tablas Engram en INT8 simetrico para offload a DRAM del host.

Su relevancia radica en que demuestra que un MoE de esta escala puede servirse en hardware no NVIDIA manteniendo 1M de contexto por rango de DP y un throughput agregado superior a 8.500 tok/s en decodificacion concurrente con 256 peticiones simultaneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con memoria condicional Engram y cabeza especulativa DSpark |
| Parametros totales | 552B (backbone MoE) + 196B (memoria condicional Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por rango DP (8,43M tokens de KV cache en 8 tarjetas) |
| Tipos de cuantizacion | W4A8 (int4 pesos + int8 activaciones dinamicas por token) en expertos enrutados; W8A8 en atencion y expertos compartidos; INT8 simetrico en tablas Engram; cabeza DSpark preservada en precision nativa |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (85 shards: 81 de backbone + DSpark y 4 de Engram INT8) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 552.000 millones de parametros, complementado con 196.000 millones de parametros en tablas de memoria condicional denominadas Engram. Ademas incorpora una cabeza de decodificacion especulativa propia, DSpark, con `block_size=5`, que se conserva nativamente en el checkpoint cuantizado. La modalidad es nativa de imagen y texto (`image-text-to-text`), con soporte de vision y tool calling en paralelo.

La cuantizacion aplicada por GPUWorks emplea `msmodelslim 26.1.0` con la receta `w4a8-v4.0` y una combinacion de tres tecnicas: QuaRot con tamano de bloque 32 (archivo `optional/quarot.safetensors`), FlexAWQ-SSZ y FlexSmoothQuant. Los expertos enrutados se comprimen a W4A8, mientras que la atencion y los expertos compartidos permanecen en W8A8 para preservar calidad. Las tablas Engram se almacenan en INT8 simetrico en cuatro shards de 203,39 GB disenados para offload a DRAM del host, lo que permite liberar HBM en las NPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multimodal: procesamiento conjunto de imagen y texto con pipeline `image-text-to-text`.
- Razonamiento de multiples pasos y modo de pensamiento extendido (etiquetas think) en el modelo base.
- Tool calling y function calling en paralelo.
- Ejecucion de agentes con cadenas de llamadas a herramientas.
- Contexto de 1 millon de tokens, adecuado para documentos extensos, repositorios de codigo y conversaciones multi-turno largas.
- Decodificacion especulativa nativa mediante DSpark (`block_size=5`), con una tasa de aceptacion medida del 72,4 % y 4,62 tokens por paso.
- Generacion de codigo y resolucion de problemas matematicos, segun los escenarios de benchmark publicados por el autor.
- Memoria condicional Engram que amplifica la capacidad efectiva de recuperacion de informacion sin incrementar proporcionalmente el coste de atencion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto por rango DP, lo que permite mantener el historial completo del cliente y documentacion de producto sin truncar. Con 64 peticiones concurrentes ofrece 77,8 tok/s por usuario y un TTFT P99 de 1.159 ms.
- Agentes de edicion de codigo en produccion: el soporte de tool calling en paralelo y el modo agente permiten integrar el modelo en pipelines de CI/CD para revisar, parchear y refactorizar repositorios. En estado estacionario con B=64 el sistema mide 5.555 tok/s de flujo agregado y 3.858,2 tok/s end-to-end.
- Analisis de documentos extensos con vision: la ventana de 1M tokens combinada con entrada de imagen permite procesar informes escaneados, planos o capturas de pantalla junto con texto de referencia largo en una sola peticion.
- Procesamiento por lotes de codigo y matematicas: la decodificacion en un solo flujo alcanza 108,3 tok/s en codigo y 106,8 tok/s en matematicas de respuesta larga, adecuado para generacion de tests, documentacion tecnica o resolucion de problemas numericos.
- Asistente de investigacion con cache de prefijo: con prompts repetidos de 30K a 43K tokens el hit rate de cache de prefijo alcanza el 99,96 % y el TTFT en caliente baja a 538 ms, lo que resulta util en asistentes que reinyectan el mismo contexto documental en cada turno.
- Servicio de inferencia MaaS sobre Ascend: el checkpoint esta integrado como plantilla de GPUWorks (`w4a8-vllm-ascend-910b-dp8-dspark`) con API compatible con OpenAI, lo que permite exponer el modelo como servicio gestionado sobre un nodo de 8 Ascend 910B3.
- Prefill de prompts muy largos en escenarios de retrieval: en modo TP8 el prefill en frio sin cache alcanza 14.190 tok/s con prompts de 32K y 14.180 tok/s con 64K, lo que facilita la indexacion y el resumen de corpus extensos.

## Benchmarks y rendimiento

Los datos siguientes han sido medidos por el autor sobre un nodo de 8 × Ascend 910B3 (64 GiB HBM2e), con DP8 + TP1 + EP8, offload de Engram a host y DSpark K=5.

| Escenario | Metrica | Resultado |
|---|---|---|
| C=256, salida sostenida 512 tok | Agregado / P50 por usuario / TTFT P50 | 8.507,9 tok/s / 38,8 tok/s / 1.551 ms |
| C=192, salida sostenida 512 tok | Agregado / P50 por usuario / TTFT P99 | 7.392,3 tok/s / 46,4 tok/s / 1.660 ms |
| C=128, salida sostenida 512 tok | Agregado / P50 por usuario / TTFT P99 | 6.090,2 tok/s / 58,6 tok/s / 1.551 ms |
| C=64, salida sostenida 512 tok | Agregado / P50 por usuario / TTFT P99 | 4.034,5 tok/s / 77,8 tok/s / 1.159 ms |
| C=64, salida interactiva 256 tok | Agregado / P50 por usuario / TTFT P99 | 3.666,4 tok/s / 76,4 tok/s / 934 ms |
| C=16, salida interactiva 256 tok | Agregado / P50 por usuario / TTFT P99 | 1.388,1 tok/s / 107,0 tok/s / 480 ms |
| Agente de edicion de codigo, B=64 | Flujo agregado / E2E / por usuario | 5.555,0 tok/s / 3.858,2 tok/s / 86,8 tok/s |
| Agente de edicion de codigo, B=32 | Flujo agregado / E2E / por usuario | 3.183,7 tok/s / 2.143,9 tok/s / 99,5 tok/s |
| Agente de edicion de codigo, B=1 / B=8 | Flujo unico / suma 8 flujos | 141,3 tok/s / 1.196,9 tok/s (149,6 por usuario) |
| Generacion libre en un flujo | Codigo / Matematicas largas / Chat | 108,3 / 106,8 / 67,5 tok/s |
| Prefill en frio sin cache, DP8 hibrido | 16K / 32K / 64K / 190K / 285K | 4.406 / 4.560 / 4.472 / 4.375 / 4.177 tok/s |
| Prefill en frio sin cache, TP8 | 32K / 64K | 14.190 / 14.180 tok/s |
| Prefill concurrente sin cache, DP8 hibrido | 4K×8 / 8K×8 / 16K×8 | 13.250 / 12.021 / 12.527 tok/s |
| Prefill concurrente sin cache, DP8 MegaMoE | 8K×16 (142,9K tokens) | 14.518 tok/s (TTFT maximo 9,84 s) |
| Cache de prefijo multi-turno | 30K / 43K | Hit rate 99,96 % / TTFT en caliente 538 ms |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores corresponden exclusivamente a rendimiento de inferencia.

## Requisitos de hardware

- VRAM/HBM estimada: el checkpoint completo ocupa 492,49 GiB (528,81 GB). Con las tablas Engram (203,39 GB) descargadas a DRAM del host, la parte residente en HBM es de aproximadamente 325,28 GB, repartida entre 8 tarjetas Ascend 910B3 de 64 GiB.
- GPU/NPU recomendadas: 8 × Huawei Ascend 910B3 de 64 GiB HBM2e con topologia HCCS full-mesh, que es la configuracion verificada por el autor. No se han publicado resultados sobre otras aceleradoras.
- Cabe en GPU de consumo: no. El volumen de pesos y la necesidad de memoria condicional Engram hacen inviable su ejecucion en tarjetas consumer.
- Opciones de despliegue: vLLM 0.34.0 con `vllm-ascend v0.34.0rc1`, CANN 9.3.0 y la plataforma GPUWorks con la plantilla `w4a8-vllm-ascend-910b-dp8-dspark`. Imagenes de runner disponibles en `quay.io/gpuworks/gpuworks-runner:cann9.3-910b-vllm0.34.0rc1-r1` y en `swr.cn-southwest-2.myhuaweicloud.com/gpuworks/gpuworks-runner:cann9.3-910b-vllm0.34.0rc1-r1`. No se mencionan soporte para llama.cpp, Ollama ni TGI.
- Configuracion de ejecucion recomendada: DP8 + TP1 + EP8, `lmhead_tensor_parallel_size=8`, DSpark K=5 con ACL Graph `FULL_DECODE_ONLY`, fusion Triton `ENGRAM_ROTATED_GATE`, enrutamiento MoE hibrido por fase (`ALLTOALL` en prefill y `ALLGATHER` con solapamiento multistream del experto compartido en decode), y fallback automatico a SysV SHM cuando `/dev/shm` es inferior a 256 GiB.
- Latencia y throughput: en un solo flujo se miden 108,3 tok/s en codigo, 106,8 tok/s en matematicas largas y 67,5 tok/s en chat. El TTFT P99 en carga interactiva con C=16 es de 480 ms y con C=64 de 934 ms. El prefill en frio de 285K tokens se sostiene a 4.177 tok/s en DP8 hibrido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-w4a8-Ascend (este) | 552B MoE + 196B Engram | 1.048.576 | MIT | Ascend 910B3, 8 tarjetas | Cuantizacion W4A8 verificada, DSpark integrado |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 552B MoE + 196B Engram | 1.048.576 | no disponible en la informacion | no disponible | Modelo base sin cuantizar; el checkpoint cuantizado deriva de el |
| DeepSeek-V4.1-Flash-1214-w4a8-Ascend en ModelScope | 552B MoE + 196B Engram | 1.048.576 | MIT | ModelScope | Espejo del mismo checkpoint |

No se dispone de datos de rendimiento de modelos comparables de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de calidad. La unica alternativa documentada es el modelo base sin cuantizar, del que no se indican requisitos de hardware ni metricas.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino. El rendimiento en castellano u otros idiomas no esta verificado y previsiblemente sera inferior.
- Sesgos: no se documenta ningun analisis de sesgos en la informacion disponible.
- Alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion para este checkpoint cuantizado.
- Riesgo de degradacion por cuantizacion: los expertos enrutados se han comprimido a W4A8, lo que puede reducir la precision frente al modelo base en tareas sensibles a errores numericos. No se aportan comparativas de calidad entre el modelo original y el cuantizado.
- Dependencia de hardware: el checkpoint esta verificado exclusivamente sobre Ascend 910B3 con CANN 9.3.0 y `vllm-ascend`. No hay evidencia de funcionamiento en NVIDIA, AMD u otras plataformas.
- Requisito de memoria del host: las tablas Engram se disenan para offload a DRAM, lo que exige una maquina con al menos 203,39 GB de memoria libre adicional y `/dev/shm` de 256 GiB o superior para evitar el fallback a SysV SHM.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de las dependencias de despliegue (vLLM, CANN, GPUWorks) y del modelo base.
- Repositorio sin metricas de adopcion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso en produccion.
- Escenarios de agente: el throughput por usuario en estado estacionario de edicion de codigo con B=64 cae a 86,8 tok/s, por debajo de los 107 tok/s de un flujo unico, lo que debe tenerse en cuenta al dimensionar cargas concurrentes.

## Enlaces

- Hugging Face: https://huggingface.co/gpuworks/DeepSeek-V4.1-Flash-1214-w4a8-Ascend
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ModelScope: https://www.modelscope.cn/models/gpuworks/DeepSeek-V4.1-Flash-1214-w4a8-Ascend
- Repositorio GPUWorks: https://github.com/flitai-io/gpuworks
- Documentacion GPUWorks: https://gpuworks.readthedocs.io
- Descargas GPUWorks: https://gpuworks.zstack.ai
- Imagen de runner (global): `quay.io/gpuworks/gpuworks-runner:cann9.3-910b-vllm0.34.0rc1-r1`
- Imagen de runner (China): `swr.cn-southwest-2.myhuaweicloud.com/gpuworks/gpuworks-runner:cann9.3-910b-vllm0.34.0rc1-r1`
