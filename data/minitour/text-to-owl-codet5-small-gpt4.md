# minitour/text-to-owl-codet5-small-gpt4

## Resumen

text-to-owl-codet5-small-gpt4 es un modelo de generacion texto-a-texto especializado en la traduccion de descripciones breves en ingles a fragmentos OWL serializados en sintaxis Turtle. Lo desarrolla el usuario minitour y se construye mediante fine-tuning de Salesforce/codet5-small, un encoder-decoder T5 de 60,5 millones de parametros. El modelo resuelve un problema concreto dentro del aprendizaje de ontologias: convertir lenguaje natural controlado en axiomas formales que puedan integrarse en una ontologia OWL.

El entrenamiento se realizo sobre un conjunto de 25.258 pares texto-OWL generados a partir de la verbalizacion de tres ontologias (DOID, ENVO y SWEET) con la herramienta ontology-verbalizer, seguida de una parafrasis del ingles controlado mediante GPT-4. Por tanto, el corpus combina la estructura formal de ontologias reales con la variabilidad linguistica introducida por un LLM. El resultado es un modelo compacto (repo de 0,2 GB) pensado para tareas de ingenieria ontologica y no para generacion de texto general.

Es relevante ahora porque demuestra que un modelo de 60 millones de parametros, entrenado con datos sinteticos generados por un LLM de mayor capacidad, puede automatizar una parte del proceso de construccion de ontologias que tradicionalmente requiere expertos. Su licencia Apache 2.0 y su tamano reducido lo hacen facil de desplegar y auditar, aunque su alcance esta deliberadamente acotado a los dominios de las ontologias de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, variante CodeT5-small) |
| Parametros totales | 60.492.288 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea max_length=2048 en la generacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5 en su variante CodeT5-small, un encoder-decoder con atencion completa y mecanismo span corruption preentrenado originalmente por Salesforce sobre codigo y texto. El fine-tuning parte de Salesforce/codet5-small y adapta el modelo a la tarea de traduccion de descripciones en ingles a fragmentos Turtle. El tokenizador utilizado es RobertaTokenizer, tal como se indica en el ejemplo de uso de la model card.

Los datos de entrenamiento consisten en 25.258 pares texto-OWL. Cada par se genero verbalizando tres ontologias (DOID, ENVO y SWEET) con la herramienta ontology-verbalizer, que produce ingles controlado a partir de axiomas, y posteriormente parafraseando ese texto con GPT-4 para aumentar la diversidad linguistica. No se documenta el uso de RLHF ni DPO, ni el numero total de tokens de entrenamiento. La innovacion principal es metodologica: el uso de un LLM para parafrasear verbalizaciones ontologicas permite generar un corpus supervisado a escala sin anotacion manual.

## Capacidades

- Generacion de fragmentos OWL en sintaxis Turtle a partir de una descripcion breve de una clase en ingles.
- Traduccion de lenguaje natural controlado a axiomas formales de ontologia (clases, relaciones y restricciones).
- Generacion de texto condicionada a la tarea mediante el esquema encoder-decoder de T5.
- Uso de un espacio de nombres por defecto en la salida (el prefijo debe anadirse antes del parseo).
- Soporte limitado a ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Construccion asistida de ontologias: un ingeniero ontologico describe una clase en ingles y el modelo propone el fragmento Turtle correspondiente, que luego se revisa e integra manualmente en la ontologia.
- Enriquecimiento de ontologias biomedicas y medioambientales: dado que se entreno sobre DOID, ENVO y SWEET, es adecuado para generar axiomas en dominios de enfermedades, entornos naturales y agricultura.
- Prototipado rapido de esquemas OWL: permite generar borradores de clases y relaciones antes de una revision formal, reduciendo el tiempo inicial de modelado.
- Generacion de datos de entrenamiento para otros sistemas: sus salidas pueden servir como candidatos para ampliar corpus de pares texto-OWL tras validacion.
- Integracion en pipelines de ingenieria de datos: puede invocarse desde scripts Python con transformers para convertir descripciones de un catalogo en fragmentos Turtle procesables.
- Docencia y experimentacion: su tamano reducido y licencia permisiva permiten usarlo en entornos academicos para ilustrar la conversion de lenguaje natural a representaciones formales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (60,5 millones de parametros, aproximadamente 242 MB de pesos) y en torno a 0,2-0,5 GB incluyendo buffers y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Cabe en RTX 3060, RTX 4090, GTX 1660 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU con latencia aceptable.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference segun los tags del repo, y conversion a ONNX o GGUF para llama.cpp u Ollama si se desea, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text-to-owl-codet5-small-gpt4 | 60,5 M | no disponible | Texto a OWL/Turtle | apache-2.0 | Hugging Face |
| Salesforce/codet5-small (base) | 60,5 M | no disponible | Generacion de codigo general | apache-2.0 | Hugging Face |
| Modelos LLM generalistas (p. ej. GPT-4) | no disponible | no disponible | Texto a OWL via prompting | propietaria | API comercial |

La comparacion con LLM generalistas es cualitativa: un LLM de gran tamano puede generar OWL mediante prompting, pero el modelo especializado ofrece un coste de inferencia mucho menor y un comportamiento mas acotado a la tarea. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo se entreno y evaluo unicamente con texto derivado de DOID, ENVO y SWEET; en otros tipos de texto, como guias clinicas, pierde la mayoria de conceptos y relaciones, segun la propia model card.
- Solo soporta ingles, lo que limita su uso con descripciones en castellano u otros idiomas.
- Riesgo de alucinacion: puede generar axiomas sintacticamente validos pero semanticamente incorrectos, por lo que toda salida requiere validacion con un razonador OWL y revision experta.
- La salida no incluye la linea de prefijo; debe anadirse manualmente antes del parseo, como se indica en el ejemplo.
- No se documentan sesgos especificos, pero al entrenarse sobre ontologias concretas hereda su sesgo de cobertura y granularidad.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de conservar avisos de licencia y atribucion.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para flujos agenticos.
- Al ser un modelo de 60 millones de parametros, su capacidad de generalizacion linguistica es limitada frente a LLM de mayor tamano.

## Enlaces

- Hugging Face: https://huggingface.co/minitour/text-to-owl-codet5-small-gpt4
- Repositorio de codigo, datos y evaluacion: https://github.com/Minitour/text-to-owl
- Herramienta ontology-verbalizer: https://github.com/Minitour/ontology-verbalizer
- Modelo base: https://huggingface.co/Salesforce/codet5-small
