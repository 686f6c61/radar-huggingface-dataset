# flower-computer/bekko-static-v1-slim-100k

## Resumen

bekko-static-v1-slim-100k es un modelo de embeddings estaticos derivado por poda de vocabulario de hotchpotch/bekko-static-embedding-v1, desarrollado por flower-computer. No es un transformer: es una tabla de lookup de tokens con mean pooling que produce vectores de 1024 dimensiones (con truncamiento Matryoshka hasta 32), lo que elimina por completo el coste de atencion y reduce la inferencia a una media de vectores. El modelo conserva 100.000 de los 200.000 tokens WordPiece originales, seleccionados por su utilidad para las 25 lenguas cubiertas por los benchmarks de retrieval multilingue que reporta el modelo fuente.

La relevancia practica esta en el coste: 102,4 millones de parametros en una unica matriz de embeddings, 205 MB en fp16 y 0.2 GB de repositorio, con inferencia que escala linealmente con el numero de tokens y no requiere GPU. Frente al modelo fuente, sacrifica entre 0,8 y 1,5 puntos de nDCG@10 en los tres benchmarks reportados (NanoBEIR-en, MNanoBEIR, NanoMIRACL) a cambio de la mitad del vocabulario y de la mitad del tamano de tabla.

El modelo mantiene el mismo espacio de embeddings y la misma tokenizacion que su base, por lo que es intercambiable en pipelines existentes. La poda se hizo ordenando tokens por dano esperado de eliminacion, combinando frecuencia de corpus y distancia entre el vector del token y la media de los vectores de sus piezas de fallback. Se distribuye bajo licencia MIT y esta pensado para busqueda semantica, deduplicacion y clasificacion ligera en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding estatico: lookup de tokens WordPiece + mean pooling (sin transformer) |
| Parametros totales | 102.400.000 (matriz de embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la tokenizacion WordPiece y el pooling; no se especifica max_seq_length) |
| Tipos de cuantizacion | int8, int16 (por defecto en el crate `encoders`), float32; tablas en fp16 en el repo |
| Idiomas soportados | 25: en, ar, bn, de, es, fa, fi, fr, hi, id, it, ja, ko, nl, no, pt, ru, sr, sv, sw, te, th, vi, yo, zh |
| Licencia | MIT |
| Formato de pesos | safetensors; integracion compilada via crate Rust `encoders` |
| Dimension del embedding | 1024 nativo; Matryoshka truncable a 512, 256, 128, 64, 32 |
| Tamano del vocabulario | 100.000 tokens (de los 200.000 del modelo base) |
| Tamano en fp16 | 205 MB |
| Modelo base | hotchpotch/bekko-static-embedding-v1 |

## Arquitectura y entrenamiento

La arquitectura es un embedding estatico puro: cada token del vocabulario WordPiece tiene asociado un vector de 1024 dimensiones, y el embedding de una frase se obtiene promediando los vectores de sus tokens. No hay capas de atencion, ni FFN, ni positional encoding; el "modelo" es esencialmente una matriz de 100.000 x 1024. Esto implica que el coste de inferencia es O(n) en el numero de tokens y que el modelo no captura orden ni composicion sintactica mas alla de lo que el mean pooling y la propia representacion de cada token permiten.

El entrenamiento heredado del modelo base (no se detalla en la informacion disponible el numero de tokens ni la composicion del dataset) produce un espacio de embeddings con truncamiento Matryoshka, de modo que los primeros 32, 64, 128, etc. componentes son utilizables de forma independiente. La innovacion propia de este derivado es el procedimiento de poda de vocabulario: los tokens se ordenan por `usefulness(t) = frecuencia en corpus de t × ||E[t] − Σ E[piezas de fallback]||`, se elimina el 10 % menos util por ronda, se re-tokeniza y se recalculan las puntuaciones de los tokens cuyo fallback cambio, hasta truncar en 100.000 piezas. No se reporta RLHF, DPO ni fine-tuning adicional sobre el modelo base; la relacion declarada es de fine-tune/derivacion.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y retrieval denso.
- Truncamiento Matryoshka a 512, 256, 128, 64 y 32 dimensiones sin reentrenamiento.
- Soporte multilingue en 25 lenguas, incluidas arabe, bengali, hindi, japones, coreano, tailandes, telugu y yoruba.
- Sin prompts ni prefijos para consultas o documentos (mismo contrato que el modelo base).
- Salida compatible con la implementacion `StaticEmbedding` de sentence-transformers (misma tokenizacion y mean pooling).
- Compilacion estatica en binarios Rust mediante el crate `encoders`, sin Python ni descarga en tiempo de ejecucion.
- Cuantizacion de tabla a int8 e int16 con salida equivalente a float32 en la practica (segun el autor).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo generativo.
- No soporta vision ni audio.

## Casos de uso

- Busqueda semantica en dispositivos de borde: el modelo ocupa 205 MB en fp16 y puede cuantizarse a int8 (aproximadamente 102 MB), por lo que cabe en moviles, routers o navegadores y permite indexar y consultar sin conexion.
- Deduplicacion de documentos a gran escala: al ser un lookup con pooling, el throughput es orders of magnitude superior al de un transformer, lo que permite procesar millones de pares con CPU y memoria acotada.
- Filtrado previo en pipelines RAG: usar los embeddings a 64 o 32 dimensiones como primera etapa de recuperacion barata y reordenar solo los candidatos con un cross-encoder o un modelo generativo.
- Clasificacion de texto por similitud a prototipos: comparar el embedding de una consulta contra vectores de clase precalculados para enrutamiento de tickets, moderacion o etiquetado, con la ventaja de no requerir GPU.
- Cache semantica de respuestas de un LLM: detectar consultas equivalentes comparando embeddings de 256 dimensiones antes de invocar al modelo generativo, reduciendo coste y latencia en atencion al cliente.
- Aplicaciones Rust embebidas: integrar el modelo con `cargo add encoders --features='bekko-static-v1-slim-100k'` para busqueda local en CLI, plugins o servicios sin runtime de Python.
- Recuperacion multilingue en mercados emergentes: cubre 25 lenguas con un unico modelo pequeno, util para busqueda en catalogos con contenido en hindi, swahili, yoruba o bengali sin desplegar modelos por idioma.

