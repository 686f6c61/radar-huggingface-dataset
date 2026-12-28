# larql/gemma-3-270m-it

## Resumen

`larql/gemma-3-270m-it` es un contenedor VINDEX3 publicado por el usuario `larql` que empaqueta los pesos originales en BF16 de `google/gemma-3-270m-it`, el modelo de lenguaje compacto de Google de la familia Gemma 3 con 270 millones de parametros y ajuste instructivo. No se trata de un modelo nuevo ni de un fine-tuning: los pesos se distribuyen sin modificar, pero acompanados de la estructura del modelo como un grafo ejecutable e inspeccionable para el runtime LARQL (`github.com/chrishayuk/larql`).

La relevancia de esta publicacion es de infraestructura mas que de investigacion: permite cargar, ejecutar y servir el modelo mediante la CLI de LARQL (`larql pull`, `larql run`, `larql chat`, `larql serve`), que expone una API compatible con OpenAI en el puerto indicado, y habilita tareas de observabilidad sobre el grafo interno (`vindex3 observe`) y consultas en el lenguaje LQL. El repositorio ocupa 0,6 GB y fue creado el 16 de noviembre de 2026, con ultima actualizacion el 24 de diciembre de 2026; a fecha de la consulta registra 0 descargas y 0 likes.

Al ser una reempaquetado de un checkpoint de Google, las capacidades efectivas son las de `google/gemma-3-270m-it`, sujetas a los Gemma Terms of Use. La model card no aporta datos propios de entrenamiento, benchmarks ni idiomas soportados, por lo que buena parte de las especificaciones de esta ficha figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (deriva de google/gemma-3-270m-it) |
| Parametros totales | 270 millones (segun el identificador del modelo base) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos incluidos estan en BF16 sin modificar) |
| Idiomas soportados | no disponibles |
| Licencia | Gemma Terms of Use (identificador `gemma`) |
| Formato de pesos | BF16 originales empaquetados en contenedor VINDEX3 (no safetensors ni GGUF) |
| Libreria | `larql` |
| Modelo base | google/gemma-3-270m-it (commit ac82b4e820549b854eebf28ce6dedaf9fdfa17b3) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni el proceso de entrenamiento. Lo unico verificable es que el contenedor VINDEX3 encapsula los pesos BF16 de `google/gemma-3-270m-it` sin modificaciones y anade una representacion de la estructura del modelo como grafo ejecutable e inspeccionable, lo que permite al runtime LARQL recorrer y observar las operaciones del modelo, no solo ejecutar la inferencia.

No se documenta en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se detallan innovaciones tecnicas del contenedor mas alla de la propia codificacion VINDEX3 y del soporte de LQL y `vindex3 observe`. Las verificaciones e integridades del proceso de codificacion se remiten al archivo `PROVENANCE.md` del repositorio.

## Capacidades

- Generacion de texto: la model card indica soporte explicito para `run`, `chat`, `serve` y LQL.
- Servidor con API compatible con OpenAI mediante `larql serve <modelo> --port <puerto>`.
- Inspeccion del grafo del modelo con `vindex3 observe`.
- Consultas en el lenguaje LQL sobre el contenedor.
- Razonamiento, codigo, matematicas, vision, tool calling, function calling, agentes y modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local con API compatible con OpenAI: `larql serve larql/gemma-3-270m-it --port 8080` levanta un endpoint que puede integrarse como sustituto de un cliente OpenAI en aplicaciones ya escritas contra esa interfaz.
- Analisis interpretativo del modelo: `vindex3 observe` permite examinar el grafo ejecutable generado a partir de los pesos BF16, util para estudiar el comportamiento interno de un transformer de 270M sin reimplementar el forward pass.
- Prototipado rapido en entornos con recursos limitados: el contenedor completo ocupa 0,6 GB, lo que facilita clonar y ejecutar el modelo en portatiles o contenedores de CI con poco almacenamiento.
- Pruebas de prompts y evaluacion en LQL: la capacidad de ejecutar LQL sobre el contenedor permite construir consultas estructuradas sobre la representacion del modelo, util en experimentos de investigacion reproducibles.
- Integracion en pipelines de evaluacion comparativa: al fijar el commit exacto del modelo base (`ac82b4e820549b854eebf28ce6dedaf9fdfa17b3`) y documentar digests en `PROVENANCE.md`, sirve como referencia reproducible en estudios que comparan runtimes sobre el mismo checkpoint.
- Educacion y demostraciones de mecanica interna de LLM: disponer de los pesos y de la estructura como grafo inspeccionable facilita explicar en clase o en talleres como se organiza un modelo de 270M a nivel de operaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, 270 millones de parametros en BF16 ocupan aproximadamente 0,54 GB solo en pesos, pero el repositorio (0,6 GB) incluye ademas la estructura VINDEX3; no hay datos sobre memoria total del runtime.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente el runtime LARQL documentado en la model card (`larql pull`, `larql run`, `larql chat`, `larql serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato VINDEX3 no es directamente consumible por esos motores sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Definicion |
|---|---|---|---|---|---|
| larql/gemma-3-270m-it | 270M | no disponible | Gemma Terms | VINDEX3 (BF16) | Contenedor ejecutable e inspeccionable de gemma-3-270m-it |
| google/gemma-3-270m-it | 270M | no disponible | Gemma Terms | Pesos HF originales | Checkpoint oficial de Google |
| Otros modelos de 270M comparatorios | no disponible | no disponible | no disponible | no disponible | No se aportan alternativas en la informacion proporcionada |

La unica comparativa posible con los datos disponibles es frente al checkpoint de origen: ambos contienen los mismos pesos BF16, pero difieren en el formato de empaquetado y en el runtime necesario para ejecutarlos. No se dispone de informacion sobre otros modelos de tamano similar para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay informacion sobre evaluaciones de sesgo o toxicidad en la model card.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al tratarse de un modelo de 270M, se recomienda validar sus salidas en cualquier contexto de produccion.
- Limitaciones de contexto o idioma: no disponibles; la model card no documenta ventana de contexto ni idiomas.
- Restricciones de licencia: el contenedor se rige por los Gemma Terms of Use (`https://ai.google.dev/gemma/terms`), incluida la seccion 3.2 y la Gemma Prohibited Use Policy (`https://ai.google.dev/gemma/prohibited_use_policy`). El autor aclara que reempaqueta los pesos de Google sin modificarlos; el uso comercial esta sujeto a dichos terminos.
- Advertencias para produccion: el runtime es la libreria `larql`, no un motor estandar, por lo que no es shuntable con vLLM, TGI ni llama.cpp sin conversion. La publicacion tiene 0 descargas y 0 likes al consultar, lo que implica ausencia de validacion comunitaria observable.
- La model card solo declara soporte para generacion de texto; no se garantiza soporte para tool calling, agentes ni vision.
- El pipeline de Hugging Face no esta declarado (`no disponible`), lo que puede afectar a integraciones automaticas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/larql/gemma-3-270m-it
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Formato VINDEX3: https://vindex3.org
- Runtime LARQL: https://github.com/chrishayuk/larql
- Terminos de la licencia Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
