# FlagRelease/MiniCPM-V-4.7-35B-A3B-BF16-metax-FlagOS

## Resumen

MiniCPM-V-4.7-35B-A3B es un modelo multimodal de gran tamano (vision-lenguaje) de arquitectura MoE desarrollado por ModelBest junto con OpenBMB, publicado bajo licencia Apache 2.0. Este repositorio concreto, `FlagRelease/MiniCPM-V-4.7-35B-A3B-BF16-metax-FlagOS`, es una adaptacion del modelo oficial realizada por la comunidad Zhongzhi FlagOS sobre su pila de software multi-chip unificada, orientada a hardware MetaX (MACA) y validada en dos aceleradores MetaX C550 de 64 GB en tensor paralelo 2.

El modelo cuenta con 35,2 mil millones de parametros totales y aproximadamente 3B activos por token (MoE), lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de uno de 35B. Su innovacion principal es Lookahead Expert Scheduling (LES), que reduce la latencia en dispositivo precargando expertos y solapando lectura y computo, junto con compresion temprana dentro del ViT, compresion de tokens visuales 4x/16x y decodificacion especulativa DSpark.

Es relevante ahora porque la adaptacion cubre 12 plataformas (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Tsingmicro, Iluvatar CoreX, Sunrise, Mac M5 Pro y CIX P1), incluyendo CPU ARM de borde, y porque se presenta como el primer MoE multimodal abierto con operacion en dispositivo sin perdida significativa. La version MetaX-FlagOS evalua con resultados muy cercanos al baseline NVIDIA en MMBench-EN (91,6 frente a 92,1) y cuenta con imagen de contenedor lista para desplegar con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (ViT con compresion temprana + compresion de tokens visuales 4x/16x + backbone transformer MoE); tipo `minicpmv4_7` con `custom_code` |
| Parametros totales | 35.212.875.824 (35,2 B) |
| Parametros activos | Aproximadamente 3 B (MoE) |
| Longitud de contexto | 65.536 tokens en la configuracion de despliegue documentada (`--max-model-len 65536`) |
| Tipos de cuantizacion | No disponible en la informacion; el repositorio distribuye pesos en BF16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards, repo de 70,4 GB) |
| Variante de despliegue | Adaptacion FlagOS para MetaX (MACA); imagen vLLM-plugin-fl |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal de tipo MoE, con un codificador visual que aplica compresion temprana dentro del ViT y compresion de tokens visuales de 4x y 16x para reducir el coste de atencion sobre imagenes. El backbone es un MoE de 35,2B parametros totales con aproximadamente 3B activos por token. La innovacion tecnica central es Lookahead Expert Scheduling (LES), que planifica y precarga expertos para solapar lectura de pesos y computo; se complementa con decodificacion especulativa DSpark para equilibrar detalle visual y eficiencia.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni de si se emplearon tecnicas de RLHF o DPO. La model card si documenta que la variante 35B-A3B se evaluo en modo Instruct, y que en dichas evaluaciones oficiales supera en puntuacion global a Qwen3.6-35B-A3B con menor tiempo de inferencia.

## Capacidades

- Comprension multimodal de imagenes y texto (entrada de imagen vía `image_url` en base64 y texto en el mismo mensaje).
- Generacion de texto en chino e ingles con contexto de hasta 65.536 tokens.
- Razonamiento visual y matemático: se reportan resultados en Math_500 (95,6), GPQA_Diamond (80,8) y ERQA (49,75) en la version MetaX-FlagOS.
- Modo Instruct documentado en las evaluaciones oficiales.
- Decodificacion especulativa DSpark integrada para acelerar generacion.
- Despliegue compatible con API estilo OpenAI (`/v1/chat/completions`) mediante vLLM, facilitando integracion con clientes y herramientas externas.
- Soporte de operacion en dispositivo (edge) segun la model card, con mas de 13 tokens/s en un iPhone 17 Pro Max con el esquema de optimizacion en dispositivo.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, audio o etiquetas think.

## Casos de uso

- Atencion al cliente automatizada multimodal: el modelo gestiona conversaciones multi-turno con imagenes adjuntas (capturas de pantalla, fotos de producto, documentos escaneados) gracias a su ventana de 65.536 tokens y a la API OpenAI-compatible que expone vLLM.
- Analisis documental con imagenes: extraccion y descripcion de contenido de capturas, formularios o paginas escaneadas mediante peticiones con `image_url` en base64, aprovechando la compresion de tokens visuales 4x/16x para reducir el coste por imagen.
- Asistente de accesibilidad y descripcion de imagenes en aplicaciones moviles: la combinacion de MoE con ~3B activos y LES permite inferencia en dispositivo con latencia reducida, con mas de 13 tokens/s reportados en un iPhone 17 Pro Max.
- Razonamiento visual y resolucion de problemas: con 95,6 en Math_500 y 80,8 en GPQA_Diamond, es adecuado para tareas de razonamiento cuantitativo sobre contenido visual, como interpretacion de graficas o problemas de geometria.
- Despliegue en centros de datos con aceleradores no NVIDIA: la adaptacion MetaX-FlagOS permite ejecutar el modelo sobre dos MetaX C550 de 64 GB en TP2 con la imagen de contenedor `vllm-plugin-fl`, evitando dependencia exclusiva de CUDA.
- Integracion en asistentes de escritorio vía AnythingLLM: la model card documenta la integracion con AnythingLLM apuntando al endpoint local, util para conocimiento interno con documentos e imagenes.
- Evaluacion comparativa de rendimiento entre stacks: las validaciones FlagOS frente al stack nativo NVIDIA hacen de este repositorio una referencia para medir consistencia numerica y latencia en portabilidad multi-chip.

