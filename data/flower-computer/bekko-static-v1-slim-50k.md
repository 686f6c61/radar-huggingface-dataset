# flower-computer/bekko-static-v1-slim-50k

## Resumen

bekko-static-v1-slim-50k es un modelo de embeddings estaticos multilingue desarrollado por flower-computer, derivado por poda de vocabulario de hotchpotch/bekko-static-embedding-v1. No es un transformer: se trata de una tabla de lookup de tokens con mean pooling que produce vectores de 1024 dimensiones (con truncamiento Matryoshka hasta 32), lo que elimina por completo el coste de atencion y permite inferencia en microsegundos sin GPU.

El modelo conserva 50.000 de los 200.000 tokens WordPiece originales, seleccionados por su utilidad para las 25 lenguas cubiertas por los benchmarks de recuperacion multilingue del modelo fuente (MNanoBEIR, NanoMIRACL, NanoMLDR y neerlandes). El resultado ocupa 102 MB en fp16 y mantiene el mismo espacio de embeddings que el modelo base, con una perdida de calidad medida y acotada: 50,22 frente a 53,71 en NanoBEIR-en y 61,35 frente a 68,03 en NanoMIRACL (nDCG@10 a 1024 dimensiones).

Su relevancia actual reside en el nicho de recuperacion y similitud semantica de bajisimo coste: busqueda vectorial en dispositivos, filtrado previo en pipelines RAG, deduplicacion a gran escala o aplicaciones embebidas en Rust sin runtime de Python. La licencia MIT y el soporte nativo en el crate `encoders` lo hacen especialmente atractivo para despliegues en produccion con requisitos estrictos de latencia y tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding estatico (lookup de tokens + mean pooling, sin transformer) |
| Parametros totales | 51.200.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8, int16 (por defecto), float32; truncamiento Matryoshka a 512, 256, 128, 64 y 32 dimensiones |
| Idiomas soportados | 25: en, ar, bn, de, es, fa, fi, fr, hi, id, it, ja, ko, nl, no, pt, ru, sr, sv, sw, te, th, vi, yo, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers); integrable en binario via crate `encoders` de Rust |
| Dimension del embedding | 1024 nativo, Matryoshka 32-1024 |
| Tamano del repo | 0,1 GB (102 MB en fp16) |
| Vocabulario | 50.000 tokens WordPiece (podado desde 200.000) |

## Arquitectura y entrenamiento

El modelo no contiene capas de atencion ni feed-forward: es una matriz de embeddings de 50.000 x 1024 que se consulta por token y se promedia sobre la secuencia de entrada. La tokenizacion es WordPiece y no se aplican prefijos ni prompts distintos para consultas y documentos, igual que en el modelo fuente. El truncamiento Matryoshka permite recortar el vector a 512, 256, 128, 64 o 32 dimensiones conservando las primeras componentes, lo que reduce el almacenamiento y acelera la busqueda a costa de calidad medida.

El entrenamiento original (del que este modelo hereda los pesos) no se detalla en la informacion disponible. La innovacion propia de esta variante es el procedimiento de poda de vocabulario: los tokens se ordenan por dano esperado de eliminacion segun la formula `usefulness(t) = frecuencia en corpus de t × ‖ E[t] − Σ E[piezas de respaldo de t] ‖`, aplicada en rondas iterativas (se elimina el 10 % menos util, se re-tokeniza y se vuelve a puntuar) hasta llegar a 50.000 piezas. Esto preserva el espacio de embeddings y evita reentrenar la tabla.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) para clasificacion, clustering y deduplicacion de textos.
- Recuperacion multilingue en 25 lenguas con un unico espacio vectorial compartido.
- Truncamiento Matryoshka a 512, 256, 128, 64 y 32 dimensiones con degradacion gradual y medible.
- Cuantizacion de la tabla a int8 o int16 con salida practicamente identica a float32.
- Integracion en Rust mediante el crate `encoders`, que compila el modelo en el binario en tiempo de build, sin descarga en runtime ni dependencia de Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un codificador.

## Casos de uso

- Busqueda semantica en dispositivos y edge: con 102 MB en fp16 (o ~25 MB en int8) y sin GPU, el modelo cabe en moviles, routers o sistemas embebidos y responde en microsegundos por consulta, adecuado para indices locales de documentacion o notas.
- Filtrado previo en pipelines RAG: al ser un recuperador de primera etapa baratisimo, puede reducir un corpus de millones de documentos a unos cientos de candidatos antes de un reranker neuronal, recortando el coste total del pipeline.
- Deduplicacion y near-duplicate detection a gran escala: comparar embeddings truncados a 128 o 64 dimensiones permite agrupar millones de registros con memoria reducida y alta velocidad, por ejemplo en catalogos de productos o corpus de entrenamiento.
- Clasificacion y clustering de tickets de soporte: agrupar incidencias por similitud semantica en 25 idiomas con un solo modelo evita mantener clasificadores por lengua y funciona en tiempo real dentro del backend.
- Aplicaciones Rust nativas sin Python: con `cargo add encoders --features='bekko-static-v1-slim-50k'` el modelo se incrusta en el binario, idoneo para servicios de busqueda, plugins de editor o herramientas CLI que no pueden depender de un runtime de Python.
- Moderacion y filtrado de contenido por similitud: comparar mensajes contra un conjunto de embeddings de referencia permite detectar contenido proximo a patrones conocidos con latencia despreciable en el camino critico.
- Busqueda multilingue en comercio electronico: consultas en espanol, arabe o japones pueden recuperar productos descritos en otro idioma del conjunto soportado gracias al espacio compartido.

