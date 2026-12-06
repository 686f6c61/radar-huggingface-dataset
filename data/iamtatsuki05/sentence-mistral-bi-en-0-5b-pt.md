# iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B-PT

## Resumen

Sentence-Mistral-Bi-EN-0.5B-PT es un modelo de embeddings de frases en ingles construido sobre una arquitectura Mistral de 518 millones de parametros (469 millones sin contar la capa de embeddings). Lo desarrolla iamtatsuki05 dentro de la familia MIREI, un proyecto que compara sistematicamente arquitecturas encoder y decoder para la generacion de representaciones vectoriales de frases. El modelo transforma texto en vectores densos de 1.536 dimensiones mediante mean pooling, pensados para tareas de similitud semantica, recuperacion de informacion y busqueda semantica.

El modelo parte de un checkpoint intermedio (Mistral-Bi-EN-0.5B-PT-stage2) y se entrena con aprendizaje contrastivo debilmente supervisado sobre los subconjuntos debilmente supervisados del dataset sentence-transformers/embedding-training-data, que suman aproximadamente 16,1 millones de pares de entrenamiento. Emplea el tokenizer de Mistral con un vocabulario de 32.000 tokens y codificacion posicional RoPE, con una longitud maxima de secuencia de 8.192 tokens.

Su relevancia radica en que demuestra que un modelo decoder de tipo Mistral, adaptado mediante tecnicas de llm2vec y entrenamiento contrastivo, puede producir embeddings competitivos con solo 0,5B de parametros y bajo licencia MIT, lo que facilita su uso comercial y su despliegue en infraestructura modesta. Forma parte de una serie de siete variantes con recetas identicas sobre arquitecturas distintas (ModernBERT, Llama, Qwen2.5, Sarashina, InstructLM), lo que permite comparar el comportamiento de cada familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (decoder transformer) adaptada a embeddings de frases |
| Parametros totales | 518.702.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF no publicada) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.536 (mean pooling) |
| Metrica de similitud | Coseno |
| Tokenizer | Mistral, vocabulario de 32.000 tokens |
| Codificacion posicional | RoPE |
| Parametros sin embeddings | 469M |
| Tamano del repositorio | 2,1 GB |
| Libreria | sentence-transformers (>=4.1.0) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Mistral, un transformer decoder con atencion causal y RoPE. Para convertirlo en un encoder de frases se aplica la receta llm2vec, que adapta el decoder a producir representaciones bidireccionales utiles para similitud semantica, y posteriormente se entrena con objetivos contrastivos. La salida se obtiene mediante mean pooling sobre las representaciones de los tokens, generando un vector de 1.536 dimensiones que se normaliza para usar similitud coseno.

El entrenamiento contrastivo es debilmente supervisado y utiliza los subconjuntos debilmente supervisados de sentence-transformers/embedding-training-data, con alrededor de 16,1 millones de pares. No se detalla en la informacion disponible el numero exacto de tokens procesados ni la composicion pormenorizada del dataset, ni si se aplicaron fases de RLHF o DPO. La model card referencia dos trabajos academicos (NLP2026 y arXiv 2611.41554) que analizan por que los embeddings basados en decoders funcionan bien y comparan arquitecturas encoder frente a decoder bajo condiciones controladas.

La serie MIREI mantiene una receta identica sobre siete arquitecturas distintas, lo que constituye una innovacion metodologica: permite aislar el efecto de la arquitectura (ModernBERT, Llama, Mistral, Qwen2.5, Sarashina, InstructLM) manteniendo constantes los datos y el procedimiento de entrenamiento. El modelo soporta atencion con flash-attention 2 para acelerar la inferencia.

## Capacidades

