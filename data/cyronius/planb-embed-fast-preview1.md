# Cyronius/planb-embed-fast-preview1

## Resumen

`planb-embed-fast-preview1` es un modelo de embeddings multilingüe desarrollado por Cyronius, publicado como parte de la colección PlanB de RAG orientada a CPU. A diferencia de los embedders habituales basados en transformer, este modelo no contiene ninguna arquitectura transformer: construye la representación de cada texto mediante tablas de búsqueda (lookup tables) para piezas de palabra, palabras completas y frases de dos y tres piezas, combinadas después por tres capas pequeñas que operan sobre grupos de cuatro piezas.

El modelo se ha destilado a partir de los vectores de `Qwen/Qwen3-Embedding-8B` y escribe directamente en ese mismo espacio vectorial, de modo que puede compartir un único índice vectorial con el modelo original de 8B y con `planb-embed-20l-preview1` sin necesidad de reindexar. Con 1.479.195.835 parámetros de pesos completos y un repositorio de 3,0 GB (tablas en fp16), está diseñado para ejecutarse en proceso sobre CPU sin GPU, con unos 6 ms por búsqueda y entre 100 y 200 fragmentos por segundo en 4 a 8 núcleos.

Su relevancia actual radica en que ocupa el nivel de máxima velocidad de la pila PlanB: ofrece aproximadamente 20 veces el rendimiento de fragmentos de `planb-embed-20l-preview1` en su configuración más rápida de CPU, a costa de perder precisión en búsquedas no inglesas o con descripciones largas y parafraseadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lookup tables de n-gramas (piezas de palabra, palabras y frases de 2 y 3 piezas) con mezclador de 3 capas sobre grupos de 4 piezas; sin transformer |
| Parametros totales | 1.479.195.835 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo ve frases de como máximo tres piezas) |
| Tipos de cuantizacion | No disponible; las tablas se publican en fp16 y el cálculo se realiza en fp32 |
| Idiomas soportados | Inglés, español, portugués, francés e hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque transformer por un esquema de recuperación de embeddings: cada texto se descompone en piezas de palabra, palabras completas y frases de dos y tres piezas, y cada una de esas unidades se resuelve contra una tabla de búsqueda. Las representaciones resultantes se mezclan mediante tres capas pequeñas que actúan sobre grupos de cuatro piezas, lo que produce un vector final en el espacio de `Qwen/Qwen3-Embedding-8B`. Las tablas son dispersas (sparse lookups), por lo que residen en RAM o en memoria mapeada (`mmap`) y la GPU aporta poco beneficio.

El entrenamiento se basa en destilación de los vectores producidos por `Qwen/Qwen3-Embedding-8B`. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La innovación técnica principal es la compatibilidad de índice: al escribir en el espacio vectorial del 8B, los tres modelos de la pila PlanB (el rápido de tablas, el de 20 capas de 485M parámetros y el 8B original) pueden mezclarse en un mismo índice vectorial sin migraciones ni índices separados por idioma.

## Capacidades

- Extracción de características y generación de embeddings de texto para búsqueda semántica y RAG.
- Compatibilidad de espacio vectorial con `Qwen/Qwen3-Embedding-8B` y con `planb-embed-20l-preview1`, lo que permite compartir un único índice.
- Ejecución en proceso dentro de la aplicación o del worker de API, sin llamada de red a un servicio de embeddings.
- Inferencia exclusiva en CPU, con tablas en RAM o `mmap`.
- Soporte multilingüe para inglés, español, portugués, francés e hindi.
- Buen rendimiento en títulos, búsquedas cortas y contenido en inglés.
- No dispone de soporte documentado de tool calling, function calling, agentes ni modos de razonamiento.
- No dispone de capacidades de visión ni de audio.

## Casos de uso

- Ingesta masiva de documentos en un pipeline RAG: con 100 a 200 fragmentos por segundo en 4 a 8 núcleos de CPU, el modelo permite vectorizar corpus grandes sin GPU ni servicio externo, manteniendo el índice compatible con los embeddings del 8B.
- Búsqueda en catálogos y títulos de cursos: el modelo obtiene 91,40 de Recall@10 en títulos en la prueba interna de búsqueda de cursos, por lo que es adecuado para indexar títulos, nombres de producto o encabezados de documentos.
- Despliegue en proceso en servicios de API: al ejecutarse dentro del worker con unos 6 ms por búsqueda en 4 a 8 hilos, elimina la latencia de red de un microservicio de embeddings y simplifica la arquitectura.
- Enrutamiento mixto por dificultad dentro de un mismo índice: se pueden vectorizar en bloque los documentos con este modelo y enviar las consultas difíciles o no inglesas al modelo de 20 capas, y volver a vectorizar los documentos de alto valor con el 8B, todo sin migraciones.
- Búsqueda multilingüe en aplicaciones con contenido en inglés, español, portugués, francés o hindi: el modelo cubre los cinco idiomas, aunque con menor precisión en consultas no inglesas (41,79 de Recall@10 frente a 56,72 del 8B).
- Sistemas con restricciones de hardware o entornos sin GPU: al no requerir VRAM y funcionar con un solo núcleo (unos 9,5 ms por búsqueda), es apto para dispositivos edge, contenedores pequeños o máquinas de desarrollo.
- Búsqueda de recuperación en corpus de hindi: en MIRACL Hindi dev (350 preguntas sobre 20.000 pasajes) sitúa un pasaje relevante en el top 10 para el 77,1 % de las preguntas, con nDCG@10 de 44,4.

