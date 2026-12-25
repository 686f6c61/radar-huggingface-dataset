# DylanCouzon/constella-nano

## Resumen

Constella Nano es un codificador de consultas (query encoder) en inglés de 34,5 millones de parámetros, afinado a partir de BAAI/bge-small-en-v1.5 y publicado por DylanCouzon con la marca Qdrant Constella. Su función es transformar preguntas del usuario en vectores de 1.024 dimensiones que se comparan por similitud coseno contra un índice documental generado con Stella 400M, un modelo mucho mayor que puede ejecutarse offline mientras Nano atiende las consultas en producción.

El problema que resuelve es el coste de codificar consultas en recuperación densa: el benchmark del autor sobre BEIR-15 muestra que Nano conserva el 90,5 % de la puntuación de Stella (50,81 frente a 56,14 de nDCG@10) y codifica consultas 14 veces más rápido en CPU (2,25 ms frente a 31,6 ms de mediana en un Apple M5 Pro con cuatro hilos). La relevancia actual está en la arquitectura de doble codificador asimétrico: permite intercambiar Zero, Nano y Stella en tiempo de consulta sin reindexar documentos.

Se distribuye en formatos ONNX y safetensors, con integración directa en FastEmbed 0.10.0 o superior y compatibilidad con Qdrant. La versión de Hugging Face acumula 310 descargas y 4 likes, con licencia MIT y un tamaño de repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (feature-extraction, doble codificador asimétrico) |
| Parametros totales | 34.392.832 (34,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | ONNX y safetensors (variantes cuantizadas no detalladas; el modelo base aparece como cuantizado en los metadatos) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Dimension de embedding | 1.024 (distancia coseno recomendada) |
| Pipeline | feature-extraction |
| Modelo base | BAAI/bge-small-en-v1.5 |
| Libreria | fastembed (>= 0.10.0) |

## Arquitectura y entrenamiento

Nano es un transformer tipo BERT derivado de BAAI/bge-small-en-v1.5, con 34,4 millones de parámetros y una ventana máxima de 512 tokens. Se usa como codificador de consultas dentro de un esquema de doble codificador asimétrico: los documentos se codifican con Stella 400M y las consultas con Nano, de modo que ambos vectores viven en el mismo espacio normalizado de 1.024 dimensiones y la recuperación se resuelve con producto escalar (equivalente a similitud coseno). Nano acepta consultas sin prefijos especiales.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO. La evidencia de entrenamiento se resume en la evaluación sobre BEIR-15 y en la comparación con su modelo base, BGE-small-en-v1.5. El autor publica el método y las puntuaciones por dataset en el repositorio de GitHub del proyecto.

## Capacidades

- Codificación de consultas en inglés para recuperación densa (asymmetric dual encoder).
- Generación de embeddings normalizados de 1.024 dimensiones compatibles con índices creados con Stella 400M.
- Intercambio en caliente de codificadores de consulta (Zero, Nano y Stella) sin reindexar documentos.
- Ejecución en CPU con latencia de codificación de 2,25 ms de mediana por consulta.
- Integración nativa con FastEmbed y Qdrant mediante la API `query_embed`.
- Exportación a ONNX para despliegue portable.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar pasajes con Stella 400M y atender consultas en producción con Nano, manteniendo el 90,5 % de la calidad de recuperación de Stella a una fracción del coste de cómputo.
- Recuperación aumentada (RAG) de bajo coste: usar Nano como primer salto de recuperación en CPU y reservar Stella para una etapa de reranking cuando la latencia lo permita.
- Búsqueda sobre corpus científicos: Nano obtiene 78,71 de nDCG@10 en TREC-COVID y 72,11 en SciFact, lo que lo hace adecuado para motores de búsqueda de artículos biomédicos y citas.
- Atención al cliente con base de conocimiento: sustituir el codificador de consultas por Nano en un sistema ya indexado con Stella sin tocar el índice, reduciendo el coste por consulta en picos de tráfico.
- Búsqueda en foros y preguntas frecuentes: con 47,78 en FiQA y 62,31 en FEVER, es apto para localizar respuestas en comunidades técnicas y bases de preguntas.
- Despliegue en entornos sin GPU: al codificar en 2,25 ms en CPU con cuatro hilos, puede correr en contenedores ligeros o dispositivos de borde junto a una base Qdrant local.
- Experimentación y evaluación de recuperación: servir como codificador de consultas de referencia en pipelines de evaluación BEIR sin necesidad de infraestructura GPU.

## Benchmarks y rendimiento

Los datos proceden del benchmark del autor sobre BEIR-15, con búsqueda exacta, media igualada de 15 datasets en escala 0-100 y tiempos medidos en un Apple M5 Pro con cuatro hilos de CPU, tamaño de lote 1 y 100 consultas de 5 a 12 palabras tras el calentamiento.

| Sistema | BEIR-15 nDCG@10 | Codificacion mediana de consulta |
|---|---:|---:|
| Stella | 56,14 | 31,582 ms |
| LEAF-IR Asym | 54,02 | 1,388 ms |
| BGE-small-en-v1.5 | 51,71 | 2,567 ms |
| **Nano** | **50,81** | **2,254 ms** |
| Zero | 45,72 | 0,044 ms |
| BM25 | 40,06 | No disponible |

Resultados por dataset de Nano frente a BGE-small-en-v1.5 y Stella:

| Dataset | Nano | BGE-small | Stella |
|---|---:|---:|---:|
| SciFact | 72,11 | 71,27 | 77,96 |
| NFCorpus | 36,31 | 34,30 | 41,34 |
| SCIDOCS | 21,77 | 20,52 | 23,95 |
| TREC-COVID | 78,71 | 75,75 | 82,34 |
| FiQA | 47,78 | 40,35 | 55,36 |
| ArguAna | 62,33 | 60,34 | 63,69 |
| FEVER | 62,31 | 86,62 | 82,07 |
| DBpedia-entity | 41,90 | 40,03 | 46,03 |
| CQADupStack | 38,59 | 39,05 | 44,48 |

Según la model card, Nano supera a BGE-small en 9 de los 15 datasets, aunque BGE-small le saca 0,90 puntos de media; la mayor brecha en contra está en FEVER (24,31 puntos). No se publican resultados de MMLU, HumanEval ni GSM8K porque el modelo no es generativo. La información disponible se corta tras CQADupStack en la tabla por dataset, de modo que las puntuaciones de los seis datasets restantes no están disponibles.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal. La model card reporta 2,25 ms de mediana por consulta en un Apple M5 Pro con cuatro hilos, lo que implica decenas de consultas por segundo por núcleo.
- VRAM en GPU: no disponible en la información proporcionada; con 34,4 M de parámetros y pesos en fp32 el modelo ocupa del orden de 138 MB, aunque no se especifican medidas oficiales.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: no disponibles en la información proporcionada.
- Opciones de despliegue: FastEmbed 0.10.0 o superior (recomendado), ONNX Runtime, Qdrant como vector store, y Sentence Transformers cuando el vector de documentos lo genera Stella.
- Latencia y throughput: 2,254 ms de mediana por consulta en CPU con lote 1; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-15 nDCG@10 | Encoding en CPU | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Constella Nano | 34,5 M | 512 tokens | 50,81 | 2,254 ms | MIT | Hugging Face, FastEmbed, ONNX |
| BGE-small-en-v1.5 | No disponible | No disponible | 51,71 | 2,567 ms | No disponible | Hugging Face |
| LEAF-IR Asym | No disponible | No disponible | 54,02 | 1,388 ms | No disponible | No disponible |
| Stella 400M | 400 M (aprox., según nombre) | No disponible | 56,14 | 31,582 ms | No disponible | Hugging Face |

Nano se posiciona como el punto intermedio entre la latencia mínima de Zero (0,044 ms, 45,72 nDCG@10) y la máxima calidad de Stella (31,582 ms, 56,14 nDCG@10). Frente a BGE-small-en-v1.5, del que deriva, gana 0,31 ms por consulta y cede 0,90 puntos de nDCG@10 de media, con mejoras claras en FiQA y SciFact y un retroceso notable en FEVER.

## Limitaciones y advertencias

- Solo codifica consultas: usarlo para indexar documentos degrada la recuperación. Los documentos deben codificarse con Stella 400M.
- Solo soporta inglés; no hay evidencia de rendimiento multilingüe.
- Ventana máxima de 512 tokens: los documentos largos deben dividirse en pasajes antes de indexar.
- Solo es evaluado en recuperación BEIR-15; no hay evaluación en otros dominios o idiomas.
- Dependencia del índice: la calidad del resultado depende de que los documentos se hayan codificado con el modelo compatible (Stella 400M) en el mismo espacio de 1.024 dimensiones.
- Brecha frente a BGE-small en FEVER (62,31 frente a 86,62): si el dominio tiene alta carga de verificación de hechos, conviene validar con datos propios.
- Licencia MIT permisiva, sin restricciones para uso comercial; los metadatos no detallan condiciones adicionales derivadas del modelo base.
- La model card desaconseja ejecutar el ejemplo con Sentence Transformers y `trust_remote_code` sin revisar el código personalizado del repositorio fijado; el quickstart de FastEmbed no carga código remoto.
- No hay datos oficiales de sesgos, alucinación o rendimiento en GPU en la información disponible.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/DylanCouzon/constella-nano
- Modelo documental Stella 400M: https://huggingface.co/Qdrant/stella-en-400M-v5-doc-onnx
- Codificador Constella Zero: https://huggingface.co/Qdrant/constella-zero
- Stella original (Sentence Transformers): https://huggingface.co/NovaSearch/stella_en_400M_v5
- Repositorio con método y puntuaciones por dataset: https://github.com/Dylancouzon/asymmetric-dual-encoders/blob/main/m15/EVIDENCE.md
- FastEmbed: https://github.com/qdrant/fastembed
- Modelo base BAAI/bge-small-en-v1.5: https://huggingface.co/BAAI/bge-small-en-v1.5
