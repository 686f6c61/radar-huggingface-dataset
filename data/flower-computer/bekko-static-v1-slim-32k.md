# flower-computer/bekko-static-v1-slim-32k

## Resumen

bekko-static-v1-slim-32k es un modelo de embeddings estaticos derivado de hotchpotch/bekko-static-embedding-v1 mediante poda de vocabulario. No es un transformer: se trata de una tabla de lookup de tokens seguida de mean pooling, con vectores de 1024 dimensiones y soporte Matryoshka de 32 a 1024 dimensiones. Lo desarrolla flower-computer y su proposito es ofrecer recuperacion semantica multilingue con una huella de memoria y computo minima, apta para entornos con recursos muy limitados.

La innovacion central es la reduccion del vocabulario WordPiece original de 200.000 tokens a 32.000, seleccionados por su utilidad para los 14 idiomas cubiertos (ingles, arabe, aleman, espanol, frances, italiano, japones, coreano, noruego, portugues, serbio, sueco, tailandes y vietnamita). Esto reduce el tamano del modelo en fp16 a unos 66 MB y elimina la necesidad de inferencia neuronal: la codificacion es una simple media de vectores de tabla.

Es relevante para desarrolladores que necesitan busqueda semantica embebida en aplicaciones, sin GPU y sin dependencias de Python en tiempo de ejecucion, gracias a su integracion con el crate de Rust `encoders`. El coste es una perdida de calidad de recuperacion respecto al modelo fuente, cuantificada en los benchmarks NanoBEIR publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding estatico (lookup de tokens + mean pooling, sin transformer) |
| Parametros totales | 32.768.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int16 (por defecto en el crate), float32; truncado Matryoshka a 512, 256, 128 y 64 dimensiones |
| Idiomas soportados | en, ar, de, es, fr, it, ja, ko, no, pt, sr, sv, th, vi (14 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers); integracion compilada en Rust via crate `encoders` |

## Arquitectura y entrenamiento

El modelo no contiene capas de atencion ni feed-forward: es una tabla de embeddings de tokens de 32.000 entradas por 1024 dimensiones. La codificacion de una frase consiste en tokenizar con WordPiece, buscar el vector de cada token y promediarlos (mean pooling). El soporte Matryoshka permite truncar el vector resultante a anchos menores (512, 256, 128, 64) con perdida gradual de calidad, lo que facilita el almacenamiento y la comparacion a gran escala.

No se entrena desde cero: hereda los pesos del modelo base hotchpotch/bekko-static-embedding-v1 y aplica una poda de vocabulario guiada por una metrica de dano esperado. Para cada token se calcula utilidad(t) = frecuencia en corpus × norma de la diferencia entre el vector de t y la suma de vectores de las piezas a las que se re-tokenizaria al eliminarlo. El proceso se ejecuta en rondas (se descarta el 10 % menos util, se re-tokeniza y se re-puntua), con frecuencias derivadas de WebFAQ-v2 y Wikipedia (peso igual por idioma, ingles ×3). Se conservan siempre los tokens especiales y todos los caracteres individuales presentes en el corpus, de modo que el texto en los idiomas cubiertos nunca degrada a `[UNK]`. No se dispone de informacion sobre RLHF, DPO ni datos de ajuste adicionales.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) para clasificacion, clustering y deduplicacion de textos.
- Recuperacion multilingue en 14 idiomas, incluidos arabe, japones, coreano, tailandes y vietnamita.
- Soporte Matryoshka: un mismo modelo produce vectores de 1024, 512, 256, 128 o 64 dimensiones.
- Cuantizacion a int8 e int16 en la implementacion Rust, con salida equivalente a la de sentence-transformers.
- Sin prompts ni prefijos: consultas y documentos se codifican de la misma forma.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un codificador de embeddings.
- No soporta vision ni audio.

## Casos de uso

- Busqueda semantica embebida en aplicaciones de escritorio o moviles: el modelo pesa 66 MB en fp16 y puede compilarse dentro del binario con el crate `encoders`, eliminando descargas en tiempo de ejecucion y dependencias de Python.
- Deduplicacion y clustering de documentos a gran escala: los vectores de 64 o 128 dimensiones permiten almacenar millones de embeddings en memoria y calcular similitudes con producto escalar a bajo coste.
- Recuperacion aumentada (RAG) en entornos sin GPU: al no requerir inferencia neuronal, la codificacion de consultas y fragmentos se ejecuta en CPU con latencia de microsegundos por frase.
- Filtrado multilingue de contenidos: cubre 14 idiomas con un unico modelo, util para moderacion o enrutado de tickets en ingles, espanol, aleman, arabe o japones, entre otros.
- Sistemas de recomendacion de articulos o productos: la similitud entre descripciones y el historial del usuario se calcula con embeddings de 256 dimensiones, reduciendo el coste de almacenamiento un 75 % respecto a 1024.
- Busqueda en bases de datos vectoriales con restricciones de memoria: la cuantizacion int8 reduce la tabla a una cuarta parte del tamano fp32, adecuada para indices en dispositivos con RAM limitada.
- Prototipado rapido de pipelines de NLP: la API de sentence-transformers permite integrar el modelo en pocas lineas para tareas de similitud y recuperacion antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Resultados de nDCG@10 × 100 a 1024 dimensiones, publicados por el autor:

