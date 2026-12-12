# flower-computer/bekko-static-v1-slim-75k

## Resumen

bekko-static-v1-slim-75k es un modelo de embeddings estaticos derivado de hotchpotch/bekko-static-embedding-v1 mediante poda de vocabulario. No es un transformer: se trata de una tabla de lookup de tokens con mean pooling que produce vectores de 1024 dimensiones (con soporte Matryoshka de 32 a 1024). Lo desarrolla flower-computer y su proposito es ofrecer un encoder de frases extremadamente ligero (154 MB en fp16) manteniendo casi toda la calidad de recuperacion del modelo original en 25 idiomas.

La innovacion principal es la reduccion del vocabulario WordPiece de 200.000 a 75.000 tokens, seleccionados por su utilidad para los benchmarks de retrieval multilingue que reporta el modelo fuente (MNanoBEIR, NanoMIRACL, NanoMLDR y neerlandes). Esto reduce el tamano del modelo a aproximadamente un 38 % del original con una perdida de calidad de solo 1,62 puntos en NanoBEIR-en, 1,56 en MNanoBEIR y 3,52 en NanoMIRACL (nDCG@10 × 100 a 1024 dimensiones).

Es relevante para escenarios donde el coste de inferencia y el tamano del binario son criticos: busqueda semantica en dispositivos, aplicaciones embebidas, o pipelines Rust sin Python en tiempo de ejecucion. La licencia MIT y la integracion con la crate `encoders` lo hacen especialmente atractivo para despliegues en produccion con requisitos estrictos de latencia y footprint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding estatico (token lookup + mean pooling, sin transformer) |
| Parametros totales | 76.800.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8, int16 (por defecto en la crate `encoders`), float32; truncamiento Matryoshka a 512, 256, 128, 64 y 32 dimensiones |
| Idiomas soportados | 25: en, ar, bn, de, es, fa, fi, fr, hi, id, it, ja, ko, nl, no, pt, ru, sr, sv, sw, te, th, vi, yo, zh |
| Licencia | MIT |
| Formato de pesos | safetensors; integracion nativa en la crate Rust `encoders` (compilacion en build time) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base: un embedding estatico que consiste en una tabla de lookup de tokens WordPiece seguida de mean pooling. No hay capas de atencion ni transformer. Cada token tiene asociado un vector de 1024 dimensiones y la representacion de una frase se obtiene promediando los vectores de sus tokens. El modelo base fue entrenado por hotchpotch; este derivado es un fine-tune que no reentrena los vectores sino que poda el vocabulario.

La seleccion de los 75.000 tokens se realizo ordenando los tokens por "dano esperado de su eliminacion", con la formula: utilidad(t) = frecuencia en corpus de t × norma de la diferencia entre el vector de t y la suma de los vectores de las piezas en que se descompone al eliminarlo. El proceso se ejecuto en rondas: se elimina el 10 % menos util, se retokeniza y se recalculan las puntuaciones de los tokens cuyo fallback cambio, hasta truncar al tamano objetivo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO (no aplica a un modelo de embeddings).

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion (sentence-similarity, feature-extraction).
- Recuperacion multilingue en 25 idiomas con un unico espacio de embeddings compartido.
- Soporte Matryoshka: truncamiento de los vectores a 512, 256, 128, 64 o 32 dimensiones con degradacion gradual del rendimiento.
- Cuantizacion de la tabla de embeddings a int8, int16 o float32; int16 es practicamente indistinguible de float32 con la mitad del tamano.
- Sin prompts ni prefijos para consultas y documentos (igual que el modelo fuente).
- Integracion con sentence-transformers (`SentenceTransformer`) y con la crate Rust `encoders`, que compila el modelo en el binario sin descarga en tiempo de ejecucion ni Python.
- Paralelizacion de lotes mediante la feature `rayon` en la crate Rust.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un encoder de frases.
- Idiomas no cubiertos (fuera de los 25 listados) no estan soportados: sus tokens especificos de escritura fueron eliminados y tokenizan a caracteres o `[UNK]`.

