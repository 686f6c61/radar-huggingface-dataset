# Apostate-Research/Apostate-Concordance-0.6B

## Resumen

Apostate-Concordance-0.6B es un modelo de embeddings de 0,6 mil millones de parámetros (595.776.512 pesos según los metadatos del Hub), desarrollado por Apostate-Research, que parte del modelo base Qwen/Qwen3-Embedding-0.6B mediante fine-tuning. Su propósito es la recuperación semántica sobre archivos estructurados pequeños, como colecciones de notas o fichas: dada una pregunta en lenguaje natural, el encoder localiza la línea que contiene la respuesta. Se distribuye en safetensors, en precisión BF16, con dimensión de salida de 1.024 y un límite de entrada de 512 tokens (incluida la instrucción de consulta).

El modelo se enmarca en una línea de trabajo experimental del autor centrada en la reproducibilidad del proceso de entrenamiento: se ha modificado una única matriz (la proyección de salida del último MLP, de 1.024 x 3.072) y se han verificado los 310 tensores restantes, que permanecen sin cambios. El repositorio incluye además un índice de 1.788 notas, comandos de búsqueda y calibración sobre datos propios, y herramientas para reconstruir y comprobar el modelo de forma independiente.

Su relevancia es acotada pero precisa: cubre el caso de uso de RAG y búsqueda local con requisitos de privacidad y de auditabilidad del entrenamiento. No pretende competir en benchmarks generales de embeddings, sino servir como caso de estudio reproducible de una técnica de fine-tuning con el resto del modelo congelado. El autor lo declara explícitamente experimental: incumple su propia regla registrada de recomendación, por lo que no debe emplearse como componente crítico sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), encoder de embeddings con pooling del token final |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada máxima, incluida la instrucción de consulta |
| Tipos de cuantizacion | no disponible (distribución en BF16; las pruebas del autor usan float32 en inferencia) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-Embedding-0.6B en la revisión 97b0c614. El fine-tuning se limita a la proyección de salida del último MLP (una matriz de 1.024 x 3.072); los otros 309 tensores se conservan intactos. Para entrenar esa matriz sin recalcular el resto, el autor cachea las entradas del último MLP y el residual, y optimiza directamente. Se realizaron 40 pasos de AdamW con tamaño de lote completo, tasa de aprendizaje 4e-4, weight decay 0,01 y logits de coseno escalados por 40. Los pesos resultantes se guardaron en BF16. En 64 entradas retenidas, el encoder recargado reprodujo el cálculo cacheado con un error inferior a 0,000001 por coordenada.

