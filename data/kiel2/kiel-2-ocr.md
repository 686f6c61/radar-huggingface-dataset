# kiel2/Kiel-2-OCR

## Resumen

Kiel-2-OCR es un modelo de vision-lenguaje (VLM) especializado en extraccion de texto y analisis de documentos, desarrollado por KielTech. Se construye mediante un ajuste fino con adaptadores LoRA sobre Qwen/Qwen2.5-VL-3B-Instruct, un modelo base de 3.000 millones de parametros orientado a tareas de imagen-texto. El modelo esta disenado para tareas de OCR de alta precision, parsing de documentos, extraccion de tablas y reconocimiento de texto en imagenes complejas.

El modelo resuelve el problema de la extraccion automatica de informacion estructurada a partir de documentos no estructurados (facturas, recibos, formularios, capturas de PDF y notas manuscritas). Su relevancia radica en que combina la capacidad de comprension visual de un VLM moderno con un ajuste especifico para tareas documentales, manteniendo un tamano contenido que permite su despliegue en hardware de consumo.

El repositorio ocupa 1,9 GB y se distribuye en formatos safetensors y GGUF, lo que facilita tanto la inferencia con la libreria transformers como el despliegue en entornos locales mediante herramientas compatibles con GGUF. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model (VLM) basado en Qwen2.5-VL; ajuste fino con LoRA/PEFT |
| Parametros totales | No disponible de forma verificada (modelo base Qwen2.5-VL-3B-Instruct de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible; cuantizaciones concretas no especificadas |
| Idiomas soportados | Multilingue (ingles y los idiomas soportados por Qwen); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Kiel-2-OCR parte de la arquitectura Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de imagen-texto. El ajuste se realiza mediante adaptadores de bajo rango (LoRA) utilizando el framework TRL de Hugging Face, lo que implica un entrenamiento de tipo PEFT (Parameter-Efficient Fine-Tuning) que modifica un subconjunto reducido de pesos del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset utilizado en el ajuste fino, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. El modelo hereda las capacidades nativas de Qwen2.5-VL, incluyendo su procesador multimodal y la plantilla de chat para conversaciones imagen-texto.

## Capacidades

- Extraccion de texto (OCR) de imagenes, capturas de PDF, recibos, facturas y formularios.
- Comprension de estructuras de layout complejas, incluyendo bloques de texto densos.
- Reconocimiento de notas manuscritas.
- Extraccion de tablas y datos clave-valor.
- Generacion de texto conversacional en tareas de imagen-texto (pipeline image-text-to-text).
- Soporte multilingue heredado de Qwen2.5-VL (ingles y los idiomas soportados por el modelo base).
- Capacidad de mantener conversaciones multi-turno con contenido visual, segun la plantilla de chat documentada.
- No se documenta soporte explicito de tool calling, function calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede recibir la imagen de una factura y extraer campos clave como importes, fechas y datos del emisor, gracias a su ajuste especifico en extraccion de datos clave-valor y tablas.
- Procesamiento de formularios en papel: permite automatizar la captura de datos de formularios escaneados o fotografiados, extrayendo los campos rellenos a mano o impresos mediante OCR multilingue.
- Extraccion de tablas de informes: el modelo puede interpretar tablas en documentos tecnicos o financieros y devolver su contenido en texto estructurado, aprovechando su capacidad de comprension de layout.
- Conversion de capturas de PDF a texto: util para pipelines de ingestion documental donde se necesita convertir paginas de PDF renderizadas como imagen a texto plano o Markdown.
- Lectura de notas manuscritas: aplicable en entornos de digitalizacion de apuntes, actas o registros manuscritos, donde el modelo reconoce texto no impreso.
- Automatizacion de back-office: integracion en flujos de procesamiento documental para clasificar y extraer informacion de documentos entrantes, reduciendo la revision manual.
- Asistencia en investigacion documental: extraccion rapida de citas y fragmentos de texto de imagenes de articulos o libros para su posterior analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; al tratarse de un modelo derivado de Qwen2.5-VL-3B-Instruct, se espera que en precision float16 requiera del orden de 6-8 GB de VRAM, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio (1,9 GB) y la disponibilidad de GGUF sugieren viabilidad en GPU de consumo, pero no se especifican modelos concretos.
- Opciones de despliegue: transformers (documentado en la model card); GGUF disponible, lo que habilita potencialmente llama.cpp y Ollama, aunque no se documenta explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kiel-2-OCR | No verificado (base 3B) | No disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-VL-3B-Instruct (base) | 3B | No disponible | Apache 2.0 | Hugging Face |
| Alternativas OCR/VLM de 3B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar el rendimiento de Kiel-2-OCR con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Hereda las limitaciones nativas de la arquitectura Qwen2.5-VL.
- El rendimiento en esquemas tecnicos muy densos o texto de baja resolucion depende en gran medida de la resolucion de entrada configurada durante la inferencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision-lenguaje; la extraccion de texto debe validarse en entornos de produccion.
- No se documentan sesgos conocidos especificos del ajuste fino.
- La lista concreta de idiomas soportados no esta disponible; se indica multilingue segun Qwen.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5-VL-3B-Instruct.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir del mismo.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-OCR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
