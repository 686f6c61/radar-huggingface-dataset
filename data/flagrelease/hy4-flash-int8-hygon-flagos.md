# FlagRelease/Hy4-flash-INT8-hygon-FlagOS

## Resumen

Hy4 Flash es un modelo multimodal de Tencent Hunyuan, distribuido en abierto con licencia Apache 2.0 y adaptado por la comunidad Zhongzhi FlagOS para su despliegue sobre multiples fabricantes de aceleradores. Esta ficha corresponde a la variante cuantizada a 8 bits (`FlagRelease/Hy4-flash-INT8-hygon-FlagOS`), empaquetada en formato `compressed-tensors` y orientada a silicios Hygon DCU mediante el stack FlagOS (FlagTree, FlagGems y plugin-FL sobre vLLM).

El modelo esta disenado para cargas de trabajo de oficina: busqueda profunda, procesamiento de documentos, generacion de presentaciones y Computer Use. Su arquitectura combina atencion hibrida, Latent MoE y componentes Engram, con unos 220.000 millones de parametros totales (de los que alrededor de 64.000 millones son parametros Engram) y unos 12.000 millones activados por token. La longitud de contexto maxima es de 1.000.000 de tokens y la huella de KV cache se reduce a una sexta parte de la de Hy4.

Su relevancia ahora radica en dos factores: por un lado, la adaptacion "Day 0" a nueve fabricantes de chips (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, Muxi, Moore Threads, TsMicro e Iluvatar CoreX) permite desplegar el mismo modelo sobre hardware heterogeneo; por otro, segun las cifras del autor, la build FlagOS sobre NVIDIA H100 mejora un 35,9% el throughput de salida y reduce hasta un 29,1% el time-to-first-token frente al stack nativo de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida, Latent MoE y Engram; multimodal texto-imagen |
| Parametros totales | 220.251.201.958 (unos 220.000 millones, incluidos unos 64.000 millones de parametros Engram) |
| Parametros activos | Unos 12.000 millones por token |
| Longitud de contexto | Hasta 1.000.000 de tokens (en la configuracion de despliegue documentada se sirve con `--max-model-len 131072`) |
| Tipos de cuantizacion | 8 bits (`compressed-tensors`); cuantizacion dinamica per-token int8 en el despliegue W8A8 documentado; pesos efectivos en bfloat16 para el resto de rutas |
| Idiomas soportados | Chino (`zh`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 288,6 GB) |

## Arquitectura y entrenamiento

La arquitectura de Hy4 Flash es un modelo de mezcla de expertos con atencion hibrida y un modulo Engram que aporta alrededor de 64.000 millones de parametros del total. El modelo activa aproximadamente 12.000 millones de parametros por token, lo que lo sitúa en la categoria de MoE disperso de gran escala pero con coste de computo por token acotado. Segun la model card, el diseno reduce la huella de KV cache a una sexta parte respecto a Hy4, un aspecto critico cuando se trabaja con ventanas de hasta un millon de tokens.

