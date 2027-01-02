# cstr/byt5-salamanca-abbr-GGUF

## Resumen

`cstr/byt5-salamanca-abbr-GGUF` es una version cuantizada en formato GGUF del checkpoint `mpilhlt/byt5-salamanca-abbr`, desarrollado por Andreas Wagner y el proyecto School of Salamanca (MPI para Historia del Derecho Europeo). El modelo resuelve un problema muy concreto de humanidades digitales: expandir abreviaturas historicas en latin y castellano a partir de transcripciones diplomaticas literales en UTF-8, sin marcado adicional. Esta pensado para alimentar el motor de embeddings CrispEmbed en pipelines de procesamiento de textos historicos.

La arquitectura subyacente es ByT5 (encoder-decoder basado en tokens de bytes), derivada de `google/byt5-base`, con 582.832.896 parametros. Al operar sobre bytes en lugar de subpalabras, ByT5 es especialmente robusto frente a variacion ortografica y a caracteres poco frecuentes tipicos de documentos medievales y de la Edad Moderna. El contexto de entrada se gestiona como ventana de texto (la model card menciona nueve ventanas de verificacion), no como una longitud de contexto en tokens documentada.

Su relevancia practica radica en la distribucion: el autor ofrece dos variantes GGUF (F16 y Q8_0) que fijan en F32 los vectores de RMSNorm y las tablas de posicion relativa aprendidas, lo que permite ejecutar el modelo localmente con CrispEmbed sin GPU dedicada y con una fidelidad numerica casi identica al original (coseno final de 0,999954760 en Q8_0 frente a 1,000000000 en F16). Los nueve tests de verificacion dan salida exacta en ambas variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (encoder-decoder transformer sobre tokens de bytes) |
| Parametros totales | 582.832.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de texto; la model card menciona nueve ventanas de verificacion) |
| Tipos de cuantizacion | F16 y Q8_0 |
| Idiomas soportados | la, es |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |

Datos adicionales de las variantes publicadas:

| Precision | Tamano (bytes) | Coseno final | Salidas exactas |
|---|---:|---:|---:|
| F16 | 1.165.855.968 | 1,000000000 | 9/9 |
| Q8_0 | 619.531.488 | 0,999954760 | 9/9 |

## Arquitectura y entrenamiento

ByT5 es una variante de T5 en la que la tokenizacion se realiza a nivel de byte UTF-8 en lugar de con SentencePiece. Esto elimina el vocabulario de subpalabras y evita errores de tokenizacion en textos historicos con grafias irregulares, abreviaturas, signos y caracteres no presentes en corpus modernos. El modelo base declarado es `google/byt5-base` (Apache 2.0), sobre el que el proyecto School of Salamanca construyo el checkpoint especializado en expansion de abreviaturas.

La conversion a GGUF la realizo CrispEmbed: reordena los tensores para su grafo nativo, cuantiza los pesos elegibles y mantiene en F32 los vectores de RMSNorm y las tablas de posicion relativa aprendidas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La model card si indica que se realizaron nueve controles de calidad sobre ventanas de texto, comparando IDs de tokens generados, texto de salida, EOS, activaciones del encoder y logits del decoder, y que se genero un recibo de release con hash SHA-256, revisiones del runtime nativo y del codigo fuente, y diferencias absolutas y coseno por etapa intermedia.

## Capacidades

- Expansion de abreviaturas historicas en latin y castellano a partir de transcripciones diplomaticas literales en UTF-8.
- Generacion de texto secuencia a secuencia (encoder-decoder), no de chat ni de completado autoregresivo de gran contexto.
- Procesamiento de grafias irregulares y caracteres raros gracias a la tokenizacion a nivel de byte de ByT5.
- Compatibilidad con el runtime CrispEmbed mediante el ejecutable dedicado `crispembed-byt5`.
- Verificacion de salida integrada mediante los nueve tests de la model card (IDs, texto, EOS, activaciones, logits).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Edicion de fuentes medievales: introducir una transcripcion diplomatica linea a linea y obtener las abreviaturas desarrolladas para compararlas con la lectura del editor. La tokenizacion por bytes permite manejar signos de abreviacion y grafias no normalizadas.
- Indexacion y busqueda sobre corpus historicos: expandir abreviaturas antes de generar embeddings con CrispEmbed, de modo que consultas modernas encuentren terminos que en el documento aparecen abreviados.
- Construccion de ediciones criticas asistidas: procesar lotes de transcripciones y producir una capa de texto expandido revisable por filologos, manteniendo el texto diplomatico original como referencia.
- Normalizacion previa a NER historico: expandir abreviaturas de nombres propios, cargos y toponimos antes de pasar el texto a un modelo de reconocimiento de entidades entrenado con formas desarrolladas.
- Analisis lexicografico y de frecuentes: generar formas expandidas para estudios de vocabulario en latin y castellano antiguo sin perder la correspondencia con el original.
- Pipeline de humanidades digitales reproducible: ejecutar el modelo en local con CrispEmbed y registrar el recibo de release (SHA-256, revisiones) para garantizar trazabilidad en publicaciones.
- Verificacion de calidad editorial: usar las nueve ventanas de control y la comparacion de logits para detectar derivas entre versiones del modelo o del runtime antes de desplegar cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evaluacion cuantitativa recogida en la model card es la fidelidad numerica de la cuantizacion frente al checkpoint original:

