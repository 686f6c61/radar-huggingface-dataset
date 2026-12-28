# memtomem/memtomem-embed-small

## Resumen

memtomem-embed-small es un modelo de embeddings de frases (sentence-embedding) de 48,5 MB desarrollado por memtomem, derivado de intfloat/multilingual-e5-small (MIT). Su propósito es la recuperación semántica de notas, mensajes de commit y documentación técnica en coreano, japonés, chino e inglés, integrado en el sistema de memoria y búsqueda memtomem. Genera vectores de 384 dimensiones con un máximo de 512 tokens de entrada.

El modelo reduce el vocabulario original de 250.037 a 60.000 entradas y almacena los pesos en 8 bits (formato ONNX con `MatMulNBits`), lo que reduce el tamaño de aproximadamente 490 MB a 48,5 MB manteniendo o mejorando el rendimiento en nDCG@10 frente a su modelo base en la mayoría de los conjuntos de prueba evaluados. Requiere onnxruntime 1.23 o superior y está pensado para ejecutarse en CPU con latencias de milisegundos.

Su relevancia radica en ofrecer recuperación multilingüe y de código con una huella mínima, adecuada para entornos con recursos limitados o despliegues en el borde donde no es viable cargar modelos de embeddings de cientos de megabytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de intfloat/multilingual-e5-small), exportado a ONNX |
| Parametros totales | no disponible (pesos cuantizados en 8 bits, 48,5 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 8 bits (`MatMulNBits` en ONNX) |
| Idiomas soportados | coreano (ko), japones (ja), chino (zh), ingles (en); vocabulario reducido a 60.000 entradas |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) + `tokenizer.json` |
| Dimension de embedding | 384 |
| Pooling | Mean pooling sobre la mascara de atencion, seguido de normalizacion L2 |
| Libreria | onnxruntime >= 1.23 |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small (licencia MIT) y aplica un recorte de vocabulario de 250.037 a 60.000 entradas, optimizado para coreano, japonés, chino, inglés y texto de desarrollador. Posteriormente se entrenó para imitar las puntuaciones de similitud de BAAI/bge-m3 (MIT), y los pesos entrenados se mezclaron con los pesos iniciales en una proporción 65/35. Finalmente, los pesos se almacenaron en 8 bits en formato ONNX.

Los datos de entrenamiento incluyen Wikipedia (ko, ja, zh, en), FineWeb-2 (ko, ja, zh), MQA, Natural Questions, SQuAD, JSQuAD, DRCD, Aya, OASST2, SODA, documentación de MDN, Kubernetes, React, Vue, FastAPI, Ruff y Apache Airflow, además de commits de 29 repositorios, código de 40 repositorios y 240 consultas generadas por Qwen3-4B-Instruct. Se eliminaron las filas que compartían pasajes largos con los conjuntos de prueba antes del entrenamiento.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para búsqueda semántica y recuperación.
- Recuperación multilingüe en coreano, japonés, chino e inglés, incluyendo consultas y textos en idiomas distintos.
- Recuperación sobre texto de desarrollador: mensajes de commit, código y documentación técnica.
- Convención de prefijos: `query: ` para preguntas y `passage: ` para textos indexados.
- Ejecución en CPU mediante onnxruntime 1.23 o superior.
- Determinismo: ejecución texto a texto produce vectores exactamente repetibles; en lote puede haber variaciones de similitud coseno de 0,999 o superior.
- No dispone de tool calling, agentes, visión ni modo de razonamiento; es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica de notas personales en memtomem: el modelo indexa notas en coreano, japonés, chino e inglés y recupera las más relevantes ante una consulta con prefijo `query: `, gracias a sus 384 dimensiones y ventana de 512 tokens.
- Recuperación de mensajes de commit y código: con entrenamiento específico en commits y documentación de proyectos (Kubernetes, React, Vue, FastAPI, Ruff, Airflow), permite localizar cambios o fragmentos de código por significado en lugar de por coincidencia exacta.
- Búsqueda entre idiomas: una consulta en inglés puede recuperar pasajes en coreano o japonés; en el conjunto de prueba de pregunta y texto en idiomas distintos obtiene nDCG@10 de 0,389 frente a 0,299 del modelo base.
- Despliegue en el borde o en dispositivos con recursos limitados: con 48,5 MB y ejecución en CPU, es viable en portátiles y contenedores pequeños donde un modelo de 490 MB no cabría o sería demasiado lento.
- Indexación de documentación técnica interna: permite construir un índice vectorial de manuales y guías (MDN, documentación de frameworks) para asistentes de búsqueda en equipos de desarrollo.
- Recuperación en sistemas de memoria a largo plazo: en las pruebas propias de memtomem sobre LoCoMo y LongMemEval, combinado con búsqueda por palabras clave, alcanza un recall de evidencia de 0,780/0,860 (primeros 5/10) en LoCoMo y 0,955/0,982 en LongMemEval.
- Filtrado y deduplicación semántica de textos: al comparar embeddings normalizados por producto escalar, se pueden agrupar notas o incidencias con significado similar en pipelines de datos.