En inferencia se segue el esquema original de Qwen: prefijo de consulta de Qwen, padding a la izquierda, pooling en el token final, inferencia en float32 y normalización L2. El autor advierte de que otras opciones de carga o de batching pueden alterar las puntuaciones. El directorio de entrenamiento contiene los ficheros fit.py, restore.py y lookup.py, además de la matriz suelta down.safetensors de 6,29 MB para reconstruir el modelo a partir del base fijado y verificar su SHA-256. No se documentan datos de RLHF ni DPO.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de pasajes.
- Búsqueda sobre archivos propios: indexación de notas (una por línea) y calibración de reglas de recuperación (máxima similitud coseno o margen sobre el segundo candidato).
- Modo de consulta con prompt_name="query" y generación de vectores normalizados L2.
- Recuperación en inglés y chino, con ejemplos de calibración en cada idioma de interés.
- Exclusión temporal de líneas (--without) y diagnóstico de candidatos (--show-best) para auditar fallos del retrievador.
- Coincidencia exacta de nombre (--same-name) contra metadatos del archivo incluido: rechaza iniciales, nombres múltiples o grafías alternativas y no comprueba el campo.
- Lookup exacto independiente (lookup.py) sin modelo, basado en vocabulario conocido y una disposición de dos líneas.
- Ejecución local con Hugging Face Hub, sentence-transformers y Transformers; no requiere código remoto (trust_remote_code=False).
- Compatibilidad declarada con text-embeddings-inference y endpoints.
- Sin soporte documentado de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda en archivos personales pequeños: indexar notas en mine.txt (una por línea) y consultar con search.py ask; el tool guarda huellas y vectores en un safetensors y reconstruye el índice cuando el texto o el encoder cambian. Adecuado por su ejecución completamente local y su ventana de 512 tokens.
- Auditoría de fallos de recuperación: usar --without para excluir una línea y --show-best para inspeccionar el candidato más cercano aun cuando el resultado sea nulo. Es el patrón con el que el autor demuestra que al retirar un registro el encoder responde con otra persona (John M. Martinis frente a Harry Martinson).
- Calibración de umbrales de RAG: el comando index evalúa dos reglas de decisión (similitud máxima y margen sobre el segundo) con ejemplos anotados línea a línea, y almacena la regla elegida junto al índice. Útil para fijar umbrales con datos propios antes de integrar un retrievador.
- Verificación de nombres en registros estructurados: --same-name exige coincidencia exacta de nombre con los metadatos del archivo incluido de 1.788 notas; encaja en controles de calidad de fichas y listados.
- Reconstrucción reproducible de checkpoints: descargar el base en la revisión fijada, aplicar restore.py con down.safetensors y comprobar SHA-256, lo que permite auditar qué cambió en el modelo respecto al original.
- Experimentación con fine-tuning selectivo: reutilizar las features publicadas en el dataset concordance-sources y fit.py para entrenar de forma independiente la proyección del último MLP; sirve como plantilla para actualizar un encoder de ~0,6B con un coste computacional reducido.
- Integración en servicios de embeddings: cargar con SentenceTransformer (model_kwargs={"dtype": "float32"}) y exportar vectores en float32 normalizados para pipelines de búsqueda o endpoints compatibles con TEI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una verificación numérica: en 64 entradas retenidas, el encoder recargado reproduce el cálculo cacheado con un error inferior a 0,000001 por coordenada. Indica también que el modelo encontró más notas útiles en el umbral elegido, pero devolvió coincidencias no respaldadas, y que no superó la regla de recomendación registrada (PROTOCOL.md).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 595,8 millones de parámetros, en BF16 el peso ocupa aproximadamente 1,19 GB, y en float32 (el modo usado en las pruebas del autor) en torno a 2,4 GB, más el margen de activaciones.
- GPU recomendadas: no especificadas. Cualquier GPU con al menos 3 GB de VRAM y soporte de BF16 o FP32 es suficiente por tamaño.
- Cabe en GPU de consumo: sí, por tamaño de pesos; el autor no indica modelos concretos.
- Opciones de despliegue: sentence-transformers y Transformers; compatibilidad declarada con text-embeddings-inference y endpoints; los scripts de búsqueda (search.py, lookup.py) funcionan en Python 3.11 o superior sin código remoto. no disponible.
- Latencia y throughput: no disponible. La limitación documentada es la longitud de entrada de 512 tokens, y la construcción de índices escanea toda la colección en memoria y está pensada para archivos pequeños.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apostate-Concordance-0.6B | 595.776.512 | 512 tokens | no disponible (experimental; falla su regla de recomendación) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros encoders de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente a su modelo base, Qwen/Qwen3-Embedding-0.6B: 1 matriz de 1.024 x 3.072 modificada (6,29 MB), 309 tensores idénticos y datos de benchmark no disponibles.

## Limitaciones y advertencias

- Cualquier cifra de benchmark o de rendimiento general está ausente; la model card advierte de que el modelo devuelve coincidencias no respaldadas y no supera su propia regla de recomendación.
- Para archivos estructurados donde ya se conoce el nombre y el campo, el autor recomienda el lookup exacto (lookup.py) en lugar del modelo.
- La búsqueda --same-name puede rechazar iniciales, nombres múltiples o grafías alternativas, y no comprueba el campo.
- Idiomas limitados a inglés y chino; no se documenta comportamiento en castellano ni en otros idiomas.
- Límite de 512 tokens por entrada, incluida la instrucción de consulta; además, se exigen al menos tres notas y un máximo de 512 tokens, y la construcción del índice escanea toda la colección en memoria (pensada para archivos pequeños).
- La carga o el batching distintos de los documentados (prefijo de query de Qwen, padding a la izquierda, pooling del token final, float32, normalización L2) pueden modificar las puntuaciones.
- El índice almacena huellas y vectores del texto original y debe tratarse como privado, igual que las notas; debe reconstruirse si cambian el texto, el orden o el encoder.
- Licencia Apache 2.0, sin restricciones documentadas de uso comercial, pero con la condición de mantener avisos y atribución.
- Creado y actualizado el mismo día, con 0 descargas y 0 likes: no hay evidencia de uso ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Apostate-Research/Apostate-Concordance-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Dataset de fuentes: https://huggingface.co/datasets/Apostate-Research/concordance-sources
- Features de entrenamiento: https://huggingface.co/datasets/Apostate-Research/concordance-sources/tree/1bc5f56b844189159c233c033db15c9a37b0c480/features
- Demo: https://huggingface.co/spaces/Apostate-Research/Concordance
- Tests y resultados: https://apostate.sh/research/concordance/
- Código: https://github.com/amiriteorg/apostate/tree/main/research/concordance
- Protocolo de recomendación: https://github.com/amiriteorg/apostate/blob/cd74f1fdfc4504866f20ac83a048f57a9ca566d2/research/concordance/PROTOCOL.md
- Matriz suelta: https://github.com/amiriteorg/apostate/blob/main/research/concordance/down.safetensors
- Wikipedia sobre apostasy: https://en.wikipedia.org/wiki/Apostasy
