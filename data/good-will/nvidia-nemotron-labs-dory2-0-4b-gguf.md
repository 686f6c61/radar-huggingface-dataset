# Good-Will/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory2.0 4B GGUF es la cuantizacion en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B en BF16, publicada por el usuario Good-Will para su uso con llama.cpp. Se trata de un modelo pequeno (4.116.202.816 parametros) orientado a razonamiento, matematicas, generacion de codigo y uso de herramientas, con capacidad de "pensar" antes de responder y de desactivar ese modo para obtener respuestas rapidas. Su rasgo diferencial es que es un modelo con bucles (looped): el usuario elige cuantas veces se ejecutan las capas intermedias en cada paso, de modo que 1 bucle prioriza la velocidad y 4 bucles aportan mas computo para tareas dificiles.

El repositorio ofrece dos cuantizaciones: Q4_K_M (2,7 GB), pensada para tarjetas graficas de 4 GB y Macs de 8 GB, y Q5_K_M (3,0 GB), para equipos con mas margen de memoria. Segun la model card, el archivo de 2,7 GB presenta un 71 % menos de deriva respecto al modelo original que un Q4_K_M estandar del mismo tamano (0,0036 frente a 0,0124), y resuelve practicamente las mismas tareas que el original: 299 frente a 298 de 400 llamadas a herramientas, 134 frente a 134 de 200 instrucciones exactas y 189 frente a 189 de 200 problemas matematicos.

