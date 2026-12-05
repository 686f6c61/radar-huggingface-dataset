# cine-labs/cine-embed-bge-v1

## Resumen

cine-embed-bge-v1 es un modelo de embeddings de frases desarrollado por cine-labs, un fine-tune de BAAI/bge-base-en-v1.5 (MIT) especializado en similitud de catalogos de cine y television. Forma parte de cine-rec-engine, un motor de recomendacion que organiza sus embeddings en cinco espacios intercambiables entre si, y este es el espacio optimizado para catalogos en ingles.

El modelo resuelve un problema concreto: los embeddings generalistas no capturan bien la relacion entre titulos audiovisuales (genero, tono, ritmo, subgeneros), por lo que la busqueda de similitudes en un catalogo produce vecinos poco relevantes. cine-embed-bge-v1 se entrena sobre pares sinteticos query-titulo derivados de un catalogo de TMDB para alinear el espacio vectorial con esa tarea.

Arquitectura BERT base con 109.482.240 parametros, salida de 768 dimensiones, contexto de 512 tokens heredado del modelo base y licencia MIT. Su relevancia actual radica en que ofrece la mejor similitud de catalogo medida entre los cinco espacios del motor (0.325 de genre-Jaccard@5 en held-out), aunque la mejora frente a su propio modelo base es marginal y esta dentro del ruido estadistico con n=80.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer), fine-tune de BAAI/bge-base-en-v1.5 |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada del modelo base; no se especifica otra en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimension del embedding | 768 |
| Tamano del repositorio | 0,4 GB |
| Prefijos query/passage | no requiere |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT base, con 109 millones de parametros y representacion de 768 dimensiones, obtenido por fine-tune de BAAI/bge-base-en-v1.5. La model card no detalla la configuracion interna (numero de capas, cabezas, hidden size) mas alla de lo heredado del modelo base. La salida es un vector de 768 dimensiones por texto, sin prefijos de query o passage, lo que simplifica la integracion en pipelines de recuperacion.

El entrenamiento se realizo sobre aproximadamente 166.000 pares sinteticos query-titulo generados a partir de un catalogo derivado de TMDB. Los datos de entrenamiento graduados y los pipelines de ajuste no estan publicados. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste supervisado de similitud sobre el modelo base. El formato de entrada del catalogo combina titulo, ano, etiquetas cinematograficas opcionales (arco emocional, ritmo, narrativa, subgeneros, experiencia) y sinopsis, con fallback a titulo mas sinopsis cuando no hay enriquecimiento.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (feature-extraction).
- Similitud de catalogo audiovisual: recomendacion de titulos por genero, tono, ritmo y subgeneros.
- Busqueda semantica sobre catalogos de cine y television en ingles.
- Extraccion de caracteristicas vectoriales de 768 dimensiones para indexacion y vecino mas cercano.
- Integracion nativa con sentence-transformers y con text-embeddings-inference.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- Capacidad de ingesta de metadatos enriquecidos (etiquetas cinematograficas) ademas de titulo y sinopsis.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un encoder de embeddings.

## Casos de uso

- Recomendacion de titulos en plataformas de streaming: se indexa el catalogo completo con el encoder y se recuperan los k vecinos mas cercanos a cada titulo para generar "similares a esta pelicula", usando las etiquetas de genero y tono como senal.
- Busqueda semantica en un catalogo editorial: un usuario describe una pelicula ("thriller lento con ambientacion nordica") y el modelo recupera titulos afines, ya que el espacio esta ajustado sobre descripciones sinteticas de catalogo.
- Deduplicacion y agrupacion de catalogos: los embeddings permiten detectar titulos duplicados o casi identicos entre fuentes distintas comparando similitud coseno por encima de un umbral.
- Construccion de filas de similitud para sistemas de recomendacion: el vector de 768 dimensiones se usa como caracteristica de entrada en un modelo de ranking posterior, dentro del motor cine-rec-engine.
- Enriquecimiento de fichas y etiquetado automatico: al comparar cada titulo con un conjunto de referencia etiquetado, se pueden inferir subgeneros y tono con bajo coste computacional.
- Despliegue en CPU o entornos con recursos limitados: al ser un modelo de 109 millones de parametros y 0,4 GB, cabe en una sola GPU consumer o incluso en CPU para volumenes moderados de indexacion.
- Integracion en pipelines de datos batch: la verificacion sha256 del manifiesto del motor permite descargar el encoder de forma reproducible en entornos de produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (metricas no verificadas por terceros). Protocolo: 80 titulos de TMDB nunca usados como anclas de entrenamiento, vecinos extraidos solo de esos 80, bootstrap pareado con 10.000 remuestreos.

