# AhmedSSabir/simcse-cosent-ja-bert-large

## Resumen

SimCSE + CoSENT (BERT-large) es un modelo de embeddings de frases en japones desarrollado por el usuario AhmedSSabir sobre el checkpoint tohoku-nlp/bert-large-japanese-v2. Su proposito es la similitud semantica textual (semantic textual similarity): transforma cada frase en un vector de 1024 dimensiones y la similitud coseno entre dos vectores actua como puntuacion de similitud. El problema que resuelve es disponer de embeddings japoneses de calidad con un coste de inferencia bajo, sin depender de modelos generativos de varios miles de millones de parametros.

El modelo se entrena en dos fases: SimCSE supervisado sobre tripletas JSNLI (premisa, implicacion, contradiccion) y, despues, ajuste con la funcion de perdida de ranking CoSENT sobre puntuaciones humanas de similitud de los conjuntos de entrenamiento JSTS y JSICK. Con 337 millones de parametros, logra 87,22 en JSTS y 89,81 en JSICK (test) bajo el protocolo de JMTEB, resultados que superan a alternativas japonesas especificas como cl-nagoya/ruri-v3-310m y que se acercan a embeddings de modelos de 8.000 millones de parametros como Qwen3-Embedding-8B en JSICK.

Su relevancia actual radica en que demuestra que un encoder BERT-large especializado y bien ajustado puede competir con modelos generativos mucho mayores en tareas de recuperacion y similitud en japones, con una huella de memoria y una latencia muy inferiores. El repositorio es de reciente creacion (diciembre de 2026) y tiene un uso muy limitado (25 descargas, 0 likes), por lo que debe considerarse un modelo de autor individual sin validacion externa amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-large (transformer encoder), ajustado con sentence-transformers |
| Parametros totales | 337.441.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base BERT-large japones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder BERT-large japones (tohoku-nlp/bert-large-japanese-v2), adaptado como modelo de frases mediante la libreria sentence-transformers. El modelo produce embeddings de 1024 dimensiones por frase. No emplea arquitecturas MoE, SSM ni hibridas: es un encoder denso clasico con atencion bidireccional, lo que limita el tipo de tareas a similitud, recuperacion y extraccion de caracteristicas, no a generacion.

El entrenamiento se estructura en dos etapas. La primera aplica SimCSE supervisado sobre tripletas JSNLI (premisa, implicacion, contradiccion). La segunda aplica la perdida de ranking CoSENT sobre puntuaciones humanas de similitud de los conjuntos de entrenamiento JSTS y JSICK. Como linea base no supervisada, el autor entreno SimCSE no supervisado sobre 1 millon de frases del dataset AhmedSSabir/Japanese-wiki-dump-sentence-dataset-v2. La seleccion del modelo final se hizo exclusivamente por la puntuacion de validacion de JSICK. El autor advierte que este repositorio se entreno con datos de JSNLI, JSTS y JSICK, y que los pares de test de MTEB coinciden con los pares reservados en el entrenamiento, lo que supone un riesgo de contaminacion de la evaluacion.

## Capacidades

- Generacion de embeddings de frases en japones con vectores de 1024 dimensiones.
- Calculo de similitud semantica entre frases mediante similitud coseno.
- Extraccion de caracteristicas (feature-extraction) para pipelines de NLP.
- Tareas de similitud textual semantica (STS) y recuperacion de informacion semantica.
- Soporte de tool calling / function calling: no disponible (modelo encoder, no instruct).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al japones segun los metadatos.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.

## Casos de uso

