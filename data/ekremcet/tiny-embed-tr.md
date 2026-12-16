# ekremcet/tiny-embed-tr

## Resumen

Tiny Embed TR es un modelo de embeddings semánticos en turco desarrollado por ekremcet, con 27,9 millones de parámetros y una arquitectura BERT de 12 capas y dimensión oculta 384. Está diseñado para búsqueda semántica y recuperación de información en turco, y destaca por su extrema compacidad: su versión cuantizada en ONNX QInt8 ocupa solo 27,23 MB, lo que supone una reducción de 93 veces respecto a su modelo profesor, BILGEM-AI/Bilge-embedding-1B (1.270 millones de parámetros, 2.536 MB).

El modelo se construye a partir de intfloat/multilingual-e5-small, cuyo vocabulario se poda de 250.037 a 16.384 piezas Unigram (turco e inglés) manteniendo las 12 capas completas del transformer. Posteriormente se destila del modelo profesor turco mediante conocimiento con negativos duros, entrenado sobre 240.000 pares de recuperación, QA y STS en turco. El resultado es un modelo sin prefijos de prompt, apto para ejecución en navegador (Transformers.js v3) y en el borde (ONNX Runtime), con soporte de truncamiento Matryoshka a 384, 256 y 128 dimensiones.

Su relevancia actual radica en que iguala o supera en varios benchmarks turcos a modelos 4 veces más grandes, con una latencia de 9,45 ms por texto en CPU, lo que lo hace adecuado para despliegues en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder de 12 capas, 384d, 12 cabezas) |
| Parametros totales | 27.931.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa max_length=256 en el ejemplo de tokenización) |
| Tipos de cuantizacion | FP32 ONNX (106,18 MB), QInt8 ONNX (27,23 MB) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y QInt8) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas con dimensión oculta 384 y 12 cabezas de atención, derivado de intfloat/multilingual-e5-small mediante poda de vocabulario: se reducen las 250.037 piezas del tokenizador original a 16.384 piezas Unigram de turco e inglés, con un 0 % de tokens UNK en texto turco, conservando íntegras las 12 capas del transformer. Esta poda reduce el tamaño de 118M a 27,9M de parámetros (4,2 veces menor).

El entrenamiento combina destilación de conocimiento con negativos duros desde BILGEM-AI/Bilge-embedding-1B (1.270M parámetros, 2048d), usando 240.000 pares sin fuga de datos de recuperación, QA y STS en turco (conjunto trmteb) y negativos duros minados en GPU con el modelo profesor. Se emplean funciones de pérdida Margin-MSE invariante a la anisotropía, InfoNCE con negativos duros y supervisión coseno-MSE sobre STSb-TR con etiquetas graduadas, además de Matryoshka Representation Learning para permitir truncar el embedding a 384, 256 o 128 dimensiones. El modelo no requiere prefijos de prompt, a diferencia de e5-small.

## Capacidades

- Generación de embeddings semánticos para extracción de características (pipeline feature-extraction).
- Similitud semántica entre frases (sentence-similarity) y recuperación de información (retrieval).
- Búsqueda semántica en turco, sin necesidad de prefijos de prompt.
- Truncamiento Matryoshka del vector de embedding a 384, 256 o 128 dimensiones con re-normalización posterior.
- Ejecución en navegador mediante Transformers.js v3 y en el borde mediante ONNX Runtime.
- Compatible con Sentence Transformers y con text-embeddings-inference.
- No dispone de generación de texto, tool calling, agentes ni capacidades multimodales: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en navegador: el modelo se ejecuta íntegramente en el cliente con Transformers.js v3 y ONNX QInt8 (27,23 MB), permitiendo búsqueda semántica instantánea sin servidor ni conexión, con una latencia de 9,45 ms por texto en CPU.
- Recuperación de documentos en turco: con 240.000 pares de entrenamiento de recuperación y resultados competitivos en NFCorpus-TR y SciFact-TR, es adecuado para indexar y consultar corpus técnicos y científicos en turco.
- Sistemas de preguntas y respuestas (QA) sobre base documental: el modelo puede generar embeddings de preguntas y pasajes para un pipeline de recuperación aumentada (RAG) en turco, con vectores de 384 dimensiones que se pueden truncar a 128 para reducir memoria.
- Detección de duplicados y agrupamiento de textos: la similitud coseno entre frases relacionadas alcanza valores como 0,704 entre noticias sobre transporte en Estambul, lo que permite deduplicar y clusterizar contenidos en turco.
- Clasificación y enrutamiento de tickets o consultas: al ser un encoder ligero, se puede integrar en servicios de atención al cliente para clasificar consultas por similitud con ejemplos etiquetados, con despliegue en CPU.
- Búsqueda en aplicaciones móviles y de borde: su tamaño de 27,23 MB y su latencia de milisegundos lo hacen viable en dispositivos con recursos limitados para búsqueda local de notas, contactos o documentación.
- Filtrado y recomendación de contenido: los embeddings permiten calcular similitud entre artículos, productos o publicaciones en turco para sistemas de recomendación basados en contenido.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre cuatro suites oficiales de trmteb:

