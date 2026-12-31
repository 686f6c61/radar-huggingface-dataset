# FlagRelease/Hy4-flash-INT8-metax-FlagOS

## Resumen

Hy4 Flash es un modelo multimodal de Tencent Hunyuan, publicado en abierto y adaptado por la comunidad Zhongzhi FlagOS a traves de la pila de software multi-chip FlagOS. El modelo esta disenado para cargas de trabajo de oficina como busqueda profunda, procesamiento de documentos, generacion de presentaciones y Computer Use. Combina arquitectura de atencion hibrida, Latent MoE y Engram, con aproximadamente 220.251 millones de parametros totales (unos 64.000 millones corresponden a parametros Engram) y unos 12.000 millones de parametros activos por token.

La version publicada en este repositorio es una adaptacion INT8 de 8 bits realizada con compressed-tensors y empaquetada en formato safetensors para el stack Metax/FlagOS. El modelo nativo admite entradas de texto e imagen y salidas de texto, con una longitud de contexto maxima de 1 millon de tokens y una huella de KV Cache equivalente a una sexta parte de la de Hy4.

La relevancia actual radica en su despliegue Cross-chip: la adaptacion Day 0 cubre nueve fabricantes de chips (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, Muxi, Moore Threads, TsingMicro e Iluvatar CoreX). Segun el autor, el build de FlagOS sobre NVIDIA H100 logra hasta un 35,9 % mas de throughput de salida y hasta un 29,1 % menos de latencia hasta el primer token frente al stack nativo de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atencion hibrida con Latent MoE y Engram |
| Parametros totales | 220.251.201.958 (~220,3 B) |
| Parametros activos | ~12 B por token (MoE); ~64 B corresponden a parametros Engram |
| Longitud de contexto | 1.000.000 tokens (maximo nativo); el script de despliegue usa 40.960 tokens |
| Tipos de cuantizacion | INT8 (8-bit) con compressed-tensors; el ejemplo de servidor usa `--dtype bfloat16` |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (148 shards, 288,6 GB en el repo; 268,6 GiB de pesos) |
| Modalidad de entrada | Texto e imagen (el despliegue limita a 16 imagenes por prompt y 0 videos) |
| Modalidad de salida | Texto |
| Requisitos de host | Memoria host >= 512 GB (Engram necesita 126,9 GB de memoria host pinned); disco >= 300 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de atencion hibrida combinado con Latent MoE y un mecanismo denominado Engram. El modelo activa aproximadamente 12.000 millones de parametros por token sobre un total de 220.251 millones, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La huella de KV Cache se reduce a una sexta parte respecto a Hy4, lo que facilita atender contextos largos con memoria limitada; la longitud de contexto maxima declarada es de 1.000.000 tokens. Los parametros Engram, unos 64.000 millones, requieren memoria host pinned de 126,9 GB, un requisito de infraestructura relevante para cualquier despliegue.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se detalla la innovacion interna de Engram o Latent MoE mas alla de su denominacion. El modelo se ha adaptado a la pila FlagOS con optimizaciones especificas presentes en el despliegue: kernels de cuantizacion FP8/FWHT (`hy4_flash_fwht_quant_fp8`), `grouped_topk`, `fused_moe` y kernels de pooling y enrutado de grupos expertos (`hy4_flash_gated_pool`, `hy4_flash_rotate_indexer`, `hy4_flash_select_groups`, `hy4_flash_expand_groups`, `hy4_flash_write_pool`, `hy4_flash_prepare_groups`, `hy4_flash_write_tails`).

## Capacidades

- Generacion de texto en chino e ingles.
- Comprension multimodal de imagen: el modelo acepta entradas de imagen y texto, con soporte configurado para hasta 16 imagenes por prompt.
- Razonamiento matematico y de proposito general: los benchmarks publicados incluyen Math_500 (98,2) y GPQA_Diamond (91).
- Procesamiento de documentos y busqueda profunda, segun los casos de uso declarados.
- Generacion de presentaciones y soporte a tareas de Computer Use en entornos de oficina.
- Contexto extendido de hasta 1 millon de tokens para tareas que requieren documentos largos o historiales extensos.
- Capacidad MoE con enrutado de grupos expertos y expert parallel habilitado en el despliegue de referencia.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo de razonamiento tipo thinking, audio, video (el despliegue lo limita a 0), ni capacidades de agente multi-paso mas alla de las tareas de Computer Use mencionadas.

