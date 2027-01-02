# BH-Language-AI/gama-text-jepa-36m

## Resumen

GAMA text-JEPA 36M es un codificador de texto compacto de 35,9 millones de parámetros desarrollado por BH-Language-AI, disenado para generar representaciones densas de 384 dimensiones de preguntas y parrafos enciclopedicos en bosnio, croata y serbio (BHS). No es un modelo generativo, sino un encoder de extraccion de caracteristicas (feature-extraction) entrenado con el objetivo SimCSE de InfoNCE simetrico para recuperacion de documentos (retrieval) en pilas RAG (generacion aumentada por recuperacion).

El modelo resuelve un problema especifico: la recuperacion densa de respuestas sobre tarjetas de conocimiento BHS donde la coincidencia lexica (BM25) falla. Con 35,9M de parametros, una ventana de contexto de 160 tokens y un tokenizador BPE BHS de 65.536 tokens, logra un hit@1 de 0,9064 en entidades no vistas frente al 0,7374 de BM25, y cuando se combina en un esquema hibrido con RRF (reciprocal rank fusion, k=60, pesos 0,5/0,5) alcanza un hit@1 de 0,9612 en el split de entidades reservadas.

Su relevancia actual reside en su ligereza: el checkpoint ocupa 137 MB, se ejecuta en una T4 con latencias de 29 ms (p50) en la ruta hibrida sobre 97.523 documentos y esta publicado bajo licencia Apache 2.0, lo que facilita su integracion en arquitecturas de contexto para asistentes de conocimiento en lenguas eslavas del sur.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (6 capas, pre-norm, GELU, FFN 1536, 6 cabezas, dropout 0.1), embedding de tokens 65536x384, embedding posicional aprendido (max_len 160), LayerNorm + mean pooling + L2 normalize |
| Parametros totales | 35.874.816 (25,2M de embedding + 10,6M en las 6 capas) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 160 tokens maximos (preguntas truncadas a 48 tokens, parrafos a 144 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio) |
| Licencia | Apache 2.0 |
| Formato de pesos | ckpt.pt (PyTorch, 137 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 6 capas TransformerEncoderLayer con normalizacion previa (pre-norm), funcion de activacion GELU, capa feed-forward de 1.536 dimensiones y 6 cabezas de atencion. Emplea un tokenizador BPE de 65.536 tokens (bs-65k, el mismo que GAMA base 2.4B), embedding posicional aprendido con longitud maxima 160, mean pooling sobre los tokens no de relleno y normalizacion L2 de la salida. El vector resultante tiene 384 dimensiones. El checkpoint publicado corresponde al mejor checkpoint de `run_simcse`, seleccionado por MRR en el conjunto de validacion cerrado durante entrenamiento.

El entrenamiento emplea el objetivo SimCSE con InfoNCE simetrico (temperatura 0,05, batch de 256 con 255 negativos en lote), AdamW con tasa de aprendizaje 4e-4, warmup del 5%, decaimiento coseno hasta el 5%, precision bf16, 4 epocas (~4.712 pasos), ejecutado en una AMD MI250X de LUMI durante 2-3 horas. Los datos son 301.536 pares: 191.717 pares (pregunta -> parrafo) y 109.819 pares (pregunta <-> pregunta) extraidos de un corpus de 97.453 tarjetas de conocimiento BHS (Wikipedia bosnia, CC BY-SA 4.0, y Wikidata). Existe ademas un modo de entrenamiento JEPA (encoder online, target EMA, predictor y regularizador de varianza), aunque el checkpoint publicado es el de SimCSE. El entrenamiento fue verificado para que ningun ejemplo de los splits FACT-70, entidades reservadas o plantilla cruzada aparezca en los datos de entrenamiento.

## Capacidades

- Generacion de embeddings densos de 384 dimensiones para preguntas y parrafos enciclopedicos en bosnio, croata y serbio.
- Recuperacion de documentos (retrieval) por similitud coseno sobre indices de hasta ~97.500 tarjetas de conocimiento.
- Integracion en pilas hibridas de recuperacion: BM25 como componente lexico mas este encoder como componente denso, fusionados con RRF (k=60, pesos 0,5/0,5).
- Buena generalizacion a entidades no vistas (+16,9 pp de hit@1 sobre BM25) y a plantillas de query no vistas (+12,0 pp), casos donde la coincidencia lexical es debil.
- Soporte para RAG y construccion de contexto de 1.024 tokens combinando recuperacion hibrida con FAQ, gaceteros y cache verificado (GAMA Context Engine P1).
- Sin capacidad generativa: no produce texto.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso.
- Sin soporte de vision, audio ni otros modos.

## Casos de uso

- Preguntas y respuestas sobre Wikipedia BHS: indexar titulos y entradas (lead) de 97.453 tarjetas y recuperar la tarjeta relevante dada una pregunta formulada en bosnio, croata o serbio. El encoder denso mejora la recuperacion cuando la pregunta no comparte palabras exactas con el texto.
- Recuperacion hibrida BM25 + denso para RAG: fusionar BM25 (top-200) y este encoder (top-200) con RRF (k=60, 0,5/0,5) para obtener un hit@1 de 0,9612 en entidades reservadas y 0,9714 en FACT-70. Es el caso de uso para el que fue entrenado.
- Construccion de contexto para asistentes conversacionales: usar el encoder como componente de una pila GAMA Context Engine (FAQ/gacetero -> cache verificado -> RRF hibrido -> constructor de contexto de 1.024 tokens) antes de pasar la respuesta a un LLM generativo.
- Aplicaciones con presupuesto de maquina muy reducido: 137 MB de checkpoint y 35,9M de parametros permiten ejecutar la recuperacion en GPU T4 o incluso CPU, con latencias de p50 de 3,7 a 129,7 ms segun el split en la ruta hibrida.
- Busqueda documental en archivado de ONGs o medios regionales: embeddings de 384 dimensiones permiten almacenar indices vectoriales pequeños (97.523 vectores de 384 floats) y ejecutar busqueda semantica sobre corpus bosnio, croata y serbio sin GPU dedicada.
- Deduplicacion y agrupacion semantica de preguntas: los pares (pregunta <-> pregunta) del entrenamiento producen representaciones compactas para detectar preguntas redundantes en un corpus FAQ.
- Enrutamiento de FAQ: usar la similitud coseno sobre un indice de preguntas frecuentes para decidir si una nueva consulta puede responderse con una FAQ existente o debe pasar al recuperador denso.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre busqueda abierta con 97.523 documentos en una Kaggle T4, usando el checkpoint `ckpt.pt`:

| Split (abierto) | n | BM25 hit@1 | text-JEPA hit@1 | RRF hit@1 | RRF hit@5 | RRF MRR |
|---|---:|---:|---:|---:|---:|---:|
| Entidades reservadas (`heldout_open`) | 438 | 0,7374 | 0,9064 | 0,9612 | 0,9954 | 0,9774 |
| Plantilla no vista (`cross_open`) | 200 | 0,8200 | 0,9400 | 0,9550 | 1,0000 | 0,9733 |
| FACT-70 (`fact70_open`) | 70 | 0,9714 | 0,8571 | 0,9714 | 0,9857 | 0,9810 |

- El encoder denso gana a BM25 en entidades reservadas (+16,9 pp) y plantilla no vista (+12,0 pp).
- BM25 supera al denso en FACT-70 (+11,4 pp) porque esas preguntas contienen nombres de entidad exactos.
- RRF hibrido es el mejor o empatado en los tres splits.
- Latencia hibrida (BM25 + matmul denso sobre 97.523 documentos + RRF) en Kaggle T4: heldout p50 29,1 ms / p95 172,8 ms; cross p50 3,7 ms; fact70 p50 129,7 ms.
- Referencia de conjunto cerrado (solo 200 tarjetas o 70 pasajes): BM25 heldout 1,000, cross 0,990, fact70 1,000. Segun el autor, los numeros de conjunto abierto son los relevantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35,9M de parametros en FP32 (~144 MB) y en bf16 (~72 MB), la inferencia cabe con holgura en cualquier GPU con 2 GB o mas. Los 137 MB del checkpoint `ckpt.pt` son el peso en disco.
- GPU recomendadas: T4 (medida por el autor), envase en AMD MI250X para entrenamiento. No se publican requisitos para A100 o H100, pero el modelo cabe en ellas sin problema.
- Cabe en GPU de consumidor: si, en cualquier GPU con al menos 2 GB de VRAM (RTX 3050 en adelante, y probablemente tambien en iGPU modernas). No hay datos publicados de latencia en GPUs de consumidor concretas.
- Opciones de despliegue: script de inferencia Python con PyTorch (`build_encoder_from_ckpt`), tokenizador de Hugging Face tokenizers (`tokenizer.json`), y scripts `eval_retrieval.py` y `hybrid_results.json` del repositorio de dataset. No se mencionan exportaciones a vLLM, llama.cpp, Ollama o TGI; al ser un encoder de feature-extraction y no un modelo generativo, estas herramientas no son la ruta natural.
- Latencia y throughput estimados: latencia p50 de 29,1 ms y p95 de 172,8 ms en la ruta hibrida sobre 97.523 documentos en T4; p50 de 3,7 ms en el split cross y 129,7 ms en FACT-70. Throughput no publicado.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El autor solo compara frente a BM25 (linea base lexica) y frente al esquema hibrido RRF, no contre otros encoders densos multilingues como LaBSE o multilingual-e5. Como referencia de categoria, el modelo ocupa el nicho de encoders densos especificos de BHS de muy bajo coste (35,9M de parametros, 384 dimensiones), donde no hay tablas comparativas publicadas en la ficha.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo embeddings.
- No es un modelo de embeddings multilingue de proposito general. Fue entrenado especificamente sobre el corpus de tarjetas de conocimiento BHS y su uso fuera de bosnio, croata o serbio degradara la calidad.
- Longitud de contexto muy corta (160 tokens), con preguntas truncadas a 48 tokens y parrafos a 144. Documentos mas largos se truncan.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero en recuperacion el modelo puede devolver documentos semanticamente cercanos que no responden la pregunta; el autor recomienda la ruta hibrida con BM25 para mitigar.
- En FACT-70, con nombres de entidad exactos, el encoder denso rinde peor que BM25 (0,8571 frente a 0,9714 de hit@1); no debe usarse en solitario en consultas con alta coincidencia lexical.
- Sesgos: no se documentan sesgos explicitos; el corpus de entrenamiento esta sesgado hacia contenido de Wikipedia bosnia y Wikidata.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. Los datos subyacentes de Wikipedia estan bajo CC BY-SA 4.0, con obligaciones de atribucion compartir-igual que pueden afectar a usos derivados de los datos (no del modelo en si).
- El modo de entrenamiento JEPA esta en el repositorio pero el checkpoint publicado es el de SimCSE; no debe asumirse el comportamiento de JEPA en el checkpoint.
- Aviso de recalculo: los datos de evaluacion se midieron en una Kaggle T4 con scripts concretos; no hay estudio independiente publicado.
- Para produccion, el autor aconseja colocar RRF detras de pistas de FAQ/gacetero y cache, y usar el constructor de contexto de 1.024 tokens del GAMA Context Engine.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/gama-text-jepa-36m
- Dataset y kit de evaluacion: https://huggingface.co/datasets/BH-Language-AI/gama-text-jepa-retrieval-eval
- Repositorio con scripts (`model.py`, `eval_retrieval.py`, `hybrid_results.json`): en el dataset anterior y en la model card del modelo.
- Paper, blog o demo: no disponible.
