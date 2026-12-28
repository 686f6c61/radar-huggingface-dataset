# espressocheese/delphyn-mini-antarctic

## Resumen

Delphyn Mini Antarctic es un ajuste fino (fine-tune) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario espressocheese dentro de la familia Delphyn v0.2 para el tier Mini de Flipper One. El modelo resuelve un problema muy concreto: la respuesta aumentada por recuperacion (RAG) sin tool calling. En lugar de invocar herramientas, el sistema que lo ejecuta busca en los knowledge packs (delphyn-rag) los pasajes relevantes para cada mensaje y los inserta en el prompt como un bloque `<reference>` con pasajes numerados; el modelo esta entrenado para responder a partir de esas referencias y citarlas como [1], [2].

Los metadatos del Hub indican 26.070.385.152 parametros en los pesos completos (aproximadamente 26,1 mil millones) y un repositorio de 175,1 GB, con pesos en formato GGUF y cuantizacion mediante imatrix. La licencia declarada es Apache 2.0 y el modelo se publica con etiquetas de compatibilidad con endpoints y uso conversacional. Fue creado el 1 de diciembre de 2026 y actualizado el 28 de diciembre de 2026, con 4.298 descargas registradas y 0 likes.

Su relevancia actual radica en que es un ejemplo de ajuste fino especializado en citacion de fuentes sobre un modelo base, orientado a despliegue local con llama.cpp y a contextos de 8.192 tokens segun la invocacion recomendada por el autor. La rama principal incluye la rama `v0.2-full` (ajuste fino completo, con todos los pesos entrenados) y conserva la version anterior en la etiqueta `v0.1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26.070.385.152 (aprox. 26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de llama-cli del autor); maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_S con imatrix (GGUF `delphyn-mini-antarctic-v0.2-Q4_K_S-attn6.gguf`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini en la informacion proporcionada. El modelo es un fine-tune de ese base, con una rama `v0.2-full` en la que, segun la model card, se entrenan todos los pesos (full fine-tune). No se especifica si se trata de un transformer denso, un MoE u otra variante, ni el numero de capas, cabezas de atencion o dimensiones ocultas.

El entrenamiento utiliza el dataset espressocheese/delphyn-v0.2-data, publicado por el mismo autor. La innovacion tecnica destacable no es arquitectonica sino de procedimiento: los modelos v0.2 no realizan tool calling; el entorno de ejecucion recupera pasajes de los knowledge packs delphyn-rag y los inyecta en el prompt como bloque `<reference>` con pasajes numerados, y el modelo ha sido entrenado para responder apoyandose en esas referencias y citarlas con marcas [1], [2]. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni del uso de RLHF o DPO. La cuantizacion publicada emplea imatrix y una variante denominada attn6 en el nombre del fichero GGUF, cuyo significado tecnico no se detalla.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational`.
- Respuesta aumentada por recuperacion (RAG) con citacion de fuentes numeradas ([1], [2]) a partir de un bloque `<reference>` inyectado en el prompt.
- Funcionamiento sin tool calling: no invoca herramientas; toda la informacion externa debe llegar en el prompt.
- Capacidad de razonamiento, codigo, matematicas o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas soportados.
- Modo de pensamiento, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistente documental con citas verificables: el sistema recupera pasajes de una base de conocimiento y los inserta como bloque `<reference>`; el modelo responde citando [1], [2], lo que permite al usuario comprobar cada afirmacion contra el pasaje original.
- Atencion al cliente sobre manuales y politicas internas: con 8.192 tokens de contexto se pueden incluir varios pasajes recuperados de documentacion de producto y obtener respuestas trazables sin necesidad de integrar tool calling.
- Busqueda aumentada en bases de conocimiento tecnicas: indexar documentacion de API o runbooks y dejar que el modelo sintetice la respuesta citando las secciones exactas recuperadas por delphyn-rag.
- Despliegue local en entornos con llama.cpp: el GGUF Q4_K_S permite ejecutar el modelo en modo conversacional con `llama-cli -cnv -c 8192 --repeat-penalty 1.1`, adecuado para estaciones de trabajo sin infraestructura de servidor.
- Cumplimiento normativo y auditoria: en escenarios donde cada respuesta debe estar respaldada por una fuente, el formato de citacion numerada facilita la revision posterior y reduce el riesgo de afirmaciones sin respaldo.
- Prototipado de asistentes sobre corpus cerrados: al no requerir tool calling, la integracion se reduce a un recuperador que construye el bloque de referencias, lo que simplifica el pipeline en equipos pequenos.
- Educacion y tutoria sobre materiales propios: el modelo puede explicar contenidos citando los fragmentos recuperados de apuntes o libros de texto indexados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 26,1 mil millones de parametros, una cuantizacion Q4_K_S situa los pesos en torno a 13-15 GB, a lo que hay que sumar la cache KV para 8.192 tokens de contexto; el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamano de pesos en Q4_K_S, el modelo no cabe en GPUs de 8-12 GB y requeriria GPUs de gama alta o configuraciones con descarga a CPU.
- Opciones de despliegue: llama.cpp, con el fichero `delphyn-mini-antarctic-v0.2-Q4_K_S-attn6.gguf` de la rama `v0.2-full`; descarga mediante `hf download espressocheese/delphyn-mini-antarctic delphyn-mini-antarctic-v0.2-Q4_K_S-attn6.gguf --local-dir .`. El Hub lo marca como compatible con endpoints. Otras opciones (vLLM, Ollama, TGI) no estan confirmadas.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 175,1 GB, lo que incluye multiples ficheros y ramas; conviene descargar solo el GGUF necesario.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base thinkingmachines/Inkling-2-Mini es el punto de comparacion natural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| delphyn-mini-antarctic | 26,07 mil millones | 8.192 (ejemplo de uso) | Apache 2.0 | GGUF | Fine-tune con citacion de referencias, sin tool calling |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion disponible |