Es relevante ahora porque permite ejecutar un modelo de razonamiento con soporte de tool calling en hardware de consumo muy limitado, aunque con una salvedad importante: llama.cpp todavia no soporta Dory en una release oficial y requiere compilar una rama especifica (PR #32766) hasta que se integre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles ajustables en las capas intermedias (looped model); numero de capas y detalles internos no disponibles |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32.768 tokens (la model card usa 8192 por defecto y 32768 para textos largos); contexto nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (2,7 GB) y Q5_K_M (3,0 GB); generadas con imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (libreria llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

La model card no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. Lo que si se describe es que Dory2.0 4B es un modelo de NVIDIA disenado para razonamiento, matematicas, codigo y uso de herramientas, con un modo de razonamiento activable y desactivable mediante el parametro `enable_thinking`.

La innovacion tecnica destacable es su naturaleza de modelo con bucles: en lugar de ejecutar una sola vez las capas intermedias, el modelo puede repetirlas un numero configurable de veces (`dory2.num_loops`, de 1 a 4). Segun los resultados de NVIDIA sobre el modelo original, el rendimiento escala con los bucles en tareas de razonamiento, con la mayor ganancia en el segundo bucle. Con 1, 2, 3 y 4 bucles, AIME25 pasa de 74,8 a 91,4, 93,2 y 94,6; SWE-bench Verified de 47,1 a 61,5, 64,1 y 65,5; y Terminal-Bench 2.1 de 14,5 a 25,8, 30,8 y 30,1 (el tercer bucle supera ligeramente al cuarto en esta ultima prueba). Esta arquitectura permite intercambiar computo por calidad en tiempo de inferencia sin cambiar de modelo.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento ("thinking") activable o desactivable.
- Razonamiento matematico y resolucion de problemas, incluidos problemas de competicion (AIME25) con hasta 8K tokens de razonamiento.
- Generacion de codigo y actuacion como agente de programacion (SWE-bench Verified).
- Uso de herramientas y llamadas a funciones (tool calling / function calling).
- Ejecucion como agente en entornos de terminal (Terminal-Bench 2.1).
- Ajuste de computo de razonamiento mediante el numero de bucles (1 a 4).
- Conversaciones con plantilla de chat (formato conversacional con soporte `--jinja`).

## Casos de uso

- Asistente local de matematicas en un portatil con Mac de 8 GB: el archivo Q4_K_M con 2 bucles resuelve problemas con un formato cercano al modelo original (189 de 200 en la prueba de matematicas) y permite desactivar el razonamiento para consultas rapidas.
- Agente de programacion en tarjetas de 6 GB o mas: con Q5_K_M y 4 bucles aprovecha la mejora sustancial en SWE-bench Verified (65,5 frente a 47,1 con un bucle) para tareas de correccion de codigo en proyectos pequenos.
- Automatizacion de llamadas a herramientas en aplicaciones locales: el modelo soporta tool calling y puede integrarse en un servidor `llama-server` con plantilla Jinja para asistentes que consulten APIs o ejecuten acciones.
- Prototipado de agentes de terminal en hardware modesto: con 3 bucles obtiene su mejor resultado en Terminal-Bench 2.1 (30,8), util para experimentar con flujos de lineas de comandos sin infraestructura en la nube.
- Evaluacion de modelos de razonamiento en entornos de investigacion con recursos limitados: la variabilidad de bucles (1 a 4) y del tamano de cuantizacion permite estudiar el compromiso entre computo, memoria y precision con un solo modelo.
- Procesamiento de textos largos en linea de comandos: subiendo el contexto a 32K tokens (unos 0,9 GB adicionales a dos bucles) se pueden resumir o analizar documentos extensos en local.
- Cliente de chat local en el navegador: `llama-server` expone la interfaz en `http://localhost:9931`, adecuada para pruebas interactivas o demos internas.

## Benchmarks y rendimiento

Resultados del modelo original de NVIDIA segun numero de bucles (de la model card):

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---:|---:|---:|---:|
| AIME25 (matematicas) | 74,8 | 91,4 | 93,2 | 94,6 |
| SWE-bench Verified | 47,1 | 61,5 | 64,1 | 65,5 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | 30,8 | 30,1 |

Comparacion de tareas resueltas entre el original y la cuantizacion Q4_K_M (dos bucles, sin muestreo aleatorio):

| Prueba | Original | Q4_K_M | Q4_K_M (version anterior) |
|---|---:|---:|---:|
| Llamadas a herramientas | 298/400 (74,5 %) | 299/400 (74,8 %) | no disponible |
| Instrucciones exactas | 134/200 (67,0 %) | 134/200 (67,0 %) | no disponible |
| Matematicas hasta 8K tokens | 189/200 (94,5 %) | 189/200 (94,5 %) | no disponible |
| Matematicas hasta 4K tokens | 177/200 (88,5 %) | 171/200 (85,5 %) | no disponible |

Deriva respecto al original en Q4_K_M: 0,0036 frente a 0,0124 de un Q4_K_M estandar del mismo tamano (71 % menor). Los resultados detallados de la version anterior de Q4_K_M no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Memoria en Apple M5 Pro con 48 GB, contexto de 8K: 3,0 GB (1 bucle) a 3,3 GB (4 bucles) con Q4_K_M; 3,3 a 3,6 GB con Q5_K_M.
- Memoria con contexto de 32K: 3,6 GB (1 bucle) a 4,9 GB (4 bucles) con Q4_K_M; 3,9 a 5,1 GB con Q5_K_M. La model card indica unos 3,4 GB de GPU con dos bucles y contexto de 16K (calculado).
- Tarjeta grafica de 4 GB: Q4_K_M recomendado con contexto limitado a `-c 8192`; hay que tener en cuenta el driver y la pantalla, y CUDA puede requerir algo mas que la medicion en Mac.
- Mac de 8 GB: Q4_K_M; un Mac de 16 GB o una tarjeta de 6 GB o mas admiten Q5_K_M.
- Rendimiento en M5 Pro (Q4_K_M): 80 tokens/s de generacion con 1 bucle, 55 con 2, 42 con 3 y 34 con 4; lectura de prompt de 1.294 a 529 tokens/s segun bucles. Con Q5_K_M: de 70 a 30 tokens/s de generacion.
- Opciones de despliegue: llama.cpp (rama `nemotron-academia`, commit c7a2009584dce855eb7dece379010e89f1ceb521, con `-DGGML_CUDA=ON` para NVIDIA) y servidor `llama-server`. No se mencionan vLLM, Ollama ni TGI.
- Ajustes recomendados de muestreo: `--temp 1.0 --top-p 0.95 --top-k 0 --min-p 0`.
- Alto razonamiento: la model card sugiere `-c 16384` para preguntas dificiles porque el modelo a veces razona durante mucho tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Dory2.0 4B GGUF Q4_K_M | 4,12B | hasta 32K (configurable) | AIME25 91,4 y SWE-bench 61,5 con 2 bucles (original) | OpenMDW 1.1 | GGUF en HF; requiere rama de llama.cpp |
| Dory2.0 4B BF16 (original) | 4,12B | no disponible | Ver tabla de benchmarks | OpenMDW 1.1 | HF (base_model) |
| Q4_K_M estandar del mismo tamano | 4,12B | no disponible | 0,0124 de deriva frente a 0,0036 de esta cuantizacion | no disponible | generado con herramienta de llama.cpp |
| Otras alternativas de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de modelos comparables de otros fabricantes; los unicos puntos de comparacion son el propio original y una cuantizacion Q4_K_M estandar.

## Limitaciones y advertencias

- Soporte incompleto en llama.cpp: no esta en ninguna release oficial y exige compilar una rama concreta (PR #32766). Con dos voces de la model card, el ID del repositorio citado en el comando de ejemplo difiere del repositorio de este ficha (`Me-Daniel/...` frente a `Good-Will/...`), por lo que hay que verificar el identificador al descargar.
- El formato de los archivos GGUF puede cambiar cuando Dory se integre en llama.cpp, con actualizaciones posteriores de estos archivos.
- Solo ingles: no hay capacidad multilingue declarada.
- Llamadas a herramientas multiples: cuando una peticion requiere varias llamadas a la vez, Dory a menudo realiza solo una, comportamiento que tambien presenta el original.
- Riesgo de razonamiento excesivo en preguntas dificiles, que puede agotar el contexto; se recomienda ampliar a 16K o 32K en esos casos.
- Rendimiento inferior en matemáticas con menos presupuesto de razonamiento: 171 frente a 177 de 200 con 4K tokens.
- Latencia crece con el numero de bucles: en M5 Pro pasa de 80 a 34 tokens/s entre 1 y 4 bucles.
- Licencia OpenMDW 1.1: es necesario revisar sus terminos antes de uso comercial; la ficha la etiqueta como "other".
- Mediciones realizadas en Mac; el rendimiento en GPU NVIDIA no esta verificado por el autor de la cuantizacion.
- Alucinacion y sesgos: no se han publicado datos especificos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Good-Will/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Pull request de llama.cpp para Dory: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp con soporte Dory: https://github.com/shan18/llama.cpp/tree/nemotron-academia