| Encoder | Dim | Genre-Jaccard@5 held-out | Delta vs su base (IC 95%) |
|---|---|---|---|
| cine-embed-bge-v1 | 768 | 0,325 | +0,026 [-0,004, +0,055] |
| cine-embed-e5-enrich-v1 | 768 | 0,310 | +0,054 [+0,026, +0,083] |
| BAAI/bge-base-en-v1.5 (base de bge) | 768 | 0,299 | — |
| cine-embed-mpnet-enrich-v1 | 768 | 0,290 | +0,026 [+0,002, +0,049] |
| cine-embed-mpnet-v1 | 768 | 0,281 | +0,016 [-0,009, +0,040] |
| BAAI/bge-m3 | 1024 | 0,274 | — |
| intfloat/multilingual-e5-large | 1024 | 0,272 | — |
| all-mpnet-base-v2 | 768 | 0,271 | — |
| paraphrase-multilingual-mpnet-base-v2 | 768 | 0,264 | — |
| beeformer/Llama-movielens-mpnet | 768 | 0,263 | -0,008 [-0,037, +0,021] |
| cine-embed-minilm-v1 | 384 | 0,259 | +0,027 [+0,007, +0,048] |
| intfloat/multilingual-e5-base | 768 | 0,257 | — |
| all-MiniLM-L6-v2 | 384 | 0,232 | — |

Diferencias entre familias (IC 95%, asterisco = significativa): cine-embed-bge-v1 supera a BAAI/bge-m3 en +0,051 [+0,024, +0,079]* y a beeFormer en +0,062 [+0,031, +0,094]*. La mejora frente a su propio modelo base (+0,026, IC [-0,004, +0,055]) no es significativa con n=80.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para los pesos (0,4 GB de repositorio) mas overhead de activaciones; en fp16 alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobradas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU para indexacion por lotes.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag endpoints_compatible), vLLM no aplica (no es un modelo generativo); llama.cpp/Ollama requeririan conversion a GGUF no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 109 millones de parametros se espera un coste por lote bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Dim | Contexto | Genre-Jaccard@5 | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| cine-embed-bge-v1 | 109 M | 768 | 512 | 0,325 | MIT | en |
| BAAI/bge-base-en-v1.5 | 109 M | 768 | 512 | 0,299 | MIT | en |
| BAAI/bge-m3 | 568 M | 1024 | 8192 | 0,274 | MIT | multilingue |
| beeformer/Llama-movielens-mpnet | 109 M | 768 | 512 | 0,263 | no disponible | en |
| intfloat/multilingual-e5-large | 560 M | 1024 | 512 | 0,272 | MIT | multilingue |

La ventaja de cine-embed-bge-v1 es la mejor puntuacion medida en similitud de catalogo con un coste de parametros cinco veces menor que bge-m3 o e5-large. Su desventaja es el ingles exclusivo y una mejora no significativa frente a su propio base, por lo que la eleccion frente a bge-base-en-v1.5 depende mas de la integracion con el motor que de una ganancia demostrada.

## Limitaciones y advertencias

- Solo ingles: catalogos en hebreo o mixtos deben usar los espacios e5_enrich o mpnet del mismo motor.
- La mejora sobre su modelo base (+0,026) esta dentro del intervalo de ruido con n=80; el autor lo reconoce explicitamente. Margenes por debajo de ±0,03 deben tratarse como paridad.
- Evaluacion realizada sobre un unico catalogo demo de 828 titulos de TMDB con particion held-out de 80; la generalizacion a otros catalogos no esta medida.
- Riesgo de sesgo hacia la distribucion de TMDB: titulos poco representados (cine no anglosajon, generos minoritarios) pueden recibir vecinos menos precisos.
- Al ser un encoder y no un modelo generativo, no produce texto ni razona; no debe usarse para tareas de generacion.
- La licencia MIT permite uso comercial, pero se mantiene la licencia del modelo base (MIT) sobre los pesos derivados.
- No hay datos publicados sobre composicion exacta del dataset de entrenamiento ni sobre el proceso de ajuste, lo que dificulta auditar posibles sesgos.
- El contexto de 512 tokens limita la longitud de las sinopsis y metadatos que se pueden codificar en una sola pasada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cine-labs/cine-embed-bge-v1
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Repositorio del motor: https://github.com/cine-labs/cine-rec-engine
- Script de evaluacion: https://github.com/cine-labs/cine-rec-engine/blob/main/eval/compare_encoders.py
- Manifiesto con verificacion sha256: https://github.com/cine-labs/cine-rec-engine/blob/main/models/MANIFEST.json
- Alternativa bge-m3: https://huggingface.co/BAAI/bge-m3
- Alternativa beeFormer: https://huggingface.co/beeformer/Llama-movielens-mpnet
