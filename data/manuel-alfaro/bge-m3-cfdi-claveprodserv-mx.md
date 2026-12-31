# manuel-alfaro/bge-m3-cfdi-claveprodserv-mx

## Resumen
`bge-m3-cfdi-claveprodserv-mx` es un modelo de embeddings especializado en la recuperación de la clave `c_ClaveProdServ` del catálogo de productos y servicios del CFDI 4.0 de México a partir de descripciones libres escritas por usuarios en facturas. Lo desarrolla el usuario de Hugging Face manuel-alfaro, y se construye mediante fine-tuning de `BAAI/bge-m3` sobre 215.000 pares de texto de factura y descripción oficial del catálogo del SAT.

El modelo resuelve un problema concreto del ecosistema de facturación electrónica mexicano: asignar una de las 52.513 claves del catálogo a una descripción escrita sin normalizar (mayúsculas, abreviaturas, errores). Su relevancia actual radica en que puede ejecutarse íntegramente en CPU sin GPU ni servicios externos, con una latencia medida de 126 ms por consulta (mediana) y un consumo de unos 3,5 GB de RAM incluyendo el catálogo codificado.

Arquitectura XLM-RoBERTa con 567.754.752 parámetros y vectores de 1024 dimensiones. Licencia MIT, que permite uso comercial sin restricciones. El modelo no es un producto oficial del SAT y la responsabilidad de la clave asignada recae en el contribuyente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, base BAAI/bge-m3) |
| Parametros totales | 567.754.752 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con un máximo de 64 tokens (textos cortos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (etiqueta `es` en la model card) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería sentence-transformers); repositorio de 2,3 GB |
| Dimension de embedding | 1024 |
| Similitud | Coseno (embeddings normalizados) |
| Prefijos de consulta | No usa (igual que bge-m3) |

## Arquitectura y entrenamiento
El modelo parte de `BAAI/bge-m3`, un encoder transformer multilingüe basado en XLM-RoBERTa, y se afina como modelo de similitud de frases mediante la librería sentence-transformers. Con 567,7 millones de parámetros, genera vectores densos de 1024 dimensiones y se entrena específicamente con textos cortos, hasta un máximo de 64 tokens.

Los datos de entrenamiento son públicos o sintéticos, sin datos de clientes, y están publicados en el dataset `manuel-alfaro/cfdi-claveprodserv-pares-mx`. El conjunto principal contiene 215.000 pares (texto de factura, descripción oficial), de los que 10.966 pares provienen de las palabras similares del catálogo del SAT excluyendo las frases usadas en los exámenes de evaluación. El modelo se entrenó con texto normalizado (minúsculas y espacios colapsados), por lo que la normalización es obligatoria en inferencia. No se documenta el uso de RLHF, DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de embeddings para similitud semántica entre descripciones de factura y descripciones oficiales de claves del catálogo CFDI 4.0.
- Recuperación (retrieval) sobre las 52.513 claves del catálogo del SAT con búsqueda exhaustiva por producto matricial.
- Clasificación de conceptos de factura en claves `c_ClaveProdServ` (top-k como sugerencias).
- Procesamiento de texto en español mexicano, incluyendo normalización de mayúsculas y espacios.
- Ejecución en CPU sin GPU con latencia media de 126 ms por consulta (p90 de 138 ms) y 6 ms para recuperar las 50 mejores claves.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso
- Sistemas de facturación electrónica: integración como componente de sugerencia de claves CFDI 4.0; el usuario escribe la descripción del concepto y el modelo devuelve las 50 claves más similares para que elija la correcta.
- Atención al cliente en despachos contables: sugerir claves a contribuyentes a partir de descripciones coloquiales, reduciendo el tiempo de búsqueda manual en el catálogo del SAT.
- Despliegue en servidores sin GPU: el modelo cabe en unos 3,5 GB de RAM incluyendo el catálogo codificado y se ejecuta en CPU (AMD Ryzen 7 7435HS con 6 hilos) con 126 ms por consulta, adecuado para pymes y entornos de facturación on-premise.
- Pipeline de validación y propuesta de claves: combinar el top-k recuperado con un modelo de lenguaje que decida la clave final, aprovechando la mejora del 46 % en la tasa de acierto en top-5 frente a bge-m3 sin afinar.
- Indexación con pgvector: almacenar los 205 MB de vectores del catálogo codificado en PostgreSQL con extensión pgvector para búsquedas integradas en la base de datos existente.
- Clasificación masiva de conceptos de facturas: procesar lotes de descripciones históricas para auditar o corregir claves asignadas en períodos anteriores.
- Actualización periódica del catálogo: recodificar las 52.513 claves (unos 22 minutos en CPU, una sola vez) cuando el SAT actualiza el catálogo, sin necesidad de reentrenar.