## Benchmarks y rendimiento

Resultados reportados por el autor (nDCG@10 x 100, 1024 dimensiones):

| Modelo | Vocab | NanoBEIR-en | MNanoBEIR | NanoMIRACL |
|---|---:|---:|---:|---:|
| hotchpotch/bekko-static-embedding-v1 | 200k | 53,71 | 43,71 | 68,03 |
| **bekko-static-v1-slim-100k** | 100k | 52,91 | 42,98 | 66,53 |
| bekko-static-v1-slim-75k | 75k | 52,09 | 42,15 | 64,51 |
| bekko-static-v1-slim-50k | 50k | 50,22 | 40,37 | 61,35 |
| bekko-static-v1-slim-32k | 32k | 49,31 | 39,86 | 49,25 |

Rendimiento segun la anchura del embedding (nDCG@10 x 100):

| Benchmark | 1024 | 512 | 256 | 128 | 64 |
|---|---:|---:|---:|---:|---:|
| NanoBEIR-en (100k) | 52,91 | 52,13 | 50,05 | 47,03 | 42,84 |
| MNanoBEIR (100k) | 42,98 | 42,07 | 40,39 | 37,08 | 32,13 |
| NanoMIRACL (100k) | 66,53 | 66,01 | 64,76 | 62,09 | 55,75 |

No se han publicado datos de latencia ni throughput en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia puede ejecutarse en CPU. En GPU, la tabla ocupa 205 MB en fp16, 102 MB en int8 y 410 MB en float32.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria libre; no hay requisito practico de A100 ni H100.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, integradas) y en CPU de un solo nucleo para lotes pequenos.
- Despliegue: sentence-transformers (`SentenceTransformer("flower-computer/bekko-static-v1-slim-100k")`), crate Rust `encoders` con compilacion estatica, y cualquier runtime que cargue safetensors y replique el mean pooling.
- Latencia y throughput: no disponibles en la informacion proporcionada; por arquitectura, el coste es una media de vectores por frase, sin atencion cuadratica.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| bekko-static-v1-slim-100k | 102,4 M (tabla) | 1024 (Matryoshka 32-1024) | no disponible | MIT | Hugging Face + crate Rust |
| hotchpotch/bekko-static-embedding-v1 | 204,8 M (tabla) | 1024 (Matryoshka 32-1024) | no disponible | no disponible en la informacion | Hugging Face |
| bekko-static-v1-slim-50k | 51,2 M (tabla) | 1024 (Matryoshka 32-1024) | no disponible | MIT | Hugging Face |
| Modelos densos tipo transformer de ~100 M (p. ej. MiniLM) | ~22-118 M | 384-768 | 256-512 tokens | variable | Hugging Face |

Frente a un transformer denso de tamano comparable, este modelo evita el coste de atencion y de las capas FFN, a cambio de una calidad de retrieval inferior en tareas que requieren composicion sintactica. Frente a su modelo base, pierde entre 0,8 y 1,5 puntos de nDCG@10 y reduce el vocabulario y el tamano de tabla a la mitad.

## Limitaciones y advertencias

- Solo soporta las 25 lenguas listadas; el texto en otras lenguas se tokeniza a caracteres o `[UNK]` porque sus tokens especificos fueron eliminados.
- Al ser un embedding estatico, no modela orden de palabras ni negaciones mas alla de lo que captura el mean pooling; el rendimiento cae en tareas que dependen de la estructura sintactica.
- La poda de vocabulario introduce dano acumulado: las palabras que usaban tokens eliminados se re-tokenizan en piezas cuyos vectores fueron entrenados para otros contextos.
- Riesgo de alucinacion no aplica (no genera texto), pero si de falsos positivos en similitud por colisiones de vocabulario en dominios tecnicos con jerga fuera del corpus.
- La licencia MIT permite uso comercial, pero el modelo base declara una licencia no especificada en la informacion disponible; conviene verificar la cadena de licencias antes de produccion.
- No se reportan sesgos medidos; al heredar el espacio del modelo base y priorizar lenguas de benchmarks de retrieval, la cobertura de variedades dialectales y registros informales es desigual.
- El contexto maximo no esta documentado; frases largas se truncan o se promedian completas segun la configuracion de sentence-transformers, lo que puede diluir la senal.
- No es adecuado para generacion, razonamiento, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flower-computer/bekko-static-v1-slim-100k
- Modelo base: https://huggingface.co/hotchpotch/bekko-static-embedding-v1
- Coleccion de la familia slim: https://huggingface.co/collections/flower-computer/bekko-static-v1-slim-6aecc3d4969e7752c8a5074f
- Variante 75k: https://huggingface.co/flower-computer/bekko-static-v1-slim-75k
- Variante 50k: https://huggingface.co/flower-computer/bekko-static-v1-slim-50k
- Variante 32k: https://huggingface.co/flower-computer/bekko-static-v1-slim-32k
- Crate Rust `encoders`: https://crates.io/crates/encoders
- Repositorio del crate: https://github.com/flowercomputers/encoders
