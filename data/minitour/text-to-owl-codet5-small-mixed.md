# minitour/text-to-owl-codet5-small-mixed

## Resumen

text-to-owl-codet5-small-mixed es un modelo de generación texto-a-texto desarrollado por el usuario Minitour que traduce descripciones cortas en inglés de una clase a un fragmento OWL serializado en sintaxis Turtle. Se construye mediante fine-tuning de Salesforce/codet5-small, un modelo T5 encoder-decoder de 60,5 millones de parámetros, sobre un corpus de 53.527 pares texto-OWL generados automáticamente a partir de tres ontologías biomédicas y medioambientales (DOID, ENVO y SWEET).

El modelo resuelve una tarea muy concreta dentro del aprendizaje de ontologías: convertir lenguaje natural controlado en axiomas OWL parseables, evitando que el usuario tenga que escribir Turtle a mano. Es relevante para pipelines de ingeniería de ontologías y web semántica donde se quiere acelerar la construcción de vocabularios, aunque su alcance está deliberadamente acotado al dominio de las ontologías con las que fue entrenado.

Por su tamaño reducido y su licencia Apache 2.0, es un modelo ligero y desplegable en hardware modesto, pensado más como componente especializado en una cadena de procesamiento que como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, variante CodeT5) |
| Parametros totales | 60.492.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso genera con max_length=2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Salesforce/codet5-small, un T5 encoder-decoder con atención completa estándar, adaptado originalmente a tareas de código. El fine-tuning se realizó sobre el denominado dataset mixto de 53.527 pares texto-OWL, generados verbalizando tres ontologías (DOID, ENVO y SWEET) con la herramienta ontology-verbalizer y parafraseando después el inglés controlado resultante mediante LLM (GPT-4 y Llava 1.5). No se documentan en la información disponible detalles sobre hiperparámetros, número de tokens de entrenamiento ni si se aplicó RLHF o DPO.

La innovación principal no está en la arquitectura sino en el pipeline de generación de datos: la verbalización automática de ontologías seguida de parafraseo con LLM permite obtener pares supervisados a escala sin anotación manual. El modelo emite el fragmento Turtle sin la línea de prefijo, que debe añadirse externamente antes de parsear la salida.

## Capacidades

- Generación de fragmentos OWL en sintaxis Turtle a partir de descripciones cortas en inglés de una clase.
- Salida text2text compatible con la librería transformers y con text-generation-inference (endpoints_compatible).
- Especialización en vocabulario y relaciones del dominio de DOID, ENVO y SWEET.
- No dispone de tool calling, function calling ni capacidades de agente.
- No soporta visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Construcción asistida de ontologías biomédicas: dado un descriptor de clase en inglés, el modelo propone el axioma OWL correspondiente que el ingeniero de ontologías revisa e integra en la jerarquía de DOID.
- Enriquecimiento de vocabularios medioambientales: a partir de descripciones de términos de ENVO, se generan fragmentos Turtle que se validan y fusionan en el repositorio ontológico.
- Prototipado rápido de esquemas semánticos: para equipos que necesitan borradores de axiomas OWL sin escribir Turtle manualmente, el modelo sirve como generador de primer borrador.
- Pipeline de curación de datos: integrado en un flujo que verbaliza ontologías existentes y genera variantes textuales para aumentar el corpus de entrenamiento de otros modelos.
- Docencia y formación en web semántica: permite mostrar a estudiantes cómo una descripción en lenguaje natural se traduce en axiomas OWL concretos, con revisión humana posterior.
- Preprocesamiento en sistemas de integración de datos: conversión de descripciones de conceptos en fragmentos OWL que alimentan razonadores o almacenes de tripletas, siempre con validación sintáctica y semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,25 GB solo para pesos (60,5 M de parámetros); en la práctica, menos de 1 GB incluyendo activaciones y tokenizador.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060 o superiores, y también en CPU.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeño para que la GPU no sea el cuello de botella.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (el tag endpoints_compatible lo indica) y, previsiblemente, llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta esa conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text-to-owl-codet5-small-mixed | 60,5 M | no disponible | texto a OWL/Turtle | Apache 2.0 | Hugging Face |
| Salesforce/codet5-small (base) | 60,5 M | no disponible | generación de código genérica | Apache 2.0 | Hugging Face |
| Alternativas específicas texto-a-OWL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables especializados en la misma tarea texto-a-OWL.

## Limitaciones y advertencias

- El propio autor advierte que el modelo se entrenó y evaluó con texto derivado de las tres ontologías citadas; en otros tipos de texto, como guías clínicas, pierde la mayoría de conceptos y relaciones.
- Riesgo de alucinación: puede generar axiomas OWL sintácticamente válidos pero semánticamente incorrectos; toda salida debe validarse con un parser y revisarse por un experto.
- La salida no incluye la línea de prefijo; es necesario añadirla antes de parsear el Turtle, como indica el ejemplo de la model card.
- Solo soporta inglés; no hay evidencia de funcionamiento en castellano u otros idiomas.
- Sesgos potenciales derivados de los datos de paráfrasis generados por GPT-4 y Llava 1.5, no documentados por el autor.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre la calidad de la salida en dominios distintos al de entrenamiento.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación comunitaria y de informes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minitour/text-to-owl-codet5-small-mixed
- Repositorio de código, preparación de datos y evaluación: https://github.com/Minitour/text-to-owl
- Herramienta de verbalización de ontologías: https://github.com/Minitour/ontology-verbalizer
- Modelo base: https://huggingface.co/Salesforce/codet5-small