## Casos de uso

- **Busqueda profunda (deep search)**: el modelo puede procesar contextos de hasta 1 millon de tokens, lo que permite integrar documentos extensos, resultados de busqueda y fuentes de referencia en una misma ventana y razonar sobre ellos sin truncar.
- **Procesamiento de documentos**: con entrada de imagen y texto, el modelo puede extraer informacion de facturas, contratos o formularios escaneados y generar resumenes estructurados; la combinacion de contexto largo y vision cubre paginas extensas o lotes de imagenes (hasta 16 por prompt en la configuracion de referencia).
- **Generacion de presentaciones (PPT)**: el modelo esta orientado a este caso de uso segun la documentacion; se usaria como generador de contenido de diapositivas a partir de un brief o de documentos fuente, apoyandose en el contexto largo para mantener coherencia entre diapositivas.
- **Computer Use**: el modelo puede actuar sobre interfaces de escritorio o aplicaciones de oficina mediante entradas visuales y de texto, generando acciones en el bucle de control de un agente; su modalidad de imagen a texto es adecuada para interpretar capturas de pantalla.
- **Atencion al cliente en chino e ingles**: con contexto de 1 millon de tokens, puede mantener conversaciones multi-turno con historial largo y documentos de producto o politicas de empresa; la cuantizacion INT8 reduce el coste de servicio y la huella de KV Cache a una sexta parte de Hy4, facilitando despliegues con concurrencia mas alta.
- **Asistencia de razonamiento matematico y verificacion**: con resultados reportados de 98,2 en Math_500, resulta adecuado para resolver problemas matematicos step-by-step en el contexto de co-pilotos de productividad o plataformas educativas.
- **Despliegue multi-chip en infraestructura heterogenea**: la adaptacion FlagOS cubre nueve fabricantes de chips, de modo que un equipo con hardware MetaX, Ascend o Hygon puede servir el modelo con el mismo stack; el ejemplo del autor escala con tensor-parallel-size 8 sobre 8 aceleradores MetaX C550 de 64 GB.
- **Integracion en aplicaciones de terceros**: el modelo se expone mediante API compatible con OpenAI (`/v1/chat/completions`) y dispone de guia de integracion con AnythingLLM, lo que facilita incorporarlo a stacks de RAG o chatbots existentes.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card, comparando el build de FlagOS frente al stack nativo de NVIDIA. La columna MATH_500 y GPQA_Diamond del baseline nativo no tiene valores publicados en la informacion disponible; la baseline de NVIDIA procede de FlagEval.

| Metrica | Hy4-flash-Nvidia-Origin | Hy4-flash-Metax-FlagOS |
|---|---:|---:|
| MMBench_EN | 92,2 | 93,4 |
| MMStar | 71,67 | 72,33 |
| MATH_500 | no disponible | 98,2 |
| GPQA_Diamond | no disponible | 91 |

Otros datos de rendimiento declarados:

| Metrica | Valor |
|---|---|
| WorkIndex (benchmark interno de Tencent Hunyuan) | 42,1 (Hy4 Flash) frente a 39,7 (Hy4 Preview) |
| Incremento de throughput de salida en H100 (FlagOS vs. stack nativo NVIDIA) | hasta +35,9 % |
| Reduccion de latencia hasta el primer token en H100 | hasta -29,1 % |

## Requisitos de hardware