## Benchmarks y rendimiento

Recall@10 (%) en una prueba privada de búsqueda de cursos de e-learning, a 1.024 dimensiones, donde cada modelo vectoriza tanto las consultas como los documentos:

| Modelo | Títulos | Consulta EN, ficha EN | Consulta EN, ficha con texto no EN | Consulta no EN | Todas las descripciones |
|---|---:|---:|---:|---:|---:|
| `planb-embed-fast-preview1` | 91,40 | 49,09 | 36,02 | 41,79 | 43,00 |
| Qwen3-Embedding-0.6B reentrenado al espacio 8B (28 capas) | 93,12 | 54,19 | 50,67 | 53,73 | 52,60 |
| `Qwen/Qwen3-Embedding-8B` original | 93,01 | 53,22 | 54,92 | 56,72 | 54,10 |

Comprobación de índice compartido: usar este modelo para las consultas contra documentos vectorizados por el 8B da 47,5 en todas las descripciones, superior a usar este modelo en ambos lados.

Hindi (MIRACL Hindi dev, 350 preguntas sobre 20.000 pasajes): pasaje relevante en el top 10 para el 77,1 % de las preguntas y nDCG@10 de 44,4; el modelo de 0,6B reentrenado obtiene el 87,4 %.

Rendimiento medido en un AMD Ryzen AI Max+ 395 con PyTorch 2.15 (cálculo en fp32), incluyendo tokenización, sobre 400 fragmentos de 300 a 1.200 caracteres en lotes de 64:

| Hilos de CPU | Fragmentos/s | Latencia de búsqueda (mediana) | Latencia de búsqueda (p95) |
|---:|---:|---:|---:|
| 1 | 37,8 | 9,5 ms | 10,4 ms |
| 4 | 101,6 | 6,3 ms | 6,6 ms |
| 8 | 201,2 | 6,1 ms | 6,4 ms |

Para comparar, `planb-embed-20l-preview1` en llama.cpp bf16 vectorizó los mismos fragmentos a unos 4,3 fragmentos/s en 4 hilos, y su ficha indica 2,0 fragmentos/s en PyTorch bf16. El `Qwen3-Embedding-8B` original tarda unos 1,4 s por búsqueda en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; las tablas son búsquedas dispersas y se mantienen en RAM o en `mmap`, y la GPU aporta poco beneficio.
- Huella en memoria: repositorio de 3,0 GB con tablas en fp16; se recomienda disponer de al menos esa cantidad de RAM para cargar las tablas.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en GPU de consumo: no es un caso de uso relevante, ya que la ejecución en CPU es el modo previsto.
- Opciones de despliegue: PyTorch en proceso mediante la clase `FastEmbedder` del módulo `embed` incluido en el repositorio (dependencias: `torch`, `numpy`, `tokenizers`, `safetensors`, `huggingface_hub`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37,8 fragmentos/s con 1 hilo; 101,6 con 4; 201,2 con 8. Búsqueda individual: 9,5 ms de mediana con 1 hilo y 6,1 ms con 8 (p95 de 6,4 ms).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Recall@10, todas las descripciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `planb-embed-fast-preview1` | 1.479.195.835 (tablas, fp16 3,0 GB) | No disponible (frases de hasta 3 piezas) | 43,00; títulos 91,40 | Apache 2.0 | Hugging Face (preview1) |
| `planb-embed-20l-preview1` | 485M (999 MB bf16) | No disponible | No disponible; el autor lo describe como el todoterreno multilingüe rápido | No disponible | Hugging Face (preview1) |
| `Qwen/Qwen3-Embedding-8B` | No disponible | No disponible | 54,10; títulos 93,01 | No disponible | Hugging Face |
| Qwen3-Embedding-0.6B reentrenado al espacio 8B (28 capas) | No disponible | No disponible | 52,60; títulos 93,12 | No disponible | No disponible |

## Limitaciones y advertencias

- Ves frases de como máximo tres piezas y apenas hay contexto más allá de eso, por lo que el rendimiento cae en descripciones largas o parafraseadas y en coincidencias entre idiomas.
- Pierde entre 12 y 15 puntos cuando la consulta o el contenido no está en inglés; frente al 0,6B reentrenado queda a unos 2 puntos en títulos y unos 5 puntos por debajo en búsquedas en inglés sobre contenido en inglés.
- En hindi, el 77,1 % de pasajes relevantes en el top 10 queda por debajo del 87,4 % del modelo de 0,6B.
- Es una versión de vista previa (`preview1`): los resultados de calidad y velocidad pueden cambiar en futuras versiones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de recuperación deficiente cuando el modelo se usa en ambos lados del índice en lugar de combinar con el 8B.
- Restricciones de licencia: Apache 2.0, sin restricciones documentadas para uso comercial.
- El modelo solo produce embeddings; no genera texto ni sintetiza respuestas, por lo que debe acompañarse de un generador en cualquier pipeline RAG.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyronius/planb-embed-fast-preview1
- Colección PlanB: https://huggingface.co/collections/Cyronius/planb-6b3310d9c3ba1867c9614817
- `planb-embed-20l-preview1`: https://huggingface.co/Cyronius/planb-embed-20l-preview1
- `planb-slotrag-preview1`: https://huggingface.co/Cyronius/planb-slotrag-preview1
- `Qwen/Qwen3-Embedding-8B`: https://huggingface.co/Qwen/Qwen3-Embedding-8B
