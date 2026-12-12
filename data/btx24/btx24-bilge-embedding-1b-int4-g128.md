# BTX24/BTX24-Bilge-Embedding-1B-INT4-G128

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G128 es una cuantización de pesos a 4 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y adaptado por BTX24. Convierte texto en turco en vectores densos de 2048 dimensiones, normalizados en L2, y está pensado para tareas de recuperación de información (retrieval) y búsqueda semántica en ese idioma.

El modelo parte de la arquitectura Llama y aplica una cuantización de solo pesos con grupos de 128 valores (G128): cada 128 pesos consecutivos de una fila comparten una única escala FP16, y cada peso se almacena como un entero con signo de 4 bits (15 niveles, de −7 a +7). Los ficheros de pesos ocupan 623,67 MiB, un 74,21 % menos que la versión BF16 de origen (2418,64 MiB).

Es relevante para quien necesite desplegar búsqueda semántica en turco con huella de memoria reducida: la pérdida media de similitud coseno frente a BF16 es pequeña (0,973 en consultas y 0,976 en documentos), y en la prueba de recuperación de cuatro consultas el documento correcto queda primero en los cuatro casos. La licencia es específica (bilge-community-1.0), no estándar, y debe revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (encoder de embeddings) |
| Parametros totales | 1B (modelo base Bilge-embedding-1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con grupos de 128 (G128), escalas FP16; tensores no lineales en precisión original |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (licencia "other", con ficheros LICENSE, NOTICE y TRADEMARK.md) |
| Formato de pesos | safetensors con código personalizado (`custom_code`, módulo `bilge_lowbit`) |
| Dimension de embedding | 2048 (normalizado L2) |
| Tamano de pesos en disco | 623,67 MiB |
| Reduccion frente a BF16 | 74,21 % |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es una cuantización de solo pesos del checkpoint BILGEM-AI/Bilge-embedding-1B (revisión fe3d333f21dca7dc28d62bffc9d9a8660f2efd16). La conversión se aplica a los pesos de las capas lineales y a la tabla de embeddings de tokens; el resto de tensores se conserva en la precisión del modelo fuente. En tiempo de inferencia, el runtime de PyTorch descomprime cada matriz lineal a coma flotante cuando es necesario, y en la tabla de embeddings solo materializa las filas efectivamente utilizadas.

La cuantización usa niveles enteros con signo de −7 a +7 almacenados en 4 bits, con la escala de grupo calculada a partir del mayor valor absoluto de cada bloque de 128 pesos. En una fila de 2048 columnas esto supone 16 escalas por fila; un grupo completo ocupa 64 bytes de códigos más 2 bytes de escala. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF/DPO ni objetivos de entrenamiento contrastivos); esa información correspondería a la model card de BILGEM-AI/Bilge-embedding-1B.

## Capacidades

- Generación de embeddings de texto en turco: transforma consultas y documentos en vectores de 2048 dimensiones normalizados en L2.
- Recuperación semántica y búsqueda por similitud coseno (tareas `query` y `document` diferenciadas en la API).
- Codificación por lotes de listas de textos mediante `TextEncoder.encode`.
- Adecuado para sistemas de búsqueda documental, FAQ y atención al cliente en turco.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni function calling.
- No dispone de capacidades de visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al turco según la metadata del modelo.

## Casos de uso

- Búsqueda semántica en centros de ayuda en turco: indexar artículos y preguntas frecuentes como vectores `document` y resolver consultas de usuario con `query`, ordenando por similitud coseno. La ventana de contexto no está documentada, pero el caso encaja con fragmentos cortos, que es el escenario evaluado en la model card.
- Enrutamiento de tickets de soporte: codificar el texto del ticket y compararlo con vectores de categorías predefinidas para asignar el departamento correcto; la prueba incluida con consultas como "Kargom hâlâ gelmedi, nerede?" muestra separación clara entre documentos relevantes (0,4544) e irrelevantes (0,3337).
- Deduplicación y agrupación de documentos turcos: calcular embeddings y agrupar por umbral de coseno para detectar duplicados en corpus internos.
- Motor de recomendación de contenido: representar artículos o productos como vectores y recuperar los más próximos a un ítem de referencia o al historial del usuario.
- Búsqueda en bases de conocimiento legales o administrativas en turco: el modelo base se asocia a evaluaciones tipo TQuAD y SciFact-TR, aunque la model card indica que esas mediciones no se incluyen en esta versión.
- Despliegue en entornos con memoria limitada: con 623,67 MiB de pesos, permite servir un índice de embeddings en CPU o en GPU de gama baja donde la versión BF16 (2418,64 MiB) no cabría con holgura.

