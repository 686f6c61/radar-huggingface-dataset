# kevinssheva/memora-filing-search

## Resumen

Memora filing y search es un ajuste fino de EmbeddingGemma 300M, desarrollado por el usuario kevinssheva, orientado a la clasificacion y busqueda semantica de notas personales cortas en indonesio e ingles. El modelo se distribuye en formato ONNX cuantizado a 4 bits y esta pensado para ejecutarse en dispositivo dentro de la aplicacion Memora para iPhone, donde archiva cada nota en una pila (stack) y recupera notas por significado.

La arquitectura subyacente es la de Gemma 3 de texto (gemma3_text), sobre la que se aplican tres intervenciones: un ajuste fino con notas sinteticas cortas para emparejar notas con nombres y descripciones de pilas, un promedio uniforme con los pesos originales para preservar la calidad de busqueda nativa, y una poda de vocabulario de 262.144 a 114.023 piezas centrada en indonesio e ingles. El resultado reduce el peso descargable de 217 MB a 130 MB sin alterar las filas restantes ni el resto de pesos.

Su relevancia inmediata es limitada pero concreta: es un ejemplo practicable de compresion agresiva de vocabulario mas cuantizacion 4-bit para modelos de embedding en movil, con una licencia Gemma que hay que respetar en cualquier redistribucion. No es un modelo generalista y su autor advierte explicitamente de que no esta revisado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (gemma3_text) |
| Parametros totales | 300 millones (heredados de EmbeddingGemma 300M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit ONNX (model_q4.onnx); pesos originales sin cuantizar en el repositorio base |
| Idiomas soportados | indonesio y ingles (otros idiomas degradados por la poda de vocabulario) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | ONNX (model_q4.onnx y model_q4.onnx_data), tokenizer.json, tokenizer_config.json, config.json |
| Tamano del repositorio | 0,3 GB; descarga del modelo cuantizado 130 MB |
| Pipeline | sentence-similarity / feature-extraction |
| Modelo base | google/embeddinggemma-300m (finetune) |

## Arquitectura y entrenamiento

El modelo parte de EmbeddingGemma 300M, un transformer de texto de 300 millones de parametros de la familia Gemma 3, adaptado originalmente como modelo de embeddings de frases. Sobre esa base, el autor realizo un ajuste fino supervisado con conjuntos de notas sinteticas cortas y pares de pila (nombre mas descripcion), con el objetivo de que el vector de una nota se acerque al de la pila a la que pertenece y se aleje de las demas. Posteriormente aplico un promedio uniforme entre los pesos ajustados y los originales, mecanismo que amortigua el olvido y conserva la calidad de busqueda del modelo de partida.

La otra intervencion tecnica relevante es la reduccion del vocabulario: se eliminaron las piezas no utilizadas por texto indonesio o ingles, pasando de 262.144 a 114.023 entradas y reduciendo el tamano de descarga de 217 MB a 130 MB. Las filas conservadas y el resto de pesos no se modificaron. Finalmente se convirtio a ONNX 4-bit reutilizando el grafo de onnx-community/embeddinggemma-300m-ONNX. No se empleo RLHF ni DPO, y no se usaron notas reales de usuarios para el entrenamiento. El modo de uso indicado por el autor consiste en leer la salida `sentence_embedding`, normalizarla y comparar vectores por producto escalar, con plantillas de prompt especificas para nota a archivar, pila y nota a buscar.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y extraccion de caracteristicas (feature extraction).
- Clasificacion de notas personales cortas en pilas predefinidas mediante comparacion vectorial con la descripcion de cada pila.
- Busqueda semantica de notas por significado, no por coincidencia literal de palabras.
- Soporte de plantillas de prompt diferenciadas para consulta, pila y documento indexado, tal como recomienda el autor.
- Ejecucion en dispositivo (on-device) gracias al formato ONNX 4-bit y al vocabulario reducido.
- Cobertura linguistica real limitada a indonesio e ingles.
- No dispone de tool calling, modo de razonamiento explicito, vision, audio ni capacidad generativa de texto libre: es un modelo de representacion vectorial.

## Casos de uso

- Archivado automatico de notas en una app movil: cada nota nueva se vectoriza con la plantilla de consulta y se compara por producto escalar con los vectores de las pilas existentes; la pila con mayor similitud se propone como destino. El autor reporto 57 de 64 notas archivadas correctamente y ninguna archivada de forma incorrecta en un conjunto sintetico.
- Busqueda semantica de notas personales: el texto de busqueda se vectoriza y se recupera la nota mas cercana en el indice local. El autor reporto la nota esperada en el top 5 en 37 de 41 busquedas sobre datos sinteticos.
- Clasificacion de entradas de diario o registros rapidos en categorias fijas (trabajo, ideas, compras, recordatorios) sin necesidad de un LLM generativo, lo que reduce consumo y latencia en el telefono.
- Asistente de captura sin conexion: al ejecutarse en ONNX local, permite archivar y buscar notas aunque no haya conectividad, manteniendo los datos en el dispositivo.
- Deduplicacion y agrupacion de notas similares: al comparar los vectores de notas con la misma plantilla (`title: none | text: {text}`), pueden detectarse duplicados o notas tematicamente proximas sin salida a servicios externos.
- Prototipado de sistemas RAG ligeros en indonesio o ingles: el modelo sirve como recuperador de primera etapa sobre corpus pequenos de documentos cortos, con un coste de memoria bajo (130 MB en disco y una huella de inferencia reducida por la cuantizacion 4-bit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta evaluaciones internas sobre conjuntos sinteticos: 57 de 64 notas archivadas correctamente y ninguna incorrecta, y la nota esperada en el top 5 en 37 de 41 busquedas. La version 2 archivo las 280 notas de prueba igual que la version 1 y obtuvo los mismos resultados de busqueda.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso del modelo cuantizado es de 130 MB, por lo que la huella de memoria es del orden de cientos de megabytes incluyendo runtime y buffers.
- GPU recomendadas: no disponible. El modelo esta orientado a ejecucion en CPU o en dispositivo (iPhone mediante ONNX Runtime).
- Cabe en GPU de consumo: si, con margen amplio, dado el tamano de 300 millones de parametros en 4 bits; no hay datos publicados de latencia por GPU concreta.
- Opciones de despliegue: ONNX Runtime (formato nativo distribuido), con posibilidad de conversion a otros runtimes a partir de los pesos; no se publican recetas para vLLM, llama.cpp, Ollama ni TGI, y el pipeline es de embeddings, no de generacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kevinssheva/memora-filing-search | 300 M | no disponible | ONNX 4-bit | Gemma | Hugging Face, 34 descargas, 0 likes |
| google/embeddinggemma-300m | 300 M | no disponible | safetensors, ONNX | Gemma | Hugging Face, modelo base oficial |
| onnx-community/embeddinggemma-300m-ONNX | 300 M | no disponible | ONNX | Gemma | Hugging Face, grafo reutilizado para la conversion |

La diferencia principal frente al modelo base es la poda de vocabulario (114.023 piezas frente a 262.144) y el ajuste fino para clasificacion de notas, a cambio de perder cobertura en idiomas distintos del indonesio y el ingles. No se dispone de datos comparativos de rendimiento con otros modelos de embeddings multilingues.

## Limitaciones y advertencias

- Idiomas: solo se validaron indonesio e ingles; el autor advierte de que otros idiomas funcionaran mucho peor porque se eliminaron la mayoria de sus piezas de vocabulario.
- Calibracion de similitud: las puntuaciones no indican de forma fiable cuando no existe ningun elemento relevante, por lo que no debe usarse un umbral de similitud como detector de "sin resultados" sin validacion propia.
- Evaluacion limitada: las pruebas se hicieron sobre conjuntos sinteticos pequenos (64 notas, 41 busquedas), no sobre datos reales de produccion; no se usaron notas reales de usuarios durante el entrenamiento.
- Sesgos: no hay evaluacion de sesgos publicada; al derivar de un modelo oficial de Google, hereda los sesgos de su corpus de entrenamiento, que no se documenta en esta ficha.
- Alucinacion: no aplica como generador de texto, pero la asignacion de notas a pilas puede ser incorrecta en casos ambiguos; el autor reporto 7 de 64 notas no archivadas correctamente en la evaluacion interna.
- Licencia: sujeta a los Gemma Terms of Use, incluidas las restricciones de uso de la seccion 3.2 y la Gemma Prohibited Use Policy; quien redistribuya el modelo debe trasladar las mismas restricciones a terceros.
- Independencia: proyecto independiente; Google no lo ha creado, revisado ni respaldado.
- Estado del repositorio: creado el 27 de diciembre de 2026 y actualizado el 28 de diciembre de 2026, con 34 descargas y 0 likes; no hay senales de mantenimiento continuado ni de soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinssheva/memora-filing-search
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Grafo ONNX de referencia: https://huggingface.co/onnx-community/embeddinggemma-300m-ONNX
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
- Politica de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