| Modelo | Parametros | Tamano | STSb-TR (Spearman) | SciFact-TR (NDCG@10) | NFCorpus-TR (NDCG@10) | FiQA-TR (NDCG@10) | Media 4 suites |
|---|---:|---:|---:|---:|---:|---:|---:|
| BILGEM-AI/Bilge-embedding-1B (profesor) | 1.270M | 2.536 MB | 79,89 | 62,94 | 20,12 | 45,71 | 52,16 |
| intfloat/multilingual-e5-small (requiere prefijo) | 118M | ~118 MB INT8 | 77,26 | 60,86 | 25,86 | 29,65 | 48,41 |
| tiny-embed-tr v3 (FP32 ONNX, 11,8 ms/txt) | 27,9M | 106,18 MB | 79,84 | 57,28 | 25,36 | 29,77 | 48,06 |
| tiny-embed-tr v3 (QInt8 ONNX, 9,45 ms/txt) | 27,9M | 27,23 MB | 78,86 | 56,03 | 25,22 | 28,45 | 47,14 |
| tiny-embed-tr v2 (QInt8 ONNX, 7,3 ms/txt) | 24,2M | 23,72 MB | 70,41 | 54,53 | 24,36 | 26,08 | 43,84 |

Truncamiento Matryoshka con QInt8 ONNX:

| Dimension | STSb-TR | SciFact-TR | NFCorpus-TR | FiQA-TR |
|---|---:|---:|---:|---:|
| 384d | 78,86 | 56,03 | 25,22 | 28,45 |
| 256d | 78,46 | 53,52 | 23,82 | 27,70 |
| 128d | 77,66 | 44,83 | 20,43 | 23,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es lo bastante pequeño para ejecutarse en CPU. La versión QInt8 ONNX ocupa 27,23 MB y la FP32 ONNX 106,18 MB, por lo que la memoria necesaria es mínima (del orden de cientos de MB incluyendo el runtime).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU con ONNX Runtime (9,45 ms por texto en QInt8). Cualquier GPU consumer (por ejemplo, RTX 4090) o integrada puede acelerar la inferencia, aunque no se especifican cifras de throughput en GPU.
- Cabe en cualquier GPU consumer e incluso en navegador mediante WebGPU/Transformers.js v3.
- Opciones de despliegue: ONNX Runtime (Python), Transformers.js v3 (navegador y Node.js), Sentence Transformers, text-embeddings-inference.
- Latencia y throughput estimados: 9,45 ms por texto en CPU con QInt8 ONNX y 11,8 ms por texto con FP32 ONNX (según la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 4 suites trmteb) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| tiny-embed-tr v3 (QInt8) | 27,9M | no disponible | 47,14 | Apache 2.0 | Hugging Face, ONNX, navegador |
| intfloat/multilingual-e5-small | 118M | no disponible | 48,41 | MIT (según el modelo original) | Hugging Face, requiere prefijos |
| BILGEM-AI/Bilge-embedding-1B | 1.270M | no disponible | 52,16 | no disponible en la información | Hugging Face |

Tiny Embed TR ofrece un rendimiento cercano a e5-small (99,3 % en FP32 y 97,4 % en QInt8) con un tamaño 4,3 veces menor y sin prefijos de prompt, y supera al profesor en NFCorpus-TR (+5,10 puntos) con un tamaño 93 veces menor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con datos turcos de trmteb, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero la similitud semántica puede producir falsos positivos en recuperación si los umbrales no se calibran.
- Limitaciones de contexto o idioma: soporta únicamente turco (etiqueta de idioma tr); el vocabulario podado incluye piezas de turco e inglés, pero no se garantiza un buen rendimiento multilingüe. La longitud máxima de contexto no está documentada (el ejemplo usa max_length=256).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no obstante, el modelo base intfloat/multilingual-e5-small tiene su propia licencia que conviene verificar.
- Caveats para producción: el truncamiento Matryoshka a 128d degrada notablemente SciFact-TR (44,83 frente a 56,03 en 384d), por lo que debe evaluarse por caso de uso. La cuantización QInt8 reduce ligeramente la calidad (47,14 frente a 48,06 en FP32).

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/tiny-embed-tr
- Demo en navegador: https://ekrcet.com/embed
- Modelo profesor: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Modelo base del estudiante: https://huggingface.co/intfloat/multilingual-e5-small