## Benchmarks y rendimiento

Resultados publicados por el autor (nDCG@10 x 100, 1024 dimensiones). La tabla compara el modelo con el resto de la familia slim y el modelo fuente:

| Modelo | Vocab · tamano fp16 | Idiomas | NanoBEIR-en | MNanoBEIR | NanoMIRACL |
|---|---|---:|---:|---:|---:|
| hotchpotch/bekko-static-embedding-v1 (fuente) | 200k · 410 MB | 40 | 53,71 | 43,71 | 68,03 |
| bekko-static-v1-slim-100k | 100k · 205 MB | 25 | 52,91 | 42,98 | 66,53 |
| bekko-static-v1-slim-75k | 75k · 154 MB | 25 | 52,09 | 42,15 | 64,51 |
| **bekko-static-v1-slim-50k** | 50k · 102 MB | 25 | 50,22 | 40,37 | 61,35 |
| bekko-static-v1-slim-32k | 32k · 66 MB | 14 | 49,31 | 39,86 | 49,25 |

Rendimiento segun la anchura del embedding (nDCG@10, vocabulario de 50k):

| Benchmark | 1024 dim | 512 dim | 256 dim | 128 dim | 64 dim |
|---|---:|---:|---:|---:|---:|
| NanoBEIR-en | 50,22 | 49,39 | 47,12 | 44,44 | 38,03 |
| MNanoBEIR | 40,37 | 39,35 | 37,60 | 34,26 | 28,49 |
| NanoMIRACL | 61,35 | 60,73 | 59,41 | 55,70 | 48,19 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de recuperacion (clasificacion, STS, etc.).

## Requisitos de hardware

- VRAM: no requiere GPU. La tabla completa ocupa 102 MB en fp16, ~51 MB en int16 y ~25,5 MB en int8.
- GPU recomendadas: ninguna necesaria; cualquier CPU moderna basta. En GPU solo tendria sentido para lotes masivos, y cualquier tarjeta (incluso integradas) sirve.
- Cabe en cualquier GPU de consumo y en la mayoria de dispositivos moviles; el cuello de botella es la memoria RAM, no la VRAM.
- Despliegue: sentence-transformers (Python), crate `encoders` de Rust con compilacion en build time (features `mrl-512` a `mrl-32`, `int8`/`int16`/`float32`, `rayon` para paralelizar lotes). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo sin transformer.
- Latencia y throughput: no se publican cifras concretas; por la naturaleza del modelo (lookup + media, sin atencion) la latencia por consulta es del orden de microsegundos en CPU, muy por debajo de cualquier encoder transformer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (NanoBEIR-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bekko-static-v1-slim-50k | 51,2 M (50k vocab) | No disponible | 50,22 | MIT | Hugging Face + crate Rust |
| bekko-static-v1-slim-100k | ~102 M (100k vocab) | No disponible | 52,91 | MIT | Hugging Face |
| bekko-static-v1-slim-32k | ~32,8 M (32k vocab) | No disponible | 49,31 | MIT | Hugging Face |
| hotchpotch/bekko-static-embedding-v1 | ~205 M (200k vocab) | No disponible | 53,71 | No disponible en la informacion | Hugging Face |

Frente a encoders transformer tipo MiniLM o multilingual-e5, este modelo sacrifica calidad de recuperacion a cambio de un orden de magnitud menos de computo y tamano; no se dispone de cifras comparativas directas con esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta las 25 lenguas listadas: el texto en otras lenguas se tokeniza a caracteres o `[UNK]` porque sus tokens especificos fueron eliminados, lo que degrada gravemente la calidad.
- La poda de vocabulario introduce dano medible: cada token eliminado re-tokeniza las palabras que lo usaban en piezas mas cortas cuyos vectores se entrenaron para otros contextos.
- Al ser un modelo estatico, no captura contexto dependiente de la posicion ni interacciones entre tokens; el orden de las palabras influye solo a traves del promedio.
- Riesgo de falsos positivos en similitud por polisemia: palabras con multiples significados comparten un unico vector.
- No se han publicado evaluaciones de sesgo; al heredar los pesos del modelo fuente, puede reflejar los sesgos de su corpus de entrenamiento, no documentado.
- Licencia MIT: permite uso comercial sin restricciones conocidas, pero conviene verificar la licencia del modelo fuente del que deriva.
- No apto para generacion de texto, razonamiento, tool calling ni tareas que requieran un transformer.
- La longitud de contexto no esta documentada; al aplicar mean pooling sobre todos los tokens, secuencias muy largas diluyen la representacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flower-computer/bekko-static-v1-slim-50k
- Modelo fuente: https://huggingface.co/hotchpotch/bekko-static-embedding-v1
- Coleccion de la familia slim: https://huggingface.co/collections/flower-computer/bekko-static-v1-slim-6aecc3d4969e7752c8a5074f
- Crate `encoders` en crates.io: https://crates.io/crates/encoders
- Repositorio del crate: https://github.com/flowercomputers/encoders