- **VRAM**: el repo pesa 288,6 GB (268,6 GiB de pesos en 148 shards) en INT8. El despliegue de referencia usa 8 aceleradores MetaX C550 de 64 GB (512 GB de VRAM agregada) con tensor-parallel-size 8 y `--gpu-memory-utilization 0.90`. Con esta configuracion, la memoria de KV Cache disponible esta limitada por los 8 x 64 GB y se sirve con `--max-model-len 40960`. No hay datos publicados de VRAM para cuantizaciones de menor precision (4 bits y similares).
- **Memoria host**: al menos 512 GB, con 126,9 GB de memoria pinned reservada para Engram. Disco de al menos 300 GB.
- **GPU recomendadas**: ocho MetaX C550 de 64 GB en la configuracion validada por el autor; el stack FlagOS tambien soporta NVIDIA H100 (donde se midieron las mejoras de throughput y TTFT), Huawei Ascend, Hygon, Kunlunxin, Muxi, Moore Threads, TsingMicro e Iluvatar CoreX.
- **GPU de consumo**: con pesos de ~269 GiB, no cabe en GPU de consumo individual (RTX 4090 de 24 GB u similares); requiere paralelismo de tensor sobre multiples aceleradores.
- **Opciones de despliegue**: vLLM con plugin FlagOS (`vllm-plugin-FL`), imagen de contenedor `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:hy4-flash-metax-20261217`, descarga via ModelScope (`modelscope download --model FlagRelease/Hy4-flash-INT8-metax-FlagOS`). No se documentan otros motores como llama.cpp, Ollama o TGI en la informacion disponible.
- **Rendimiento**: no se publican cifras absolutas de latencia ni tokens por segundo; solo los incrementos porcentuales frente al stack nativo de NVIDIA en H100 (+35,9 % de throughput de salida y -29,1 % de TTFT). El servidor de ejemplo se arranca con `--max-num-seqs 16` y `--max-num-batched-tokens 4096`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4 Flash (esta ficha, INT8 Metax) | ~220,3 B | ~12 B | 1 M tokens | Apache-2.0 | MMBench_EN 93,4; MMStar 72,33; MATH_500 98,2; GPQA_Diamond 91; WorkIndex 42,1 | Hugging Face (FlagRelease), descarga via ModelScope |
| Hy4 Preview | no disponible | no disponible | no disponible | no disponible | WorkIndex 39,7 | referencia interna citada en la model card |
| Hy4 | no disponible | no disponible | no disponible | no disponible | huella de KV Cache 6x mayor que Hy4 Flash | no disponible |

No se han proporcionado datos suficientes en la informacion disponible para comparar con modelos de otros autores de la misma categoria (mismo tamano o misma tarea). La unica comparativa directa publicada es frente a Hy4 Preview en WorkIndex y frente a la baseline nativa de NVIDIA en los benchmarks de vision.

## Limitaciones y advertencias

- **Idiomas**: solo se declaran chino e ingles; el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- **Cuantizacion**: la version publicada esta cuantizada a INT8 con compressed-tensors; no se documenta la perdida de calidad frente a los pesos originales en BF16 mas alla de los benchmarks comparados con la baseline NVIDIA.
- **Requisitos de infraestructura muy altos**: 8 x 64 GB de VRAM, >= 512 GB de memoria host con 126,9 GB pinned para Engram y >= 300 GB de disco; no es un modelo desplegable en un solo equipo de consumo.
- **Sesgos**: no se publica informacion sobre sesgos demograficos, politicos o culturales; el entrenamiento se orienta a chino e ingles y a cargas de oficina, lo que puede sesgar el comportamiento en otros dominios.
- **Alucinacion**: no hay evaluciones publicadas especificas de tasa de alucinacion; en tareas de generacion de documentos o presentaciones conviene validar la salida.
- **Limitaciones de contexto**: aunque el maximo nativo es de 1 M tokens, el despliegue de referencia arranca con `--max-model-len 40960`, por lo que en esa configuracion practica el contexto util es de 40.960 tokens.
- **Licencia**: Apache-2.0 permite uso comercial sin restricciones adicionales documentadas; no obstante, el modelo incorpora un mecanismo Engram propietario cuya documentacion tecnica no se ha publicado en esta ficha.
- **Soporte de agentes**: no se documenta tool calling ni function calling en la model card; el caso de Computer Use se menciona como orientacion pero sin detalle del bucle de accion.
- **Compatibilidad con motores**: el despliegue validado depende de los plugins FlagOS y del entorno MetaX/MACA especifico; su uso en otros motores no esta verificado en la informacion disponible.
- **Estado del repositorio**: 55 descargas y 0 likes en el momento de la consulta; es un build comunitario reciente (creado el 2026-11-18, actualizado el 2026-12-24) sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Hy4-flash-INT8-metax-FlagOS
- Baseline NVIDIA en FlagEval: https://flageval.baai.ac.cn/#/eval/detail?id=3935
- AnythingLLM: https://anythingllm.com/
- Imagen de contenedor FlagOS: harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:hy4-flash-metax-20261217
- Paper: no disponible
- Blog del autor: no disponible
- Repositorio de codigo: no disponible