## Benchmarks y rendimiento

La model card incluye una prueba de recuperación sobre cuatro consultas y cinco documentos, con codificación `query`/`document` y ordenación por coseno.

| Version | Pesos (MiB) | Documento correcto primero | Mismo primero que BF16 | Coseno consulta | Coseno documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | no disponible |
| INT4-G32 | 680,35 | 4/4 | 4/4 | 0,980242 | 0,983517 | 1,000000 |
| INT4-G64 | 642,57 | 4/4 | 4/4 | 0,976686 | 0,979425 | no disponible |
| INT4-G128 | 623,67 | 4/4 | 4/4 | 0,973203 | 0,976153 | 1,000000 |
| INT4-G256 | 614,22 | 4/4 | 4/4 | 0,969630 | 0,971107 | 1,000000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible. La propia model card advierte que la prueba de cuatro consultas es un control reducido y que no se incluyen mediciones completas sobre TQuAD ni SciFact-TR.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,7 GB solo para pesos; el runtime descomprime matrices lineales a coma flotante bajo demanda, por lo que el pico de memoria es mayor y no está cuantificado en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM debería bastar para lotes pequeños; no hay datos oficiales de latencia ni throughput.
- Cabe en GPU de consumo (por ejemplo, GTX 1660, RTX 3060 o superiores) y también en CPU, dado el tamaño reducido de los pesos.
- Opciones de despliegue: la model card solo documenta el uso mediante `transformers==4.57.1`, `accelerate`, `safetensors` y el módulo personalizado `bilge_lowbit` incluido en el repositorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato INT4 con escalas G128 no es un formato GGUF estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Pesos en disco |
|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT4-G128 | 1B | no disponible | tr | bilge-community-1.0 | 623,67 MiB |
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1B | no disponible | tr | bilge-community-1.0 | 2418,64 MiB |
| BTX24-Bilge-Embedding-1B-INT4-G32 | 1B | no disponible | tr | bilge-community-1.0 | 680,35 MiB |
| BTX24-Bilge-Embedding-1B-INT4-G256 | 1B | no disponible | tr | bilge-community-1.0 | 614,22 MiB |

Frente a la versión BF16, esta cuantización reduce el tamaño un 74,21 % a cambio de una caída media de similitud coseno de aproximadamente 0,027 en consultas y 0,024 en documentos. Frente a G32 y G64 ahorra 56,68 MiB y 18,90 MiB respectivamente, con una pérdida adicional pequeña. No se dispone de comparación con modelos de embeddings turcos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre corpus turco, puede heredar sesgos de ese material.
- Riesgo de alucinación: no aplica en sentido generativo, pero la recuperación puede devolver documentos poco relevantes si el corpus no cubre el dominio; la prueba incluida es de solo cuatro consultas.
- Limitación de idioma: el modelo está orientado exclusivamente al turco; su comportamiento en otros idiomas no está evaluado.
- Longitud de contexto: no documentada, lo que impide planificar el troceado de documentos largos con garantías.
- Licencia: bilge-community-1.0 es una licencia no estándar con ficheros LICENSE, NOTICE y TRADEMARK.md; es imprescindible revisar sus condiciones antes de cualquier uso comercial o redistribución.
- Dependencia de código personalizado: requiere cargar el módulo `bilge_lowbit` desde el repositorio y una versión concreta de `transformers` (4.57.1), lo que complica la integración en stacks estándar y limita la portabilidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La descompresión de pesos en tiempo de ejecución puede incrementar la latencia y el consumo de memoria respecto a lo que sugiere el tamaño en disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G128
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión concreta del modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperación: ./retrieval_results.json (incluido en el repositorio)
- Licencia del repositorio: ./LICENSE
- Aviso legal: ./NOTICE
- Marcas: ./TRADEMARK.md
