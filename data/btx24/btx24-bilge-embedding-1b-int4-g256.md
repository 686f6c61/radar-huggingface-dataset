# BTX24/BTX24-Bilge-Embedding-1B-INT4-G256

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G256 es una cuantizacion de pesos a 4 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM y adaptado por BTX24. El modelo convierte texto en turco en vectores densos de 2048 dimensiones normalizados en L2, pensados para tareas de recuperacion de informacion, busqueda semantica y similitud entre textos. Su proposito es reducir drasticamente el espacio en disco y los requisitos de memoria del modelo original manteniendo la calidad de recuperacion.

La innovacion principal reside en el esquema de cuantizacion INT4 con grupos de 256 valores (G256): cada fila de una matriz de pesos comparte una unica escala FP16 por cada bloque de 256 elementos consecutivos, lo que reduce los ficheros de pesos a 614,22 MiB frente a los 2418,64 MiB de la version BF16, un 74,60% menos. Segun la model card, la similitud coseno media de los vectores de documento respecto a BF16 es de 0,971107, y en una prueba controlada de cuatro consultas el documento correcto quedo primero en todos los casos, igual que en BF16.

Es relevante ahora porque demuestra que la cuantizacion agresiva a 4 bits con agrupacion amplia es viable en modelos de embeddings sin perdida aparente de precision en tareas de recuperacion, lo que abarata el despliegue de busqueda semantica en turco en entornos con recursos limitados. El modelo esta etiquetado con la licencia bilge-community-1.0 y solo declara soporte para el idioma turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings, base Llama segun tags) |
| Parametros totales | 1B (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con grupos de 256 (G256), escalas FP16; pesos lineales y tabla de embeddings cuantizados, resto de tensores en precision original |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors con codigo personalizado (custom_code), requiere el modulo bilge_lowbit |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B es un transformer de aproximadamente 1000 millones de parametros orientado a la generacion de embeddings en turco. La version INT4-G256 no reentrena el modelo: aplica una cuantizacion post-entrenamiento de solo pesos sobre las capas lineales y la tabla de embeddings de tokens. Cada peso se mapea al nivel entero mas cercano entre -7 y +7 (15 niveles incluido el cero) almacenado en 4 bits, y cada bloque de 256 valores consecutivos de una fila de matriz comparte una unica escala FP16 calculada a partir del maximo valor absoluto del grupo. Una fila de 2048 columnas contiene por tanto 8 escalas.

En tiempo de inferencia, el runtime de PyTorch descomprime cada matriz lineal a coma flotante cuando es necesaria y, en la tabla de embeddings, solo materializa las filas efectivamente utilizadas, lo que reduce el pico de memoria. El resto de tensores no cuantizados se conservan en la precision del modelo fuente. La model card no detalla el volumen de datos de entrenamiento, la composicion del corpus ni si hubo fases de RLHF o DPO en el modelo original; esa informacion no esta disponible en el material proporcionado.

## Capacidades

- Generacion de embeddings de texto en turco: produce vectores de 2048 dimensiones normalizados en L2.
- Tareas de recuperacion de informacion: codificacion diferenciada por rol mediante el parametro `task` (`query` para consultas y `document` para documentos).
- Busqueda semantica y similitud coseno entre consultas y pasajes.
- Soporte de codificacion por lotes (listas de textos en una sola llamada).
- No soporta tool calling ni function calling: es un modelo de extraccion de caracteristicas, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al turco segun la metadata del modelo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en turco: indexar un corpus de documentos turcos con `task="document"` y codificar las consultas del usuario con `task="query"` para recuperar los pasajes mas relevantes por similitud coseno, aprovechando los 2048 dimensiones del vector.
- Atencion al cliente automatizada: tal como muestra la model card, el modelo distingue consultas como "Kargom hâlâ gelmedi, nerede?" del pasaje correcto sobre estado de envio, lo que permite enrutar tickets o sugerir articulos de ayuda en centros de soporte en turco.
- Motor de FAQ y bases de conocimiento: emparejar preguntas de usuarios con respuestas predefinidas en un corpus turco, con un coste de almacenamiento reducido gracias a los 614 MiB de pesos.
- Deduplicacion y agrupacion de textos: calcular similitud entre documentos turcos para detectar duplicados, noticias repetidas o contenido casi identico en pipelines de limpieza de datos.
- Recomendacion de contenido: generar embeddings de articulos, productos o entradas de blog en turco y recomendar items similares a partir del historial del usuario.
- Clasificacion y clustering no supervisado: usar los embeddings como caracteristicas de entrada para modelos de clasificacion ligera o algoritmos de clustering (k-means, HDBSCAN) sobre textos turcos.
- Despliegue en entornos con poca memoria: al ocupar 614 MiB en disco y descomprimir solo las matrices necesarias, es adecuado para servicios de recuperacion en contenedores con limites estrictos de RAM o en CPUs.

## Benchmarks y rendimiento

La model card incluye una prueba controlada de recuperacion en turco con cuatro consultas y cinco documentos, codificados con `task="query"` y `task="document"` respectivamente y ordenados por similitud coseno.

| Version | Pesos (MiB) | Documento correcto primero | Mismo primero que BF16 | Coseno consulta | Coseno documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418.64 | 4/4 | 4/4 | 1.000000 | 1.000000 | no disponible |
| INT4-G32 | 680.35 | 4/4 | 4/4 | 0.980242 | 0.983517 | 1.000000 |
| INT4-G64 | 642.57 | 4/4 | 4/4 | 0.976686 | 0.979425 | no disponible |
| INT4-G128 | 623.67 | 4/4 | 4/4 | 0.973203 | 0.976153 | 1.000000 |
| INT4-G256 | 614.22 | 4/4 | 4/4 | 0.969630 | 0.971107 | 1.000000 |

La propia model card advierte que se trata de una comprobacion pequena y que no se incluye una medicion completa sobre TQuAD ni SciFact-TR. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 614,22 MiB en disco; el pico de memoria depende de las matrices que se descomprimen en tiempo de ejecucion y del tamano de lote, pero el modelo completo en BF16 ocuparia unos 2,4 GiB, por lo que en INT4 el consumo deberia mantenerse por debajo de esa cifra.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia poder ejecutar el modelo; no se especifican modelos concretos en la documentacion.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090), aunque no se aportan mediciones especificas.
- Opciones de despliegue: el modelo requiere el runtime personalizado `bilge_lowbit` incluido en el repositorio, con `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Pesos |
|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT4-G256 | ~1B | no disponible | tr | bilge-community-1.0 | 614,22 MiB (INT4 G256) |
| Bilge-embedding-1B (BF16) | ~1B | no disponible | tr | bilge-community-1.0 | 2418,64 MiB |
| BTX24-Bilge-Embedding-1B-INT4-G32 | ~1B | no disponible | tr | bilge-community-1.0 | 680,35 MiB |
| BTX24-Bilge-Embedding-1B-INT4-G128 | ~1B | no disponible | tr | bilge-community-1.0 | 623,67 MiB |

La comparacion con modelos de embeddings de otros fabricantes (por ejemplo, familia E5, BGE o multilingual-e5) no esta disponible en la informacion proporcionada. Dentro de la propia familia, G256 ofrece el menor tamano de pesos (614,22 MiB) a costa de una similitud coseno ligeramente inferior frente a BF16 (0,971107 en documentos frente a 0,983517 de G32).

## Limitaciones y advertencias

- Solo soporta turco segun la metadata del modelo; su uso en otros idiomas no esta validado.
- La evaluacion publicada se limita a cuatro consultas y cinco documentos, insuficiente para garantizar calidad en produccion; no hay resultados en TQuAD ni SciFact-TR.
- La cuantizacion INT4 introduce una perdida medible de similitud coseno respecto a BF16 (0,971107 en documentos), que podria afectar a tareas de recuperacion de alta precision.
- Requiere codigo personalizado (`bilge_lowbit`) y una version concreta de `transformers` (4.57.1); no es compatible con runtimes estandar de inferencia.
- La licencia bilge-community-1.0 es de tipo "other": es imprescindible revisar los terminos del fichero LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- Riesgo de alucinacion no aplica en sentido estricto al ser un modelo de embeddings, pero los vectores pueden producir recuperaciones erroneas en dominios especializados o con jerga no vista durante el entrenamiento.
- El modelo no genera texto ni responde preguntas: cualquier caso de uso conversacional requiere un modelo generativo adicional.
- No se dispone de informacion sobre sesgos del modelo base ni sobre la composicion del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G256
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revision del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperacion (JSON): https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G256/blob/main/retrieval_results.json