## Benchmarks y rendimiento
Clave exacta entre las primeras *k* sugerencias, búsqueda exacta sobre las 52.513 claves del catálogo usando solo la descripción oficial:

| Examen | Modelo | Top 1 | Top 5 | Top 50 |
|---|---|---|---|---|
| Conceptos reales de facturas (107) | bge-m3 | 15,0 % | 26,2 % | 57,0 % |
| Conceptos reales de facturas (107) | este modelo | 15,0 % | 38,3 % | 60,7 % |
| Sugerencias del SAT (148) | bge-m3 | 45,3 % | 69,6 % | 86,5 % |
| Sugerencias del SAT (148) | este modelo | 48,0 % | 78,4 % | 93,9 % |
| Palabras similares del SAT (1.958) | bge-m3 | 46,2 % | 64,2 % | 81,5 % |
| Palabras similares del SAT (1.958) | este modelo | 54,6 % | 72,3 % | 87,6 % |

Notas: la partición de conceptos reales de facturas no se publica porque contiene datos de clientes; el top 5 mejora 12 puntos con prueba de signos pareada p = 0,015 (top 10: 34,6 % → 46,7 %, p = 0,007). En la otra partición (133 casos) el resultado fue similar: top 5 31,6 % → 42,1 %, p = 0,007. El examen de palabras similares del SAT es más optimista que los otros dos porque el modelo vio otras palabras similares de las mismas claves durante el entrenamiento.

Rendimiento medido solo con CPU (AMD Ryzen 7 7435HS, limitado a 6 hilos):

| Operacion | Resultado |
|---|---|
| Codificar una consulta | 126 ms (mediana; p90 138 ms) |
| Buscar las 50 mejores entre 52.513 claves | 6 ms (producto matricial con NumPy, sin base vectorial) |
| RAM del proceso (modelo + catálogo codificado) | ~3,5 GB |
| Carga del modelo | ~5 s (una sola vez al arrancar) |
| Codificar el catálogo completo | ~22 min, una sola vez; se guarda (205 MB) |

## Requisitos de hardware
- VRAM: no aplica; el modelo está diseñado para ejecutarse íntegramente en CPU.
- RAM: ~3,5 GB para el proceso completo (modelo + catálogo codificado de 205 MB).
- GPU recomendadas: no se requiere GPU; si se dispone de ella (A100, H100, RTX 4090), puede acelerar la inferencia, pero no se documentan mediciones en GPU.
- Cabe en cualquier equipo con 4 GB de RAM disponible, incluidos portátiles comunes.
- Opciones de despliegue: sentence-transformers en Python, text-embeddings-inference, endpoints de Hugging Face, pgvector para almacenar los vectores, búsqueda exacta con NumPy.
- Latencia y throughput: 126 ms por consulta (mediana en CPU de 6 hilos); 6 ms para recuperar top-50. Latencia y throughput en GPU no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top 5 (conceptos reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bge-m3-cfdi-claveprodserv-mx | 567,7 M | 64 tokens en entrenamiento | 38,3 % | MIT | Hugging Face |
| BAAI/bge-m3 (sin afinar) | ~568 M | 8192 tokens (documentado en bge-m3) | 26,2 % | MIT | Hugging Face |
| Otros modelos de embeddings especializados en CFDI | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No mejora la primera opción (Top 1 igual a bge-m3 en conceptos reales de facturas: 15,0 %). El catálogo tiene claves hermanas casi idénticas (por ejemplo, 7 claves de "Uva emerald riesling": orgánica, congelada, en lata, etc.), y elegir la exacta requiere contexto que el texto no siempre aporta.
- No asignar la primera opción automáticamente; usar el modelo para mostrar opciones al usuario o proponer candidatas a un modelo de lenguaje que decida.
- Es obligatorio normalizar la entrada (minúsculas y colapsar espacios); los usuarios escriben en mayúsculas y el tokenizador fragmenta las palabras en pedazos sin sentido.
- No está afiliado al SAT; no es un producto oficial. La responsabilidad de la clave usada en una factura es del contribuyente y no sustituye la revisión de un contador.
- Limitado a textos cortos (máximo 64 tokens en entrenamiento).
- Los idiomas soportados no están disponibles más allá de la etiqueta `es` de la model card.
- La partición de evaluación con conceptos reales de facturas no se publica por contener datos de clientes; los resultados de ese examen no son verificables externamente.
- Uso comercial permitido por la licencia MIT, pero con la advertencia de responsabilidad tributaria mencionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/manuel-alfaro/bge-m3-cfdi-claveprodserv-mx
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Dataset de pares de entrenamiento: https://huggingface.co/datasets/manuel-alfaro/cfdi-claveprodserv-pares-mx
- Repositorio de la librería sentence-transformers: no disponible en la información proporcionada
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada
