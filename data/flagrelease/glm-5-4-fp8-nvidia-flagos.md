# FlagRelease/GLM-5.4-FP8-nvidia-FlagOS

## Resumen

FlagRelease/GLM-5.4-FP8-nvidia-FlagOS es la adaptacion de inferencia en GPU NVIDIA del modelo GLM-5.4 de Zhipu, empaquetada dentro del stack de software de sistema FlagOS (comunidad FlagOS de Zhongzhi). No es un modelo nuevo, sino un checkpoint en precision FP8 (MXFP8) con scripts, imagen de contenedor y configuracion optimizada para desplegar GLM-5.4 sobre aceleradores NVIDIA, en concreto 2 nodos x 8 H100 de 80 GB.

El modelo base GLM-5.4 es el modelo insignia de Zhipu y el primero en adoptar la arquitectura recurrente Loop Transformer: ejecuta dos rondas de computo recurrente sobre las 28 capas centrales de la red, de modo que aumenta la profundidad computacional efectiva sin incrementar el numero de parametros. Zhipu situa a GLM-5.4, con 750B de parametros, en el nivel de capacidad intelectual de modelos de 2-3T.

El interes de esta publicacion es practico: proponer una via de despliegue reproducible (contenedor, vLLM con plugin FlagOS, integracion con AnythingLLM) y un checkpoint FP8 W8A8 que reduce los requisitos de memoria respecto al modelo en precision completa. El repositorio tiene 0 descargas y 0 likes, y el propio README advierte de que la ubicacion publica de la imagen y el identificador verificado del checkpoint no estan anunciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer recurrente (2 rondas de computo sobre las 28 capas centrales) |
| Parametros totales | 750B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (MXFP8, W8A8 en la version FlagOS) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (indexado con `model.safetensors.index.json`) |
| Identificador de modelo en servicio | `GLM-5.4-FlagOS-MXFP8-W8A8` |
| Entorno de inferencia validado | PyTorch 2.14.0, Triton 3.8.0, vLLM 0.34.0 + plugin FlagOS 0.5.0.dev0, FlagGems 0.0.0+g9893806, CUDA 13 |
| Hardware de referencia | NVIDIA H100 80 GB, 2 nodos x 8 GPU, Ubuntu 24.04.3 en contenedor |

## Arquitectura y entrenamiento

GLM-5.4 emplea una arquitectura Loop Transformer, una variante recurrente de transformer en la que las 28 capas centrales se ejecutan en dos pasadas. Segun la introduccion oficial recogida en el README, esto eleva la profundidad computacional efectiva sin aumentar el conteo de parametros, lo que permite a un modelo de 750B aproximarse al comportamiento de modelos de 2-3T. La ficha de FlagOS no proporciona detalles sobre el mecanismo concreto de reciclado de estado, el numero de capas totales ni la configuracion de atencion.

No hay informacion disponible sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni el contexto maximo entrenado. Lo que si destaca el README es un foco conjunto en generacion de codigo y comprension visual, orientado a "codificacion generalizada": el modelo puede escribir codigo y llamar a herramientas profesionales para tareas de creacion de video, desarrollo de juegos, modelado 3D y diseno mecanico. Zhipu reporta resultados destacados en un benchmark propio de 200 casos reales de programacion visual, recreacion visual y tareas de horizonte largo.

La capa anadida por FlagRelease es de sistema, no de modelo: el stack FlagOS unifica las capas "modelo-sistema-chip" para permitir un flujo "desarrollar una vez, ejecutar en cualquier acelerador", con adaptacion cross-chip el dia 0 para nueve plataformas, incluidas ediciones Token Factory para Hygon, Moore Threads y Huawei Ascend. La edicion NVIDIA se ha validado comparando rendimiento y resultados frente al stack nativo en varios benchmarks publicos (sin cifras en la informacion disponible).

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Generacion de codigo y programacion visual (el README menciona programacion visual, recreacion visual y tareas de horizonte largo en su benchmark de 200 casos).
- Comprension visual: el modelo combina capacidades de codigo y vision.
- Llamada a herramientas profesionales para tareas complejas: creacion de video, desarrollo de juegos, modelado 3D y diseno mecanico.
- Tareas de horizonte largo con multiples pasos.
- Servidor compatible con la API OpenAI de chat completions (`/v1/chat/completions`), lo que habilita integracion con clientes de terceros como AnythingLLM.
- Soporte de despliegue multi-nodo con RDMA/InfiniBand y comunicacion distribuida entre rangos.
- No disponible: longitud de contexto, soporte explicito de function calling, modo thinking, capacidades de audio y otros idiomas distintos de zh y en.

