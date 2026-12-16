# Lux1997/Omni2Vec-3B

## Resumen

Omni2Vec-3B es un modelo de embeddings multimodales desarrollado por Lux1997 que proyecta texto, imagenes, video y audio en un unico espacio vectorial de 2.048 dimensiones. Se construye mediante fine-tuning del backbone Qwen2.5-Omni-3B Thinker y esta disenado para tareas de recuperacion (retrieval) y busqueda cross-modal: permite buscar paginas escaneadas con una pregunta en texto, localizar un audio a partir de su descripcion o recuperar clips de video segun lo que ocurre en pantalla.

El modelo resuelve el problema de la fragmentacion de indices vectoriales por modalidad, ofreciendo un unico encoder que codifica tanto consultas como candidatos en el mismo espacio, de modo que la relevancia se calcula con similitud coseno. Con 4.703.464.448 parametros totales, se distribuye bajo licencia Apache 2.0 en formato safetensors y se integra en el ecosistema transformers mediante `Qwen2_5OmniThinkerForConditionalGeneration`.

Su relevancia actual radica en que cubre una categoria poco poblada: embeddings nativos multimodales open source con soporte simultaneo de cuatro modalidades y evaluacion publicada en 190 tareas de MMEB-V3 (media de 52,56). Existe tambien una variante mayor, Omni2Vec-7B, con vectores de 3.584 dimensiones y una media de 54,69 en el mismo benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-Omni-3B Thinker (encoder de embeddings con pooling de estados ocultos finales) |
| Parametros totales | 4.703.464.448 |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 posiciones para entradas multimodales; 2.048 tokens para entradas solo de texto (truncado en el ejemplo de referencia) |
| Tipos de cuantizacion | no disponible (el ejemplo usa bfloat16 y float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,4 GB) |

## Arquitectura y entrenamiento

Omni2Vec-3B parte del backbone Qwen2.5-Omni-3B Thinker, un transformer multimodal que procesa texto, imagen, video y audio. El adaptador de fine-tuning esta fusionado en los pesos finales. El mecanismo de embedding es sencillo y determinista: se ejecuta el modelo con `output_hidden_states=True`, se toma el ultimo estado oculto, se aplica un pooling de media sobre las posiciones no de padding (usando la mascara de atencion) y se normaliza L2 el vector resultante, obteniendo un vector de forma `(batch_size, 2048)` cuya producto escalar equivale a similitud coseno.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion publicada se realiza sobre 190 tareas de MMEB-V3, un benchmark multimodal de embeddings, con una media de 52,56 para la variante 3B. El modelo usa atencion SDPA (`attn_implementation="sdpa"`) en el ejemplo de inferencia y requiere `use_cache=False` para la extraccion de embeddings.

## Capacidades

- Generacion de embeddings multimodales en un espacio comun de 2.048 dimensiones para texto, imagen, video y audio.
- Recuperacion cross-modal: busqueda de imagenes o paginas de documento mediante consultas en texto, y viceversa.
- Recuperacion de audio a partir de descripciones textuales, con carga de waveform mono a 16 kHz.
- Recuperacion de video basada en el contenido visual (con opcion `use_audio_in_video` desactivada en el ejemplo).
- Ranking de candidatos por similitud coseno mediante producto escalar de vectores normalizados.
- Procesamiento de lotes (batching) con padding a la derecha y pooling enmascarado.
- Soporte de plantilla de chat (`apply_chat_template`) para construir prompts de consulta y de documento.
- No es un modelo generativo en el uso documentado: la model card lo presenta como encoder para `feature-extraction`, no como generador de texto.

## Casos de uso

- Busqueda documental sobre paginas escaneadas: se codifican las paginas como imagenes con el prompt de documento y las preguntas como texto; el ranking por similitud coseno devuelve las paginas mas relevantes sin necesidad de OCR previo.
- Recuperacion de audio por descripcion: se indexa una coleccion de grabaciones (waveform mono a 16 kHz) y se consulta con una frase descriptiva para localizar el clip que coincide.
- Busqueda de clips de video por contenido visual: se codifican fotogramas o clips con `videos_kwargs` y se recuperan los segmentos donde ocurre una accion descrita en texto.
- Sistemas RAG multimodales: el modelo actua como encoder del indice vectorial y del lado de la consulta, permitiendo que una misma base vectorial sirva para preguntas en texto y candidatos en imagen, audio o video.
- Moderacion y deduplicacion de contenido multimedia: al proyectar todo al mismo espacio, se pueden detectar duplicados o contenido semanticamente cercano entre modalidades distintas.
- Recomendacion y clasificacion zero-shot: se calculan embeddings de un catalogo y de etiquetas o descripciones, y se asignan por vecino mas cercano sin entrenamiento adicional.
- Indexacion compacta a gran escala: los vectores de 2.048 dimensiones (frente a 3.584 del 7B) reducen el coste de almacenamiento y de busqueda aproximada en indices como FAISS o HNSW.