## Benchmarks y rendimiento

| Metrica | MiniCPM-V-4.7-35B-A3B-NVIDIA-Origin | MiniCPM-V-4.7-35B-A3B-MetaX-FlagOS |
|---|---:|---:|
| MMBench_EN | 92,1 | 91,6 |
| MMStar | 77,13 | 76,13 |
| Math_500 | No disponible | 95,6 |
| GPQA_Diamond | No disponible | 80,8 |
| ERQA | No disponible | 49,75 |

Baseline NVIDIA tomado de FlagEval (`https://flageval.baai.ac.cn/#/eval/detail?id=3896`). La model card indica que, en evaluaciones oficiales en modo Instruct, tanto el 35B-A3B como el 1B obtienen puntuaciones globales superiores a Qwen3.6-35B-A3B y Qwen3.5-0.8B respectivamente, con menor tiempo de inferencia, aunque no se detallan las tablas completas de esa comparacion.

## Requisitos de hardware

- Configuracion de referencia documentada: 2 x MetaX C550 de 64 GB (TP2, tarjetas 0 y 1), con BF16.
- Peso del repositorio: 70,4 GB; en disco se mencionan aproximadamente 66 GiB apparent de pesos en 16 shards safetensors (con amplificacion de bloques en NFS).
- Memoria compartida: el contenedor se lanza con `--shm-size 512g` y `--gpu-memory-utilization 0.9`.
- Software: driver/MACA en host con `mx-smi 3.100.1`, MACA 3.10.1.11, contenedor con `torch 2.10.0+metax3.8.1.0`, Python 3.12.13, FlagTree 0.7.0+metax3.6, FlagGems y `plugin-FL 0.5.0-dev`.
- Opciones de despliegue: vLLM con plugin FlagOS (`VLLM_PLUGINS=fl`), imagen `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minicpmv4.7-35b-a3b-metax-20261220`; descarga de pesos vía ModelScope. No se documenta en la informacion disponible compatibilidad con llama.cpp, Ollama ni TGI.
- Parametros de servicio recomendados: `--max-num-seqs 16`, `--block-size 512`, `--no-enable-prefix-caching`, `--no-enable-chunked-prefill`, `cudagraph_mode` PIECEWISE con tamanos de captura 1, 2, 4, 8, 16, 32, `--trust-remote-code`.
- Cabe en GPU de consumo? Con 35,2B parametros en BF16 (unos 70 GB de pesos) no cabe en una GPU de consumo unica; la model card menciona despliegue en dispositivo y ARM edge CPU para la familia, pero no detalla requisitos de VRAM exactos para esas rutas.
- Latencia y throughput: la model card reporta mas de 13 tokens/s en un iPhone 17 Pro Max con el esquema de optimizacion en dispositivo. Para la configuracion MetaX TP2 no se publican cifras de throughput ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks clave | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B (MetaX-FlagOS) | 35,2B totales / ~3B activos (MoE) | 65.536 | Apache 2.0 | MMBench_EN 91,6; MMStar 76,13; Math_500 95,6; GPQA_Diamond 80,8 | Hugging Face y ModelScope; imagen MetaX para vLLM |
| MiniCPM-V-4.7-35B-A3B (NVIDIA Origin) | 35,2B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | MMBench_EN 92,1; MMStar 77,13 | Referenciado en FlagEval y ModelScope |
| Qwen3.6-35B-A3B | No disponible en la informacion | No disponible | No disponible | Inferior en puntuacion global segun la model card del MiniCPM-V-4.7 | No disponible en la informacion |
| MiniCPM-V-4.7-1B (variante densa pequena) | 1B | No disponible | Apache 2.0 | Superior a Qwen3.5-0.8B en puntuacion global segun la model card | ModelScope y Hugging Face |

Los datos de contexto, licencia y benchmarks de los modelos Qwen citados no se incluyen en la informacion proporcionada, por lo que no se pueden comparar con detalle.

## Limitaciones y advertencias

- Solo se declaran los idiomas chino e ingles; el rendimiento en otras lenguas o en dialectos no esta documentado.
- La model card no describe sesgos conocidos ni datos de mitigacion; al desplegarse en atencion al cliente o analisis documental hay riesgo de reproduccion de sesgos presentes en los datos, no cuantificado aqui.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones de fidelidad de descripciones visuales.
- Las tablas de benchmarks completas solo cubren parcialmente la variante MetaX-FlagOS; varios campos de la baseline NVIDIA estan vacios, lo que impide comparaciones completas.
- Se requiere `--trust-remote-code` con `custom_code` y `chat_template.jinja`, lo que implica ejecutar codigo del repositorio y revisar su procedencia antes de produccion.
- La variante MetaX exige infraestructura concreta (MetaX C550 con MACA y plugin FlagOS); hay lista negra de operadores en `VLLM_FL_FLAGOS_BLACKLIST_APPEND` y la configuracion desactiva prefix caching y chunked prefill, lo que reduce eficiencia en cargas con muchos prefijos compartidos.
- No se documenta soporte de tool calling ni comportamiento en modo agente, por lo que no conviene asumir esas capacidades sin validacion propia.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de licencia y atribucion de la pila FlagOS, la imagen de contenedor y el codigo `custom_code` no se detallan y deben verificarse por separado.
- La model card se interrumpe en la seccion de integracion con AnythingLLM ("After model load"), por lo que faltan pasos documentados de esa integracion.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-V-4.7-35B-A3B-BF16-metax-FlagOS
- FlagEval, baseline NVIDIA: https://flageval.baai.ac.cn/#/eval/detail?id=3896
- Imagen de contenedor: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minicpmv4.7-35b-a3b-metax-20261220`
- AnythingLLM: https://anythingllm.com/
