# iamtatsuki05/Sentence-Llama-Bi-EN-0.5B

## Resumen

Sentence-Llama-Bi-EN-0.5B es un modelo de embeddings de frases en ingles desarrollado por iamtatsuki05 (Tatsuki Okada y colaboradores, en el marco del proyecto MIREI). Se trata de un encoder bi-direccional derivado de una arquitectura Llama de aproximadamente 0,5B de parametros, afinado mediante aprendizaje contrastivo supervisado para producir representaciones densas de 1.280 dimensiones. Su proposito es convertir frases y parrafos en vectores normalizados utiles para busqueda semantica, recuperacion de informacion, similitud textual y clustering.

El modelo parte del checkpoint preentrenado debilmente supervisado iamtatsuki05/Sentence-Llama-Bi-EN-0.5B-PT y se afina sobre subconjuntos supervisados de sentence-transformers/embedding-training-data (AllNLI, MS MARCO, Quora, NQ, SQuAD y TriviaQA). Admite secuencias de hasta 8.192 tokens, lo que lo hace adecuado para documentos largos, y emplea pooling por media con similitud coseno.

Es relevante porque forma parte de un estudio comparativo sistematico sobre arquitecturas encoder frente a decoder para embeddings de frases, con resultados publicados en MTEB (eng, v2). Con 661,9 millones de parametros totales y licencia MIT, ofrece una alternativa ligera y de codigo abierto para pipelines de retrieval en ingles, aunque su rendimiento queda por debajo de otros miembros de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder transformer bi-direccional adaptado para embeddings) |
| Parametros totales | 661.976.320 (661M; 530M sin embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, uso recomendado en bfloat16) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.280 (mean pooling) |
| Tokenizer | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | Coseno |
| Libreria | sentence-transformers (>=4.1.0), transformers (>=4.51.0) |
| Modelo base | iamtatsuki05/Sentence-Llama-Bi-EN-0.5B-PT |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama, un transformer originalmente decoder-only que aqui se adapta a un regimen bi-direccional para generar embeddings de frases. La representacion final se obtiene mediante mean pooling sobre las activaciones del modelo, produciendo un vector de 1.280 dimensiones que se normaliza para comparacion por similitud coseno. Incorpora RoPE como codificacion posicional y un tokenizer SentencePiece con vocabulario de 102.400 entradas.

El entrenamiento parte de un checkpoint preentrenado con supervision debil (Sentence-Llama-Bi-EN-0.5B-PT) y aplica aprendizaje contrastivo supervisado sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data: AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion cuantitativa del dataset, ni si se aplicaron fases de RLHF o DPO. El trabajo se enmarca en el proyecto MIREI, que compara sistematicamente arquitecturas encoder y decoder para embeddings de frases bajo condiciones controladas.

## Capacidades

- Generacion de embeddings de frases y parrafos en ingles con 1.280 dimensiones y normalizacion opcional.
- Recuperacion de informacion (retrieval) densa mediante similitud coseno.
- Similitud semantica entre textos (sentence similarity).
- Clustering y agrupamiento de documentos por representacion vectorial.
- Reranking de candidatos en pipelines de busqueda.
- Clasificacion de texto basada en embeddings (text classification).
- Procesamiento de secuencias largas de hasta 8.192 tokens, adecuado para documentos extensos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas (feature-extraction), no generativo.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar articulos o manuales de hasta 8.192 tokens y recuperar fragmentos relevantes por similitud coseno en un motor vectorial.
- Sistemas de preguntas y respuestas sobre corpus (RAG): generar embeddings de chunks de conocimiento y de la consulta del usuario para recuperar el contexto mas pertinente antes de pasarlo a un LLM generativo.
- Deduplicacion de contenido: detectar articulos, tickets o registros duplicados o casi duplicados comparando embeddings normalizados con un umbral de coseno.
- Clustering de feedback de usuarios: agrupar reseñas o tickets de soporte en temas recurrentes mediante clustering sobre los vectores de 1.280 dimensiones.
- Reranking en pipelines de busqueda hibrida: reordenar los candidatos devueltos por un buscador lexico (BM25) usando la similitud semantica del modelo.
- Moderacion y clasificacion tematica: entrenar un clasificador ligero sobre los embeddings para etiquetar contenido por categoria, con bajo coste de inferencia al ser un modelo de 0,5B.
- Analisis de similitud entre pares de frases: evaluar la cercania semantica entre consultas y respuestas en evaluacion de sistemas conversacionales.

## Benchmarks y rendimiento

