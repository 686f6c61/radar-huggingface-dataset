# Apostate-Research/paper-128

## Resumen

Paper-128 es un modelo experimental de recuperacion de informacion desarrollado por Apostate-Research. Se trata de un adaptador de proyeccion supervisado que toma las representaciones de 768 dimensiones generadas por google/embeddinggemma-2 y las comprime a vectores de 128 dimensiones, reduciendo el espacio de almacenamiento de cada embedding en un factor de seis (de 3.072 a 512 bytes en float32).

El modelo resuelve un problema concreto de ingenieria: reducir el coste de almacenamiento y el consumo de memoria de indices vectoriales sin perder demasiada precision de recuperacion. Para ello, combina centrado especifico de consultas y documentos con una matriz de proyeccion compartida de 128 x 768, entrenada con perdida contrastiva simetrica sobre pares de consultas y titulos de articulos publicados en Hugging Face Daily Papers.

Es relevante ahora porque demuestra una metodologia reproducible y ligera para adaptar modelos de embedding de gran dimension a entornos locales sin GPU. No obstante, se trata de un piloto con evidencia limitada: los resultados provienen de un unico dominio tematico, con consultas generadas automaticamente y sin validacion en busquedas humanas ni en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal sobre embeddings de google/embeddinggemma-2 (768 a 128 dimensiones) |
| Parametros totales | no disponible (el artefacto pesa 399.592 bytes, correspondientes a la matriz de proyeccion y dos medias) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el CLI rechaza entradas de mas de 512 tokens, incluido el prefijo |
| Tipos de cuantizacion | no disponible (el modelo trabaja en float32 por defecto) |
| Idiomas soportados | no disponibilidad declarada por el autor; hereda las capacidades del modelo base |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tensor de salida denominado `vectors`) |

## Arquitectura y entrenamiento

El modelo no es una red neuronal completa, sino un adaptador que opera sobre las representaciones congeladas de EmbeddingGemma 2. El proceso de inferencia consta de cuatro pasos: aplicar los prefijos de busqueda y documento del modelo base, hacer mean pooling sobre todas las posiciones no de padding, normalizar el vector resultante y, finalmente, restarle la media correspondiente (de consulta o de titulo) antes de multiplicar por la matriz de proyeccion compartida de 128 x 768. Tras la proyeccion se vuelve a normalizar, de modo que cada fila del tensor de salida es un vector unitario y la similitud entre consulta y documento se calcula mediante producto escalar.

El entrenamiento se realizo sobre pares extraidos de Hugging Face Daily Papers (una respuesta publica por fecha), con 992 titulos unicos y 572 consultas; 420 titulos se mantuvieron como distractores. La matriz se inicializo seleccionando las primeras 128 coordenadas y se ajusto con entropia cruzada contrastiva simetrica, temperatura 0,045 y AdamW a tasa 0,002 con weight decay 0,01, usando todos los demas ejemplos emparejados del lote como negativos. Se probaron 1, 4, 12 y 32 pasos de entrenamiento, seleccionando el mejor por reciprocal rank en un conjunto de 72 consultas del 18 al 22 de diciembre; gano un unico paso. El ajuste final se rehizo desde cero con 444 pares anteriores, sin que las 128 consultas de test entraran en el ajuste ni en la seleccion de pasos.

## Capacidades

- Generacion de embeddings de texto de 128 dimensiones a partir de la representacion interna de EmbeddingGemma 2.
- Busqueda semantica sobre un indice de 992 titulos de articulos cientificos recientes.
- Indexacion de notas personales breves (un pasaje por linea en UTF-8) para busqueda local.
- Codificacion de consultas en modo separado (`--query`), aplicando la media de consulta correspondiente.
- Distincion entre roles de consulta y documento mediante prefijos y medias independientes.
- Ejecucion en CPU sin GPU ni endpoint de servicio.
- Comparticion de indice con validacion: el CLI rechaza abrir un indice cuyo texto fuente, modelo o rol no coincida.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Busqueda semantica local sobre notas personales: el modelo permite indexar notas breves (hasta 512 tokens) en un archivo safetensors y recuperar las lineas mas relevantes para una consulta en CPU, con vectores de 512 bytes cada uno.
- Recuperacion de literatura cientifica en dispositivos con poca memoria: la reduccion de 768 a 128 dimensiones permite mantener indices de miles de titulos en memoria muy limitada, util en portatiles o entornos de investigacion sin GPU.
- Filtrado previo a un reranker: los indices compactos pueden actuar como primera etapa de recuperacion de bajo coste antes de aplicar un modelo de reranking mas pesado sobre los candidatos.
- Recuperacion hibrida con BM25 o sparse: el autor reporta que la combinacion de Paper-128 con el codificador sparse de OpenSearch mejora el recall (first 10 pasa de 90 a 96), lo que hace viable un pipeline hibrido en sistemas de busqueda documental.
- Prototipado de sistemas RAG economicos: al requerir solo CPU y almacenar vectores de 512 bytes, es adecuado para pruebas de concepto de recuperacion aumentada en entornos con presupuesto de memoria restringido.
- Reproduccion e investigacion metodologica: el repositorio incluye scripts de verificacion y ajuste (`verify.py`, `fit.py`, `score.py`) que permiten reproducir todos los rankings desde caracteristicas en cache, util para estudiar tecnicas de compresion de embeddings.

