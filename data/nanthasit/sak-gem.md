# Nanthasit/Sak-Gem

## Resumen

Sak-Gem es un modelo de embeddings de frases (sentence transformer) publicado por el usuario Nanthasit en Hugging Face, obtenido mediante fine-tuning de google/embeddinggemma-300m. Su funcion es transformar frases y parrafos en vectores densos de 768 dimensiones para tareas de similitud semantica, busqueda semantica, mineria de parafrases, clasificacion y clustering. La longitud maxima de secuencia es de 2048 tokens y la similitud recomendada es la del coseno.

El modelo tiene 302.863.104 parametros en pesos completos y un repositorio de 1,3 GB en formato safetensors, orientado a la libreria sentence-transformers y a Text Embeddings Inference (endpoints compatibles). La model card lo describe explicitamente como un checkpoint experimental de verificacion funcional generado con solo 3 muestras de entrenamiento, no como un modelo destinado a produccion.

Su relevancia es limitada: sirve como prueba de concepto de compatibilidad de pipeline con la familia EmbeddingGemma, pero el propio autor remite a Nanthasit/sakthai-embedding-multilingual para tareas de embeddings en tailandes e ingles en produccion. La licencia declarada es Gemma, y la model card corrige explicitamente una version anterior que indicaba Apache 2.0 por error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SentenceTransformer sobre Gemma3TextModel (feature-extraction) + Pooling (mean, include_prompt) + dos capas Dense (768→3072→768, sin bias, identidad) + Normalize |
| Parametros totales | 302.863.104 |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en); prueba de humo cross-lingual TH↔EN reportada por el autor |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Dimension de salida | 768 dimensiones |
| Funcion de similitud | Similitud del coseno |
| Modalidad | Texto |
| Libreria | sentence-transformers |
| Modelo base | google/embeddinggemma-300m (revision 57c266a740f537b4dc058e1b0cda161fd15afa75) |
| Tamano del repositorio | 1,3 GB |
| Descargas | 383 |
| Likes | 0 |
| Fecha de creacion | 2026-08-12 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo sigue el esquema estandar de un SentenceTransformer: un encoder Gemma3TextModel que devuelve last_hidden_state en tarea de feature-extraction, un pooling por media con include_prompt activado, dos capas densas sin sesgo con funcion de activacion identidad (768→3072 y 3072→768) y una capa final de normalizacion. El resultado es un vector unitario de 768 dimensiones por texto de entrada, apto para busqueda por similitud del coseno.

El entrenamiento se realizo con la libreria sentence-transformers (tag generated_from_trainer) y la funcion de perdida MultipleNegativesRankingLoss, asociada a los papers arXiv:1908.10084 y arXiv:1807.03748 que aparecen en las etiquetas del repositorio. El dato clave es que el dataset de entrenamiento tiene dataset_size: 3, es decir, tres muestras. La model card califica este checkpoint como "Experimental Sanity Check Checkpoint" producido en una ejecucion de verificacion funcional de 3 muestras para validar la compatibilidad del pipeline de embeddings. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni fases de RLHF o DPO.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones para frases y parrafos, con funcion de similitud del coseno.
- Similitud semantica entre textos (semantic textual similarity).
- Busqueda semantica y recuperacion por vectores.
- Mineria de parafrases.
- Clasificacion de texto mediante representaciones vectoriales.
- Clustering de documentos o frases.
- Extraccion de caracteristicas (feature-extraction) con hasta 2048 tokens de entrada.
- Prueba de humo cross-lingual tailandes-ingles reportada en la model card (no verificada formalmente).
- No es un modelo generativo: no soporta tool calling, agentes, modo de razonamiento ni entrada multimodal.

## Casos de uso

- Verificacion de compatibilidad de pipeline: el proposito declarado del checkpoint es validar que un pipeline de sentence-transformers o de Text Embeddings Inference procesa correctamente pesos derivados de EmbeddingGemma-300m antes de pasar a un modelo afinado en serio.
- Prototipado de busqueda semantica: para montar una prueba inicial de un indice vectorial con codigo sentence-transformers y medir latencias y dimensiones de salida, dado que produce vectores normalizados de 768 dimensiones sin pasos adicionales.
- Banco de pruebas de integracion en CI: al ser un checkpoint pequeno con endpoints compatibles, puede usarse como fixture que comprueba que la libreria, la tokenizacion y la capa de pooling funcionan en el entorno de despliegue.
- Prueba de humo de similitud bilingue tailandes-ingles: la model card reporta una similitud cross-lingual de 0,6885, por lo que puede servir para validar un pipeline que espera textos en ambos idiomas antes de conectar el modelo multilingue recomendado.
- Evaluacion de tecnicas de cuantizacion o servidores de embeddings: como el modelo base tiene 300M de parametros, permite medir el efecto de distintas configuraciones de Text Embeddings Inference sin coste elevado.
- Demostracion docente de sentence-transformers: la arquitectura completa (transformer, pooling, dos capas densas, normalizacion) es un ejemplo claro de como se construye un modelo de embeddings, aunque sin calidad garantizada.

