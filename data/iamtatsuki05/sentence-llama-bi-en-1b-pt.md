# iamtatsuki05/Sentence-Llama-Bi-EN-1B-PT

## Resumen

Sentence-Llama-Bi-EN-1B-PT es un modelo de embeddings de frases en ingles construido sobre una arquitectura Llama de tipo decoder, desarrollado por iamtatsuki05 dentro de la familia MIREI. Convierte texto en vectores densos de 1.792 dimensiones mediante mean pooling, pensados para tareas de similitud semantica, recuperacion de informacion y busqueda semantica. El modelo parte de iamtatsuki05/Llama-Bi-EN-1B-PT-stage2 y se entrena con un regimen de aprendizaje contrastivo debilmente supervisado sobre subconjuntos de sentence-transformers/embedding-training-data.

La propuesta encaja en una linea de investigacion reciente que cuestiona la supremacia de los encoders clasicos para embeddings de frases: el paper asociado (arXiv 2611.41554) analiza que hace fuertes a los embeddings basados en decoders. El modelo tiene 1.224 millones de parametros totales (1.040 millones sin contar la capa de embeddings), una ventana maxima de 8.192 tokens y un tokenizador SentencePiece con vocabulario de 102.400 entradas.

Es relevante para quien necesite un encoder de 1B con contexto largo y licencia MIT permisiva, integrable en sentence-transformers y en Text Embeddings Inference. El modelo es monolingue en ingles y esta publicado con muy poca traccion (99 descargas, 0 likes), por lo que debe evaluarse con cautela antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder transformer) con mean pooling |
| Parametros totales | 1.224.038.144 (1.224 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 4,9 GB) |
| Dimension del embedding | 1.792 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Modelo base | iamtatsuki05/Llama-Bi-EN-1B-PT-stage2 |
| Libreria | sentence-transformers (>=4.1.0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de estilo Llama adaptado a la produccion de embeddings de frases. En lugar de usar la salida del ultimo token, aplica mean pooling sobre las representaciones del ultimo estado oculto para obtener un vector de 1.792 dimensiones, normalizado y comparable por similitud coseno. Usa RoPE para la codificacion posicional y un tokenizador SentencePiece con un vocabulario grande (102.400), lo que reduce la fragmentacion en texto ingles.

El entrenamiento parte del checkpoint stage2 del mismo autor y aplica aprendizaje contrastivo debilmente supervisado sobre subconjuntos debilmente supervisados de sentence-transformers/embedding-training-data. La serie MIREI emplea 25 subconjuntos de ese dataset, con aproximadamente 43 millones de pares en total. No se detalla en la informacion disponible el numero exacto de tokens vistos, la composicion final del dataset ni si hubo etapas de RLHF o DPO; el autor remite al paper arXiv 2611.41554 para el analisis metodologico. La innovacion principal es el propio planteamiento del trabajo: evaluar sistematicamente si un decoder transformer puede igualar o superar a encoders clasicos en embeddings de frases bajo condiciones controladas.

## Capacidades

- Generacion de embeddings de frases en ingles de 1.792 dimensiones con normalizacion opcional.
- Similitud semantica y ranking entre consultas y documentos mediante coseno.
- Recuperacion de informacion (retrieval) sobre pasajes largos gracias a la ventana de 8.192 tokens.
- Feature extraction y text embedding para pipelines de busqueda semantica.
- Integracion nativa con sentence-transformers y compatibilidad declarada con Text Embeddings Inference (endpoints compatible).
- Soporte de Flash Attention 2 (flash-attn >=2.7.3) para acelerar la inferencia.
- Capacidades multilingues: no disponibles; el modelo solo declara ingles.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles; es un modelo de embeddings, no un modelo generativo de instrucciones.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales y articulos en ingles con vectores de 1.792 dimensiones y recuperar los pasajes mas relevantes para una consulta, aprovechando la ventana de 8.192 tokens para indexar fragmentos largos sin truncar.
- RAG (generacion aumentada por recuperacion): usar el modelo como recuperador en un pipeline que alimente a un LLM generativo, con embeddings normalizados y similitud coseno para seleccionar los k pasajes mas relevantes.
- Deduplicacion y agrupamiento de contenido: calcular embeddings de articulos, tickets o registros y agrupar por similitud para eliminar duplicados o detectar temas recurrentes en corpus en ingles.
- Clasificacion semantica zero-shot: comparar embeddings de textos con embeddings de etiquetas descriptivas para asignar categorias sin entrenar un clasificador supervisado.
- Motor de recomendacion de contenido: representar items y preferencias del usuario como vectores y ordenar candidatos por similitud coseno en un sistema de recomendacion textual.
- Moderacion y deteccion de similitud entre casos: comparar nuevas incidencias con un historico de casos resueltos para sugerir resoluciones previas o detectar patrones repetidos.
- Evaluacion de calidad de respuestas: medir la similitud semantica entre respuestas generadas y referencias en ingles como metrica auxiliar en pipelines de evaluacion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB solo para pesos (1.224 M de parametros a 2 bytes), mas memoria para activaciones y el tokenizador; en la practica conviene reservar 4-6 GB para lotes pequenos con contexto corto.
- Contexto completo de 8.192 tokens: la memoria de activaciones crece con la longitud de secuencia; con Flash Attention 2 el consumo es mas contenido, pero se recomienda al menos 16-24 GB para lotes moderados a longitud maxima.
- GPU recomendadas: A100 (40/80 GB) o H100 para indexacion masiva y lotes grandes; RTX 4090 (24 GB) para desarrollo y cargas medias; RTX 3090 o 4080 (16-24 GB) para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 para secuencias cortas; en cuantizacion de 8 bits o 4 bits cabria en GPUs de 4-6 GB, aunque el autor no documenta cuantizaciones oficiales.
- Opciones de despliegue: sentence-transformers (libreria nativa), Text Embeddings Inference (compatible segun los tags), transformers con trust_remote_code, y accelerate para carga distribuida. No se documenta soporte explicito de llama.cpp, Ollama o vLLM para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentence-Llama-Bi-EN-1B-PT (este) | Llama decoder | 1.224 M | 8.192 | 1.792 | MIT | Hugging Face |
| Sentence-ModernBERT-EN-1B-PT | ModernBERT | 1.304 M | no disponible | no disponible | MIT (misma serie) | Hugging Face |
| Sentence-Sarashina-Bi-EN-1B-PT | Llama | 1.224 M | no disponible | no disponible | MIT (misma serie) | Hugging Face |

Los tres modelos pertenecen a la misma serie MIREI y comparten la receta de entrenamiento debilmente supervisado sobre 25 subconjuntos de embedding-training-data (unos 43 millones de pares). No se dispone de resultados de benchmarks comparativos entre ellos en la informacion proporcionada, por lo que la eleccion entre arquitecturas (ModernBERT frente a Llama) debe basarse en pruebas propias sobre el dominio objetivo.

## Limitaciones y advertencias

- Modelo monolingue: solo declara soporte de ingles; su uso con texto en castellano u otros idiomas producira embeddings de baja calidad.
- No es un modelo generativo: no responde instrucciones, no hace tool calling ni razonamiento multi-paso; solo produce embeddings.
- Traccion muy baja: 99 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su robustez en produccion.
- Riesgo de sesgos: al entrenarse sobre datos web debilmente supervisados, puede heredar sesgos de genero, raza o dominio presentes en el corpus; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud semantica puede producir falsos positivos en retrieval si los pasajes comparten vocabulario sin compartir significado.
- Longitud de contexto: aunque soporta 8.192 tokens, el rendimiento en secuencias muy largas no esta documentado; conviene validar con datos propios.
- Licencia MIT: permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye "tal cual".
- Dependencias especificas: requiere sentence-transformers >=4.1.0, transformers >=4.51.0, accelerate >=1.6.0, sentencepiece >=0.2.0 y flash-attn >=2.7.3, lo que puede complicar el despliegue en entornos con versiones fijas.
- Codigo remoto: la carga requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-1B-PT
- Modelo base (stage2): https://huggingface.co/iamtatsuki05/Llama-Bi-EN-1B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper (arXiv 2611.41554): https://arxiv.org/abs/2611.41554
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-1B-PT
- Modelo hermano Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-1B-PT
- README en japones: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-1B-PT/blob/main/README_JA.md
- Licencia MIT: https://opensource.org/license/mit/
