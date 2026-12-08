# minitour/text-to-owl-codet5-base-gpt4

## Resumen

text-to-owl-codet5-base-gpt4 es un modelo de generacion texto-a-texto especializado en la traduccion de descripciones cortas en ingles de una clase a un fragmento OWL expresado en sintaxis Turtle. Lo desarrolla el usuario de Hugging Face minitour y parte del modelo base Salesforce/codet5-base, un transformer encoder-decoder de tipo T5 adaptado a codigo. El modelo resuelve un problema concreto del ambito de la ingenieria ontologica: convertir lenguaje natural controlado en axiomas OWL parseables, reduciendo el trabajo manual de construccion de ontologias.

El modelo se ha afinado sobre un conjunto de 25.258 pares texto-OWL generados mediante la verbalizacion de tres ontologias (DOID, ENVO y SWEET) con la herramienta ontology-verbalizer y la posterior parafrasis del ingles controlado con GPT-4. Con 222,8 millones de parametros y un repositorio de 0,9 GB, es un modelo pequeno y ligero, pensado para integrarse en pipelines de extraccion de conocimiento mas que para uso conversacional general.

Su relevancia actual radica en la escasez de modelos abiertos dedicados a la generacion de OWL/Turtle a partir de texto y en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. No obstante, su alcance esta acotado a los dominios de las ontologias de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, base Salesforce/codet5-base) |
| Parametros totales | 222.882.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto corto; `max_length` de generacion configurable, el ejemplo usa 2048) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura CodeT5-base, un transformer encoder-decoder derivado de T5 con 222,8 millones de parametros, adaptado originalmente por Salesforce para tareas de codigo. La tarea se formula como generacion texto-a-texto: la entrada es una descripcion breve en ingles de una clase y la salida es un fragmento OWL en sintaxis Turtle, con un espacio de nombres por defecto que el usuario debe prefijar antes de parsear.

El entrenamiento se realizo sobre 25.258 pares texto-OWL. Los datos se obtuvieron verbalizando tres ontologias (DOID, ENVO y SWEET) con la herramienta ontology-verbalizer, que produce ingles controlado a partir de los axiomas, y parafraseando despues ese ingles controlado con un LLM (GPT-4) para aumentar la variabilidad linguistica. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla del propio pipeline de generacion de datos.

## Capacidades

- Generacion de fragmentos OWL en sintaxis Turtle a partir de descripciones cortas en ingles de una clase.
- Traduccion de lenguaje natural (parafraseado) a axiomas ontologicos dentro de los dominios cubiertos por DOID, ENVO y SWEET.
- Generacion de texto condicionada (text2text-generation) mediante `T5ForConditionalGeneration`.
- Integracion con la libreria transformers y tokenizador `RobertaTokenizer`.
- Compatibilidad con text-generation-inference y endpoints segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Construccion asistida de ontologias biomedicas: dado un termino y su descripcion en ingles (por ejemplo, una enfermedad de DOID), el modelo genera el fragmento Turtle correspondiente que se puede insertar en la ontologia tras validacion.
- Enriquecimiento de ontologias medioambientales: para descripciones de entidades de ENVO o SWEET, el modelo produce axiomas OWL que aceleran la incorporacion de nuevas clases.
- Pipelines de extraccion de conocimiento: el modelo actua como componente de traduccion texto-a-OWL dentro de un flujo mayor que segmenta documentos, genera descripciones y valida la salida con un razonador OWL.
- Prototipado rapido de vocabularios controlados: permite generar borradores de clases y relaciones a partir de glosarios en ingles antes de la revision por un ontologo.
- Generacion de datos sinteticos de entrenamiento: las salidas Turtle pueden servir como material de aumento para otros modelos o para pruebas de herramientas de parseo.
- Investigacion en ontology learning: sirve como linea base reproducible (codigo y datos publicos en el repositorio de GitHub) para comparar tecnicas de generacion de OWL desde texto.
- Normalizacion de descripciones: dado un texto libre corto sobre un concepto, el modelo propone una representacion OWL estandarizada que facilita la integracion entre sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,9 GB de pesos, con overhead adicional de activaciones; en fp16 o bf16 se reduce a unos 0,45 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1660, RTX 3060, RTX 4090, asi como en CPU para inferencia por lotes pequenos.
- GPU recomendadas para produccion: T4, L4, A10G o A100 si se procesan lotes grandes; para uso individual basta una GPU de 4 GB o incluso CPU.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (etiqueta del repositorio), endpoints compatibles; no se documenta soporte explicito de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text-to-owl-codet5-base-gpt4 | 222,9 M | no disponible | Texto a OWL/Turtle | Apache 2.0 | Hugging Face |
| Salesforce/codet5-base (base) | 222,9 M | 512 tokens (estandar T5) | Generacion de codigo general | BSD-3-Clause (segun model card de Salesforce) | Hugging Face |
| Modelos LLM generalistas (p. ej. GPT-4) | no disponible | no disponible | Generacion de texto general, incluible en tareas OWL | Propietaria | API |
| Alternativas abiertas dedicadas a texto-a-OWL | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos especificos de texto-a-OWL no esta disponible en la informacion proporcionada; el modelo se distingue por ser un ajuste fino pequeno y ligero sobre CodeT5-base, frente al uso de LLM generalistas de mayor coste.

## Limitaciones y advertencias

- El modelo se entreno y evaluo con texto derivado de solo tres ontologias (DOID, ENVO y SWEET); en otros tipos de texto, como guias clinicas, pierde la mayoria de conceptos y relaciones, segun reconoce el autor.
- Solo soporta ingles; las entradas en otros idiomas no estan cubiertas.
- Riesgo de alucinacion: puede generar axiomas OWL sintacticamente validos pero semanticamente incorrectos; se recomienda validacion con un razonador y revision humana.
- La salida no incluye la linea de prefijo del espacio de nombres; el usuario debe anadirla antes de parsear, tal como indica la model card.
- El ejemplo de la model card utiliza el tokenizador de `Salesforce/codet5-small`, no el de `codet5-base`; conviene verificar la coherencia del tokenizador en produccion.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantia ni soporte por parte del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion externa; tratar como modelo de investigacion.
- No se documentan sesgos especificos, pero al derivarse de GPT-4 y de ontologias cientificas puede heredar sesgos de esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minitour/text-to-owl-codet5-base-gpt4
- Repositorio de codigo, datos y evaluacion: https://github.com/Minitour/text-to-owl
- Herramienta ontology-verbalizer: https://github.com/Minitour/ontology-verbalizer
- Modelo base: https://huggingface.co/Salesforce/codet5-base
