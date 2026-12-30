# Gabriel/sv-embed-saga-v2-onnx

## Resumen

Gabriel/sv-embed-saga-v2-onnx es una conversión cuantizada a ONNX del modelo de embeddings naiss-se/sv-embed-saga-v2, un modelo de similitud de frases orientado a sueco, danés, noruego e inglés. Lo publica el usuario Gabriel con licencia Apache 2.0, derivado del trabajo de Birger Moëll y NAISS sobre el modelo original, que a su vez se construye sobre saga-embed_v1 de Niclas Hertzberg. No se reentrena nada en esta versión: el autor del repo ONNX se limita a cuantizar los pesos y a empaquetar en el grafo las operaciones de pooling, agregación y normalización.

La publicación es relevante porque reduce el modelo de unos 1.6 GB en precisión completa a unos 260 MB en cuantización de 4 bits (bloques de 32), lo que permite ejecutar búsqueda semántica directamente en navegador (ONNX Runtime Web con WebGPU) o en CPU con apenas unos cuantos hilos. El modelo está pensado para búsqueda por significado en documentos históricos en sueco antiguo, empleado por el proyecto RA-ATR del AI-Riksarkivet.

La arquitectura es la del modelo base (no detallada en la información disponible), una variante de embeddings con dimensiones Matryoshka de 1024, reducibles a 512 o 256 reescalando a norma unitaria. El contexto y el número de parámetros totales del modelo base no se indican en la información consultada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (derivado de naiss-se/sv-embed-saga-v2); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base es un encoder de frases) |
| Tipos de cuantizacion | Int8/4 bits en bloques de 32 para pesos de multiplicaciones matriciales y tabla de embeddings (fichero model_q4.onnx, 260 MB) |
| Idiomas soportados | sv (sueco), da (danes), no (noruego), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_q4.onnx) con tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (número de capas, dimensiones de atención, mecanismo exacto). Se sabe que el modelo base pertenece a la familia de modelos de embeddings de frases de NAISS (Suecia), constructores sobre darkasago/saga-embed_v1, un modelo de embeddings de texto en sueco. El repo ONNX aplica una cuantización de tipo bloque de 4 bits sobre las matrices más pesadas (proyecciones lineales y tabla de embeddings), manteniendo en el grafo el pooling por media, la agregación de las tres últimas capas y la normalización a norma L2, de modo que la salida ya está lista para similitud coseno.

No hay datos sobre volumen de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) o procedimiento de optimización del modelo base; la conversión ONNX no introduce ningún reentrenamiento ni ajuste fino. La innovación destacable es la inclusión en el grafo ONNX de las operaciones de pooling y normalización, más la cuantización a 4 bits en bloques de 32, que permite cargar el modelo en entornos con poca memoria (navegador o CPU doméstico).

## Capacidades

- Generación de embeddings de frases en sueco, danés, noruego e inglés (similitud coseno y búsqueda semántica).
- Matryoshka: la salida de 1024 dimensiones puede truncarse a 512 o 256 y reescalarse a norma unitaria, reduciendo el coste de almacenamiento y búsqueda.
- Salida normalizada (float32, forma [b, 1024]) lista para producto punto o similitud coseno.
- Funcionamiento sin prefijos especiales entre pregunta y pasaje ("questions and passages need no prefix").
- Ejecución en navegador mediante ONNX Runtime Web (WebGPU) o en CPU con ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo estrictamente de embeddings.

## Casos de uso

- Búsqueda semántica en archivos históricos suecos: el modelo se emplea en el proyecto RA-ATR del AI-Riksarkivet para localizar pasajes relevantes por significado en documentos en sueco antiguo, con resultados superiores a BM25 en 1.421 pasajes de unas 70 palabras.
- Búsqueda de documentos en el navegador sin servidor: gracias a la cuantización a 4 bits (260 MB) y a ONNX Runtime Web con WebGPU, se puede cargar en una página y responder consultas de similitud localmente.
- Aplicaciones multilingües nórdico-inglés: al cubrir sv, da, no y en, sirve para sistemas de preguntas y respuestas y búsqueda entre países nórdicos.
- Recuperación aumentada (RAG) en corpus pequeños con latencia baja: 0.02 s por pasaje con WebGPU en GPU potente (8 pasajes a la vez) y 1.3 s en CPU de cuatro hilos, datos publicados en la model card.
- Indexación y deduplicación de textos: los embeddings truncados a 256 dimensiones abaratan el índice y permiten búsqueda aproximada con memoria reducida.
- Clasificación por similitud (cero shot): calcular la similitud entre un texto y etiquetas textuales para categorizar sin entrenamiento adicional.
- Recuperación combinada texto + semántica: la model card muestra un modo híbrido con BM25 ("words together") que sube la tasa de relevantes en top-10 a 31 (frente a 29 del modelo solo).

