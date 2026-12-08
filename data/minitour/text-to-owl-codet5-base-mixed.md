# minitour/text-to-owl-codet5-base-mixed

## Resumen

text-to-owl-codet5-base-mixed es un modelo de generación texto-a-texto desarrollado por el usuario minitour, resultado del ajuste fino de Salesforce/codet5-base para traducir descripciones cortas en inglés de una clase a un fragmento OWL serializado en Turtle. El modelo aborda una tarea muy específica dentro de la ingeniería de ontologías: automatizar la verbalización inversa, es decir, convertir lenguaje natural controlado en axiomas OWL parseables. Con 222.882.048 parámetros, se trata de un modelo compacto de la familia T5, orientado a la generación condicional y no a la conversación general.

Su relevancia es acotada pero clara para el nicho de la web semántica y la construcción de ontologías: permite reducir el trabajo manual de escribir Turtle a mano a partir de descripciones textuales, siempre que el texto de entrada se parezca al dominio de entrenamiento. El modelo se entrenó sobre 53.527 pares texto-OWL generados mediante la verbalización de tres ontologías (DOID, ENVO y SWEET) y la paráfrasis del inglés controlado con LLM.

La ficha se basa únicamente en la model card y los metadatos publicados; no hay información pública sobre benchmarks, latencia ni detalles completos de entrenamiento más allá de lo indicado por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, base de CodeT5) |
| Parametros totales | 222.882.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (T5 base de CodeT5; típicamente limitado, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite cuantización estándar vía herramientas externas, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Salesforce/codet5-base, un transformer encoder-decoder de la familia T5 adaptado a código, y se ajusta para la tarea de generación condicional texto-a-OWL. La entrada es una descripción corta en inglés de una clase y la salida es un fragmento OWL en sintaxis Turtle, sin la línea de prefijo, que el usuario debe anteponer antes de parsear. El tokenizador recomendado en la model card es RobertaTokenizer cargado desde Salesforce/codet5-small, lo que conviene respetar para reproducir el pipeline de inferencia.

El entrenamiento se realizó sobre el denominado dataset mixto, compuesto por 53.527 pares texto-OWL. Estos pares se generaron verbalizando tres ontologías (DOID, ENVO y SWEET) con la herramienta ontology-verbalizer y parafraseando después el inglés controlado resultante mediante LLM (GPT-4 y Llava 1.5, según la model card). No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO; al ser un ajuste fino supervisado de un T5, lo esperable es entrenamiento supervisado, pero no se confirma explícitamente. No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de fragmentos OWL en sintaxis Turtle a partir de descripciones cortas en inglés de una clase.
- Traducción de lenguaje natural controlado a axiomas de ontología dentro de los dominios cubiertos (DOID, ENVO, SWEET).
- Generación texto-a-texto condicional mediante T5ForConditionalGeneration.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Integración con text-generation-inference y endpoints compatibles según los tags del repositorio.

## Casos de uso

- Construcción asistida de ontologías biomédicas: dado que el modelo se entrenó con DOID, puede generar fragmentos Turtle para clases de enfermedades a partir de descripciones breves, acelerando el borrador inicial de axiomas que luego un experto revisa.
- Ontologías medioambientales: el entrenamiento con ENVO permite generar clases y relaciones para entidades ambientales, útil en pipelines de anotación semántica de datos ecológicos.
- Ontologías de ciencias de la Tierra: el uso de SWEET lo hace adecuado para verbalizar conceptos de variables y fenómenos terrestres en formato OWL.
- Prototipado rápido de esquemas: un desarrollador puede describir una clase en una frase y obtener un fragmento Turtle válido para pegarlo en un editor de ontologías, reduciendo el coste de escribir sintaxis manualmente.
- Generación de datos sintéticos de ontología: el modelo puede emplearse para producir variantes de axiomas OWL que sirvan como datos de aumento para otros sistemas de aprendizaje de ontologías.
- Validación de pipelines de verbalización: al ser el inverso de la verbalización, sirve para comprobar la coherencia entre texto controlado y axiomas generados en herramientas como ontology-verbalizer.
- Docencia y demostraciones de web semántica: permite ilustrar de forma interactiva la relación entre descripción textual y axioma OWL en entornos formativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 222,9 millones de parámetros; en fp32 ocupa aproximadamente 0,9 GB de pesos, y en fp16 alrededor de 0,45 GB, más memoria para activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente; cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: transformers (T5ForConditionalGeneration), text-generation-inference y endpoints compatibles según los tags; para CPU puede usarse con llama.cpp u Ollama solo si se convierte a GGUF, algo no documentado por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text-to-owl-codet5-base-mixed | 222,9 M | no disponible | Texto a OWL (Turtle) | apache-2.0 | Hugging Face |
| Salesforce/codet5-base | 222,9 M | no disponible | Generación de código y texto | apache-2.0 | Hugging Face |
| Modelos genéricos text-to-code (p. ej. CodeT5, CodeT5+) | variable | variable | Generación de código | variable | Hugging Face |

No se dispone de información sobre modelos comparables específicos de texto-a-OWL en la información proporcionada; la comparativa con alternativas de la misma tarea queda como no disponible más allá del modelo base.

## Limitaciones y advertencias

- El modelo se entrenó y evaluó solo con texto derivado de DOID, ENVO y SWEET; en otros tipos de texto, como guías clínicas, pierde la mayoría de conceptos y relaciones, según advierte el propio autor.
- Riesgo de alucinación: puede generar axiomas OWL sintácticamente plausibles pero semánticamente incorrectos fuera del dominio de entrenamiento.
- Limitación de idioma: solo inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- La salida no incluye la línea de prefijo; es necesario anteponer el namespace antes de parsear, tal como indica la model card.
- El tokenizador debe cargarse desde Salesforce/codet5-small según el ejemplo del autor; usar otro tokenizador puede degradar los resultados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Salesforce/codet5-base y de los datos de entrenamiento derivados de las ontologías de origen.
- Escaso soporte comunitario: 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación independiente.
- No hay información sobre sesgos específicos ni sobre evaluación de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minitour/text-to-owl-codet5-base-mixed
- Repositorio de código, preparación de datos y evaluación: https://github.com/Minitour/text-to-owl
- Herramienta de verbalización de ontologías: https://github.com/Minitour/ontology-verbalizer
- Modelo base: https://huggingface.co/Salesforce/codet5-base
