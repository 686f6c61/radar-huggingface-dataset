# MouseWurX/Riker-89Bob-A6B-Flash-Next-REAP70-GGUF

## Resumen

Riker 89Bob A6B Flash-Next REAP70 GGUF es una version podada mediante REAP (router-weighted expert activation pruning) del modelo Qwen/Qwen3.8-Flash-Next, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba (Qwen) y adaptado aqui por MouseWurX, autor del proyecto personal Bob. El podado elimina 153 de los 512 expertos de cada una de las 48 capas, conservando el 70 % (359 expertos por capa), lo que deja unos 88,9B parametros de los 125B del modelo base (sin contar el embedding n-gram de 51B ni la capa MTP).

El modelo resuelve un problema practico: acercar las capacidades del Flash-Next completo a un ordenador domestico con 16 GB de VRAM y 32 GB de RAM. Para ello no entrena ni repara nada: selecciona expertos con puntuaciones REAP calculadas sobre tareas diarias reales del asistente (correo, ficheros de oficina, codigo) y re-cuantiza desde el GGUF Q8_0 de Unsloth usando un imatrix propio del autor.

Es relevante ahora porque demuestra un flujo completo de compresion de un MoE grande y abierto basado en el principio de pruning guiado por trazas de enrutamiento del router, con evaluacion en conjuntos reservados que no participaron en la seleccion de expertos, y ofrece pesos listos para llama.cpp en distintos niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) podado, con capa MTP y embedding n-gram de 51B |
| Parametros totales | ~88,9B segun la model card; 140.827.870.080 segun metadatos del Hub |
| Parametros activos | No disponible (el nombre indica A6B, es decir, ~6B activos, pero la model card no confirma el dato exacto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, Q3_K_M, IQ4_XS, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (qwen-community-1.0) |
| Formato de pesos | GGUF (los ficheros tienen entre 53,5 GB y 95,0 GB segun la cuantizacion) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un MoE de 48 capas y 512 expertos por capa. Sobre el se aplica una poda REAP: por cada capa se calcula una puntuacion por experto equivalente a la frecuencia de seleccion por el router multiplicada por el peso asignado y por el tamano de su salida, sumando sobre cada token de las ejecuciones limpias. Esas ejecuciones son 153 tareas reales del asistente Bob (correo, ficheros de oficina, repositorios de codigo) ejecutadas por el modelo completo con su bucle de herramientas, y solo se conservan las que pasaron los criterios de evaluacion. Los conjuntos de evaluacion se mantuvieron apartados durante todo el proceso.

En cada capa se conservan los 359 expertos con mayor puntuacion (70 %). La lista del 70 % se construyo a partir de la lista del 65 % anadiendo los 26 expertos mas repetidos de la banda entre las listas del 65 % y del 75 %. En la capa 47 la traza solo encontro unos 30 expertos con peso real, y el resto se rellenan por numero de experto. La capa MTP (draft) conserva los expertos mas veces seleccionados en las demas capas; el experto compartido y el resto de componentes no sufren cambios. No hubo reentrenamiento ni reparacion posterior.

Los ficheros se cortaron desde el GGUF Q8_0 de unsloth/Qwen3.8-Flash-Next con el script gguf_cut_experts.py, copiando rodajas completas de experto sin modificar su interior, y se cuantizaron con llama-quantize aplicando un imatrix propio entrenado con conversaciones del autor. Al partir de Q8_0, la re-cuantizacion no procede de BF16. Dos elementos tienen filas que no son multiplos de 256 (la proyeccion down de cada experto, de 640, y el embedding n-gram, de 160): en los IQ2 las proyecciones down usan Q2_0; el resto emplea un tipo de 32 de ancho. El embedding n-gram ocupa unos 29 GB a ~4,5 bits y, con memory mapping activado, se lee del disco sin consumir RAM ni VRAM.

## Capacidades

- Generacion de texto conversacional en el marco del asistente Bob.
- Razonamiento orientado a tareas de oficina: clasificar y responder correo, crear y editar ficheros de oficina.
- Trabajo en proyectos de codigo (uso en repositorios, segun las tareas de evaluacion descritas).
- Busquedas web y manejo de aplicaciones dentro del bucle de herramientas de Bob (segun la descripcion del proyecto).
- Selected expert mask determinista: la lista de expertos conservados esta publicada en keep.json (ids de experto por capa), lo que permite reproducir el corte.
- Soporte de cuantizacion variable de los expertos y del embedding n-gram para ajustar a memoria disponible.
- Modo thinking, tool calling, agentes multi-paso, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de escritorio local: el modelo puede actuar como cerebro de un asistente personal tipo Bob en un equipo domestico con 16 GB de VRAM y 32 GB de RAM, ejecutando tareas de chat, correo y ficheros sin enviar datos fuera.
- Clasificacion y respuesta de correo electronico: reproduce el caso de evaluacion de "Office" e "Inbox" descrito por el autor; con el modelo podado se reduce el coste de inferencia manteniendo capacidades en tareas de correo.
- Edicion de documentos de oficina: generacion y modificacion de hojas de calculo y documentos, uno de los conjuntos con los que se evalua la retencion de capacidades (14 tareas "Office").
- Revision de repositorios de codigo: los 12 casos "Code repo" de evaluacion muestran que el modelo mantiene cierto nivel en analisis de codigo realista, aunque con una caida verificable frente al modelo completo.
- Investigacion en compresion de MoE: el modelo y el repositorio bob-lessons permiten estudiar el efecto de podar expertos en funcion de trazas del router y comparar niveles de retencion (80 %, 70 %, 60 %).
- Experimentos de cuantizacion: la combinacion de imatrix propio, Q2_0 para proyecciones down y memory mapping en el embedding n-gram sirve como referencia para cuantizar MoE con dimensiones no multiplas de 256.

## Benchmarks y rendimiento

No se han publicado resultados detallados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona evaluaciones de retencion sobre conjuntos reservados por tarea ("Office" sobre 14, "Code repo" sobre 12, "Web" sobre 11, e "Inbox" parcialmente cortado en el texto disponible), pero la tabla de puntuaciones no aparece completa en la informacion proporcionada.

| Conjunto | Tareas | Resultado |
|---|---|---|
| Office | 14 | No disponible en el extracto |
| Code repo | 12 | No disponible en el extracto |
| Web | 11 | No disponible en el extracto |
| Inbox | No disponible | No disponible en el extracto |

## Requisitos de hardware

- VRAM estimada segun fichero: IQ2_XXS 53,5 GB e IQ2_M 57,3 GB pueden ejecutarse con offload parcial a CPU y memory mapping del embedding n-gram; Q3_K_M 75,4 GB, IQ4_XS 77,8 GB y Q4_K_M 95,0 GB requieren mas memoria combinada de GPU y sistema.
- Objetivo declarado del autor: ordenador domestico con GPU de 16 GB y 32 GB de RAM, apoyandose en el memory mapping del embedding n-gram (unos 29 GB que se leen del disco sin ocupar RAM ni VRAM).
- GPU recomendadas: no hay recomendaciones especificas en la informacion; por tamano, encajan GPUs de servidor como A100 80 GB o H100 80 GB para los cuantizados mayores, y GPUs de consumo con offload para los IQ2.
- Despliegue: llama.cpp (unico backend indicado; funciona con builds que ejecutan Qwen/Qwen3.8-Flash-Next). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Se requiere espacio en disco suficiente para el fichero completo (entre 53,5 GB y 95,0 GB) y, para el memory mapping, acceso rapido al almacenamiento del embedding n-gram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Riker 89Bob A6B Flash-Next REAP70 (este) | ~88,9B (70 % de expertos) | No disponible | GGUF IQ2 a Q4_K_M | Qwen Community 1.0 | Hugging Face (MouseWurX) |
| Qwen/Qwen3.8-Flash-Next (base) | ~125B (sin embedding ni MTP) | No disponible | No disponible en la info | Qwen Community 1.0 | Hugging Face (Qwen) |
| Bobert (80 % de expertos) | No disponible | No disponible | No disponible | Qwen Community 1.0 | Hugging Face (MouseWurX) |
| Bill (60 % de expertos) | No disponible | No disponible | No disponible | Qwen Community 1.0 | Hugging Face (MouseWurX) |

## Limitaciones y advertencias

- El podado no se reentrena: los expertos eliminados no se compensan, por lo que la perdida de capacidad en tareas fuera del ambito de las trazas (correo, oficina, codigo) no esta caracterizada.
- Los expertos se eligieron con trazas de tareas concretas del asistente Bob; otros dominios poco representados pueden sufrir degradaciones mayores.
- En la capa 47 la traza solo encontro unos 30 expertos con peso real, y el resto se rellena por numero de experto: es una decision de compromiso sin evaluacion publica individualizada.
- La cuantizacion parte de Q8_0 y no de BF16; el embedding n-gram se cuantiza a ~4,5 bits (~29 GB), lo que anade perdida adicional.
- Los ficheros son mas grandes de lo que sugiere el nombre de la cuantizacion por las dimensiones no multiplas de 256.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no documentados en la informacion proporcionada.
- Licencia Qwen Community 1.0: es una licencia "other" con condiciones propias; conviene revisar el archivo LICENSE antes de un uso comercial.
- Solo hay un "like" y 1106 descargas: es una modificacion reciente (creada el 24-11-2026) y la comunidad no la ha validado de forma amplia.
- No se declaran idiomas soportados en los metadatos.
- El repo ocupa 359,9 GB en total por contener todas las cuantizaciones; el despliegue exige espacio de disco considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouseWurX/Riker-89Bob-A6B-Flash-Next-REAP70-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del proyecto Bob: https://github.com/MouseWurX/Bob
- Perfil del autor: https://huggingface.co/MouseWurX
- Dataset bob-lessons: https://huggingface.co/datasets/MouseWurX/bob-lessons
- Licencia: https://huggingface.co/MouseWurX/Riker-89Bob-A6B-Flash-Next-REAP70-GGUF/blob/main/LICENSE
- Referencia a REAP (Lasby et al. 2025, router-weighted expert activation pruning): citada en la model card; no se proporciona URL directa.