## Benchmarks y rendimiento

La model card publica un benchmark interno sobre 1.421 pasajes de unas 70 palabras en sueco antiguo y 42 preguntas en sueco actual, midiendo frecuencia de aparecer en primer lugar, top-3 y top-10:

| Metodo | Top-1 | Top-3 | Top-10 |
|---|---|---|---|
| Solo palabras (BM25 sobre partes de palabras) | 12 | 15 | 29 |
| Este fichero, 1024 numeros | 18 | 25 | 29 |
| Este fichero, 256 numeros | 16 | 23 | 27 |
| Este fichero + palabras (hibrido) | 16 | 25 | 31 |

Nota: la model card advierte que las preguntas son pocas y las diferencias pequeñas no son concluyentes; el modelo original en precisión completa no se incluyó en la tabla.

Rendimiento medido (ONNX Runtime Web 1.31.1, pasajes de ~70 palabras): 0.02 s por pasaje en WebGPU (8 a la vez), 1.3 s en CPU de cuatro hilos y 5 s en un hilo; aproximadamente 1.2 GB de memoria en CPU.

## Requisitos de hardware

- VRAM/RAM: el fichero cuantizado ocupa 260 MB y requiere alrededor de 1.2 GB de memoria durante la inferencia en CPU (dato publicado en la model card).
- GPU recomendadas: cualquier GPU compatible con WebGPU para el modo navegador; no se especifican modelos concretos. En servidor, ONNX Runtime admite ejecución en CPU; no hay datos publicados de latencia en GPU de centro de datos (A100, H100) ni en RTX 4090.
- Consumer GPU: el modelo cabe en cualquier GPU de consumo y funciona completamente en CPU; 1 hilo tarda 5 s por pasaje, 4 hilos 1.3 s.
- Despliegue: ONNX Runtime (Python o Web) y ONNX Runtime Web con WebGPU; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de embeddings de este formato).
- Latencia y throughput: 0.02 s por pasaje en WebGPU (lote de 8) y 1.3 s/pasaje en CPU de 4 hilos según la model card; no hay más datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gabriel/sv-embed-saga-v2-onnx | no disponible | no disponible | sv, da, no, en | Apache 2.0 | ONNX (4 bits) | 260 MB, ejecutable en navegador |
| naiss-se/sv-embed-saga-v2 (base) | no disponible | no disponible | sv, da, no, en | Apache 2.0 | safetensors (presumible) | Versión completa (~1.6 GB) |
| SagaEmbed/saga-embed_v1 | no disponible | no disponible | sv | no disponible | no disponible | Modelo anterior en el que se basa |

No se dispone de datos de benchmarks ni de especificaciones detalladas de parámetros y contexto de los modelos comparables en la información consultada.

## Limitaciones y advertencias

- El benchmark interno se hizo con solo 42 preguntas, por lo que las diferencias entre configuraciones son poco fiables estadísticamente, tal como reconoce la propia model card.
- La cuantización a 4 bits reduce la calidad frente al modelo original en precisión completa; no se ha publicado una comparativa directa con el original.
- El modelo está optimizado para sueco (preguntas en sueco actual, pasajes en sueco antiguo) y probablemente rinde peor en danés, noruego e inglés, aunque se declaren como idiomas soportados.
- No se ha verificado ni documentado el comportamiento en dominios distintos al histórico; posible riesgo de degradación fuera de ese corpus.
- No hace generación de texto ni razonamiento; cualquier uso que no sea similitud de frases está fuera de su propósito.
- El contexto máximo no está documentado; la truncación y el pooling del modelo base podrían descartar información en documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribución a NAISS, Birger Moëll, Niclas Hertzberg y al autor de la conversión.
- No hay datos de sesgos sociales ni de robustez frente a textos ruidosos.

## Enlaces

- Repositorio ONNX en Hugging Face: https://huggingface.co/Gabriel/sv-embed-saga-v2-onnx
- Modelo base naiss-se/sv-embed-saga-v2: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo predecesor saga-embed_v1: https://huggingface.co/SagaEmbed/saga-embed_v1
- Proyecto RA-ATR que lo utiliza: https://github.com/AI-Riksarkivet/ra-atr
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web; los resultados devueltos corresponden a entidades y personas denominadas "Gabriel" sin relación con el modelo.