El modelo es nativamente multimodal: acepta entradas de texto e imagen y produce salida de texto. En el despliegue documentado se limita el numero de imagenes por prompt a 16 y se desactiva el video. El servidor de inferencia expone un `reasoning-parser` especifico (`hy_v4`), lo que indica que el modelo emplea un modo de razonamiento con etiquetas think, aunque la model card no detalla su formato de entrenamiento.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones de decodificacion especulativa; el despliegue de referencia se ejecuta con `--enforce-eager` y sin MTP (multi-token prediction) en el nombre del checkpoint servido.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles, con modo de razonamiento activable mediante parser dedicado.
- Comprension de imagenes: soporte multimodal de entrada con hasta 16 imagenes por prompt en la configuracion documentada.
- Procesamiento de documentos y busqueda profunda, escenarios explicitamente citados como objetivo del modelo.
- Generacion de presentaciones (PPT) y tareas de Computer Use para automatizacion de escritorio.
- Razonamiento matematico de nivel alto: 98,2 en Math_500 segun la evaluacion del autor.
- Razonamiento cientifico: 91 en GPQA Diamond y 93,2 en Mmbench_en en la build Hygon-FlagOS.
- Ventana de contexto de hasta 1.000.000 de tokens para tareas con documentos extensos.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`), lo que facilita integracion en pipelines existentes.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con una ventana de hasta un millon de tokens, el modelo puede ingerir contratos, informes o expedientes completos en una sola llamada y responder preguntas que cruzan informacion distante dentro del mismo documento.
- Busqueda profunda (deep search): el modelo esta disenado para tareas de investigacion iterativa; se puede integrar en un agente que formula consultas, lee resultados y sintetiza respuestas con citas.
- Generacion de presentaciones: a partir de un informe o de una entrada multimodal (capturas de pantalla incluidas), el modelo puede producir el esquema y el texto de cada diapositiva.
- Computer Use y automatizacion de escritorio: el modelo recibe capturas de pantalla como entrada de imagen y puede actuar como planificador de acciones dentro de un agente de automatizacion de tareas de oficina.
- Evaluacion visual de documentos escaneados: la entrada de imagen permite extraer informacion de facturas, formularios o graficos sin un OCR separado en el pipeline.
- Despliegue sobre hardware no NVIDIA: gracias a la adaptacion FlagOS para Hygon DCU y otros ocho fabricantes, equipos que ya dispongan de aceleradores chinos pueden servir el modelo con vLLM y el plugin-FL sin reescribir la capa de inferencia.
- Razonamiento matematico y cientifico asistido: los resultados de Math_500 (98,2) y GPQA Diamond (91) lo hacen adecuado para tutoria o verificacion de calculos en entornos academicos.

## Benchmarks y rendimiento

| Metrica | Hy4-flash-Nvidia-Origin | Hy4-flash-Hygon-FlagOS |
|---|---:|---:|
| Mmbench_en | 92,2 | 93,2 |
| MmStar | 71,67 | 71,0 |
| Math_500 | No disponible | 98,2 |
| GPQA_Diamond | No disponible | 91,0 |

La model card cita como linea base de NVIDIA el resultado de FlagEval (enlace en la seccion de enlaces) y reporta ademas un resultado interno de Tencent Hunyuan: 42,1 en el benchmark WorkIndex frente a 39,7 de Hy4 Preview, con un coste por tarea inferior. Las cifras de mejora de rendimiento del stack FlagOS sobre NVIDIA H100 son de hasta un 35,9% mas de throughput de salida y hasta un 29,1% menos de time-to-first-token, comparadas con el stack nativo de NVIDIA.

## Requisitos de hardware

- El repositorio de pesos ocupa 288,6 GB, lo que descarta el despliegue en GPU de consumo para la variante INT8 completa.
- La configuracion de referencia documentada usa 8 aceleradores Hygon DCU BW1101 por nodo, con 143,98 GiB (147.440 MiB) por tarjeta, es decir, aproximadamente 1,15 TiB de memoria agregada.
- El servidor se arranca con `--tensor-parallel-size 8`, `--pipeline-parallel-size 1`, `--enable-expert-parallel`, `--gpu-memory-utilization 0.90` y `--max-num-seqs 32`.
- El backend de inferencia es vLLM con el plugin FL de FlagOS (`VLLM_PLUGINS=fl`), FlagGems activado y FlagTree 0.7.0+hcu3.6.
- Contenedor listo para usar: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:hy4-flash-hygon-20261219`.
- Entorno de host verificado: Ubuntu 24.04.2 LTS, kernel 6.8, Docker 24.0.0, driver 6.4.0-V1.7.0c y DTK 26.04.
- No se documentan estimaciones de latencia o throughput absolutas en tokens por segundo; solo las mejoras porcentuales frente al stack nativo en H100.
- No hay datos sobre despliegue en llama.cpp, Ollama o TGI para esta variante; la ruta soportada es vLLM con plugin-FL.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4 Flash (esta variante, INT8 Hygon-FlagOS) | Unos 220.000 M | Unos 12.000 M | Hasta 1.000.000 tokens | Apache 2.0 | Hugging Face, ModelScope y contenedor FlagOS |
| Hy4 Flash (NVIDIA Origin) | Unos 220.000 M | Unos 12.000 M | Hasta 1.000.000 tokens | Apache 2.0 | Referenciado como linea base en la model card |
| Hy4 Preview | No disponible | No disponible | No disponible | No disponible | Referenciado en resultados internos (WorkIndex 39,7 frente a 42,1) |

No se dispone de datos de parametros, contexto ni licencia de Hy4 Preview en la informacion proporcionada, y no se han identificado otros modelos comparables dentro de la misma categoria en las fuentes consultadas.

## Limitaciones y advertencias

- Idiomas soportados limitados a chino e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La tarjeta del modelo no detalla los datos de entrenamiento, por lo que no se pueden evaluar sesgos de composicion del dataset.
- El riesgo de alucinacion no se cuantifica en las metricas publicadas; los benchmarks presentados son de opcion multiple y capacidad visual, no de fidelidad factual en generacion abierta.
- Aunque la ventana nominal es de 1.000.000 de tokens, la configuracion de servidor documentada arranca con `--max-model-len 131072`, de modo que el contexto efectivo depende del parametro de despliegue.
- La licencia es Apache 2.0 (uso comercial permitido), pero los terminos de la model card de Tencent Hunyuan deben revisarse por si incluyen clausulas adicionales de uso responsable.
- La variante cubre solo texto e imagen; el video esta explicitamente desactivado en el lanzamiento documentado (`"video":0`).
- El despliegue requiere 8 aceleradores y un stack de software muy especifico (DTK 26.04, FlagGems 5.6.0.dev, plugin-FL 0.5.0-dev con build day0-hy4-flash-hygon); cualquier otro hardware distinto de Hygon DCU exigira consultar la imagen correspondiente del catalogo FlagRelease.
- El servidor se lanza con `--enforce-eager` y `TORCH_COMPILE_DISABLE=1`, lo que puede limitar el rendimiento maximo frente a configuraciones con kernel fusionado.
- El numero de descargas del repositorio (40) es bajo, por lo que el ecosistema de terceros y el soporte de la comunidad son todavia reducidos.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/FlagRelease/Hy4-flash-INT8-hygon-FlagOS
- Resultado de referencia NVIDIA en FlagEval: https://flageval.baai.ac.cn/#/eval/detail?id=3935
- Imagen de contenedor FlagOS para Hygon: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:hy4-flash-hygon-20261219`
- Descarga de pesos via ModelScope: `modelscope download --model FlagRelease/Hy4-flash-INT8-hygon-FlagOS --local_dir /data/Hy4-flash`
