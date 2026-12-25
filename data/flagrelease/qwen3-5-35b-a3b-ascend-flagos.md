# FlagRelease/Qwen3.5-35B-A3B-ascend-FlagOS

## Resumen

Qwen3.5-35B-A3B es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado por el equipo Qwen de Alibaba Cloud, con 35 000 millones de parametros totales y 3000 millones activos por token. Emplea una arquitectura hibrida que combina Gated Delta Networks con MoE disperso y fue entrenado con fusion temprana de tokens multimodales, lo que le permite procesar imagen, video y texto de forma unificada y soportar contextos nativos de 262 144 tokens. Su base declarada en el Hub es `Qwen/Qwen3.5-35B-A3B-Base`.

La ficha concreta que nos ocupa, `FlagRelease/Qwen3.5-35B-A3B-ascend-FlagOS`, es una adaptacion cruzada de chip (day 0) realizada por la comunidad Zhongzhi FlagOS. Sobre la pila de software unificada FlagOS se ha generado una variante optimizada para aceleradores Huawei Ascend 910C, distribuida con scripts de inferencia preconfigurados y una imagen de contenedor lista para desplegar con vLLM 0.28.0 sobre CANN 9.0 y openEuler 22.03.

Su relevancia ahora es doble: por un lado, ofrece un MoE multimodal de 35B con contexto de 256K bajo licencia Apache 2.0; por otro, demuestra que es posible ejecutar ese modelo en hardware no NVIDIA (Ascend) con resultados de benchmark practicamente equivalentes a la version original, lo que interesa a equipos que buscan alternativas de silicio o despliegues soberanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Networks + Mixture-of-Experts (MoE) disperso, con fusion temprana multimodal; tipo `qwen3_5_moe` |
| Parametros totales | 35 951 822 704 (≈35.951B) segun metadatos del Hub |
| Parametros activos | ≈3B por token (modelo A3B) |
| Longitud de contexto | 262 144 tokens nativos (en la configuracion de despliegue Ascend documentada se limita a 40 960) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el despliegue FlagOS documentado usa BF16 |
| Idiomas soportados | Zh, En (segun la model card); el campo `language` del Hub aparece como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers), tamano del repo 71.9 GB |
| Pipeline | Image-text-to-text |
| Modelo base | `Qwen/Qwen3.5-35B-A3B-Base` |
| Variante y framework | Ascend 910C x4, vLLM 0.28.0, CANN 9.0, openEuler 22.03 (LTS-SP4), driver 25.5.0 |
| Componentes FlagOS | FlagTree 0.7.0+ascend3.5, FlagGems 5.5.0.dev0+g8f8fe0e0d, plugin-FL 0.4.0.dev0+gfb7bc907d |
| Paralelismo documentado | Tensor-parallel-size 4, `--max-num-seqs 64`, `--gpu-memory-utilization 0.68` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen3.5 y es el segundo MoE publicado tras el Qwen3.5 397B MoE. Su arquitectura es hibrida: combina Gated Delta Networks (una familia de capas con estado recurrente de tipo delta, orientada a modelar dependencias de largo alcance con coste subcuadratico) con capas de Mixture-of-Experts disperso. Con 35.951B de parametros totales y unos 3B activos, el coste de inferencia por token es el de un modelo de ~3B, mientras que la capacidad parametrica almacenada es mucho mayor.

El entrenamiento incorpora fusion temprana de tokens multimodales, es decir, los tokens de imagen y video se proyectan al espacio de representacion del modelo desde etapas tempranas en lugar de anadirse solo en una torre de vision separada. Esto habilita comprension vision-lenguaje unificada sobre imagen, video y otros formatos multimodales. La model card declara mejoras en razonamiento, programacion, tareas de agente y comprension visual, pero no detalla el numero de tokens de entrenamiento, la composicion del corpus ni el uso de RLHF o DPO; esos datos figuran como no disponibles.