## Benchmarks y rendimiento

Evaluacion sobre 128 consultas de test (23 al 30 de diciembre de 2026) frente a 992 titulos, con tres frases clave por consulta:

| Metodo | First | First 5 | First 10 | MRR |
|---|---:|---:|---:|---:|
| EmbeddingGemma 2, 768 dimensiones completas | 62 | 88 | 94 | 0,575 |
| Primeras 128 dimensiones, normalizado | 54 | 75 | 81 | 0,496 |
| Primeras 128 dimensiones centradas | 59 | 77 | 88 | 0,529 |
| Paper-128 | 58 | 78 | 90 | 0,531 |
| OpenSearch sparse | 54 | 83 | 87 | 0,519 |
| Paper-128 + sparse | 60 | 84 | 96 | 0,559 |

La proyeccion gana seis aciertos en primera posicion y pierde dos frente al prefijo de 128 dimensiones sin entrenar. El centrado por si solo obtiene un acierto mas en primera posicion que Paper-128, y el modelo base completo coloca cuatro articulos mas en primera posicion. El propio autor advierte de que las diferencias son pequenas y de que no hay evidencia de mejora general en busquedas humanas, otros dominios ni otros idiomas.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse localmente sin GPU; el autor indica explicitamente que no requiere GPU ni endpoint de servicio.
- Almacenamiento de vectores: 512 bytes por vector en float32 (128 dimensiones), un sexto de los 3.072 bytes del modelo base.
- Peso del artefacto: 399.592 bytes para la matriz de proyeccion y las dos medias.
- Modelo base: para codificar texto nuevo sigue siendo necesario descargar google/embeddinggemma-2 (checkpoint fijado en revision f9972ac22e696a105c482202646979e33e4b5a1e), cuyos requisitos de VRAM no se detallan en la informacion disponible.
- Opciones de despliegue: scripts Python locales del repositorio (paper.py, verify.py, fit.py, score.py); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de tiempo ni de rendimiento por segundo.

## Comparativa con modelos similares

| Modelo | Dimension | First | First 5 | First 10 | MRR | Licencia |
|---|---:|---:|---:|---:|---:|---|
| EmbeddingGemma 2 (completo, 768) | 768 | 62 | 88 | 94 | 0,575 | no disponible |
| OpenSearch sparse | sparse | 54 | 83 | 87 | 0,519 | no disponible |
| Paper-128 | 128 | 58 | 78 | 90 | 0,531 | AGPL-3.0 |

La comparativa se limita al modelo base y al codificador sparse usado por el autor en la misma evaluacion. No se dispone de datos de otros modelos de embeddings comprimidos de 128 dimensiones en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y dominio: la evaluacion se realizo exclusivamente sobre titulos de Hugging Face Daily Papers (992 titulos, un unico dominio tematico) y con consultas generadas automaticamente por maquina, no por humanos.
- Idiomas: no se declara ni se evalua el rendimiento multilingue; no hay evidencia de que la compresion conserve calidad fuera del ingles.
- Alucinacion: como modelo de embeddings no genera texto, pero la recuperacion puede devolver articulos irrelevantes; el autor no ofrece garantias de precision en dominios distintos al evaluado.
- Restricciones de licencia: AGPL-3.0 implica obligaciones de publicacion de codigo derivado para uso en red; debe revisarse antes de integrar en productos comerciales cerrados. La licencia del modelo base google/embeddinggemma-2 no se detalla en la informacion disponible.
- Requisito de modelo base: para codificar texto nuevo no basta con paper-128; es obligatorio usar EmbeddingGemma 2 con una revision concreta.
- Limite de entrada: el CLI rechaza entradas de mas de 512 tokens, incluido el prefijo, lo que restringe pasajes largos.
- Privacidad: el autor recomienda mantener los vectores privados junto con su texto fuente, ya que permiten reconstruir informacion parcial sobre las consultas.
- Consistencia del indice: el CLI se niega a abrir indices cuyo texto fuente, modelo o rol no coincida, lo que puede obstaculizar la migracion de indices existentes.
- Estado experimental: pocas descargas y likes, creado y actualizado el 30 de diciembre de 2026, sin evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Apostate-Research/paper-128
- Modelo base: https://huggingface.co/google/embeddinggemma-2/tree/f9972ac22e696a105c482202646979e33e4b5a1e
- Dataset y caracteristicas en cache: https://huggingface.co/datasets/Apostate-Research/paper-retrieval-2026-12
- Codigo fuente: https://github.com/amiriteorg/apostate/tree/main/research/paper
- Pagina de Apostate Research: https://apostate.sh/research/paper/
- Codificador sparse de referencia: https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-asym-multilingual-v1/tree/78d58ddbbe5978106f3aa4708471e1bc2fe1d851
- Fuente de los datos de evaluacion: https://huggingface.co/papers
