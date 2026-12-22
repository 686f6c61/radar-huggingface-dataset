# FaustianDeal/Amuse-Glummer-30B-v1-EXL3

## Resumen

Amuse-Glummer-30B-v1-EXL3 es una conversión comunitaria del fine-tune Amuse-Glummer-30B-v1 de TheDrummer, a su vez derivado del modelo base Muse-Glimmer-1.5-30B de Meta, cuantizado en formato EXL3 para su uso con ExLlamaV3. El autor de la conversión es FaustianDeal y no realizó ningún fine-tuning adicional: se trata de una cuantización directa desde la revisión BF16 fijada del modelo original.

El modelo tiene 30.000 millones de parámetros y se distribuye en trece ramas de cuantización independientes, desde 2,0 hasta 8,0 bits por peso (bpw), cada una con su propio directorio completo de pesos en shards. Las ramas de 2,0 a 5,5 bpw usan una cabeza de 6 bits; las de 6,0 a 8,0 bpw usan una cabeza de 8 bits. Los embeddings y la torre de visión permanecen sin cuantizar.

Su relevancia es práctica: ofrece una vía para ejecutar un modelo de 30B con requisitos de memoria reducidos (desde 12,90 GiB en la variante 2,0 bpw) en GPUs de consumo o profesionales, a costa de requerir el runtime ExLlamaV3 y de que las tasas bajas de bits son experimentales y no han sido evaluadas en precisión comparativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B de Meta; no se detalla en la información proporcionada) |
| Parámetros totales | 30B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 (ExLlamaV3), 13 ramas: 2,0 / 2,5 / 3,0 / 3,5 / 4,0 / 4,5 / 5,0 / 5,5 bpw con cabeza de 6 bits; 6,0 / 6,5 / 7,0 / 7,5 / 8,0 bpw con cabeza de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha de Hugging Face; el modelo base Muse-Glimmer es Apache 2.0 (licencia incluida) y el fine-tune de TheDrummer remite a su propia model card para uso comercial |
| Formato de pesos | EXL3 (requiere ExLlamaV3; no es GGUF ni EXL2.5) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada más allá de que el modelo base es Muse-Glimmer-1.5-30B de Meta y de que el modelo incluye una torre de visión (los embeddings y la torre de visión permanecen sin cuantizar en esta conversión). Tampoco se especifican datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

La conversión se realizó directamente desde la revisión BF16 fijada `e59d57a4fea9e6d79782451930db916179b2b455` usando ExLlamaV3 v1.7.5 y el corpus de calibración incluido en la herramienta. No se realizó ningún fine-tuning adicional. El objetivo en bpw es un presupuesto de cuantización, no el tamaño total del archivo. La plantilla de chat original se mantiene.

## Capacidades

- Generación de texto y conversación multi-turno (plantilla de chat original conservada).
- Capacidades de visión: el modelo base incluye torre de visión, que en esta conversión permanece sin cuantizar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento, código, matemáticas y tool calling: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking mode, audio, agentes) en la información disponible.

## Casos de uso

- Despliegue local en GPU de consumo: las ramas de 2,0 a 4,0 bpw (12,90 a 18,76 GiB de pesos) permiten ejecutar un modelo de 30B en tarjetas de 24 GB de VRAM con ExLlamaV3, útil para prototipado y pruebas sin infraestructura de servidor.
- Inferencia en estación de trabajo profesional: las ramas de 5,0 a 6,0 bpw (21,69 a 24,93 GiB) ofrecen un compromiso entre calidad y memoria para GPUs de 32-48 GB, adecuado para desarrollo de aplicaciones con contexto moderado.
- Evaluación de calidad frente a cuantización: al disponer de trece tasas de bits del mismo modelo, es posible medir la degradación de precisión entre 2,0 y 8,0 bpw en una tarea concreta antes de fijar una rama para producción.
- Servicio de chat con visión: la torre de visión sin cuantizar permite tareas de descripción de imágenes y preguntas sobre imágenes en entornos locales, siempre que el runtime ExLlamaV3 soporte la modalidad.
- Pipelines de generación de texto en lote: ExLlamaV3 está orientado a inferencia de alto rendimiento en GPUs NVIDIA, adecuado para procesar grandes volúmenes de texto con un modelo de 30B cuantizado.
- Investigación reproducible: la conversión desde una revisión BF16 fijada y con corpus de calibración incluido facilita reproducir la cuantización y comparar resultados entre revisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las trece cuantizaciones superaron pruebas locales de generación (smoke tests) en RTX PRO 6000 Blackwell y comprobaciones SHA-256, pero no son benchmarks comparativos de precisión, visión, contexto largo ni rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, según la tabla del autor): 12,90 GiB (2,0 bpw), 14,36 GiB (2,5 bpw), 15,83 GiB (3,0 bpw), 17,29 GiB (3,5 bpw), 18,76 GiB (4,0 bpw), 20,22 GiB (4,5 bpw), 21,69 GiB (5,0 bpw), 23,15 GiB (5,5 bpw), 24,93 GiB (6,0 bpw), 26,39 GiB (6,5 bpw), 27,86 GiB (7,0 bpw), 29,32 GiB (7,5 bpw) y 30,79 GiB (8,0 bpw). A esto hay que sumar la memoria de la caché KV y del contexto, no cuantificada en la información disponible.
- GPU recomendadas: el autor verificó las cuantizaciones en RTX PRO 6000 Blackwell. Por tamaño de pesos, las ramas de 2,0 a 4,0 bpw caben en GPUs de 24 GB (por ejemplo RTX 4090) si se deja margen para contexto; las ramas de 5,0 a 8,0 bpw requieren GPUs de 32 GB o más (A100 40/80 GB, H100, RTX PRO 6000).
- Cabe en GPU de consumo: sí, en las ramas de menor bpw (2,0 a 4,0 bpw) sobre tarjetas de 24 GB, con contexto limitado.
- Opciones de despliegue: ExLlamaV3 es obligatorio; el formato no es compatible con llama.cpp, Ollama, vLLM ni TGI en su forma actual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-EXL3 | 30B | no disponible | EXL3 (ExLlamaV3) | no disponible (base Apache 2.0; fine-tune con guía comercial propia) | Hugging Face, 13 ramas de cuantización |
| TheDrummer/Amuse-Glummer-30B-v1 | 30B | no disponible | BF16 (original) | guía comercial propia de TheDrummer | Hugging Face |
| Meta Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de baja tasa de bits (2,0-3,5 bpw) son experimentales según el autor; no hay evaluación de precisión comparativa.
- Las pruebas realizadas son smoke tests de generación y verificación SHA-256; no cubren visión, contexto largo ni rendimiento.
- Requiere ExLlamaV3; no es compatible con GGUF, EXL2.5, llama.cpp, Ollama ni otros runtimes habituales.
- La subida estaba en curso en el momento de la información: algunas ramas pueden no contener todos los shards; hay que esperar a que la rama tenga todos los archivos de su manifiesto antes de descargar.
- Cada rama es un directorio completo: hay que seleccionar una revisión y descargar todos sus archivos; la rama principal solo contiene índice, manifiesto y licencia.
- La licencia de esta ficha de Hugging Face no está disponible; el modelo base es Apache 2.0, pero el fine-tune de TheDrummer remite a su propia model card para orientación de uso comercial (contactar con TheDrummer).
- No es una publicación oficial: es una conversión independiente.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL3
- Modelo base del fine-tune: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Rama 2.0bpw: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL3/tree/2.0bpw
- Rama 8.0bpw-h8: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL3/tree/8.0bpw-h8
