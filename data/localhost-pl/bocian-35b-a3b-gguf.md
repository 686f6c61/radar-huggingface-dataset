# localhost-pl/Bocian-35B-A3B-GGUF

## Resumen

Bocian-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo Bocian S 1.01, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por localhost-pl y orientado a generacion de texto, razonamiento y uso agéntico. El modelo base cuenta con 35.896.293.748 parametros totales y una nomenclatura A3B que indica aproximadamente 3.000 millones de parametros activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano.

Esta version GGUF esta pensada para su ejecucion en llama.cpp y requiere un parche especifico (`nvfp4_act_sat.patch`) porque el modelo fue entrenado con cuantizacion de activaciones que el llama.cpp estandar no reproduce; sin dicho parche la generacion produce texto corrupto. El modelo soporta polaco (pl) e ingles (en), incorpora modo de razonamiento configurable (con etiquetas think y niveles `low`, `high`, `xhigh` y `off`) y se distribuye bajo licencia Apache-2.0.

La relevancia actual radica en que combina una arquitectura MoE eficiente con soporte de razonamiento y uso de herramientas, empaquetado en un unico archivo IQ3_S de 18,4 GB mas un archivo complementario de embeddings de capa de 11,5 GB, lo que permite ejecutarlo en equipos de consumo como un Mac con M4 Pro y 24 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 35.896.293.748 |
| Parametros activos | Aproximadamente 3.000 millones (segun la nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S (archivo principal) y Q4_0 para embeddings de capa (archivo `ple`) |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache-2.0 (modelo); MIT para el parche `nvfp4_act_sat.patch` |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts con 35.896.293.748 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la denominacion A3B. No se dispone de informacion detallada sobre el numero de capas, el numero de expertos, la dimension de las embeddings ni la composicion del dataset de entrenamiento.

La version 1.01, publicada el 18 de diciembre de 2026, es un reentrenamiento del modelo en todos los modos de razonamiento para corregir un fallo por el cual, en algunas configuraciones, el modelo no cerraba correctamente el bloque de razonamiento (etiquetas think). Ademas, se redujeron los pesos de todos los tokens del alfabeto chino en la capa de salida para limitar intrusiones accidentales de caracteres chinos. El modelo fue entrenado con cuantizacion de activaciones (NVFP4 con saturacion, segun el nombre del parche), una tecnica que el llama.cpp estandar no reproduce, de ahi la necesidad de aplicar `nvfp4_act_sat.patch` para obtener inferencia correcta. La version 1.0 original sigue disponible bajo el tag `v1.0`.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Modo de razonamiento (thinking) activado por defecto en nivel `high`, configurable por peticion mediante `chat_template_kwargs` con `reasoning_effort` en valores `low`, `high`, `xhigh` u `off`.
- Uso de herramientas (tool calling) y flujos agénticos; la model card recomienda mantener el razonamiento activado para trabajo con herramientas.
- Razonamiento multi-paso orientado a tareas de agente.
- API compatible con OpenAI servida en `http://127.0.0.1:18080/v1` mediante el script `run_bocian.sh`.
- Capacidad de desactivar el razonamiento globalmente arrancando el servidor con `BOCIAN_THINK=off`.
- No se documentan capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Atencion al cliente en polaco e ingles: el modelo puede mantener conversaciones multi-turno en ambos idiomas y, con el modo de razonamiento en nivel `low` o `off`, reducir la latencia en respuestas simples; para consultas complejas se puede elevar a `high` o `xhigh`.
- Agentes autonomos con uso de herramientas: la model card recomienda el razonamiento activado para trabajo agéntico, por lo que el modelo es adecuado para pipelines donde el agente invoca funciones externas y encadena varios pasos de razonamiento.
- Asistentes de codigo integrados en IDE o CLI local: al ejecutarse en llama.cpp con API compatible con OpenAI, puede conectarse a clientes que esperen ese protocolo y funcionar sin conexion a servicios en la nube.
- Procesamiento de documentos en polaco: al estar entrenado especificamente para polaco, es adecuado para resumen, extraccion y clasificacion de texto en ese idioma, un nicho con menos modelos disponibles que el ingles.
- Despliegue en equipos de consumo: con el archivo IQ3_S de 18,4 GB mas el archivo `ple` de 11,5 GB, puede ejecutarse en un Mac con M4 Pro y 24 GB de memoria a unos 39 tokens por segundo, lo que habilita prototipos y uso personal sin GPU dedicada.
- Razonamiento con control de coste: los niveles `reasoning_effort` permiten ajustar el presupuesto de razonamiento por peticion, util en entornos donde se quiere equilibrar calidad y latencia segun la tarea.
- Evaluacion e investigacion de modelos MoE cuantizados: el repositorio incluye el parche, el script de arranque, la plantilla de chat y sumas SHA256, lo que facilita reproducir el entorno de inferencia en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, tras el reentrenamiento a la version 1.01, el modelo obtiene resultados iguales o mejores que la version 1.0 en la mayoria de las pruebas, sin cifras concretas; los detalles se remiten a la pagina principal del modelo base.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 18,4 GB para el archivo principal IQ3_S mas 11,5 GB para el archivo de embeddings de capa (`ple`), es decir, del orden de 30 GB en total si se cargan ambos.
- Rendimiento documentado: unos 39 tokens por segundo en un Mac con M4 Pro y 24 GB de memoria.
- GPU recomendadas: no se especifican modelos concretos; el despliegue documentado es en Apple Silicon (M4 Pro, 24 GB). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay confirmacion para GPUs NVIDIA de consumo; el caso validado es un equipo Apple con memoria unificada de 24 GB.
- Opciones de despliegue: llama.cpp en el commit `c873d177e151c955207439730fa5b6664d7ad5e0` con el parche `nvfp4_act_sat.patch` aplicado, servido mediante `run_bocian.sh` con API compatible con OpenAI en el puerto 18080.
- Latencia y throughput: 39 tokens por segundo en M4 Pro con 24 GB; no hay mas datos de latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bocian-35B-A3B-GGUF | 35,9B totales / ~3B activos | No disponible | Sin benchmarks publicados | Apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo requiere obligatoriamente el parche `nvfp4_act_sat.patch` y un commit concreto de llama.cpp; sin el, la salida es texto corrupto. Esto limita su uso en despliegues estandar como vLLM, Ollama o TGI sin adaptaciones.
- Idiomas limitados a polaco e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de intrusiones de caracteres chinos en la salida, mitigado en la version 1.01 pero no eliminado por completo, segun la propia model card.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- El razonamiento esta activado por defecto en nivel `high`, lo que incrementa la latencia; es necesario ajustar `reasoning_effort` o desactivarlo para respuestas rapidas.
- La licencia Apache-2.0 permite uso comercial, pero el parche se distribuye bajo MIT y el modelo base tiene sus propias limitaciones documentadas en su pagina principal, que conviene revisar antes de produccion.
- El tamano del repositorio (103,5 GB) indica que contiene multiples artefactos y revisiones; hay que seleccionar cuidadosamente los archivos a descargar.
- No hay datos de rendimiento en GPU NVIDIA ni de despliegue en servidores, por lo que el uso en produccion a gran escala no esta validado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/localhost-pl/Bocian-35B-A3B-GGUF
- Modelo base: https://huggingface.co/localhost-pl/Bocian-35B-A3B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