- Busqueda semantica en corpus japoneses: el modelo genera embeddings normalizados de 1024 dimensiones que se indexan en una base vectorial (por ejemplo FAISS o pgvector); la similitud coseno permite recuperar documentos semanticamente cercanos a una consulta en japones sin coincidencia lexical exacta.
- Deduplicacion de documentos y frases: comparar pares de frases de un corpus japones y aplicar un umbral de similitud coseno para eliminar duplicados o casi duplicados en procesos de limpieza de datos.
- Agrupacion tematica (clustering) de opiniones o noticias: los embeddings se emplean como entrada de algoritmos de clustering (k-means, HDBSCAN) para organizar grandes volumenes de texto japones por tematica.
- Deteccion de preguntas frecuentes y enrutamiento de soporte: comparar la consulta del usuario con una base de preguntas frecuentes japonesas y enrutar a la respuesta o al departamento mas similar.
- Sistemas de recomendacion basados en contenido: representar descripciones de articulos en japones y calcular vecinos mas cercanos para sugerir items similares.
- Evaluacion de sistemas de traduccion o parafraseo: medir la similitud semantica entre una referencia y una hipotesis en japones usando la puntuacion coseno como metrica auxiliar.
- Filtrado de pares de entrenamiento para otros modelos: puntuar pares de frases japonesas con el modelo antes de usarlos en tareas de ajuste supervisado o de alineacion.

## Benchmarks y rendimiento

Correlacion de Spearman multiplicada por 100, segun la model card.

| Modelo | JSICK validation | JSICK test | JSTS |
|---|---|---|---|
| SimCSE no supervisado (linea base del autor) | 79,79 | 79,89 | 81,43 |
| SimCSE supervisado (etapa 1 de este modelo) | 81,77 | 80,91 | 82,86 |
| **SimCSE + CoSENT (este modelo)** | **90,22** | **89,81** | **87,22** |

Comparativa publicada en JSTS:

| Modelo | JSTS |
|---|---|
| cl-nagoya/unsup-simcse-ja-large | 81,40 |
| cl-nagoya/sup-simcse-ja-large | 83,07 |
| cl-nagoya/ruri-v3-310m | 83,60 |
| openai/text-embedding-3-large | 83,76* |
| google/embeddinggemma-300m | 84,92 |
| Qwen/Qwen3-Embedding-4B | 85,76 |
| codefuse-ai/F2LLM-v2-14B | 85,77 |
| sbintuitions/sarashina-embedding-v2-1b | 85,88 |
| NGA-KR/ja-embed-sts | 86,06 |
| Qwen/Qwen3-Embedding-8B | 86,21 |
| **SimCSE + CoSENT (este modelo)** | **87,22** |

Comparativa publicada en JSICK (test):

| Modelo | JSICK test |
|---|---|
| cl-nagoya/ruri-v3-310m | 77,97 |
| sbintuitions/sarashina-embedding-v2-1b | 82,56 |
| cl-nagoya/ruri-large-v2 | 82,63 |
| google/embeddinggemma-300m | 84,40* |
| NGA-KR/ja-embed-sts | 85,11 |
| GritLM/GritLM-7B | 85,63* |
| microsoft/harrier-oss-v1-0.6b | 85,83 |
| naiss-se/global-saga | 86,41 |
| Qwen/Qwen3-Embedding-0.6B | 86,62* |
| microsoft/harrier-oss-v1-27b | 87,79 |
| Bytedance/Seed1.6-embedding-1215 (API) | 88,30* |
| Qwen/Qwen3-Embedding-4B | 88,83* |
| Qwen/Qwen3-Embedding-8B | 89,38* |
| Octen/Octen-Embedding-8B | 89,63 |
| **SimCSE + CoSENT (este modelo)** | **89,81** |

