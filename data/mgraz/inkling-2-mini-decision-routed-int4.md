# mgraz/inkling-2-mini-decision-routed-int4

## Resumen

Inkling 2 Mini Decision Routed INT4 es una cuantizacion comunitaria del modelo eltokh7/inkling-2-mini-decision, a su vez derivado de Inkling-2-Mini de Thinking Machines Lab. No es un modelo generativo de texto: se trata de un modelo de decision que recibe texto y una pregunta tipada (por ejemplo, una pregunta de opcion multiple) y devuelve una respuesta estructurada, como un identificador de opcion y sus probabilidades asociadas. No emite tokens de texto.

La aportacion principal de esta build es el empaquetado en INT4 de los expertos enrutados de la arquitectura MoE, lo que reduce el checkpoint de unos 48 GiB en BF16 a aproximadamente 15 GiB en disco. El modelo incorpora un cargador en PyTorch que ejecuta la inferencia sobre Metal mediante MPS, pensado para Apple Silicon, con un caso validado en un Apple M5 Pro con 24 GB de memoria unificada.

El checkpoint declara 1.146.044.928 parametros totales en safetensors y licencia Apache 2.0. Su interes practico es acercar un modelo MoE de decision a hardware de consumo Apple, manteniendo las cabezas de decision originales del modelo base y un formato de pesos empaquetado que requiere el script incluido para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con expertos enrutados; modelo de decision, no generativo de texto |
| Parametros totales | 1.146.044.928 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con signo en las proyecciones de expertos enrutados, una escala BF16 por grupo de 64 pesos; el resto de pesos mantiene su precision original (BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (requiere el cargador `inkling_mini_int4.py` incluido) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) orientado a tareas de decision: recibe texto y una pregunta tipada y produce una salida estructurada en lugar de texto libre. En preguntas de opcion multiple devuelve el identificador de la opcion seleccionada junto con las probabilidades. La cuantizacion afecta exclusivamente a las proyecciones de los expertos enrutados, que se almacenan como enteros de 4 bits con signo y una escala BF16 por cada grupo de 64 pesos; el runtime mantiene los pesos empaquetados y descomprime solo los expertos seleccionados en cada paso. El resto de componentes, incluidas las cabezas de decision del modelo original, conserva su precision original.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La revision del checkpoint fuente citada en la model card es `dc334283b9a69ef68622fae41317ba9c698ab7f6`.

## Capacidades

- Clasificacion y decision sobre texto: dado un texto y una pregunta tipada, devuelve una respuesta estructurada.
- Preguntas de opcion multiple: retorna el identificador de la opcion elegida y las probabilidades asociadas.
- Salida estructurada en JSON mediante el script de inferencia incluido.
- Ejecucion local en Apple Silicon mediante MPS, con fallback a CPU (`--device cpu`) en maquinas sin Metal.
- Inferencia offline una vez instaladas las dependencias (variables `HF_HUB_OFFLINE` y `TRANSFORMERS_OFFLINE`).
- Control del numero de iteraciones del bucle de inferencia mediante el parametro `--loops`.
- No genera texto: no debe emplearse como modelo conversacional ni de generacion libre.
- Soporte de tool calling, agentes, vision, audio y modo de razonamiento extendido: no disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto de la incidencia y una lista de equipos o categorias, y devuelve la opcion asignada con su probabilidad, lo que permite enrutar automaticamente casos como el ejemplo de la model card (que equipo debe gestionar un cobro duplicado).
- Moderacion y clasificacion de contenido: se le presenta un texto y un conjunto cerrado de etiquetas de politica, y devuelve la etiqueta seleccionada con scores para umbralizar decisiones.
- Enrutamiento de consultas en un pipeline RAG: dado el texto de la consulta del usuario y un conjunto de rutas o indices disponibles, el modelo elige la ruta mas probable antes de recuperar documentos.
- Clasificacion de intenciones en asistentes conversacionales: con una lista tipada de intenciones, devuelve la intencion detectada y su distribucion de probabilidad, util para decidir el siguiente paso del dialogo.
- Etiquetado asistido en anotacion de datos: el modelo propone una opcion entre las candidatas y sus probabilidades, que el anotador humano revisa, acelerando el proceso en tareas de clasificacion supervisada.
- Decisiones de escalado en entornos locales: al ejecutarse en un portatil Apple Silicon con 24 GB de memoria unificada, permite incorporar un clasificador de decision en herramientas de escritorio sin depender de la nube.
- Evaluacion de politicas o reglas: presentando un caso y un conjunto de acciones posibles, se obtiene la accion preferida con su probabilidad para auditar decisiones automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Disco: al menos 15 GiB libres para el checkpoint, mas espacio para dependencias; el repo ocupa 15,8 GB.
- Memoria: el caso validado por el autor es un Apple M5 Pro con 24 GB de memoria unificada; no se especifica el minimo exacto para otros equipos.
- GPU: el objetivo principal es Apple Silicon con Metal (MPS). En maquinas sin MPS, el cargador admite `--device cpu`, con la penalizacion de rendimiento correspondiente.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el cargador incluido esta orientado a MPS y CPU, y los expertos empaquetados requieren `inkling_mini_int4.py` para cargarse.
- Despliegue: script propio `inkling_mini_int4.py` con Python 3.12 y `uv`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Entorno: se recomienda ejecucion offline con `HF_HUB_OFFLINE=1` y `TRANSFORMERS_OFFLINE=1` tras instalar dependencias.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini Decision Routed INT4 (este) | 1.146.044.928 | no disponible | safetensors INT4 empaquetado | Apache 2.0 | Modelo de decision, cargador MPS/CPU propio, ~15 GiB en disco |
| eltokh7/inkling-2-mini-decision | no disponible | no disponible | no disponible | no disponible | Modelo base de esta cuantizacion |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo original del que deriva la familia |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos base en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, por lo que no sirve para chat, redaccion ni generacion de codigo.
- Requiere el cargador incluido (`inkling_mini_int4.py`); los expertos empaquetados no se pueden cargar con un pipeline estandar de Transformers.
- El soporte esta centrado en Apple Silicon con MPS; el rendimiento en CPU puede ser muy inferior y no hay soporte documentado para CUDA.
- La cuantizacion INT4 de los expertos puede introducir perdida de precision frente al checkpoint BF16; no se han publicado metricas de degradacion.
- No hay informacion sobre sesgos, riesgo de alucinacion (limitado por el formato de decision, pero presente en la seleccion de opciones) ni cobertura idiomatica.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una build comunitaria sin validacion externa conocida.
- Aunque la licencia es Apache 2.0, conviene revisar los ficheros LICENSE y NOTICE del repositorio y las condiciones del modelo base antes de un uso comercial.
- Al no publicarse benchmarks, no hay evidencia cuantitativa de calidad frente al modelo sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mgraz/inkling-2-mini-decision-routed-int4
- Modelo base de la cuantizacion: https://huggingface.co/eltokh7/inkling-2-mini-decision
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
