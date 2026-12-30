# LocalMode-AI/multilingual-e5-small-compact

## Resumen

multilingual-e5-small-compact es una version cuantizada y compacta del modelo de embeddings intfloat/multilingual-e5-small, publicada por LocalMode-AI. Se trata de un modelo encoder de tipo BERT (feature-extraction) que genera vectores de 384 dimensiones para busqueda semantica, recuperacion de informacion y reranking multilingue en 12 idiomas.

El objetivo concreto es llevar la busqueda semantica al navegador: la build habitual de 8 bits pesa 135,4 MB (modelo mas tokenizer), mientras que esta version ocupa 49,9 MB. La reduccion se consigue sin reentrenar el modelo, mediante un vocabulario reducido a 108.507 tokens, una tabla de embeddings en 4 bits por bloques de 64 valores y pesos de atencion y feed-forward en 8 bits dinamicos, todo con operaciones estandar de ONNX compatibles con WebAssembly.

Es relevante ahora porque permite ejecutar embeddings multilingues en cliente (WebGPU y WebAssembly) con Transformers.js, sin servidor de inferencia, y manteniendo compatibilidad practicamente total con indices ya construidos con el modelo original, de modo que no hace falta volver a vectorizar los documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (feature-extraction), pooling por media y normalizacion L2 |
| Parametros totales | 63.306.752 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (evaluado principalmente hasta 256 tokens) |
| Tipos de cuantizacion | Embeddings en 4 bits (bloques de 64 valores); capas de atencion y feed-forward en 8 bits dinamico; pesos full-precision disponibles en safetensors (253 MB) |
| Idiomas soportados | 12: en, es, fr, de, pt, it, ru, ar, hi, zh, ja, ko |
| Licencia | MIT |
| Formato de pesos | ONNX (transformers.js, WebGPU/WebAssembly), safetensors |
| Dimension de embedding | 384 |
| Tamano de descarga | 49,9 MB (46,0 MB modelo + 3,9 MB tokenizer) frente a 135,4 MB de la build habitual de 8 bits |
| Modelo base | intfloat/multilingual-e5-small (relacion: quantized) |

## Arquitectura y entrenamiento

Arquitectura transformer encoder derivada de intfloat/multilingual-e5-small, orientada a extraccion de features con pooling por media y normalizacion. No se ha realizado ningun entrenamiento: las capas transformer son las del modelo original. Las modificaciones se aplican en tres puntos: reduccion del vocabulario de 250.037 a 108.507 piezas a partir de conteos en FineWeb y FineWeb-2, equalizando la cobertura por idioma al 99,8% del texto corrientes y partiendo las palabras raras en subtokens mas pequenos; almacenamiento de la tabla de embeddings en 4 bits por bloques de 64 valores usando solo operaciones estandar de ONNX para mantener compatibilidad con WebAssembly; y cuantizacion dinamica a 8 bits de los pesos de atencion y feed-forward.

El resultado es un modelo que conserva la geometria del espacio de embeddings del original: segun el autor, buscar vectores de documentos generados con el modelo original usando consultas de esta version cambia la puntuacion media en menos de 0,2 puntos en todas las filas medidas. No hay informacion sobre decodificacion especulativa ni mecanismos de atencion lineal, ya que el modelo no es autoregresivo.

## Capacidades