Resultados publicados por el autor en el subconjunto ingles de 37 tareas de MTEB (eng, v2), comparados con otros modelos de la serie MIREI:

| Modelo | Arquitectura | Parametros | MTEB-Avg | Retrieval | STS | Classification | Reranking | Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-Llama-Bi-EN-0.5B (este) | Llama | 661M | 52,12 | 37,31 | 74,10 | 66,28 | 42,29 | 40,63 |
| Sentence-ModernBERT-EN-0.5B | ModernBERT | 677M | 53,66 | 40,32 | 76,04 | 67,31 | 42,93 | 41,69 |
| Sentence-Sarashina-Bi-EN-0.5B | Llama | 661M | 56,54 | 42,62 | 78,91 | 72,45 | 45,39 | 43,35 |
| Sentence-Mistral-Bi-EN-0.5B | Mistral | 518M | 52,70 | 38,44 | 75,04 | 66,60 | 42,53 | 40,87 |
| Sentence-Qwen2.5-Bi-EN-0.5B | Qwen2.5 | 494M | 57,19 | 44,18 | 79,48 | 71,92 | 45,23 | 45,15 |
| Sentence-InstructLM-Bi-EN-0.5B | Mistral | 518M | 57,73 | 46,11 | 80,01 | 73,19 | 45,71 | 43,62 |

Las puntuaciones se miden sobre el subconjunto ingles de 37 tareas de MTEB (eng, v2), que cubre las cinco familias de tareas de JMTEB; cada puntuacion de familia promedia todos los datasets, splits y subconjuntos, y MTEB-Avg es la media macro sobre las cinco familias.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los pesos (661M parametros) ocupan aproximadamente 1,3 GB; con overhead de activaciones y cache, alrededor de 2-3 GB para lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 3060), asi como en GPUs de datacenter (A100, H100) para mayor throughput.
- El modelo recomienda flash-attn >= 2.7.3 y accelerate >= 1.6.0 para inferencia eficiente.
- Opciones de despliegue: sentence-transformers, transformers, Text Embeddings Inference (TEI, etiqueta text-embeddings-inference) y endpoints compatibles. No se declara soporte explicito de llama.cpp, Ollama o GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentence-Llama-Bi-EN-0.5B | 661M | 8.192 | 52,12 | MIT | Hugging Face |
| Sentence-ModernBERT-EN-0.5B | 677M | no disponible | 53,66 | no disponible | Hugging Face |
| Sentence-Qwen2.5-Bi-EN-0.5B | 494M | no disponible | 57,19 | no disponible | Hugging Face |
| Sentence-InstructLM-Bi-EN-0.5B | 518M | no disponible | 57,73 | no disponible | Hugging Face |

Dentro de la propia familia MIREI, este modelo es el de menor MTEB-Avg entre los comparados; Sentence-InstructLM-Bi-EN-0.5B y Sentence-Qwen2.5-Bi-EN-0.5B obtienen resultados superiores con menos parametros. Sentence-ModernBERT-EN-0.5B queda ligeramente por encima en la media global.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni validado para otros idiomas, por lo que su uso multilingue degradara la calidad de los embeddings.
- Rendimiento inferior al de otros modelos de la misma serie y tamano en MTEB (52,12 frente a 57,73 del mejor de la familia), lo que puede desaconsejarlo cuando se busque maxima calidad.
- Como modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas, tool calling o agentes.
- Riesgo de sesgos heredados de los datos de entrenamiento (AllNLI, MS MARCO, Quora, NQ, SQuAD, TriviaQA) y del preentrenamiento del modelo base; no se documenta ninguna evaluacion de sesgo.
- Riesgo de representaciones poco fiables en dominios muy alejados de los datos de entrenamiento (por ejemplo, jerga tecnica muy especializada o texto informal).
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets empleados.
- Requiere `trust_remote_code=True` en sentence-transformers, lo que implica ejecutar codigo remoto del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- El numero de descargas (61) y de likes (0) es bajo, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-0.5B
- Modelo base: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-0.5B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper (arXiv): https://arxiv.org/abs/2611.41554
- Modelo hermano Sentence-ModernBERT-EN-0.5B: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B
- Modelo hermano Sentence-Sarashina-Bi-EN-0.5B: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B
- Modelo hermano Sentence-Mistral-Bi-EN-0.5B: https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B
- Modelo hermano Sentence-Qwen2.5-Bi-EN-0.5B: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B
- Modelo hermano Sentence-InstructLM-Bi-EN-0.5B: https://huggingface.co/iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B
- Licencia MIT: https://opensource.org/license/mit/
