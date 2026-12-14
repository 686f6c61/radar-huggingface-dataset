# jasirjru/shoprank-reranker-minilm-int8

## Resumen

ShopRank reranker MiniLM INT8 es un modelo de reordenación (reranking) de productos para búsqueda en comercio electrónico, publicado por el desarrollador jasirjru. Se trata de un cross-encoder derivado de `cross-encoder/ms-marco-MiniLM-L-12-v2` que recibe una consulta de compra y una lista de productos candidatos (título, marca, color y viñetas descriptivas) y asigna a cada producto una puntuación de relevancia para ordenarlos de mejor a peor. No realiza recuperación: asume que un motor de búsqueda previo (por palabras clave o vectorial) ya ha generado los candidatos.

El modelo parte de una arquitectura transformer MiniLM-L12 con 33 millones de parámetros y una ventana de entrada de 128 tokens, y se ha afinado mediante destilación de conocimiento desde un modelo profesor DeBERTa-v3-base entrenado con validación cruzada sobre el conjunto de datos ESCI Task 1 (búsqueda de productos en inglés estadounidense). Se distribuye como un fichero ONNX de 32 MB con cuantización INT8 dinámica de pesos por canal, pensado para inferencia en CPU sin GPU ni claves de API.

Su relevancia actual reside en la relación entre rendimiento y coste: con 33 millones de parámetros alcanza un nDCG de 0,8674 en la lista completa del test oficial de ESCI, superando a rerankers genéricos mucho mayores como BGE-reranker-v2-m3 (568M) y Qwen3-Reranker-0.6B (596M) en evaluación zero-shot sobre el conjunto de desarrollo, y quedando por debajo del profesor DeBERTa (0,8877). Está orientado a equipos que necesitan mejorar el orden de resultados de una tienda online con latencias de decenas de milisegundos en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer MiniLM-L12 (base: `cross-encoder/ms-marco-MiniLM-L-12-v2`) |
| Parametros totales | 33 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en la entrada `query [SEP] title brand colour bullets`) |
| Tipos de cuantizacion | INT8 dinámica de pesos por canal (ONNX); también disponible la variante fp32 ONNX según la model card |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`); tokenizador de transformers |
| Tamano del fichero | 32 MB (INT8), ~35 MB de descarga total del repositorio |
| Pipeline | text-ranking |
| Libreria | onnxruntime |
| Salida | Una puntuación escalar por par consulta-producto (logit) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en MiniLM-L12 con 33 millones de parámetros que procesa conjuntamente la consulta y el texto del producto en una única secuencia de hasta 128 tokens, con el formato `query [SEP] title brand colour bullets`. La salida es un único logit de relevancia por par, lo que permite ordenar los candidatos dentro de una misma consulta. La arquitectura no incorpora mecanismos de atención lineal ni decodificación especulativa; es un transformer estándar adaptado a una tarea de ranking puntual.

El entrenamiento se realizó sobre ESCI Task 1 (inglés estadounidense), con 323.302 pares que cubren aproximadamente 16.000 consultas (alrededor del 77% de las consultas oficiales de entrenamiento; el resto se reservó para dev, dev2 y un 10% para parada temprana). La técnica central es destilación de conocimiento: para cada par se usa como objetivo la puntuación de un modelo DeBERTa-v3-base entrenado con validación cruzada (out-of-fold), de modo que el profesor nunca vio la consulta evaluada. Se entrenó con pérdida MSE, una época, tasa de aprendizaje 7e-6 con 5.000 pasos de calentamiento lineal, batch de 32, precisión bf16 y semilla 42. Para servicio se aplica fusión de kernels de transformer y cuantización INT8 dinámica de pesos por canal en ONNX Runtime.

## Capacidades

- Reordenación de productos: asigna una puntuación de relevancia a cada par consulta-producto para ordenar listas de candidatos.
- Comprensión de campos estructurados de producto: integra título, marca, color y viñetas descriptivas en un único texto de entrada.
- Clasificación implícita en cuatro niveles de relevancia: Exacto, Sustituto, Complemento e Irrelevante, mediante la escala de puntuación entrenada.
- Funcionamiento en CPU: inferencia con ONNX Runtime sin GPU ni API externa.
- Procesamiento por lotes: admite múltiples candidatos por consulta en una sola llamada.
- Comparación intra-consulta: las puntuaciones son relativas a la consulta y no probabilidades calibradas.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Multilingüe: no; entrenado y evaluado únicamente en inglés.

## Casos de uso

- Reordenación en buscador de tienda online: el motor de búsqueda existente (palabras clave, vectorial o base de datos) recupera entre 20 y 200 candidatos y ShopRank los reordena antes de mostrarlos. Adecuado por su latencia de 69 ms de mediana y 232 ms de p95 para ~16 candidatos en CPU de portátil.
- Sustitución de recetas de reranking genéricas: equipos que hoy usan BGE-reranker-v2-m3 o Qwen3-Reranker-0.6B pueden reducir el tamaño del modelo 17 veces manteniendo o mejorando el nDCG en dominios de producto, según los datos del autor.
- Búsqueda en catálogos con campos estructurados: la entrada acepta título, marca, color y viñetas en el orden entrenado, lo que encaja con fichas de producto de plataformas de comercio.
- Despliegue en infraestructura sin GPU: al ejecutarse en ONNX Runtime sobre CPU, permite servir reranking en contenedores pequeños o entornos edge sin coste de GPU.
- Prototipado rápido de motores de búsqueda: el repositorio incluye un ejemplo ejecutable (`examples/site_search.py`) que integra el modelo en un flujo de búsqueda de sitio completo.
- Evaluación comparativa de estrategias de ranking: el cuaderno de laboratorio del repositorio registra cada ejecución y predicción, útil para reproducir experimentos de destilación y cuantización.
- Filtrado de accesorios y productos irrelevantes: la escala entrenada distingue sustitutos, complementos e irrelevantes, lo que ayuda a degradar accesorios que no coinciden con la intención de compra.

## Benchmarks y rendimiento

| Conjunto de datos | Métrica | Valor |
|---|---|---|
| ESCI Task 1 test oficial US (8.956 consultas), modelo PyTorch | nDCG lista completa | 0,8674 [0,8643; 0,8703] |
| Mismo conjunto | nDCG@10 | 0,7743 [0,7702; 0,7783] |
| dev (2.001 consultas retenidas), ONNX INT8 | nDCG lista completa | 0,8654 |
| dev, ONNX fp32 | nDCG lista completa | 0,8662 |

Comparativas en el mismo test o conjunto de desarrollo, según la model card:

| Modelo | nDCG | Notas |
|---|---|---|
| BM25 | 0,8202 | Línea base léxica en test oficial |
| Receta MiniLM de Amazon | 0,8544 | Test oficial |
| ShopRank MiniLM INT8 (este modelo) | 0,8674 (test) / 0,8667 (dev) | 33M parámetros |
| DeBERTa-v3-base profesor | 0,8877 | Test oficial |
| BGE-reranker-v2-m3 | 0,8585 | Zero-shot en dev, 568M parámetros |
| Qwen3-Reranker-0.6B | 0,8540 | Zero-shot en dev, 596M parámetros |

Rendimiento en CPU de portátil con 16 hilos y una llamada a la vez: p50 de 69 ms y p95 de 232 ms por petición de ~16 candidatos; 217-230 pares por segundo (~11 peticiones por segundo) por proceso. Los intervalos de confianza al 95% se calcularon mediante bootstrap por consulta. Las ganancias de la escala de relevancia son Exacto 1, Sustituto 0,1, Complemento 0,01, Irrelevante 0.

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero INT8 ocupa 32 MB y el modelo se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no aplica. Cualquier CPU moderna con AVX2 es suficiente; el autor reporta mediciones en CPU de portátil con 16 hilos.
- GPU de consumo: no es necesario; el modelo cabe holgadamente en cualquier equipo, incluso en entornos edge.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (soporte principal), integrable en servidores Python con `onnxruntime`, `transformers` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un cross-encoder ONNX de este tipo.
- Latencia y throughput: p50 69 ms, p95 232 ms por petición de ~16 candidatos; 217-230 pares/s y ~11 peticiones/s por proceso en CPU de portátil con 16 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG (dev/test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShopRank reranker MiniLM INT8 | 33M | 128 tokens | 0,8674 test / 0,8667 dev | Apache 2.0 | Hugging Face, ONNX |
| BGE-reranker-v2-m3 | 568M | No disponible en la información | 0,8585 dev (zero-shot) | No disponible en la información | Hugging Face |
| Qwen3-Reranker-0.6B | 596M | No disponible en la información | 0,8540 dev (zero-shot) | No disponible en la información | Hugging Face |
| DeBERTa-v3-base (profesor) | No disponible en la información | No disponible en la información | 0,8877 test | No disponible en la información | Uso interno en el entrenamiento |

La comparación es en dominio de producto y en inglés; los rerankers genéricos se evaluaron zero-shot sobre el mismo texto de producto, por lo que la ventaja de ShopRank refleja en parte la especialización en ESCI.

## Limitaciones y advertencias

- Solo reordena: no recupera documentos ni construye índices; requiere un motor de búsqueda previo que genere los candidatos.
- Idioma: entrenado y evaluado únicamente en inglés estadounidense; su comportamiento en otros idiomas no está documentado.
- Longitud de entrada: truncado a 128 tokens, por lo que fichas de producto largas pueden perder información de las viñetas.
- Puntuaciones no calibradas: los valores son comparables dentro de una misma consulta, no probabilidades absolutas de relevancia.
- Sesgos: al entrenarse sobre ESCI (consultas y catálogo de Amazon en EE. UU.), puede heredar sesgos de dominio, de catálogo y de distribución de consultas de esa fuente.
- Riesgo de alucinación: bajo en el sentido generativo, ya que no produce texto libre; el riesgo se limita a ordenaciones incorrectas en pares ambiguos o fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `cross-encoder/ms-marco-MiniLM-L-12-v2` y del conjunto ESCI para el uso de datos.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor lo describe como un cuaderno de laboratorio; no hay evidencia de adopción en producción.
- Dependencia de la calidad del texto de producto: el rendimiento cae si los campos (marca, color, viñetas) están vacíos o mal normalizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasirjru/shoprank-reranker-minilm-int8
- Página en vivo con búsquedas reales: https://shoprank-jasirjru.vercel.app
- Código, entrenamiento y evaluación: https://github.com/jasirjru/shoprank
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-12-v2
- Conjunto de datos ESCI (referencia en la model card): no disponible como enlace directo en la información proporcionada.
