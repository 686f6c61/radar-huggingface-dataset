# BTX24/BTX24-Bilge-Embedding-1B-INT2-G32

## Resumen

BTX24-Bilge-Embedding-1B-INT2-G32 es una versión cuantizada a 2 bits del modelo de embeddings en turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y adaptado por el usuario BTX24. Convierte texto en turco en vectores de 2048 dimensiones normalizados en L2, pensados para tareas de recuperación y búsqueda semántica. Su relevancia radica en la reducción de tamaño: los pesos ocupan 378,04 MiB frente a los 2418,64 MiB de la versión BF16, un 84,37 % menos, lo que permite desplegar un modelo de 1B parámetros en entornos con recursos muy limitados.

La cuantización emplea códigos de 2 bits por peso con cuatro niveles (−3, −1, +1, +3) y escalas FP16 compartidas por grupos de 32 valores consecutivos (G32). El modelo se distribuye como versión experimental con código personalizado (`custom_code`) y licencia `bilge-community-1.0`, que impone condiciones de atribución y uso. Está orientado exclusivamente al turco y su pipeline es `feature-extraction`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo de embeddings derivado de Bilge-embedding-1B) |
| Parametros totales | 1B (modelo base); pesos cuantizados a 2 bits en capas lineales y tabla de embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el benchmark TQuAD se ejecuto con limite de 512 tokens) |
| Tipos de cuantizacion | INT2 con escalas FP16 por grupo de 32 (G32); el resto de tensores se mantiene en precision de origen |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | Safetensors con codigo personalizado (`bilge_lowbit`) |
| Dimension de embedding | 2048 (normalizados L2) |
| Tamano en disco | 378,04 MiB (reduccion del 84,37 % frente a BF16) |

## Arquitectura y entrenamiento

El modelo parte de Bilge-embedding-1B, un encoder tipo Llama de 1B parámetros orientado a representaciones de texto en turco. Sobre el modelo base, BTX24 aplica una cuantizacion de pesos a 2 bits en las capas lineales y en la tabla de embeddings: cada peso se codifica con 2 bits que seleccionan uno de cuatro niveles (−3, −1, +1, +3), y cada grupo de 32 valores consecutivos comparte una escala FP16 calculada mediante cuatro actualizaciones de mínimos cuadrados. En una fila de 2048 columnas hay 64 escalas; un grupo completo ocupa 8 bytes de códigos más 2 bytes de escala.

En inferencia, el runtime de PyTorch dequantiza cada matriz lineal bajo demanda y, en la tabla de embeddings, solo descomprime las filas utilizadas. Los tensores restantes se conservan en la precisión original. No se ha publicado información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de embeddings de texto en turco con vectores de 2048 dimensiones normalizados en L2.
- Soporte de tareas diferenciadas `query` y `document` para recuperación asimétrica (búsqueda semántica).
- Búsqueda semántica y ranking de documentos por similitud coseno.
- Recuperación de documentos relevantes en corpus turcos (evaluado en TQuAD con 892 consultas y 275 documentos).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es exclusivamente un modelo de embeddings.
- Capacidad multilingüe limitada al turco.

## Casos de uso

- Búsqueda semántica en corpus turcos con recursos limitados: el modelo indexa documentos en vectores de 2048 dimensiones y permite recuperar los más relevantes por similitud coseno, con un coste de almacenamiento de 378 MiB de pesos, adecuado para servidores modestos o entornos embebidos.
- Sistemas de atención al cliente en turco: codificación de consultas de usuarios y documentos de ayuda (por ejemplo, seguimiento de pedidos o restablecimiento de contraseña) para enrutar la consulta al artículo correcto, como muestra el experimento de recuperación de la model card.
- RAG (generación aumentada por recuperación) en turco: el modelo actúa como retriever en pipelines donde un LLM genera la respuesta final; su reducido tamaño permite desplegarlo junto a otros componentes en la misma máquina.
- Clasificación y agrupamiento de documentos turcos: los embeddings pueden alimentar clustering, deduplicación o clasificación por similitud sin necesidad de un modelo generativo.
- Búsqueda interna en bases de conocimiento empresariales en turco: indexación de manuales, políticas o tickets con recuperación por consulta en un entorno con GPU de gama baja.
- Prototipado e investigación en PLN turco: versión experimental útil para estudiar el impacto de la cuantización INT2 en tareas de recuperación, comparando con el modelo BF16 de referencia.