- Generacion de embeddings de 384 dimensiones para extraccion de features.
- Busqueda semantica y recuperacion de informacion (retrieval) multilingue en 12 idiomas.
- Reranking de resultados de recuperacion.
- Comparacion de similitud entre textos mediante coseno (el autor recomienda usar `query: ` en ambos textos para comparar textos similares).
- Convencion de prefijos obligatoria: `query: ` para consultas y `passage: ` para documentos.
- Ejecucion en navegador con Transformers.js sobre WebGPU y WebAssembly.
- Compatibilidad con indices existentes creados con intfloat/multilingual-e5-small, sin reindexar.
- Integracion con Sentence Transformers (Python) usando los pesos full-precision, y con LocalMode mediante `transformers.embedding(..., { quantized: true })`.
- No es un modelo generativo: no soporta chat, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en aplicaciones web sin backend de inferencia: el modelo cabe en 49,9 MB y se ejecuta en WebAssembly o WebGPU via Transformers.js, por lo que una PWA puede vectorizar consultas en el cliente y buscar sobre un indice alojado en un fichero estatico.
- Recuperacion multilingue sobre documentacion de producto: una misma consulta en castellano puede recuperar pasajes en ingles, aleman o japones, aprovechando los 12 idiomas con cobertura equivalente y vectores de 384 dimensiones.
- Reranking de resultados de un buscador hibrido (BM25 mas vectores): los scores de MIRACL reranking (67,96 en la version compacta frente a 67,69 del original) indican que sirve como etapa de reordenacion sobre candidatos cortos de hasta 256 tokens.
- Asistente de soporte dentro de la propia pagina: indexar preguntas frecuentes y tickets historicos con `passage: ` y buscar con `query: ` directamente en el navegador, sin enviar el contenido del usuario a un servidor.
- Extension de navegador para clasificacion y agrupacion ligera de contenido: dado el coste de ejecucion (33 ms por texto en WebAssembly en Chromium 149), permite procesar lotes pequenos de textos del usuario en local.
- Migracion sin reindexado de sistemas existentes: los indices construidos con intfloat/multilingual-e5-small siguen siendo validos con menos de 0,2 puntos de variacion media, lo que permite cambiar a la build compacta sin reprocesar un corpus completo.
- Recomendacion por similitud entre articulos o notas: usar `query: ` en ambos textos y comparar cosenos relativos entre candidatos para ordenar articulos relacionados en un lector RSS o gestor de notas.
- Despliegue en entornos con memoria limitada (microservicios, edge, funciones serverless): inferencia sobre CPU con ONNX sin requisitos de acelerador dedicado.

## Benchmarks y rendimiento

nDCG@10 (de 0 a 100, mayor es mejor) promediado por idioma, con los mismos textos cortados a 256 tokens.

| Benchmark | Original | Este modelo | Diferencia |
|---|---|---|---|
| NanoBEIR, 5 datasets, 9 idiomas | 57,21 | 56,99 | -0,21 |
| MIRACL reranking, 10 idiomas | 67,69 | 67,96 | +0,27 |
| NanoBEIR, 5 datasets adicionales, 9 idiomas | 53,28 | 53,20 | -0,08 |
| MIRACL reranking, otras consultas, 10 idiomas | 69,57 | 69,56 | -0,02 |

Segun el autor, la mayor caida en un solo idioma en cualquier fila fue de 1,2 puntos y las diferencias medias estan dentro del rango esperable por azar. Con un indice preexistente del modelo original y consultas de este modelo, la puntuacion media cambia menos de 0,2 puntos en todas las filas.

Rendimiento de idiomas fuera de la cobertura de 12 (nDCG@10 en reranking de MIRACL, 50 consultas por idioma):

| Idioma | Original | Este modelo |
|---|---|---|
| Telegu | 88,3 | 11,4 |
| Bengalí | 72,0 | 8,8 |
| Tailandes | 83,5 | 24,3 |
| Persa | 62,2 | 47,2 |
| Suajili | 79,4 | 67,7 |
| Fines | 82,5 | 76,9 |
| Indonesio | 50,6 | 45,8 |
| Yoruba | 77,1 | 78,4 |

Latencia por texto (mediana, un texto cada vez, Mac con Apple silicon):

| Motor del navegador | WebAssembly | WebGPU |
|---|---|---|
| Chromium 149 | 33 ms | 79 ms |
| WebKit 26.5 | 71 ms | no probado |
| Firefox 151 | 380 ms | no probado |

La build habitual de 8 bits rinde aproximadamente a la misma velocidad en los tres motores, por lo que la mejora de esta version es el tamano de descarga, no el tiempo por texto.