## Casos de uso

- Generacion de codigo asistida por vision: dar al modelo capturas de interfaz o diagramas y obtener codigo de aplicacion. La combinacion de vision y generacion de codigo es el eje del benchmark propio de Zhipu, y esta edicion FP8 permite servirlo en un cluster de H100 sin reentrenar.
- Desarrollo de juegos y prototipado interactivo: el modelo puede escribir logica de juego y llamar a herramientas de generacion de recursos, adecuado para pipelines donde se requiere un modelo que opere con herramientas en varios pasos.
- Modelado 3D y diseno mecanico asistido: la capacidad de invocar herramientas especializadas permite usar GLM-5.4 como orquestador de un flujo de diseno CAD, generando scripts paramétricos y llamando a las herramientas del sector.
- Creacion de video automatizada: el modelo actua como capa de planificacion y generacion de prompts/scripts para herramientas de video, en escenarios donde el horizonte de tareas es largo.
- Inferencia empresarial en私有 (privada) sobre GPU NVIDIA: el paquete incluye imagen de contenedor con parametros de hardware preconfigurados y scripts de arranque, orientado a despliegues privados en nodos H100 con red RDMA.
- Servicio de chat interno con AnythingLLM: el README documenta la integracion paso a paso (descarga, configuracion de parametros del LLM y conversacion), util para equipos que quieren un asistente sobre documentos con interfaz grafica.
- Investigacion en arquitecturas recurrentes: al ser Apache-2.0 y exponer los safetensors en FP8, sirve como banco de pruebas para estudiar el efecto de la doble pasada sobre las 28 capas centrales en tareas de codigo.
- Migracion cross-chip: el mismo modelo esta adaptado a nueve plataformas via FlagOS, por lo que se puede usar como referencia para comparar comportamiento entre NVIDIA, Ascend y otros aceleradores con el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El README solo indica que Zhipu evaluo GLM-5.4 en un benchmark propio de 200 casos reales de programacion y que FlagOS comparo rendimiento y resultados frente al stack nativo en varios benchmarks publicos, sin mostrar tabla ni valores.

| Benchmark | Resultado | Modelo comparado |
|---|---|---|
| MMLU | No disponible | No disponible |
| HumanEval | No disponible | No disponible |
| GSM8K | No disponible | No disponible |
| Benchmark propio de codigo (200 casos, Zhipu) | Descripcion cualitativa ("resultados destacados") | No disponible |
| Comparativa FlagOS vs stack nativo | No cuantificada | Stack nativo NVIDIA |

## Requisitos de hardware

