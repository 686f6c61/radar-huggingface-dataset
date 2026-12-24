# moebie/Qwen4-35B-A3B-DyadVQ

## Resumen

Qwen4-35B-A3B-DyadVQ es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B, empaquetados por el usuario moebie bajo el proyecto Hexis para su ejecución nativa en coprocesadores Hexagon v81 (Snapdragon X2 Elite). No es un modelo entrenado desde cero, sino una conversión de los pesos originales de Qwen4-35B-A3B a los formatos propietarios Dyad-3.5 (Dyad-3.5 / VQ2-3.5b-MR + RankR-32) y W8A16/W8 que requiere el motor de inferencia Hexis en plataformas Windows on ARM.

El paquete incluye las 40 capas del MoE (13,36 GiB), una tabla de embeddings por capa en INT8 de 19,67 GiB que se transmite sin buffer desde NVMe, un borrador especulativo MTP (DSpine2-b8, 866 MiB), proyecciones densas, embeddings de tokens en INT8, un Vision Transformer de 27 capas en W8A16 y el indexador de atención dispersa QSA de 10 capas. En total ocupa unos 36,2 GiB repartidos en un repositorio de 8,9 GB en Hugging Face (los archivos se sirven mediante Xet/LFS).

Su relevancia radica en que no existían, en el momento de publicación, pesos de Qwen4-35B-A3B en el formato específico que requiere el stack Hexis para NPU Hexagon; este repositorio cubre ese hueco. El modelo subyacente es un MoE con 35.000 millones de parámetros totales y 3.000 millones activos, con capacidades previstas de visión, atención dispersa y decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (datos derivados de la card: capas MoE, estado GDN, atención dispersa QSA, MTP drafter y ViT) |
| Parametros totales | 35B (según el nombre del modelo; no detallado en la model card) |
| Parametros activos | 3B (según el nombre del modelo; no detallado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Dyad-3.5 (VQ2-3.5b-MR + RankR-32), INT8 (tablas de embeddings), W8A16 (ViT), W8 (indexador) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bin` propietario de Hexis (no safetensors ni GGUF); tokenizer en `tiktoken.model` y `encoding_qwen4.py` |

## Arquitectura y entrenamiento

El paquete no contiene información sobre el entrenamiento del modelo base Qwen4-35B-A3B ni sobre su composición de datos. Lo que la model card sí describe es la arquitectura de inferencia empaquetada para Hexis: 40 capas MoE con pesos comprimidos mediante Dyad-3.5 (esquema de cuantización vectorial VQ2-3.5b-MR combinado con RankR-32), un mecanismo de embeddings por capa (PLE) en INT8 que se carga sin buffer desde disco, proyecciones de estado GDN, routers y capas de normalización en `scaf_vq235_40l.bin`, y un indexador de atención dispersa QSA de 10 capas.

La inferencia aprovecha además un borrador especulativo MTP (DSpine2-b8, PD5) para decodificación especulativa y un Vision Transformer de 27 capas en W8A16, lo que indica soporte multimodal en el modelo base. No se documenta en el repositorio si el modelo original usó RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto y razonamiento (capacidades del modelo base Qwen4-35B-A3B; no detalladas en la card).
- Procesamiento de imagen mediante el Vision Transformer de 27 capas empaquetado en W8A16.
- Atención dispersa nativa a través del indexador QSA (10 capas), orientada a contextos largos.
- Decodificación especulativa acelerada con el drafter MTP DSpine2-b8 (PD5).
- Ejecución offload de embeddings por capa mediante streaming desde NVMe (PLE en INT8).
- Soporte de chat mediante plantilla incluida en el repositorio (`encoding_qwen4.py` y ficheros JSON).
- Tool calling, agentes, capacidades multilingües: no disponibles en la información del repositorio.

## Casos de uso

- Inferencia local en portátiles Windows on ARM con Snapdragon X2 Elite: el paquete está pre-empaquetado en el formato que necesita la NPU Hexagon v81 con el motor Hexis, por lo que es la vía directa para ejecutar Qwen4-35B-A3B sin GPU dedicada.
- Prototipado de asistentes con visión en clientes ultraligeros: el ViT de 27 capas en W8A16 y el MoE de 3B activos permiten tareas de pregunta-respuesta sobre imágenes con consumo bajo de potencia.
- Contextos largos con atención dispersa: el indexador QSA de 10 capas sugiere uso para documentos extensos en los que solo se atiende a un subconjunto de tokens.
- Evaluación de esquemas de cuantización Dyad-3.5: investigadores que quieran comparar la calidad de VQ2-3.5b-MR + RankR-32 frente a cuantizaciones estándar (GGUF, AWQ, GPTQ) pueden usar estos pesos como referencia.
- Streaming de embeddings desde SSD: el diseño de PLE sin buffer en INT8 permite ejecutar el modelo con menos RAM de la que exigiría cargar todo en memoria, útil en equipos con 32 GB.
- Decodificación especulativa en producción local: el drafter DSpine2-b8 (PD5) está pensado para reducir latencia en respuestas interactivas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repositorio: 8,9 GB en Hugging Face; el conjunto expandido de pesos suma unos 36,2 GiB.
- Hardware objetivo: NPU Hexagon v81 en Snapdragon X2 Elite (Qualcomm), ejecutado con el motor Hexis.
- GPU dedicada: no aplica; el formato `.bin` propietario no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- RAM/almacenamiento: el PLE de 19,67 GiB se transmite sin buffer desde NVMe, por lo que se recomienda SSD NVMe con lectura sostenida alta.
- No se dispone de estimaciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DyadVQ | 35B totales / 3B activos | No disponible | Apache-2.0 | `.bin` Hexis | NPU Hexagon v81 (Hexis) |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible en esta búsqueda | No disponible en esta búsqueda | No disponible | GPU/CPU estándar |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | GGUF | CPU, GPU vía llama.cpp |

No se dispone de datos comparativos de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Formato propietario: los pesos `.bin` solo son utilizables con el motor Hexis sobre Hexagon v81; no hay conversión documentada a safetensors ni GGUF.
- Repositorio recién publicado (24 de diciembre de 2026) con 0 descargas y 0 likes: sin validación comunitaria ni pruebas de calidad reportadas.
- Capacidades, idiomas y contexto del modelo base no están documentados en esta ficha; las únicas afirmaciones provienen de la model card del empaquetador.
- No se han publicado benchmarks ni evaluaciones de degradación por la cuantización Dyad-3.5.
- Riesgo de alucinación, sesgos y comportamiento multilingüe: no cuantificados en la información disponible.
- Licencia Apache-2.0 declarada por el empaquetador; conviene verificar que la licencia del modelo base Qwen4-35B-A3B sea compatible antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/moebie/Qwen4-35B-A3B-DyadVQ
- No se han encontrado otros enlaces (paper, blog, repositorio de Hexis, demo) en la información proporcionada.