## Requisitos de hardware

- Inferencia en CPU: el modelo ONNX cuantizado (46 MB) se ejecuta solo con CPU; no se han publicado requisitos minimos de RAM.
- Navegador: WebAssembly funciona sin aceleracion; WebGPU con `{ device: 'webgpu' }` como tercer argumento de `pipeline`. En textos cortos uno a uno, WebAssembly fue mas rapido que WebGPU en las pruebas del autor (33 ms frente a 79 ms en Chromium 149).
- GPUs recomendadas: no se han publicado recomendaciones especificas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Ejecucion en consumer GPU: si, cabe en cualquier GPU consumer y en CPU, al tratarse de un encoder de 63,3 M de parametros; no hay cifras de VRAM publicadas.
- Opciones de despliegue: Transformers.js (navegador y Node), LocalMode via `@localmode/core` y `@localmode/transformers`, Sentence Transformers en Python con los pesos full-precision (253 MB), y text-embeddings-inference segun las etiquetas del repositorio.
- Latencia y throughput: 33 ms por texto en WebAssembly/Chromium 149; 71 ms en WebKit 26.5; 380 ms en Firefox 151. No se han publicado cifras de throughput por lotes.
- Compatibilidad de navegadores: Safari se probo mediante WebKit de Playwright, no en el navegador publicado; telefonos no probados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| LocalMode-AI/multilingual-e5-small-compact | 63.306.752 | 512 tokens | 384 | 12 | MIT | Build compacta, 49,9 MB de descarga, ONNX y safetensors |
| intfloat/multilingual-e5-small (original) | 118 M aprox. (no disponible en detalle) | 512 tokens | 384 | 100 idiomas segun la ficha del modelo base | MIT | Mejor cobertura idiomatica; base de esta version |
| Build habitual de 8 bits en navegador (referencia del autor) | Mismo base | 512 tokens | 384 | 12 segun el recorte | MIT | 135,4 MB de descarga, misma velocidad que la compacta |

No se han publicado en la informacion disponible comparativas directas contra otros modelos de embeddings multilingues (por ejemplo, familia bge-m3 o paraphrase-multilingual) con sus cifras.

## Limitaciones y advertencias

- No debe usarse con idiomas fuera de los 12 soportados: las caidas medidas son severas en telegu (88,3 a 11,4), bengali (72,0 a 8,8) y tailandes (83,5 a 24,3). Para otros idiomas, el autor recomienda usar el modelo original.
- Las puntuaciones de similitud se concentran entre 0,7 y 1,0, igual que en el original: hay que comparar puntuaciones entre si y no aplicar umbrales fijos como 0,5.
- Las evaluaciones se hicieron con textos de hasta 256 tokens; el limite es de 512, y en 96 textos de longitud cercana al limite la similitud coseno media respecto al original fue de 0,997 o superior en todos los idiomas.
- Es obligatorio prefijar `query: ` o `passage: `; usar mal el prefijo degrada la calidad de recuperacion.
- Riesgo de alucinacion: no aplica a generacion, pero los embeddings no recuperan informacion por si mismos; la calidad del sistema depende del filtrado de los resultados recuperados.
- Hereda los sesgos del modelo original y de sus datos de entrenamiento; no se ha realizado ninguna mitigacion adicional.
- Sin pruebas en telefonos y con Safari probado solo mediante WebKit de Playwright, por lo que no hay garantias sobre navegadores moviles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un modelo recien publicado, sin validacion independiente conocida.
- Licencia MIT: permite uso comercial siempre que se conserve el aviso de copyright y la licencia; conviene verificar las condiciones del modelo base si se combinan componentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LocalMode-AI/multilingual-e5-small-compact
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- LocalMode: https://localmode.dev
- Paper citado en las etiquetas: https://arxiv.org/abs/2402.05672
- Dataset de entrenamiento del vocabulario (FineWeb): https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de entrenamiento del vocabulario (FineWeb-2): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