- Hardware de referencia documentado: 2 nodos, 8 GPU NVIDIA H100 80 GB por nodo (16 GPU en total para la configuracion validada). Dado el tamano de 750B parametros en FP8 (aproximadamente 750 GB solo de pesos, sin contar estados de runtime ni cache KV), se necesita un despliegue multi-GPU/multi-nodo; no se indica la configuracion minima exacta.
- VRAM estimada: no disponible de forma explicita. Como referencia aritmetica, 750B en FP8 a 1 byte por peso supone del orden de 750 GB de pesos, por lo que no cabe en una GPU individual ni en un nodo de 8 GPU de 80 GB (640 GB) sin mayor reparto o cuantizacion adicional; la configuracion validada usa dos nodos.
- GPU recomendadas: NVIDIA H100 80 GB en configuracion 2x8 con RDMA. No se documentan configuraciones con A100, H200, RTX 4090 ni GPU de consumo: por tamano, no cabe en GPU consumer.
- Software y red: NVIDIA Container Toolkit, runtime CUDA 13, Ubuntu 24.04.3 en contenedor, `--shm-size=100g`, `--ulimit memlock=-1` y acceso a `/dev/infiniband` para la comunicacion distribuida.
- Opciones de despliegue documentadas: contenedor FlagOS-Nvidia con vLLM 0.34.0 y plugin FlagOS 0.5.0.dev0, FlagGems 0.0.0+g9893806 y FlagGems-vLLM 0.3.0.dev1; servidor arrancado con el script `formal-serve-block128.sh` y endpoint de salud en el puerto 31751. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Alternativa de despliegue: ediciones Token Factory para Hygon, Moore Threads y Huawei Ascend (esta ultima ya desplegada por Qingmao Intelligence sobre supernodos Ascend 910C).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni resultados de benchmarks de otros modelos). La unica comparacion cualitativa recogida es la afirmacion de Zhipu de que GLM-5.4, con 750B, alcanza la capacidad intelectual de modelos de 2-3T, sin identificar esos modelos ni aportar cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.4 (Zhipu), edicion FlagOS NVIDIA FP8 | 750B | No disponible | Apache-2.0 | Repositorio HF FlagRelease; imagen publica no anunciada | Arquitectura Loop Transformer |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se proporcionan referencias |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, con fecha de creacion 2026-12-08 y actualizacion 2026-12-24; es un artefacto muy reciente y sin validacion comunitaria visible.
- El propio README advierte de que "la ubicacion publica de la imagen no ha sido anunciada" y de que no se proporciona un identificador de descarga publico verificado para el checkpoint MXFP8 exacto: el usuario debe aportar su propio `IMAGE_REF` fijado por digest y un `MODEL_DIR` con permisos de acceso. Las instrucciones de descarga con `modelscope` apuntan al repositorio FlagRelease, pero el chequeoexige `config.json` y `model.safetensors.index.json` presentes.
- La configuracion solo se ha validado en 2 nodos x 8 H100 80 GB con CUDA 13, PyTorch 2.14.0 y vLLM 0.34.0 con complementos en versiones de desarrollo (`0.5.0.dev0`, `0.3.0.dev1`); reproducir en otro hardware o version de stack no esta garantizado.
- Requisitos infraestructurales altos: RDMA/InfiniBand, `--shm-size=100g`, `memlock` ilimitado y despliegue multi-nodo, lo que descarta entornos de una sola GPU o de consumo.
- Idiomas soportados solo zh y en; no hay informacion sobre castellano.
- Sin datos de contexto: no se puede planificar documentacion larga, RAG sin troceado agresivo ni conversaciones de historial extenso con garantias.
- Sin datos de sesgo, alucinacion ni evaluaciones de seguridad; al ser un modelo orientado a codigo y vision que invoca herramientas, en produccion conviene aislar la ejecucion de las herramientas llamadas y validar las salidas antes de actuar sobre sistemas reales.
- Licencia Apache-2.0 favorable a uso comercial del modelo y del stack, pero la licencia no cubre los pesos originales de GLM-5.4 si se obtienen de una fuente distinta; el README indica usar el checkpoint oficial MXFP8 "de una fuente que este autorizado a acceder".
- Las afirmaciones de rendimiento ("nivel de 2-3T", "resultados destacados") provienen de material de Zhipu y no de evaluaciones independientes; no hay tablas de benchmarks publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FlagRelease/GLM-5.4-FP8-nvidia-FlagOS
- AnythingLLM (cliente de chat integrado en la guia): https://anythingllm.com/
- Registro de contenedor referenciado en el README: harbor.baai.ac.cn/flagrelease-public/flagrelease-nvidia-release-model_glm-5.4-fp8-tree_0.7.0-gems_0.0.0.g9893806-cx_none-python_3.12.3-torch_cuda-2.14.0.cu130-pcp_cuda13.0-gpu_nvidia004-arc_amd64-driver_580.126.20:202612240756 (ubicacion publica no anunciada segun el README)
- Paper, blog oficial, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