## Benchmarks y rendimiento

Resultados publicados en la model card para la tarea TQuAD (892 consultas, 275 documentos, límite de 512 tokens, medida en Tesla T4). La tabla original está ordenada por nDCG@10; se muestran las filas disponibles en la información proporcionada:

| Modelo | Ajuste (MiB) | nDCG@10 | Diferencia vs BF16 (puntos) | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 fuente | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | −0,1301 | 97,7578 | 82,6620 | no disponible |
| INT2-G32 | 378,04 | 70,3409 (derivado: 86,4782 − 16,1373) | −16,1373 | no disponible | no disponible | 463 consultas con documento relevante en primer lugar (frente a 668 en BF16) |

Experimento adicional de recuperación con 4 consultas y 5 documentos:

| Version | Ajuste (MiB) | Documento correcto en primer lugar | Mismo primer documento que BF16 | Coseno de consulta | Coseno de documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | no disponible |
| INT2-G32 | 378,04 | 3/4 | 3/4 | 0,389536 | 0,497616 | 0,875000 |
| INT2-G64 | 340,26 | 2/4 | 2/4 | 0,307231 | 0,435654 | no disponible |
| INT2-G128 | 321,36 | 2/4 | 2/4 | 0,290951 | 0,409074 | 0,750000 |
| INT2-G256 | 311,91 | 2/4 | 2/4 | 0,238826 | 0,416953 | 0,708333 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 378,04 MiB en disco; el runtime de PyTorch descomprime matrices bajo demanda, por lo que el pico de memoria depende de la longitud de secuencia y del lote. No se proporciona una cifra de VRAM pico.
- GPU recomendadas: los benchmarks se ejecutaron en Tesla T4; no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: sí, por tamaño de pesos (378 MiB) es compatible con cualquier GPU de consumo moderna; no se detallan modelos concretos.
- Opciones de despliegue: el modelo requiere código personalizado (`bilge_lowbit.TextEncoder`) con `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TQuAD nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BF16 fuente (BILGEM-AI/Bilge-embedding-1B) | 1B | no disponible | 86,4782 | bilge-community-1.0 | Hugging Face |
| INT8 (mismo origen) | 1B | no disponible | 86,3481 | bilge-community-1.0 | Hugging Face |
| INT2-G32 (este modelo) | 1B | no disponible | 70,3409 (derivado) | bilge-community-1.0 | Hugging Face |
| INT2-G64 / G128 / G256 | 1B | no disponible | no disponible en la informacion | bilge-community-1.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Versión experimental: la model card la califica explícitamente como experimental; el rendimiento en recuperación cae 16,1373 puntos de nDCG@10 respecto al BF16 y el número de consultas con documento relevante en primer lugar baja de 668 a 463.
- Pérdida de calidad por cuantización: la similitud coseno media entre vectores INT2-G32 y BF16 es de 0,3895 para consultas y 0,4976 para documentos, lo que indica una deriva notable en el espacio de embeddings.
- Solo turco: no está entrenado ni evaluado para otros idiomas.
- Licencia restrictiva: `bilge-community-1.0` impone condiciones de atribución y uso (LICENSE, NOTICE y TRADEMARK.md en el repositorio); es necesario revisarlas antes de un uso comercial.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero sí existe riesgo de recuperar documentos irrelevantes por la degradación de la representación.
- Dependencia de código personalizado: requiere cargar `bilge_lowbit` desde el repositorio y versiones concretas de dependencias, lo que complica la integración en pipelines estándar.
- Contexto limitado en las evaluaciones: los benchmarks se realizaron con un límite de 512 tokens; el comportamiento con secuencias más largas no está documentado.
- Sin datos de sesgo ni de robustez fuera del dominio evaluado (TQuAD y un experimento de 4 consultas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G32
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperación (retrieval_results.json): https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G32/blob/main/retrieval_results.json
