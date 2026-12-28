# FlagRelease/GLM-5.4-FP8-hygon-FlagOS

## Resumen

GLM-5.4-FP8-hygon-FlagOS es una distribucion adaptada del modelo Zhipu GLM-5.4 en precision FP8 (mxfp8), publicada por la comunidad FlagRelease sobre el stack de software FlagOS. El modelo base GLM-5.4 es el buque insignia de Zhipu y el primero en adoptar la arquitectura Loop Transformer, que ejecuta dos rondas de computo recurrente sobre las 28 capas intermedias de la red para aumentar la profundidad computacional efectiva sin incrementar el numero de parametros. Con unos 754.000 millones de parametros y un repositorio de 780,3 GB distribuido en 282 ficheros safetensors (aproximadamente 727 GB de pesos), Zhipu situa su capacidad intelectual segun su propia documentacion en el rango de un modelo de 2 a 3 billones de parametros.

La relevancia de esta publicacion concreta es la adaptacion para hardware no NVIDIA: FlagOS, la plataforma de Zhongzhi, ofrece imagenes optimizadas para nueve plataformas de chips y ediciones Token Factory para Hygon, Moore Threads y Huawei Ascend. Esta ficha corresponde a la edicion FlagOS-Hygon, preparada para aceleradores Hygon DCU BW1101 (gfx938) con 143,98 GiB por tarjeta y despliegue en dos nodos de ocho tarjetas (TP=16) sobre vLLM 0.32.0 con FlagGems y FlagTree.