Los asteriscos indican que la puntuacion se obtuvo sobre una revision distinta de JSTS o JSICK dentro de MTEB. El autor indica que la evaluacion oficial con mteb 2.28.13 (tareas JSTS y JSICK, Spearman coseno) reproduce los mismos valores. Advertencia importante: los pares de test de MTEB coinciden con los pares reservados en el entrenamiento, y JSICK usa el split de JMTEB, no el split original, por lo que las puntuaciones de JSICK no son comparables con articulos que usan el split original.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,35 GB para pesos (337 millones de parametros) mas el consumo de activaciones y el batch; en la practica, entre 2 y 4 GB segun la longitud de las frases y el tamano de batch.
- VRAM estimada en fp16: aproximadamente 0,7 GB de pesos, con un total tipico de 1,5 a 3 GB en inferencia.
- Cuantizacion: no se han publicado datos especificos de cuantizacion para este repositorio; al ser un BERT-large estandar, es probable que admita cuantizacion dinamica a int8 desde sentence-transformers, pero no esta documentado.
- GPU recomendadas: el modelo cabe con holgura en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4070, RTX 4090), asi como en T4, L4, A100 y H100. En CPU es viable para lotes pequenos, aunque con mayor latencia.
- Opciones de despliegue: sentence-transformers es la libreria principal; admite exportacion a ONNX y a TensorRT para optimizacion; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (orientadas a modelos generativos).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JSTS | JSICK test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **SimCSE + CoSENT (este modelo)** | 337M | no disponible | 87,22 | 89,81 | no disponible | Hugging Face, 25 descargas |
| cl-nagoya/ruri-v3-310m | 310M | no disponible | 83,60 | 77,97 | no disponible | Hugging Face |
| sbintuitions/sarashina-embedding-v2-1b | 1B | no disponible | 85,88 | 82,56 | no disponible | Hugging Face |
| Qwen/Qwen3-Embedding-8B | 8B | no disponible | 86,21 | 89,38 | no disponible | Hugging Face |

Los datos de contexto y licencia de los modelos comparados no se han incluido en la informacion proporcionada. En terminos de rendimiento bruto en los benchmarks citados, este modelo supera a alternativas japonesas especificas de tamano similar (ruri-v3-310m, ruri-large-v2, sarashina-embedding-v2-1b) y se aproxima a modelos generativos multilingues mucho mayores (Qwen3-Embedding-8B), aunque con la salvedad de una posible contaminacion por el entrenamiento sobre JSTS y JSICK.

## Limitaciones y advertencias

- Riesgo de contaminacion de la evaluacion: el autor declara que el repositorio se entreno con JSNLI, JSTS y JSICK, y que los pares de test de MTEB coinciden con los pares reservados en el entrenamiento. Las puntuaciones publicadas pueden estar infladas respecto a un uso real en datos nuevos.
- JSICK con split de JMTEB: las puntuaciones de JSICK no son comparables con articulos que emplean el split original de JSICK.
- Monolingue: entrenado unicamente para japones; su uso en otros idiomas no esta soportado.
- Modelo encoder: no genera texto, no soporta tool calling, razonamiento multi-paso ni modo de pensamiento.
- Licencia no disponible: la ausencia de licencia explicita supone un riesgo legal para el uso comercial; es necesario contactar con el autor antes de desplegarlo en produccion.
- Sesgos: no se han publicado analisis de sesgos; el entrenamiento a partir de Wikipedia japonesa y conjuntos de inferencia linguistica puede heredar sesgos de esas fuentes.
- Repositorio de autor individual: 25 descargas y 0 likes; sin revision externa ni mantenimiento garantizado.
- Longitud de contexto maxima no documentada: las frases largas pueden truncarse segun la configuracion del tokenizador de BERT-large japones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedSSabir/simcse-cosent-ja-bert-large
- Modelo base: https://huggingface.co/tohoku-nlp/bert-large-japanese-v2
- Dataset JMTEB: https://huggingface.co/datasets/sbintuitions/JMTEB
- Dataset de frases de Wikipedia en japones: https://huggingface.co/datasets/AhmedSSabir/Japanese-wiki-dump-sentence-dataset-v2
- Articulo de Tsukagoshi et al. (2023) sobre SimCSE japones: https://arxiv.org/abs/2310.19349
- Repositorio de resultados MTEB: https://github.com/embeddings-benchmark/results
- cl-nagoya/unsup-simcse-ja-large: https://huggingface.co/cl-nagoya/unsup-simcse-ja-large
- cl-nagoya/sup-simcse-ja-large: https://huggingface.co/cl-nagoya/sup-simcse-ja-large
- cl-nagoya/ruri-v3-310m: https://huggingface.co/cl-nagoya/ruri-v3-310m
- cl-nagoya/ruri-large-v2: https://huggingface.co/cl-nagoya/ruri-large-v2
- sbintuitions/sarashina-embedding-v2-1b: https://huggingface.co/sbintuitions/sarashina-embedding-v2-1b
- google/embeddinggemma-300m: https://huggingface.co/google/embeddinggemma-300m
- Qwen/Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Qwen/Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B