La variante Ascend-FlagOS no modifica los pesos: son los mismos pesos del modelo base, adaptados mediante la pila FlagOS (FlagTree, FlagGems, plugin de vLLM para Ascend) y dos parches de compatibilidad documentados: uno en `mm_encoder_attention.py` que sustituye el padding con `F.pad` por `torch.cat`, y otro en `vllm/v1/worker/utils.py` que trocea el grid de lanzamiento de `_zero_kv_blocks_kernel` para evitar superar `coreDim > 65535` en Ascend con alta concurrencia.

## Capacidades

- Generacion de texto y razonamiento multi-paso en contextos muy largos (hasta 262 144 tokens nativos).
- Comprension de imagen (pipeline image-text-to-text); la model card cita tambien video y otros formatos multimodales, aunque la configuracion de servidor documentada limita el prompt a `image: 1, video: 0`.
- Programacion y matematicas: la model card afirma mejoras en coding y reasoning, sin cifras de benchmark asociadas en la informacion disponible.
- Tareas de agente: la model card menciona avances en Agent tasks; el soporte explicito de tool calling o function calling no se detalla en la documentacion proporcionada.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos de la model card.
- Modo reducido de activacion por token (≈3B) gracias al enrutamiento MoE, que reduce el coste computacional por inferencia.
- Plantilla de chat propia (`chat_template.jinja`) incluida en el paquete de pesos.

## Casos de uso

- Atencion al cliente automatizada en chino e ingles: sesiones multi-turno con historial extenso gracias a la ventana nativa de 262 144 tokens, aunque en el despliegue Ascend documentado haya que operar con `--max-model-len 40960`.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos desde una unica pila.
- Asistente de programacion en entornos con restricciones de soberania tecnologica: el MoE activa solo ≈3B parametros por token, lo que abarata el servicio en aceleradores Ascend 910C donde el rendimiento por vatio es critico.
- Agentes de automatizacion multi-paso: la model card declara mejoras en Agent tasks, y el despliegue vLLM con `--max-num-seqs 64` permite atender varias sesiones concurrentes con la misma instancia.
- Procesamiento de contexto largo en investigacion: resumen y extraccion de informacion sobre corpus extensos (hasta 256K tokens) sin necesidad de trocear el documento.
- Evaluacion comparativa de pilas de software heterogeneas: la variante FlagOS sirve como caso de estudio para equipos que necesitan validar paridad funcional entre stacks NVIDIA y Ascend con datos de benchmarking publicados (ver seccion siguiente).
- Servicio de inferencia en contenedor: la imagen Docker preconstruida y los scripts de arranque permiten levantar el endpoint en minutos en un nodo Ascend de 4 chips (davinci12-15).

## Benchmarks y rendimiento

| Metrica | Qwen3.5-35B-A3B-Nvidia-Origin | Qwen3.5-35B-A3B-Ascend-FlagOS |
|---|---:|---:|
| MMBench_en | 91.0 | 91.5 |
| MMStar | 79.67 | 78.60 |