| Variante | Coseno final | Salidas exactas |
|---|---:|---:|
| F16 | 1,000000000 | 9/9 |
| Q8_0 | 0,999954760 | 9/9 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,8 GB en total; el fichero F16 pesa 1.165.855.968 bytes (aproximadamente 1,1 GB) y el Q8_0 619.531.488 bytes (aproximadamente 0,6 GB). Con overhead de runtime, la inferencia en Q8_0 deberia caber en menos de 2 GB de memoria y la F16 en torno a 2-3 GB.
- GPU recomendadas: no disponible; con este tamano cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es mas que suficiente, y el modelo tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, dado el tamano de 582,8 M de parametros y las variantes cuantizadas disponibles.
- Opciones de despliegue: CrispEmbed, compilado con su submodulo GGML y el objetivo `crispembed-byt5`. La model card solo documenta este runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cstr/byt5-salamanca-abbr-GGUF` | 582.832.896 | no disponible | Expansion de abreviaturas historicas (la, es) | CC BY 4.0 | GGUF, runtime CrispEmbed |
| `mpilhlt/byt5-salamanca-abbr` | 582.832.896 | no disponible | Expansion de abreviaturas historicas (la, es) | CC BY 4.0 | Checkpoint original |
| `google/byt5-base` | no disponible en la informacion | no disponible | Modelo base ByT5 multilingue | Apache 2.0 | Checkpoint original |

El checkpoint original y las dos variantes GGUF comparten arquitectura y tamano; la diferencia esta en el formato de pesos y en la fidelidad numerica tras la cuantizacion. `google/byt5-base` es el punto de partida generico, sin el ajuste especifico para abreviaturas historicas.

## Limitaciones y advertencias

- Errores editoriales compartidos: la model card advierte de que tanto el modelo original como ambas variantes GGUF pueden cometer el mismo error. En dos versiones de una abreviatura descompuesta del panel de desarrollo de Dux, los tres devuelven *aiudam* donde se espera *animam*. Toda expansion propuesta debe revisarse contra la entrada diplomatica.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir lecturas plausibles pero incorrectas de abreviaturas; no hay verificacion automatica de plausibilidad filologica.
- Alcance limitado: orientado a textos historicos en latin y castellano; no hay soporte documentado para otros idiomas ni para dominios ajenos a la expansion de abreviaturas.
- Entrada restringida: la model card exige entrada UTF-8 sin marcado; el texto con etiquetas o formatos intermedios puede degradar la salida.
- Runtime especifico: la ejecucion local documentada depende de CrispEmbed y su submodulo GGML, con un ejecutable dedicado (`crispembed-byt5`); no se garantiza compatibilidad con otros runtimes GGUF.
- Licencia: CC BY 4.0 permite uso comercial con atribucion obligatoria a Andreas Wagner y al proyecto School of Salamanca, citando el DOI del checkpoint y el pipeline `svsal-poco`; el modelo base `google/byt5-base` esta bajo Apache 2.0.
- Datos incompletos: no se documentan longitud de contexto, composicion del dataset de entrenamiento, sesgos conocidos ni metricas de calidad en tareas externas.

## Enlaces

- [Repositorio en Hugging Face: cstr/byt5-salamanca-abbr-GGUF](https://huggingface.co/cstr/byt5-salamanca-abbr-GGUF)
- [Modelo base: mpilhlt/byt5-salamanca-abbr](https://huggingface.co/mpilhlt/byt5-salamanca-abbr)
- [Revision del checkpoint fuente](https://huggingface.co/mpilhlt/byt5-salamanca-abbr/tree/ee7a37cfcf3f7ef06e8de23e6e6a982c26319662)
- [DOI del checkpoint](https://doi.org/10.57967/hf/8641)
- [Pipeline svsal-poco](https://github.com/digicademy/svsal-poco)
- [CrispEmbed](https://github.com/CrispStrobe/CrispEmbed/tree/64193364c2d692b8874561c24a73e2b7cb96963c)
- [Modelo base de Google: google/byt5-base](https://huggingface.co/google/byt5-base)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