Ademas de generacion de codigo, el modelo combina capacidades de comprension visual que amplian el ambito del codigo generalizado: puede escribir codigo y llamar herramientas profesionales para tareas como creacion de video, desarrollo de videojuegos, modelado 3D y diseno mecanico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (transformer recurrente; dos rondas de computo sobre las 28 capas intermedias) |
| Parametros totales | 753.985.860.610 (aproximadamente 754B) |
| Parametros activos | no disponible (la model card no confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (mxfp8) en los pesos publicados; no se documentan otras variantes en la model card |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (282 ficheros, aproximadamente 727 GB) |

## Arquitectura y entrenamiento

GLM-5.4 emplea la arquitectura Loop Transformer, presentada por Zhipu como la primera de su familia en usarla. La innovacion central es la reutilizacion recurrente: las 28 capas intermedias del modelo se ejecutan en dos rondas de computo, lo que incrementa la profundidad efectiva de calculo sin anadir parametros. El resultado, segun la documentacion oficial, es una capacidad equiparable a la de un modelo de 2–3 billones de parametros con los aproximadamente 754.000 millones del modelo. Los pesos publicados en este repositorio estan cuantizados en mxfp8.

No se dispone de datos en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron etapas de RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan detalles del proceso de cuantizacion FP8. La model card si describe el trabajo de adaptacion: FlagOS proporciono imagenes optimizadas para nueve plataformas de chips, con ediciones Token Factory para Hygon, Moore Threads y Huawei Ascend, y una validacion rigurosa comparando el rendimiento y los resultados del stack FlagOS frente a los stacks nativos en varios benchmarks publicos.

## Capacidades

- Generacion de texto y razonamiento general en chino e ingles.
- Generacion de codigo, con un enfasis especial en programacion visual: la model card cita resultados destacados en programacion visual, recreacion visual y tareas de horizonte largo sobre un benchmark interno de 200 casos.
- Llamada a herramientas (tool calling): el modelo puede invocar herramientas profesionales para completar tareas complejas.
- Capacidades visuales combinadas con generacion de codigo, habilitando tareas de codigo generalizado.
- Aplicaciones de codigo para creacion de video, desarrollo de videojuegos, modelado 3D y diseno mecanico.
- Ejecucion de tareas de horizonte largo (long-horizon tasks) segun la evaluacion interna de Zhipu.
- No se documentan en la informacion disponible capacidades de audio ni un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Desarrollo de videojuegos asistido: el modelo puede generar codigo de gameplay y sistemas de juego apoyandose en su capacidad de programacion visual y de llamada a herramientas, adecuado para tareas de desarrollo largo que requieren mantener coherencia entre iteraciones.
- Modelado 3D y diseno mecanico automatizado: la combinacion de comprension visual y generacion de codigo permite al modelo invocar herramientas profesionales de CAD o modelado para traducir requisitos en artefactos intermedios y codigo de automatizacion.
- Creacion de video por codigo: el modelo puede escribir codigo y llamar herramientas de procesamiento de video, lo que resulta adecuado para pipelines de postproduccion programaticos.
- Programacion visual y recreacion de interfaces: a partir de una captura o especificacion visual, el modelo puede reconstruir componentes de interfaz, escenario citado en el benchmark interno de 200 casos de Zhipu.
- Tareas de agentes de horizonte largo: el soporte de tool calling y los objetivos de rendimiento en tareas largas permiten usarlo en flujos multicomponente donde el modelo planifica y ejecuta pasos sucesivos.
- Investigacion sobre inferencia en hardware no NVIDIA: el repositorio incluye imagen Docker, variables de entorno y scripts para vLLM sobre Hygon DCU, util para evaluar el stack FlagOS como alternativa a CUDA en entornos con chips domesticos.
- Despliegue empresarial privado de gran escala: la edicion Token Factory sobre datos internos de la organizacion, con despliegue en dos nodos de ocho DCU cada uno (TP=16) segun la guia incluida.

## Benchmarks y rendimiento

La model card menciona un benchmark interno de codigo en escenarios reales de 200 casos, en el que GLM-5.4 obtiene "resultados destacados" en programacion visual, recreacion visual y tareas de horizonte largo. No se publican tablas numericas ni resultados de MMLU, HumanEval u otros benchmarks en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| Benchmark interno de codigo de Zhipu (200 casos) | resultados destacados en programacion visual, recreacion visual y tareas de horizonte largo; cifras no disponibles |
| Benchmarks publicos (MMLU, HumanEval, GSM8K, etc.) | no disponibles en la informacion proporcionada |
| Comparativa FlagOS vs. stacks nativos | se indica validacion en varios benchmarks publicos; cifras no disponibles |

## Requisitos de hardware

- Pesos completos en FP8: aproximadamente 727 GB en 282 shards safetensors; el repositorio ocupa 780,3 GB.
- Configuracion documentada: dos nodos con ocho Hygon DCU BW1101 (gfx938) cada uno, 143,98 GiB por tarjeta, 16 tarjetas en total la inferencia. Con esa memoria agregada (alrededor de 2,3 TB), la inferencia TP=16 es la unica configuracion oficial documentada.
- No cabe en GPU de consumo: con 727 GB de pesos, ni siquiera una RTX 4090 (24 GB) ni una H100 (80 GB) individual pueden alojar el modelo completo; se requiere un cluster multi-nodo.
- GPU recomendadas: Hygon DCU BW1101 x8 por nodo (recomendacion de la guia). No se documentan configuraciones para A100, H100 ni otras GPU NVIDIA o Ascend en esta ficha, aunque la introduccion menciona ediciones Token Factory para Ascend 910C y Moore Threads.
- Opciones de despliegue: imagen Docker FlagOS-Hygon con vLLM 0.32.0, vllm-plugin-fl 0.5.0-dev, FlagGems 5.5.0.dev, FlagTree 0.7.1a1 y PyTorch 2.10.0; requisitos host: Ubuntu 24.04.2 LTS, driver 6.4.0-V1.7.0c (hy-smi 1.26.0), DTK 26.04 compatible con ROCm 6.4.0, Docker 24.0.0. No se documenta soporte con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La guia fija VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=1800, lo que sugiere margenes amplios por ejecucion en este entorno.
- Interconexion: despliegue dual-node con RCCL/RoCE (variables NCCL_IB_*, NCCL_SOCKET_IFNAME=eth0) y shm-size de 128 GB en el contenedor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue documentado | Rendimiento citado |
|---|---|---|---|---|---|
| GLM-5.4 (edicion FlagOS-Hygon) | aproximadamente 754B | no disponible | Apache 2.0 | Hygon DCU x16 (vLLM 0.32.0 + FlagOS) | codigo y vision destacados (cifras no disponibles) |
| GLM-5.4 base de Zhipu | aproximadamente 754B | no disponible | no disponible en esta ficha | no disponible | capacidad equivalente a 2–3T segun Zhipu |
| Edicion FlagOS-Huawei Ascend Token Factory | no disponible | no disponible | no disponible | Ascend 910C supernodos | no disponible |
| Edicion FlagOS-Moore Threads Token Factory | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones milimétricas independientes; la afirmacion de capacidad equivalente a 2–3T proviene de Zhipu y no se acompana de datos verificables en la informacion proporcionada.
- Idiomas limitados a chino e ingles: el rendimiento en castellano u otras lenguas no esta documentado y no deberia asumirse.
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones especiales documentadas en la model card. En la practica, conviene revisar si las licencias de las herramientas externas invocadas imponen condiciones adicionales al usuario.
- La unica configuracion de inferencia documentada exige dos nodos con ocho DCU cada uno (TP=16) y comparticion de pesos en la misma ruta de ambos nodos; la puesta en marcha esta atada a una imagen Docker concreta y a un conjunto amplio de variables de entorno, con el riesgo de deriva de compatibilidad que ello implica.
- Contexto, datos de entrenamiento y proceso de cuantizacion no se describen, lo que limita la evaluacion rigurosa para despliegues en produccion.
- El repositorio aparecia con 0 descargas y 0 likes en el momento de consulta (creado el 2026-12-28), por lo que el soporte de la comunidad y el historial de incidencias son practicamente inexistentes.
- Advertencia operativa particular para este repositorio: la guia de uso de la model card esta adaptada al entorno Ascend y usa terminos de ese stack, mientras que esta edicion corresponde a Hygon DCU; conviene contrastar los parametros de despliegue con la documentacion especifica de Hygon antes de usarla.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/GLM-5.4-FP8-hygon-FlagOS
- Imagen Docker FlagOS-Hygon (harbor.baai.ac.cn/flagrelease-public/glm5.4-hygon001-gems5.5.0-tree0.7.1-cxnone-plugin0.0.0-gemsvllm0.3.0-vllm0.32.0-cp310-pt210-dtk2604-x64-6.4.0-v1.7.0c:202612240225): no disponible como URL navegable
- Paper, blog oficial y demos: no disponibles en la informacion proporcionada
