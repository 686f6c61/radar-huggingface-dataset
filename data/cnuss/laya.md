# cnuss/laya

## Resumen

`cnuss/laya` es una copia sin modificar del modelo en ingles de `convaiinnovations/laya`, publicado por Embedding Space y redistribuido por el usuario cnuss en el Hub. El original es un modelo orientado a clasificacion de texto y decisiones estructuradas, cuyo uso previsto en la model card se articula a traves de la libreria `laya` (version 0.7.1) y de una clase `Agent` con un metodo `predict` que recibe un texto y un esquema de etiquetas con tipo e instrucciones.

El modelo base declara 421.293.830 parametros en los metadatos del Hub, con un repositorio de 0,8 GB y pesos en formato `safetensors`. El pipeline declarado es `text-classification` y la licencia Apache 2.0. La model card redistribuida apenas aporta informacion tecnica: remite a la pagina original de `convaiinnovations/laya` para la descripcion del modelo y la citacion, y aclara que se han excluido del repositorio los modelos `multilingual` y `typed-decisions`, las imagenes, los ficheros de evaluacion y los scripts del autor original.

Su relevancia practica reside en que permite evaluar el modelo original sin depender de un repositorio que pueda cambiar o desaparecer: el contenido de los ficheros es identico al de la revision `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5` del modelo base, y se publica el SHA-256 de `model.safetensors` para verificar la integridad. Tambien sirve de ejemplo de como un modelo de decision textual se integra en codigo mediante la libreria `laya` en lugar de un pipeline estandar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no indicado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos `safetensors`) |
| Idiomas soportados | no disponible (la model card solo indica que es la copia del modelo en ingles del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`) |
| Tarea declarada | `text-classification` |
| Libreria | `laya` |

Otros metadatos del Hub: repositorio de 0,8 GB, 0 descargas y 0 likes en la fecha de consulta, creado el 2026-12-30 y actualizado el mismo dia. SHA-256 de `model.safetensors`: `891102d372688fc2a094dac56a384bc537b87c63f21f9f3dac0be2b7cbc8d86c`.

## Arquitectura y entrenamiento

No disponible. La informacion proporcionada no describe el tipo de arquitectura (transformer, hibrida u otra), la composicion del dataset, el numero de tokens de entrenamiento ni si hubo etapas de RLHF, DPO o ajuste supervisado. La model card indica explicitamente que es una copia sin modificar del modelo en ingles de `convaiinnovations/laya` en la revision `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`, y que la descripcion del modelo y la citacion deben consultarse en la pagina original.

Lo unico recuperable sobre el diseno de uso es la interfaz que propone la libreria `laya`: un objeto `Agent` inicializado con el identificador del modelo y un metodo `predict(texto, esquema)` en el que el esquema asocia etiquetas con un `type` y unas `instructions` en lenguaje natural. El ejemplo de la model card es `agent.predict("The build failed on main.", {"broken": {"type": "noul", "instructions": "Something is broken."}})`. El significado del tipo `noul` no esta documentado en la informacion disponible.

## Capacidades

- Clasificacion de texto con etiquetas definidas por el usuario en forma de esquema (etiqueta, tipo e instrucciones en lenguaje natural).
- Decisiones estructuradas o tipadas: el metodo `predict` devuelve una decision asociada al esquema proporcionado; la semantica exacta de los tipos no esta documentada.
- Uso programatico mediante la libreria `laya` (`pip install laya==0.7.1`), con carga desde el identificador de repositorio `cnuss/laya`.
- Generacion de texto libre: no disponible (el pipeline declarado es de clasificacion).
- Razonamiento multi-paso, agentes autonomos, tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en esta copia; la model card indica que el autor original dispone de un modelo `multilingual` que no se incluye en este repositorio.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento extendido (etiquetas think) y decodificacion especulativa: no disponibles.

## Casos de uso

- Triaje de incidencias en CI/CD: el ejemplo de la propia model card muestra como pasar el mensaje de un fallo de build ("The build failed on main.") junto con un esquema que define la etiqueta `broken` y su instruccion, de modo que el modelo devuelve si la incidencia encaja con esa categoria. Es adecuado porque la tarea es una decision acotada sobre texto corto y el esquema se ajusta sin reentrenar.
- Clasificacion de tickets de soporte: definir etiquetas como incidencia, peticion o duda con sus instrucciones y procesar los mensajes entrantes en un flujo programatico con la libreria `laya`. Encaja por su naturaleza de clasificacion y por la posibilidad de cambiar el esquema por dominio.
- Moderacion de contenido: entregar al modelo el texto del usuario y un esquema con categorias de riesgo e instrucciones especificas; el resultado se puede usar como primera capa de filtrado antes de una revision humana.
- Etiquetado de datos para conjuntos de entrenamiento: aplicar el modelo sobre corpus propios con un esquema fijo para preetiquetar ejemplos y reducir el trabajo de anotacion manual, verificando despues una muestra.
- Enrutamiento de peticiones en un backend: a partir del texto de una consulta, decidir a que flujo o cola enviarla definiendo en el esquema las rutas disponibles. Adecuado porque la salida es una etiqueta del conjunto definido, no texto libre.
- Analisis de resenas o feedback: clasificar opiniones en categorias tipadas (por ejemplo, queja, sugerencia o elogio) con instrucciones precisas por etiqueta, integrandolo en un pipeline de analisis posterior.
- Busqueda y filtrado documental: usar la decision del modelo como criterio de seleccion de documentos antes de un paso de recuperacion, siempre que el esquema refleje los criterios de inclusion disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio redistribuido excluye explicitamente los ficheros de evaluacion del modelo original, por lo que no hay cifras verificables de precision, F1 ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato publicado. Como referencia de calculo, el repositorio de pesos ocupa 0,8 GB en `safetensors`, lo que es coherente con 421,3 millones de parametros en precision de 16 bits (unas 0,84 GB de pesos). En `float32` los pesos ocuparian del orden de 1,7 GB; a 8 bits, unos 0,42 GB. A estas cifras hay que sumar la memoria de activaciones y del entorno de ejecucion, que no se ha publicado.
- GPU recomendadas: no disponible. Por tamano de pesos, cualquier GPU con al menos 2-4 GB de VRAM libre deberia poder cargar los pesos, pero no se han publicado requisitos oficiales ni probado configuraciones concretas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de pesos, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: la model card solo documenta el uso mediante la libreria `laya` (`pip install laya==0.7.1`). No se ha publicado soporte de vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos cuantizados GGUF en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion disponible no incluye resultados de evaluacion del modelo base, lo que impide una comparacion cuantitativa. Una comparacion a nivel de metadatos con los modelos emparentados del propio autor original:

| Modelo | Parametros | Contexto | Tarea | Licencia | Incluido en este repo |
|---|---|---|---|---|---|
| `cnuss/laya` (este repositorio) | 421.293.830 | no disponible | `text-classification` | Apache 2.0 | si, modelo en ingles |
| `convaiinnovations/laya` (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 (segun este repo) | origen del fichero |
| Modelo `multilingual` de `convaiinnovations/laya` | no disponible | no disponible | no disponible | no disponible | no, excluido |
| Modelo `typed-decisions` de `convaiinnovations/laya` | no disponible | no disponible | no disponible | no disponible | no, excluido |

Comparativas con modelos de terceros: no disponibles, al no haber datos de rendimiento publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No se ha publicado informacion sobre datos de entrenamiento ni sobre analisis de sesgos.
- Riesgo de alucinacion y de clasificacion erronea: el modelo emite una decision por defecto sobre el esquema recibido, por lo que en produccion conviene fijar umbrales y revision humana; no se aportan metricas de precision que permitan acotar la tasa de error.
- Cobertura de idiomas: esta copia corresponde al modelo en ingles; el propio autor original separa un modelo `multilingual` que no esta incluido. No se debe asumir buen comportamiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con las obligaciones de la licencia (atribucion y conservacion del aviso de licencia); el fichero `LICENSE` procede del repositorio fuente `laya`.
- Procedencia y soporte: el repositorio es una copia de terceros que no incluye scripts, imagenes ni ficheros de evaluacion, de modo que puede faltar codigo necesario para reproducir el entrenamiento o la evaluacion original. El propietario del repositorio es cnuss, no el autor del modelo.
- Revision fijada: los ficheros corresponden a la revision `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`; conviene comprobar el SHA-256 de `model.safetensors` (`891102d372688fc2a094dac56a384bc537b87c63f21f9f3dac0be2b7cbc8d86c`) tras la descarga.
- Dependencia de una libreria concreta: el uso documentado depende de `laya==0.7.1`; no hay interfaz documentada alternativa.
- Adopcion practica: 0 descargas y 0 likes en la fecha de consulta, lo que indica ausencia de validacion por parte de la comunidad en el momento de la publicacion.
- Semanticas no documentadas: el significado de los tipos del esquema (como `noul` en el ejemplo) no se explica en la informacion disponible, por lo que puede inducir a error en integraciones sin revisar la documentacion original.

## Enlaces

- Pagina del repositorio: https://huggingface.co/cnuss/laya
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Revision del modelo base: `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`
- Repositorio fuente de la libreria y la licencia (`laya`): no disponible la URL en la informacion proporcionada; el paquete se instala con `pip install laya==0.7.1`
- Papers, blogs, demos y repositorios adicionales: no disponibles en la informacion proporcionada