## Benchmarks y rendimiento

| Modelo | Backbone | Dimensiones | MMEB-V3 mean |
|---|---|---|---|
| Omni2Vec-3B | Qwen2.5-Omni-3B Thinker | 2.048 | 52,56 |
| Omni2Vec-7B | Qwen2.5-Omni-7B Thinker | 3.584 | 54,69 |

Las puntuaciones son medias sobre 190 tareas de MMEB-V3, publicadas en el repositorio de codigo del proyecto. No se han publicado resultados desglosados por tarea ni comparativas con otros modelos de embeddings multimodales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 9,4 GB en safetensors; en bfloat16 los pesos ocupan aproximadamente 9,4 GB, por lo que se necesita una GPU con al menos 12-16 GB de VRAM para cargar el modelo completo con margen para activaciones y lotes pequenos.
- En float32 el modelo ocuparia aproximadamente 18,8 GB, lo que exige GPUs de 24 GB o mas.
- GPU recomendadas: A100, H100 o L40S para produccion con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) son adecuadas para inferencia en bfloat16.
- Cabe en GPU de consumo de gama alta (RTX 4090/3090) en bfloat16; en GPUs de 16 GB (RTX 4080, A4000) puede requerir cuantizacion o procesamiento por lotes muy pequenos, aunque no se documentan recetas de cuantizacion.
- Opciones de despliegue: transformers 4.52.3 con `Qwen2_5OmniThinkerForConditionalGeneration` y `AutoProcessor`, atencion SDPA, `use_cache=False`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Dependencias del ejemplo: torch 2.9.1, torchvision 0.24.1, Pillow >= 10, librosa >= 0.10, soundfile >= 0.12, en Python 3.11.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | MMEB-V3 mean | Licencia |
|---|---|---|---|---|---|
| Omni2Vec-3B | 4,70 B | 2.048 | 4.096 (multimodal) | 52,56 | Apache 2.0 |
| Omni2Vec-7B | no disponible | 3.584 | no disponible | 54,69 | no disponible |
| Qwen2.5-Omni-3B (base) | ~3 B (Thinker) | no aplica (generativo) | no disponible | no disponible | no disponible |

La unica alternativa directamente comparable documentada es Omni2Vec-7B, de la misma familia, que sacrifica compacidad del indice (3.584 dimensiones frente a 2.048) a cambio de +2,13 puntos en la media de MMEB-V3. El backbone base Qwen2.5-Omni-3B no es un modelo de embeddings y no compite en la misma tarea. No se dispone de comparativas con otros encoders multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar el backbone Qwen2.5-Omni-3B es razonable esperar sesgos similares a los de ese modelo, pero no se documentan.
- Riesgo de alucinacion: el modelo no genera texto en el uso documentado, por lo que el riesgo se traslada a falsos positivos en el ranking por similitud coseno; no hay calibracion publicada de umbrales.
- Limite de contexto: las entradas multimodales deben caber en 4.096 posiciones; el ejemplo lanza una excepcion si se supera. Las entradas solo de texto se truncan a 2.048 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Omni-3B.
- Debe usarse el mismo checkpoint para consultas y candidatos; mezclar Omni2Vec-3B y Omni2Vec-7B produce vectores de dimensiones distintas e incompatibles.
- Un unico elemento multimedia por prompt, en el mismo orden que la lista de textos.
- El modelo esta orientado a `feature-extraction`; no debe esperarse generacion de texto ni respuestas conversacionales.
- Adopcion muy baja (78 descargas, 3 likes en el momento de la consulta) y fecha de creacion reciente, lo que implica poca validacion comunitaria en produccion.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lux1997/Omni2Vec-3B
- Variante 7B: https://huggingface.co/Lux1997/Omni2Vec-7B
- Pagina del proyecto: https://lux-1997.github.io/omni2vec/
- Paper (arXiv:2612.09747): https://arxiv.org/abs/2612.09747
- Codigo y puntuaciones MMEB-V3: https://github.com/EIT-NLP/Omni2Vec
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