## Limitaciones y advertencias

- El modelo no realiza tool calling: cualquier informacion externa debe inyectarse en el prompt como bloque `<reference>`; sin ese bloque, las respuestas no tendran respaldo documental.
- Riesgo de alucinacion: aunque esta entrenado para citar referencias, no se publican evaluaciones de fidelidad de citas ni de tasas de alucinacion.
- Sesgos conocidos: no disponibles; no se documenta la composicion del dataset de entrenamiento delphyn-v0.2-data.
- Idiomas soportados: no declarados; el rendimiento fuera del idioma o idiomas de entrenamiento no esta verificado.
- Contexto limitado a 8.192 tokens en el ejemplo recomendado, lo que restringe el numero de pasajes recuperados que pueden incluirse.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los ficheros `LICENSE` y `UPSTREAM-LICENSE` de la rama, que pueden imponer condiciones adicionales derivadas del modelo base.
- La versatilidad conversacional no esta validada mediante benchmarks publicos; no se han publicado resultados.
- El repositorio ocupa 175,1 GB y contiene varias ramas y versiones; descargar el fichero GGUF concreto evita consumir espacio innecesario.
- No se especifica la arquitectura subyacente; las estimaciones de VRAM y despliegue son aproximadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espressocheese/delphyn-mini-antarctic
- Rama v0.2-full: https://huggingface.co/espressocheese/delphyn-mini-antarctic/tree/v0.2-full
- GGUF recomendado: https://huggingface.co/espressocheese/delphyn-mini-antarctic/resolve/v0.2-full/delphyn-mini-antarctic-v0.2-Q4_K_S-attn6.gguf
- Etiqueta v0.1: https://huggingface.co/espressocheese/delphyn-mini-antarctic/tree/v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/espressocheese/delphyn-v0.2-data
- Knowledge packs delphyn-rag: https://huggingface.co/datasets/espressocheese/delphyn-rag
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
