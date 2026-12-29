# HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized

## Resumen

HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized es un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3-VL-4B-Instruct. Lo publica el usuario HLDKNotFound en Hugging Face y consiste en una inicialización de los embeddings de entrada y de las filas de la cabeza de salida para un vocabulario de 64.000 tokens de tipo byte-level BPE procedente de un tokenizador LLaVA-Med (`HLDKNotFound/llava-med-60k-bpe-64k-tokenizer`).

El interés de esta versión reside en cómo se construyen los embeddings: las filas de los tokens compartidos con el vocabulario original se copian exactamente de Qwen3-VL-4B (5.350 filas), mientras que las 58.650 filas restantes, correspondientes a tokens nuevos, se inicializan copiando el token original más cercano en un espacio de similitud coseno de GloVe relativo a anclas, entrenado sobre el mismo corpus. Los embeddings de entrada y de salida están atados (tied).

Con 4.212.699.648 parámetros y licencia Apache 2.0, el modelo se presenta como un punto de partida para adaptar un VLM de 4B al dominio médico y a un vocabulario ampliado, aunque el repositorio no documenta todavía un proceso de fine-tuning posterior ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (vision-lenguaje), base Qwen/Qwen3-VL-4B-Instruct |
| Parametros totales | 4.212.699.648 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la denominación "64k" hace referencia al tamaño del vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-4B-Instruct: un transformer multimodal de tipo image-text-to-text con codificador visual y modelo de lenguaje, empaquetado para la librería `transformers` (tag `qwen3_vl`). No se documentan en la información disponible cambios en el número de capas, dimensiones ocultas, atención o codificador visual respecto al modelo base.

La modificación específica de esta versión afecta únicamente a la matriz de embeddings y a la cabeza de salida, que están atadas. El vocabulario se amplía hasta 64.000 tokens mediante un tokenizador BPE a nivel de byte derivado de LLaVA-Med. De esos 64.000 tokens, 5.350 coinciden con tokens del vocabulario original de Qwen3-VL-4B y sus filas se copian de forma exacta. Los 58.650 tokens nuevos se inicializan copiando la fila del token original más cercano según la similitud coseno en un espacio GloVe relativo a anclas entrenado sobre el mismo corpus. El autor indica que los ficheros `initialization.json` y `checkpoint/latest.json` contienen la procedencia y el estado de reanudación. No se ha documentado ninguna fase de entrenamiento o ajuste posterior, ni uso de RLHF o DPO.

## Capacidades

- Recepción conjunta de imagen y texto (pipeline image-text-to-text), heredada del modelo base Qwen3-VL-4B-Instruct.
- Generación de texto conversacional, con etiqueta `conversational` en el Hub.
- Capacidad de ampliar el vocabulario a dominios especializados (médico, en este caso) manteniendo la alineación semántica inicial con los embeddings originales.
- Capacidades concretas de razonamiento, código, matemáticas o tool calling: no disponible en la información proporcionada (se esperan las del modelo base, pero no se detallan).
- Capacidades multilingües: no disponible.
- Compatibilidad con endpoints (`endpoints_compatible`).

## Casos de uso

- Adaptación a dominio médico: el vocabulario BPE ampliado a 64.000 tokens con terminología LLaVA-Med permite representar de forma más fragmentada términos clínicos, fármacos y abreviaturas; esta versión sirve como punto de partida antes de un fine-tuning supervisado sobre corpus médico.
- Investigación en inicialización de embeddings: el esquema de copia exacta más mapeo por similitud GloVe permite comparar métodos de inicialización de tokens nuevos frente a alternativas como inicialización aleatoria o promedio de subpalabras.
- Evaluación de tokenizadores especializados: los ficheros de procedencia (`initialization.json`, `checkpoint/latest.json`) y las estadísticas de copia (5.350 exactas frente a 58.650 mapeadas) permiten reproducir y auditar el proceso de ampliación de vocabulario.
- Desarrollo de pipelines de imagen y texto en medicina: transcripción de informes con imágenes asociadas (radiografías, histopatologías) una vez realizado el ajuste correspondiente.
- Base para experimentación con modelos de 4B en GPU de consumo: el tamaño de 4.212 M de parámetros permite experimentar en tarjetas de gama alta de consumo tras cuantización, aunque no se publican datos de cuantización.
- Integración en entornos `transformers`: al usar la librería estándar y el tag `qwen3_vl`, puede cargarse en pipelines de evaluación y en servidores compatibles con endpoints del Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4.212 M de parámetros en bf16 requiere aproximadamente 8,4 GB solo de pesos, más memoria para activaciones y caché de contexto; estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño, sería viable en tarjetas de 16-24 GB en bf16 y en tarjetas de 8-12 GB con cuantización, pero no hay datos publicados.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 71,4 GB, lo que implica que el checkpoint completo incluye múltiples ficheros o estados intermedios (`checkpoint/latest.json`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized | 4.212 M | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | no disponible en la información | no disponible | no disponible en la información | Hugging Face |
| Alternativas médicas multimodales de 4B | no disponible | no disponible | no disponible | no disponible |

El único comparable identificable en la información es el modelo base Qwen/Qwen3-VL-4B-Instruct, del que este checkpoint difiere por el vocabulario ampliado y la inicialización de embeddings; no se dispone de datos de rendimiento de ninguno de los dos.

## Limitaciones y advertencias

- No hay documentación de entrenamiento posterior a la inicialización: el modelo no ha sido ajustado explícitamente al dominio médico en esta versión, solo inicializado.
- Sesgos conocidos: no disponibles; al heredar el modelo base, arrastra los sesgos de este, no evaluados en la ficha.
- Riesgo de alucinación: no evaluado; en un contexto médico es un riesgo crítico que requiere validación humana.
- Limitaciones de idioma: no se especifican idiomas soportados.
- La etiqueta "64k" del nombre se refiere al tamaño del vocabulario y no a la ventana de contexto; no confundir.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios, pero conviene verificar las condiciones del modelo base y del tokenizador LLaVA-Med.
- Repositorio con 0 descargas y 0 likes y sin resultados de evaluación: no hay evidencia pública de calidad.
- El tamaño del repositorio (71,4 GB) es desproporcionado para un modelo de 4.212 M de parámetros, lo que sugiere ficheros de estado intermedios; verificar el contenido antes de descargar.
- El campo de idiomas no está informado en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Tokenizador: https://huggingface.co/HLDKNotFound/llava-med-60k-bpe-64k-tokenizer
- Ficheros de procedencia citados en la model card: `initialization.json` y `checkpoint/latest.json` (dentro del repositorio)
- Otros enlaces (papers, blogs, demos): no disponible.