## Benchmarks y rendimiento

Los resultados que siguen son datos declarados por el autor en el model-index, no verificados y no procedentes de una ejecucion formal de MTEB (autocheck en vivo del 2026-12-23, fichero `.eval_results/sakgem-selfcheck-20261223T010544Z.yaml`).

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| sentence-similarity | Sak-Gem live inference self-check 2026-12-23 | Similitud del coseno, par cercano semanticamente (EN) | 0,8641 | No |
| sentence-similarity | Sak-Gem unrelated-pair control 2026-12-23 | Similitud del coseno, par deliberadamente no relacionado (EN) | 0,1825 | No |
| sentence-similarity | Sak-Gem cross-lingual smoke 2026-12-23 | Similitud cross-lingual TH↔EN | 0,6885 | No |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ninguna ejecucion del MTEB en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1,2 GB para los 302,9M de parametros, mas la memoria de activaciones y de la biblioteca.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB de pesos mas activaciones y overhead de la biblioteca; el tamano del repositorio es de 1,3 GB con pesos safetensors.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, RTX A4000, etc. Tambien es viable en CPU para lotes pequenos.
- GPUs de centros de datos (A100, H100, L40S) son sobredimensionadas para este modelo; su utilidad seria solo para evaluar a gran escala o市场中 throughput reservado.
- Opciones de despliegue: sentence-transformers (llamada directa en Python), Text Embeddings Inference (el modelo incluye el tag text-embeddings-inference y endpoints_compatible) y Hugging Face Inference Endpoints. No se declara soporte de GGUF ni de llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles. Con una ventana de 2048 tokens y 768 dimensiones de salida, el coste por lote pequeno en GPU de consumo es bajo, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Nanthasit/Sak-Gem | 302,9M | 2048 tokens | 768 | Gemma | Autocheck sin verificar (coseno par cercano EN 0,8641; control 0,1825; TH↔EN 0,6885) |
| google/embeddinggemma-300m | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Gemma | No disponible en esta ficha |
| Nanthasit/sakthai-embedding-multilingual | No disponible | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha; recomendado por el autor para produccion TH/EN |

Los tags del repositorio mencionan modelos comparables de la misma familia (Nanthasit/sakthai-context-3b-merged-v8.1, 1.5B y 0.5B), pero pertenecen a la categoria de modelos generativos con tool calling (BFCL v3 AST de 86,5 %, 65,6 % y 47,6 % respectivamente) y no son alternativas equivalentes para la tarea de embeddings.

## Limitaciones y advertencias

- Entrenado con dataset_size: 3. La propia model card lo describe como checkpoint experimental de verificacion de sanity check, no apto para servidores de produccion.
- Los tres valores de benchmarks son autochecks sin verificar (verified: false) y no corresponden a una ejecucion formal del MTEB; no permiten inferir calidad general.
- Idioma declarado: solo ingles. La prueba cross-lingual TH↔EN es una prueba de humo del autor, sin validacion externa.
- Riesgo de alucinacion no aplica como modelo generativo, pero si existe riesgo de similitudes espurias en un espacio vectorial practicamente no entrenado, lo que puede degradar la recuperacion en sistemas de busqueda.
- La licencia es Gemma Terms of Use, no Apache 2.0; la model card corrige expresamente esa afirmacion erronea de versiones anteriores. Es imperativo revisar los terminos de Google para uso comercial y redistribucion.
- No hay cuantizaciones publicadas (GGUF, ONNX, etc.), por lo que las opciones de despliegue se reducen a safetensors y a los servidores compatibles con sentence-transformers y TEI.
- Para tareas reales de embeddings en tailandes e ingles, el autor recomienda Nanthasit/sakthai-embedding-multilingual en lugar de este checkpoint.
- No se documentan datos de entrenamiento, composicion del dataset ni sesgos conocidos; su ausencia impide evaluar garantias de robustez o equidad.

## Enlaces

- [Nanthasit/Sak-Gem en Hugging Face](https://huggingface.co/Nanthasit/Sak-Gem)
- [Modelo base google/embeddinggemma-300m](https://huggingface.co/google/embeddinggemma-300m)
- [Nanthasit/sakthai-embedding-multilingual (recomendado para produccion)](https://huggingface.co/Nanthasit/sakthai-embedding-multilingual)
- [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
- [Documentacion de Sentence Transformers](https://sbert.net)
- [Repositorio de Sentence Transformers en GitHub](https://github.com/huggingface/sentence-transformers)
- [Sentence Transformers en Hugging Face](https://huggingface.co/models?library=sentence-transformers)
- [Paper Sentence-BERT (arXiv:1908.10084)](https://arxiv.org/abs/1908.10084)
- [Paper Contrastive representations (arXiv:1807.03748)](https://arxiv.org/abs/1807.03748)
- [SakThai leaderboard (Space de Hugging Face)](https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard)
- [Nanthasit/sakthai-context-3b-merged-v8.1](https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1)
- [Nanthasit/sakthai-context-1.5b-tools-sft-v7](https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7)
- [Nanthasit/sakthai-context-0.5b-merged-v8](https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8)