La linea base NVIDIA procede de FlagEval (https://flageval.baai.ac.cn/#/eval/detail?id=3906). La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la informacion disponible.

## Requisitos de hardware

- Inferencia documentada: Huawei Ascend 910C x4 (chips 12-15) con tensor-parallel-size 4, `--gpu-memory-utilization 0.68` y `--max-model-len 40960`.
- Precision: BF16 en el despliegue de referencia; el repo ocupa 71.9 GB de pesos, por lo que el peso en BF16 se situa en ese orden de magnitud.
- VRAM equivalente para consumer GPU: no disponible en la informacion proporcionada. Con 35.951B parametros totales, en BF16 un unico acelerador consumidor de 24 GB no puede alojar el modelo completo; se requeririan cuantizaciones o paralelismo, y no se documentan recetas para ello.
- Opciones de despliegue documentadas: vLLM 0.28.0 con plugin `vllm_fl.worker.worker.WorkerFL` y la imagen `harbor.baai.ac.cn/flagrelease-public/ascend001-gems5.5.0-tree0.7.0-cxnone-plugin0.4.0-vllm0.28.0-cp311-ptnpu210-cann90-a64-25.5.0:202611140128-v1`. No se documentan llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles; la configuracion usa `--enforce-eager`, sin chunked prefill, sin prefix caching y con `cudagraph_mode: FULL_DECODE_ONLY` capturado hasta tamano 32.
- Software de host: openEuler 22.03 (LTS-SP4), driver 25.5.0, CANN 9.0, Docker 20.10.8, `--shm-size=2g`, `HCCL_SOCKET_IFNAME=bond0`.
- Parches obligatorios: dos parches de compatibilidad (`mm_encoder_attention.py` y `vllm/v1/worker/utils.py`) que deben reaplicarse si se reconstruye el contenedor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Hardware de referencia |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-Ascend-FlagOS (esta ficha) | 35.951B totales / ~3B activos | 262 144 nativos (40 960 en el despliegue documentado) | MMBench_en 91.5; MMStar 78.60 | Apache 2.0 | Huawei Ascend 910C x4 |
| Qwen3.5-35B-A3B (original NVIDIA) | 35.951B totales / ~3B activos | 262 144 | MMBench_en 91.0; MMStar 79.67 | Apache 2.0 | NVIDIA (linea base FlagEval) |
| Qwen3.5 397B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

El repositorio citado como modelo base es `Qwen/Qwen3.5-35B-A3B-Base`, del que no se aportan cifras en la informacion disponible. No se dispone de datos de otros modelos competidores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: los metadatos y la model card solo declaran chino e ingles; el comportamiento en castellano u otras lenguas no esta documentado.
- Alucinacion: como todo modelo generativo no se dispone de informacion sobre tasas de alucinacion medidas en esta variante.
- Configuracion Ascend muy restrictiva: `--limit-mm-per-prompt "{\"image\":1,\"video\":0}"` desactiva video en la receta publicada, por lo que las capacidades de video que anuncia la model card no se ejercitan en el despliegue documentado.
- Dependencia de parches manuales: sin aplicar `_patch_mm_attn.py` y `patch_vllm_zero_kv.py` el encoder multimodal y la gestion de bloques KV pueden fallar en Ascend; los parches se pierden al reconstruir el contenedor.
- Variables de entorno criticas: la receta incluye una lista negra muy amplia de operaciones (`VLLM_FL_FLAGOS_BLACKLIST_APPEND`) y `FLAGGEMS_EXCLUDE_ALL=1`; modificarlas puede degradar el rendimiento o provocar errores.
- Rendimiento ligeramente inferior en MMStar respecto a la linea base NVIDIA (78.60 frente a 79.67), aunque superior en MMBench_en (91.5 frente a 91.0).
- Sin benchmarks de texto publicados: no hay datos de MMLU, HumanEval, GSM8K ni de evaluacion de tool calling en la informacion disponible.
- Trazabilidad: el README menciona una URL de Hugging Face en la pagina de modelos, pero el contenido proporcionado no incluye el enlace completo, por lo que la disponibilidad de la variante original en el Hub debe verificarse directamente en `https://huggingface.co/Qwen/Qwen3.5-35B-A3B`.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar los terminos del modelo base y de las dependencias del stack FlagOS antes de produccion.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/FlagRelease/Qwen3.5-35B-A3B-ascend-FlagOS
- Modelo base en el Hub: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Evaluacion linea base NVIDIA (FlagEval): https://flageval.baai.ac.cn/#/eval/detail?id=3906
- Descarga de pesos via ModelScope: `modelscope download --model FlagRelease/Qwen3.5-35B-A3B-ascend-FlagOS --local_dir /public-flash/models/Qwen3.5-35B-A3B`
- Imagen Docker de despliegue: `harbor.baai.ac.cn/flagrelease-public/ascend001-gems5.5.0-tree0.7.0-cxnone-plugin0.4.0-vllm0.28.0-cp311-ptnpu210-cann90-a64-25.5.0:202611140128-v1`
- Otros enlaces (paper, blog, repositorio de codigo): no disponibles en la informacion proporcionada.