- Generacion de embeddings de frases en ingles de 1.536 dimensiones para similitud semantica y recuperacion.
- Extraccion de caracteristicas (feature-extraction) y representaciones densas de texto.
- Busqueda semantica y recuperacion de documentos (retrieval) mediante similitud coseno.
- Calculo de similitud entre frases y agrupamiento semantico.
- Soporte de secuencias de hasta 8.192 tokens, adecuado para documentos y parrafos largos.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de manuales o documentacion de API y recuperar los mas relevantes para una consulta en lenguaje natural, aprovechando la ventana de 8.192 tokens para chunks amplios.
- Sistemas RAG (retrieval-augmented generation): generar embeddings de fragmentos de conocimiento y de la pregunta del usuario para alimentar un LLM generativo con el contexto adecuado, con un coste computacional bajo gracias a los 0,5B de parametros.
- Deduplicacion y agrupamiento de contenido: calcular similitud coseno entre articulos, tickets o resenas para detectar duplicados o agrupar temas afines.
- Clasificacion zero-shot por similitud: comparar la representacion de un texto con descripciones de categorias para asignar etiquetas sin entrenamiento adicional.
- Motor de recomendacion basado en contenido: representar items (noticias, productos, publicaciones) y calcular afinidad con el perfil del usuario codificado como embedding.
- Moderacion y filtrado semantico: comparar mensajes entrantes con patrones de referencia para detectar contenido similar a casos conocidos.
- Evaluacion de calidad de traducciones o resumenes: medir la similitud semantica entre el texto generado y una referencia mediante embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,1 GB para los pesos (518M parametros) mas overhead de activaciones; en la practica, entre 2 y 4 GB segun el tamano de lote y la longitud de secuencia.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 y superiores.
- GPUs de datacenter recomendadas para alto throughput: A100, H100, L4 o T4 para despliegues economicos.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (TEI), Hugging Face Inference Endpoints. No se ha publicado version GGUF para llama.cpp u Ollama.
- Requiere flash-attn >= 2.7.3 para la implementacion de atencion recomendada, aunque puede ejecutarse con atencion estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Dimension | Licencia |
|---|---|---|---|---|---|
| Sentence-Mistral-Bi-EN-0.5B-PT (este) | Mistral | 518M (469M sin emb.) | 8.192 | 1.536 | MIT |
| Sentence-ModernBERT-EN-0.5B-PT | ModernBERT | 677M (546M sin emb.) | no disponible | no disponible | MIT |
| Sentence-Llama-Bi-EN-0.5B-PT | Llama | 661M (530M sin emb.) | no disponible | no disponible | MIT |
| Sentence-Qwen2.5-Bi-EN-0.5B-PT | Qwen2.5 | 494M (357M sin emb.) | no disponible | no disponible | MIT |

Los cuatro modelos comparten la misma receta de entrenamiento debilmente supervisado sobre aproximadamente 16,1 millones de pares, lo que permite una comparacion controlada por arquitectura. No se dispone de resultados de benchmarks que permitan comparar el rendimiento empirico entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni evaluado.
- Al ser un modelo de embeddings y no generativo, no puede producir texto, razonar de forma multi-paso ni invocar herramientas.
- Riesgo de sesgos heredados de los datos de entrenamiento debilmente supervisados; no se documenta una evaluacion de sesgos.
- La supervision debil puede introducir ruido en las representaciones y afectar a la precision en dominios muy especializados.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas establecidas.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones de los datos de entrenamiento subyacentes.
- Requiere trust_remote_code=True y versiones especificas de sentence-transformers (>=4.1.0) y transformers (>=4.51.0), lo que puede complicar la integracion en entornos con dependencias fijas.
- No hay versiones cuantizadas publicadas (GGUF, ONNX), lo que limita el despliegue en CPU o en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B-PT
- Modelo base (stage2): https://huggingface.co/iamtatsuki05/Mistral-Bi-EN-0.5B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper arXiv: https://arxiv.org/abs/2611.41554
- README en japones: README_JA.md (en el repositorio del modelo)
- Modelos de la serie: Sentence-ModernBERT-EN-0.5B-PT, Sentence-Llama-Bi-EN-0.5B-PT, Sentence-Sarashina-Bi-EN-0.5B-PT, Sentence-Qwen2.5-Scratch-Bi-EN-0.5B-PT, Sentence-Qwen2.5-Bi-EN-0.5B-PT, Sentence-InstructLM-Bi-EN-0.5B-PT (todos bajo https://huggingface.co/iamtatsuki05/)