| Modelo | Vocabulario · tamano fp16 | Idiomas | NanoBEIR-en | MNanoBEIR | NanoMIRACL |
|---|---|---:|---:|---:|---:|
| hotchpotch/bekko-static-embedding-v1 (fuente) | 200k · 410 MB | 40 | 53,71 | 43,71 | 68,03 |
| bekko-static-v1-slim-100k | 100k · 205 MB | 25 | 52,91 | 42,98 | 66,53 |
| bekko-static-v1-slim-75k | 75k · 154 MB | 25 | 52,09 | 42,15 | 64,51 |
| bekko-static-v1-slim-50k | 50k · 102 MB | 25 | 50,22 | 40,37 | 61,35 |
| **bekko-static-v1-slim-32k** | 32k · 66 MB | 14 | 49,31 | 39,86 | 49,25 |

Rendimiento segun el ancho de embedding (nDCG@10 × 100):

| Modelo | 1024 dim | 512 dim | 256 dim | 128 dim | 64 dim |
|---|---:|---:|---:|---:|---:|
| NanoBEIR-en (32k) | 49,31 | 48,39 | 46,16 | 42,53 | 36,51 |
| MNanoBEIR (32k) | 39,86 | 38,88 | 36,85 | 33,12 | 27,50 |
| NanoMIRACL (32k) | 49,25 | 48,60 | 47,19 | 44,10 | 36,47 |

La caida mas pronunciada se produce en NanoMIRACL (68,03 a 49,25), porque ese benchmark incluye idiomas que el modelo de 32k descarta. En NanoBEIR-en la perdida respecto al fuente es de 4,4 puntos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier configuracion; el modelo en fp16 ocupa unos 66 MB y en int8 aproximadamente 16 MB.
- GPU: no requiere GPU. Puede ejecutarse en CPU con latencia de microsegundos por frase al ser un lookup de tabla y un promedio.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090) e incluso en dispositivos embebidos o moviles.
- Despliegue: sentence-transformers (Python), crate `encoders` de Rust con compilacion en tiempo de build, y cualquier runtime que cargue safetensors. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no se publican cifras concretas; al no haber operaciones matriciales por token, el coste dominante es la tokenizacion y el promedio de vectores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | NanoBEIR-en |
|---|---|---:|---:|---|---:|
| bekko-static-v1-slim-32k | 32,8 M | no disponible | 14 | MIT | 49,31 |
| bekko-static-v1-slim-50k | no disponible (50k vocab) | no disponible | 25 | MIT | 50,22 |
| bekko-static-v1-slim-100k | no disponible (100k vocab) | no disponible | 25 | MIT | 52,91 |
| hotchpotch/bekko-static-embedding-v1 | no disponible (200k vocab) | no disponible | 40 | no disponible | 53,71 |

La comparativa con codificadores transformer (por ejemplo, familia E5 o BGE) no esta disponible en la informacion proporcionada; la diferencia cualitativa es que aquellos requieren inferencia neuronal y este modelo no.

## Limitaciones y advertencias

- Solo soporta los 14 idiomas indicados; el texto en otros idiomas se tokeniza a caracteres o `[UNK]` porque sus piezas de escritura fueron eliminadas.
- La calidad de recuperacion es inferior a la del modelo fuente: 49,31 frente a 53,71 en NanoBEIR-en y 49,25 frente a 68,03 en NanoMIRACL.
- Al ser un modelo estatico, no captura contexto posicional ni interacciones entre tokens mas alla del promedio; el orden de las palabras no influye en el embedding.
- No genera texto ni razona: no es adecuado para tareas generativas, agentes o tool calling.
- Riesgo de alucinacion no aplica en sentido generativo, pero la similitud semantica puede producir falsos positivos en textos con vocabulario compartido y significado distinto.
- La licencia MIT permite uso comercial sin restricciones conocidas; no se indican clausulas adicionales.
- No se publican datos sobre sesgos; al derivar de un corpus web (WebFAQ-v2 y Wikipedia), puede heredar sesgos de esas fuentes.
- La longitud de contexto no esta documentada; el truncado de secuencias depende de la implementacion de sentence-transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flower-computer/bekko-static-v1-slim-32k
- Modelo base: https://huggingface.co/hotchpotch/bekko-static-embedding-v1
- Coleccion de la familia slim: https://huggingface.co/collections/flower-computer/bekko-static-v1-slim-6aecc3d4969e7752c8a5074f
- Crate de Rust `encoders`: https://crates.io/crates/encoders
- Repositorio del crate: https://github.com/flowercomputers/encoders