## Benchmarks y rendimiento

Resultados en nDCG@10 (mayor es mejor) sobre conjuntos de prueba no vistos durante el entrenamiento, comparados con intfloat/multilingual-e5-small (~490 MB):

| Conjunto de prueba | multilingual-e5-small | memtomem-embed-small | Diferencia |
|---|---|---|---|
| Coreano, 3 conjuntos | 0,577 | 0,592 | +0,016 [+0,003, +0,028] |
| Japones, 3 conjuntos | 0,665 | 0,671 | +0,006 [-0,005, +0,018] |
| Chino, 3 conjuntos | 0,700 | 0,722 | +0,022 [+0,009, +0,034] |
| Ingles, 4 conjuntos | 0,473 | 0,512 | +0,039 [+0,030, +0,049] |
| Codigo y commits, 2 conjuntos | 0,380 | 0,439 | +0,058 [+0,034, +0,083] |
| Pregunta y texto en idiomas distintos, 1 conjunto | 0,299 | 0,389 | +0,090 [+0,064, +0,116] |

Recall de evidencia en la búsqueda propia de memtomem (combinado con búsqueda por palabras clave):

| Prueba | multilingual-e5-small | memtomem-embed-small |
|---|---|---|
| LoCoMo, primeros 5 / primeros 10 | 0,747 / 0,837 | 0,780 / 0,860 |
| LongMemEval, primeros 5 / primeros 10 | 0,946 / 0,971 | 0,955 / 0,982 |

Latencia de consulta medida en un Apple M3 Ultra con 4 hilos de CPU: mediana de 1,5 ms y percentil 95 dentro de 2,6 ms (5.720 consultas). No se ha medido en portátiles ni en x86.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ocupa 48,5 MB en disco y puede ejecutarse íntegramente en CPU con onnxruntime.
- GPU recomendadas: no aplica; el proveedor de ejecución documentado es `CPUExecutionProvider`.
- Cabe en cualquier equipo con CPU moderna; en un Apple M3 Ultra con 4 hilos la mediana de consulta es de 1,5 ms.
- Opciones de despliegue: onnxruntime 1.23 o superior con `model.onnx` y `tokenizer.json`, o integrado en memtomem configurando `embedding.provider` a `onnx`, `embedding.model` a `memtomem-embed-small` y `embedding.onnx_artifact_path` al directorio con los dos archivos.
- Latencia y throughput: mediana de 1,5 ms y percentil 95 de 2,6 ms por consulta en Apple M3 Ultra con 4 hilos; no se han publicado datos de throughput en lote ni mediciones en x86 o portátiles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Dimension | Idiomas | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|---|
| memtomem-embed-small | 48,5 MB (8 bits) | 512 tokens | 384 | ko, ja, zh, en | MIT | Mejor que multilingual-e5-small en la mayoria de conjuntos (nDCG@10) |
| intfloat/multilingual-e5-small | ~490 MB | 512 tokens | 384 | multilingue (100 idiomas) | MIT | Base de referencia; inferior en coreano, chino, ingles, codigo y consultas entre idiomas |
| BAAI/bge-m3 | no disponible en la informacion | no disponible | no disponible | multilingue | MIT | Usado como profesor de similitud; sin comparativa directa publicada |

## Limitaciones y advertencias

- En 3 de los 16 conjuntos de prueba el modelo puntua por debajo de multilingual-e5-small en nDCG@10; ninguna diferencia individual es estadisticamente clara.
- En japones el rendimiento es aproximadamente igual al del modelo base.
- La mejora en LongMemEval primeros 5 (0,955 frente a 0,946) no es estadisticamente clara.
- El vocabulario se recortó a 60.000 entradas para los cuatro idiomas y código; se esperan resultados peores en otros idiomas no probados.
- Los conjuntos de prueba ya se han usado con cuatro modelos previos, por lo que no son completamente frescos.
- La latencia solo se ha medido en Apple M3 Ultra; no hay datos en x86 ni en portátiles.
- En ejecución por lotes los vectores pueden variar ligeramente (similitud coseno de 0,999 o superior); para vectores exactamente repetibles hay que procesar texto a texto.
- Requiere onnxruntime 1.23 o superior por el uso de pesos `MatMulNBits` de 8 bits.
- Es un modelo exclusivamente de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero los datos de entrenamiento provienen de fuentes con licencias diversas (CC BY-SA, ODC-BY, Apache-2.0, MPL-2.0, etc.) que conviene revisar si se redistribuye el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/memtomem/memtomem-embed-small
- Proyecto memtomem: https://github.com/memtomem/memtomem
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo profesor de similitud: https://huggingface.co/BAAI/bge-m3
- Paper de multilingual-e5: https://arxiv.org/abs/2402.05672
