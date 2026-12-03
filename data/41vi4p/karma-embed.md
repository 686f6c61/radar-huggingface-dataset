# 41vi4p/karma-embed

## Resumen

Karma-embed es un modelo de embeddings de frases en inglés, derivado de BAAI/bge-small-en-v1.5, desarrollado por el usuario 41vi4p para el asistente local Karma. Su propósito es la búsqueda semántica de archivos en el propio dispositivo: localizar un fichero por aquello de lo que trata aunque las palabras de la consulta no aparezcan en su nombre, como encontrar un plan de tarifa de internet guardado como `IMG_0911` al preguntar "how fast is my home internet". Todo el procesamiento ocurre en el teléfono, sin salida de datos a la red.

El modelo no introduce pesos nuevos: reexporta los pesos sin modificar de bge-small-en-v1.5 a formato ONNX, incorpora el pooling dentro del grafo (vector [CLS] normalizado a longitud uno) y aplica cuantización dinámica de 8 bits a los pesos. El resultado es un artefacto de 34 MB (`embedder-int8.onnx`) acompañado de `vocab.txt`, empaquetado en `karma-embed.zip`, frente a los 133 MB del modelo original.

Es relevante por su enfoque de despliegue: un embedder pequeño, cuantizado y portable que cabe en un móvil y ofrece latencias de 7 a 16 ms por consulta. La ventana de contexto efectiva está limitada a los primeros 256 word pieces de cada pasaje. La licencia es MIT y el modelo base también es MIT, lo que facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BGE small, base BAAI/bge-small-en-v1.5), exportado a ONNX con pooling en el grafo |
| Parametros totales | no disponible (modelo base bge-small-en-v1.5; el artefacto cuantizado pesa 34 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 word pieces por pasaje (el texto posterior se trunca) |
| Tipos de cuantizacion | INT8 dinámica (pesos), exportación ONNX |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (`embedder-int8.onnx`) + `vocab.txt`, dentro de `karma-embed.zip` |
| Dimension del embedding | 384 |
| Entradas / salidas | `input_ids`, `attention_mask` / `vector` (384 números) |
| Prefijo de consulta | "Represent this sentence for searching relevant passages: " (solo en consultas, no en pasajes) |
| SHA-256 del zip | f033a262981abe970de5fb5db7f13124377d8683053330a0430b6794a53e0623 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de BAAI/bge-small-en-v1.5, un transformer encoder de tipo BERT small orientado a embeddings de frases. Karma-embed no reentrena ni ajusta los pesos: los toma sin cambios y los exporta a ONNX, integrando en el grafo la operación de pooling que extrae el vector [CLS] y lo normaliza a norma unitaria. Sobre ese grafo aplica cuantización dinámica de 8 bits a los pesos, que reduce el tamaño de 133 MB a 34 MB.

No se documentan en la información disponible detalles sobre el dataset de entrenamiento original de bge-small-en-v1.5 (número de tokens, composición, uso de RLHF/DPO), más allá de lo que figure en la model card del modelo base. La innovación destacable de esta ficha es de ingeniería de despliegue: pooling embebido en el grafo, cuantización INT8 sin pérdida medible en el conjunto de prueba del autor y un protocolo de prefijo asimétrico (prefijo solo en la consulta) heredado de la familia BGE.

## Capacidades

- Generación de embeddings de frases en inglés con salida de 384 dimensiones normalizada.
- Búsqueda semántica de pasajes y documentos: recupera por significado, no solo por coincidencia léxica.
- Similitud entre frases (pipeline `sentence-similarity`).
- Ejecución en el dispositivo (on-device) mediante ONNX Runtime, sin llamadas a servicios externos.
- Recuperación asimétrica consulta-pasaje mediante el prefijo "Represent this sentence for searching relevant passages: " aplicado únicamente a la consulta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Búsqueda de archivos por contenido en un asistente móvil: indexar los embeddings de los documentos del dispositivo y recuperar el más relevante ante una consulta en lenguaje natural, incluso cuando la consulta no comparte palabras con el nombre del fichero (caso medido por el autor: 96,7 % de acierto en el top 3 frente al 80,0 % del índice por palabras).
- Recuperación semántica en aplicaciones de notas personales: embeber cada nota y resolver consultas difusas ("presupuesto del viaje del verano pasado") sin depender de etiquetas manuales.
- Clasificación y deduplicación de documentos locales: comparar embeddings para agrupar ficheros similares o detectar duplicados por contenido.
- Búsqueda en bases de conocimiento pequeñas offline: desplegar el ONNX en un servicio ligero o en el navegador para recuperar pasajes de una FAQ o manual sin conexión.
- Filtrado previo en pipelines RAG de bajo recursos: usar el embedder cuantizado como primera etapa de recuperación en entornos con CPU y memoria limitadas.
- Prototipado rápido de sistemas de similitud semántica: el formato ONNX y el tamaño de 34 MB permiten integrarlo en aplicaciones de escritorio, móviles o edge sin infraestructura GPU.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 30 documentos inventados y 60 consultas, ejecutada con el código de búsqueda real de la aplicación:

| Metrica | Karma-embed | Indice por palabras |
|---|---|---|
| Acierto en el top 3 (todas las consultas) | 96,7 % | 80,0 % |
| Acierto en el top 3 (consultas sin palabras en comun con el fichero) | 93,3 % | 63,3 % |

Además, la cuantización de 133 MB a 34 MB no produjo pérdida medible en este conjunto, y en un teléfono de prueba la carga tarda unos 0,4 s y el embedding de una consulta entre 7 y 16 ms. No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el artefacto INT8 de 34 MB está pensado para ejecutarse en un teléfono; no requiere GPU.
- VRAM estimada: no aplica en el escenario objetivo (on-device); en GPU el modelo es trivial en memoria, aunque no se documentan requisitos.
- GPU recomendadas: no disponible; cualquier GPU consumer podría ejecutarlo, pero el diseño apunta a CPU y edge.
- Cabe en cualquier dispositivo con unos pocos cientos de MB de RAM libre; el autor reporta carga en ~0,4 s en un teléfono de prueba.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); otros runtimes compatibles con ONNX no están documentados.
- Latencia y throughput: 7 a 16 ms por embedding de consulta en el teléfono de prueba del autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Karma-embed | no disponible (34 MB INT8) | 256 word pieces | en | MIT | ONNX INT8 | Cuantizado, pooling en grafo, orientado a on-device |
| BAAI/bge-small-en-v1.5 | no disponible (133 MB en el artefacto original) | 512 tokens (modelo base) | en | MIT | safetensors / PyTorch | Modelo base sin modificar del que deriva |
| Otros embedders pequeños en inglés | no disponible | no disponible | en | variable | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo inglés: no procesa otros idiomas.
- Truncamiento: el texto de un pasaje más allá de los primeros 256 word pieces se descarta, lo que puede degradar la recuperación en documentos largos.
- Evaluación limitada: las métricas proceden de 30 documentos y 60 consultas inventados por el autor; con miles de ficheros aumentan los falsos positivos por proximidad semántica.
- El autor no reporta análisis de sesgos; al heredar los pesos de bge-small-en-v1.5, arrastra los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí de recuperación incorrecta: un pasaje semánticamente cercano puede desplazar al correcto.
- Uso comercial permitido por licencia MIT, tanto del artefacto como del modelo base; conviene verificar las condiciones del modelo base en su propia model card.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0.0 GB; conviene descargar el zip y verificar el SHA-256 indicado antes de usarlo en producción.
- No hay garantía de mantenimiento ni de soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/41vi4p/karma-embed
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
