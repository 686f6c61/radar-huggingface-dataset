# ahmedsamirtarjama/Tashkeel-v3

## Resumen

Tashkeel-v3 es un modelo de diacritización del árabe (tashkeel) desarrollado por ahmedsamirtarjama. Su tarea consiste en restaurar las marcas vocálicas (harakat) sobre texto árabe sin vocalizar, un paso imprescindible para desambiguar la pronunciación y el significado en aplicaciones de síntesis de voz, enseñanza del árabe y procesamiento lingüístico fino. No es un modelo generativo: es un modelo de etiquetado de tokens (token classification) construido sobre MARBERTv2, el encoder BERT en árabe de UBC-NLP, al que se añade una capa de decodificación estructurada de tipo CRF.

El modelo cuenta con 171.573.661 parámetros totales y un repositorio de 2,7 GB en formato safetensors con código propio (custom_code), lo que implica que la arquitectura exacta y la capa CRF se cargan mediante `trust_remote_code`. Está especializado exclusivamente en árabe y se distribuye con licencia Apache 2.0, aunque el acceso está restringido en Hugging Face y exige aceptar las condiciones del autor.

Su relevancia actual radica en que la diacritización automática sigue siendo un cuello de botella para TTS árabe de calidad, para la generación de material didáctico vocalizado y para pipelines de normalización lingüística. Los resultados declarados por el autor (DER total de 2,26 en SadeedDiac-25 y 4,98 en CATT) sitúan al modelo en un rango competitivo dentro de esta tarea especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, base MARBERTv2) con cabeza de token classification y capa CRF |
| Parametros totales | 171.573.661 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de MARBERTv2; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repositorio) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con custom_code (requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de UBC-NLP/MARBERTv2, un encoder BERT entrenado especificamente con grandes volúmenes de texto árabe y dialectal. Sobre esa base se añade una cabeza de clasificación por token que predice, para cada carácter, la marca diacrítica correspondiente (fatha, damma, kasra, sukun, shadda, tanwin, etc.), incluyendo las vocales de caso finales. La presencia de una capa CRF en la arquitectura (indicada en los tags del repositorio) permite modelar dependencias entre etiquetas consecutivas, lo que reduce secuencias de diacríticos inválidas y mejora la coherencia local de la vocalización.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF/DPO ni detalles del procedimiento de ajuste fino. El modelo se publica con código propio (`custom_code`), por lo que la definición exacta de la cabeza y del CRF debe consultarse en el repositorio. La referencia arXiv 2407.03236 aparece en los tags del modelo y probablemente documenta la metodología, pero su contenido no se ha verificado aquí.

## Capacidades

- Diacritización de texto árabe no vocalizado a nivel de carácter, incluyendo vocales de caso finales.
- Etiquetado de tokens con decodificación estructurada mediante CRF, que impone coherencia entre marcas adyacentes.
- Salida alineada con la entrada carácter a carácter, apta para reconstruir el texto vocalizado sin cambios en el contenido léxico.
- Manejo de texto árabe estándar moderno y, por la base MARBERTv2, cierta cobertura de variantes dialectales.
- Integración en pipelines de NLP como tarea de `token-classification` con la API de Transformers.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso ni capacidades multimodales.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Síntesis de voz en árabe (TTS): la vocalización previa del texto es necesaria para que el motor de voz pronuncie correctamente homógrafos como كتب (kataba/kitāb); el modelo proporciona la secuencia de harakat carácter a carácter que consume el front-end fonético.
- Generación de material didáctico vocalizado: escuelas y plataformas de enseñanza del árabe pueden producir textos con diacríticos completos para niveles iniciales, donde la lectura sin vocalización es inviable.
- Normalización en pipelines de búsqueda y recuperación: la diacritización permite indexar y comparar formas vocalizadas con no vocalizadas, mejorando la coincidencia en corpus mixtos.
- Preprocesamiento para análisis morfológico y desambiguación léxica: las marcas de caso y voz aportan información gramatical que alimenta etiquetadores posteriores.
- Lectura asistida y accesibilidad: aplicaciones que añaden vocalización a textos digitales para lectores con dificultades o para usuarios no nativos.
- Enriquecimiento de corpus y anotación semiautomática: el modelo puede preanotar grandes volúmenes de texto árabe que después se revisan manualmente, reduciendo el coste de creación de datasets vocalizados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Dataset | Metrica | Valor |
|---|---|---|
| SadeedDiac-25 (Misraj/SadeedDiac-25) | Total DER (con vocales de caso) | 2,26 |
| SadeedDiac-25 (Misraj/SadeedDiac-25) | Total WER (con vocales de caso) | 6,63 |
| CATT benchmark (Bisher/CATT_benchmark) | Total DER (con vocales de caso) | 4,98 |
| CATT benchmark (Bisher/CATT_benchmark) | Total WER (con vocales de caso) | 14,04 |

No se han publicado en la información disponible resultados comparativos con otros modelos de diacritización en las mismas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,7 GB solo para pesos (171,6 M de parámetros), más overhead de activaciones y del CRF; en la práctica, menos de 2 GB.
- En fp16/bf16 los pesos ocupan aproximadamente 0,35 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las GPU de gama media son suficientes.
- Cabe en CPU para inferencia por lotes pequeños, con latencia mayor pero viable dado el tamaño reducido.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (necesario por el código propio y el CRF), TorchScript o exportación ONNX si se valida la compatibilidad de la capa CRF; vLLM, llama.cpp, Ollama y TGI no son adecuados porque el modelo no es generativo.
- Throughput y latencia: no disponibles en la información proporcionada; al ser un encoder de 171 M de parámetros, se espera un procesamiento de miles de tokens por segundo en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| Tashkeel-v3 | 171,6 M | Diacritizacion arabe (token classification) | no disponible | Apache 2.0 | Restringido (gated) |
| Modelos de diacritizacion basados en MARBERTv2 | ~163 M (encoder base) | Diacritizacion arabe | no disponible | depende del autor | no disponible |
| CATT (sistema de referencia del benchmark) | no disponible | Diacritizacion arabe | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar parámetros, contexto y rendimiento con alternativas concretas de la misma categoría; la comparativa queda limitada a la referencia del benchmark CATT y a la base MARBERTv2.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Requiere `trust_remote_code=True` por el uso de código propio y de la capa CRF; conviene auditar ese código antes de desplegarlo en producción.
- Especializado exclusivamente en árabe; no procesa otros idiomas ni tareas generativas.
- Riesgo de error en palabras ambiguas u homógrafas, en texto dialectal muy alejado del árabe estándar y en nombres propios o préstamos, donde la vocalización correcta depende del contexto.
- Las métricas declaradas no están verificadas de forma independiente y proceden del propio autor.
- No se documentan sesgos concretos en la información disponible; al tratarse de un modelo entrenado sobre corpus árabe, puede heredar los sesgos de dichas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones adicionales del acceso gated deben revisarse antes de su explotación.
- No apto para generación de texto, razonamiento, tool calling ni tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedsamirtarjama/Tashkeel-v3
- Modelo base MARBERTv2: https://huggingface.co/UBC-NLP/MARBERTv2
- Dataset SadeedDiac-25: https://huggingface.co/datasets/Misraj/SadeedDiac-25
- Benchmark CATT: https://huggingface.co/datasets/Bisher/CATT_benchmark
- Paper referenciado en los tags: https://arxiv.org/abs/2407.03236