## Casos de uso

- Busqueda semantica en dispositivos con recursos limitados: el modelo ocupa 154 MB en fp16 y puede cuantizarse a int8 (aproximadamente 38 MB), lo que permite ejecutar recuperacion densa en moviles o navegador sin GPU.
- Deduplicacion y clustering de documentos multilingues: con 25 idiomas en un mismo espacio vectorial, se pueden agrupar articulos, tickets o resenas en varios idiomas comparando directamente sus embeddings.
- Filtrado previo en pipelines RAG: usar el modelo como primera etapa de recuperacion (retrieval) barata antes de un reranker mas pesado, reduciendo el coste computacional total del pipeline.
- Clasificacion de texto por similitud a prototipos: calcular embeddings de frases de referencia por categoria y asignar etiquetas por vecino mas cercano, sin entrenamiento adicional.
- Aplicaciones Rust embebidas: gracias a la crate `encoders`, el modelo se compila en el binario y elimina la dependencia de Python y de descargas en tiempo de ejecucion, adecuado para CLI tools, servicios edge o plugins.
- Moderacion y deteccion de contenido similar: comparar embeddings de mensajes entrantes contra una base de ejemplos conocidos para identificar duplicados o variantes en multiples idiomas.
- Busqueda en catalogo de productos o documentacion tecnica: indexar descripciones y consultas en 25 idiomas y recuperar por similitud semantica con latencia muy baja al no requerir forward pass de transformer.

## Benchmarks y rendimiento

Resultados de nDCG@10 × 100 a 1024 dimensiones, segun la model card:

| Modelo | Vocab | Tamano fp16 | NanoBEIR-en | MNanoBEIR | NanoMIRACL |
|---|---|---:|---:|---:|---:|
| hotchpotch/bekko-static-embedding-v1 (fuente) | 200k | 410 MB | 53,71 | 43,71 | 68,03 |
| bekko-static-v1-slim-100k | 100k | 205 MB | 52,91 | 42,98 | 66,53 |
| **bekko-static-v1-slim-75k** | 75k | 154 MB | 52,09 | 42,15 | 64,51 |
| bekko-static-v1-slim-50k | 50k | 102 MB | 50,22 | 40,37 | 61,35 |
| bekko-static-v1-slim-32k | 32k | 66 MB | 49,31 | 39,86 | 49,25 |

Rendimiento por dimension (NanoBEIR-en, nDCG@10 × 100):

| Vocab \ dims | 1024 | 512 | 256 | 128 | 64 |
|---|---:|---:|---:|---:|---:|
| 200k (fuente) | 53,71 | 52,84 | 50,84 | 47,82 | 43,96 |
| 100k | 52,91 | 52,13 | 50,05 | 47,03 | 42,84 |
| 75k | 52,09 | 51,62 | 48,72 | 46,36 | 40,78 |
| 50k | 50,22 | 49,39 | 47,12 | 44,44 | 38,03 |
| 32k | 49,31 | 48,39 | 46,16 | 42,53 | 36,51 |

Rendimiento por dimension (MNanoBEIR, nDCG@10 × 100):

| Vocab \ dims | 1024 | 512 | 256 | 128 | 64 |
|---|---:|---:|---:|---:|---:|
| 200k (fuente) | 43,71 | 42,83 | 41,03 | 38,03 | 32,87 |
| 100k | 42,98 | 42,07 | 40,39 | 37,08 | 32,13 |
| 75k | 42,15 | 41,28 | 39,28 | 36,04 | 30,87 |
| 50k | 40,37 | 39,35 | 37,60 | 34,26 | 28,49 |
| 32k | 39,86 | 38,88 | 36,85 | 33,12 | 27,50 |

Rendimiento por dimension (NanoMIRACL, nDCG@10 × 100):

| Vocab \ dims | 1024 | 512 | 256 | 128 | 64 |
|---|---:|---:|---:|---:|---:|
| 200k (fuente) | 68,03 | 67,67 | 66,47 | 63,99 | 58,33 |
| 100k | 66,53 | 66,01 | 64,76 | 62,09 | 55,75 |
| 75k | 64,51 | 63,96 | 62,42 | 59,59 | 53,07 |
| 50k | 61,35 | 60,73 | 59,41 | 55,70 | 48,19 |
| 32k | 49,25 | 48,60 | 47,19 | 44,10 | 36,47 |

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo es una tabla de lookup de 154 MB en fp16, 77 MB en int16 y aproximadamente 38 MB en int8. Cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU (RTX 4090, A100, H100) acelera el procesamiento por lotes, pero el modelo esta disenado para ejecutarse en CPU con latencia minima.
- Cabe en GPU consumer: si, en todas; tambien en dispositivos moviles y entornos embebidos.
- Opciones de despliegue: sentence-transformers (Python), crate Rust `encoders` (compilacion en build time, sin runtime Python), y cualquier entorno que cargue los safetensors. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo estatico de embeddings).
- Latencia y throughput: no se publican cifras concretas en la informacion disponible. Al no haber forward pass de transformer, la inferencia se reduce a tokenizacion y media de vectores, por lo que la latencia es orders de magnitud inferior a la de un encoder transformer del mismo tamano de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Idiomas | Licencia | Tamano fp16 |
|---|---:|---|---|---|---:|
| bekko-static-v1-slim-75k | 76,8 M | 32-1024 (Matryoshka) | 25 | MIT | 154 MB |
| bekko-static-v1-slim-100k | no disponible | 32-1024 (Matryoshka) | 25 | MIT | 205 MB |
| bekko-static-v1-slim-50k | no disponible | 32-1024 (Matryoshka) | 25 | MIT | 102 MB |
| hotchpotch/bekko-static-embedding-v1 | no disponible | 32-1024 (Matryoshka) | 40 | no disponible en la informacion | 410 MB |

No se dispone de datos de benchmarks de encoders transformer multilingues comparables en la informacion proporcionada, por lo que la comparativa se limita a los miembros de la misma familia.

## Limitaciones y advertencias

- Solo soporta los 25 idiomas listados. Texto en otros idiomas tokeniza a caracteres o `[UNK]`, degradando gravemente la calidad de los embeddings.
- Al ser un modelo estatico, no captura contexto ni orden de palabras mas alla del mean pooling; el rendimiento en tareas que requieren comprension sintactica o negacion es inferior al de un transformer.
- La poda de vocabulario implica que palabras que usaban tokens eliminados se retokenizan en piezas mas cortas cuyos vectores fueron entrenados para otros contextos, lo que introduce ruido en la representacion.
- Riesgo de alucinacion: no aplica directamente (no genera texto), pero la recuperacion puede devolver documentos irrelevantes si la similitud coseno no refleja la intencion de la consulta.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar los vectores del modelo fuente, podria arrastrar sesgos de su corpus de entrenamiento (no detallado).
- Licencia MIT: permite uso comercial sin restricciones, pero se recomienda verificar la licencia del modelo base hotchpotch/bekko-static-embedding-v1, no indicada en la informacion disponible.
- No hay datos publicados sobre longitud maxima de contexto ni sobre el comportamiento con textos muy largos.
- El modelo tiene 0 descargas y 3 likes en Hugging Face en el momento de la consulta; es un artefacto reciente (creado el 2026-11-05) sin validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flower-computer/bekko-static-v1-slim-75k
- Modelo base: https://huggingface.co/hotchpotch/bekko-static-embedding-v1
- Coleccion de la familia slim: https://huggingface.co/collections/flower-computer/bekko-static-v1-slim-6aecc3d4969e7752c8a5074f
- Modelo hermano 100k: https://huggingface.co/flower-computer/bekko-static-v1-slim-100k
- Modelo hermano 50k: https://huggingface.co/flower-computer/bekko-static-v1-slim-50k
- Modelo hermano 32k: https://huggingface.co/flower-computer/bekko-static-v1-slim-32k
- Crate Rust `encoders`: https://crates.io/crates/encoders
- Repositorio GitHub de `encoders`: https://github.com/flowercomputers/encoders
