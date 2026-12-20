# mangaba-ai/Mangaba-Embed-Edge

## Resumen

Mangaba-Embed-Edge es un modelo de embeddings de frases orientado a busqueda semantica en portugues, distribuido en formato ONNX para ejecucion en CPU y dispositivos sin GPU. Lo publica mangaba-ai (Mangaba AI), un proyecto brasileno de IA on-premises, y no es un entrenamiento nuevo: son los pesos de intfloat/multilingual-e5-small (licencia MIT) convertidos a ONNX, con dos variantes de cuantizacion (FP32 e INT8).

El modelo produce vectores de 384 dimensiones y sigue la convencion de prefijos de E5 (`query: ` para consultas y `passage: ` para fragmentos indexados). Su relevancia practica esta en el coste: la version ONNX FP32 mantiene exactamente la calidad del original (66,7% de acierto en primer lugar y 94,0% en top-10 sobre SQuAD v1 en portugues) con una mediana de 9,4 ms por consulta en CPU de un solo hilo, 3,3 veces mas rapida que la referencia PyTorch. La variante INT8 reduce el peso a 113 MB a cambio de unos 6 puntos de precision en primer lugar.

El repositorio ocupa 0,6 GB e incluye tokenizador y pesos, con integracion declarada para text-embeddings-inference y endpoints compatibles. Esta pensado para despliegues de recuperacion (RAG) y busqueda semantica en entornos con recursos limitados, especialmente en portugues de Brasil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base_model intfloat/multilingual-e5-small) |
| Parametros totales | no disponible (repo de 0,6 GB; el checkpoint original PyTorch pesa 449 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en el ejemplo de inferencia) |
| Tipos de cuantizacion | FP32 (model.onnx, 449 MB) e INT8 (model_int8.onnx, 113 MB) |
| Idiomas soportados | portugues (pt) y multilingue (heredado del modelo base) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx, model_int8.onnx); tokenizador de transformers |
| Dimension del embedding | 384 |
| Libreria | onnx / onnxruntime |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT, concretamente la variante small de la familia multilingual-e5 de intfloat. No hay entrenamiento nuevo ni ajuste fino por parte de Mangaba AI: el proceso documentado es unicamente la conversion de los pesos originales a ONNX y la generacion de una version cuantizada a INT8. Por tanto, los datos de entrenamiento, el numero de tokens y el proceso de alineacion (si lo hubo) corresponden al modelo base y no se detallan en la informacion disponible.

La innovacion practica es de despliegue, no de arquitectura: pooling medio ponderado por la mascara de atencion y normalizacion L2 de los vectores, con prefijos `query:` y `passage:` obligatorios para replicar el comportamiento de E5. La conversion ONNX permite ejecutar la inferencia con CPUExecutionProvider de onnxruntime sin dependencia de GPU, y la cuantizacion INT8 reduce el tamano del artefacto cuatro veces respecto a FP32.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones para similitud semantica y recuperacion.
- Busqueda semantica y recuperacion de pasajes en portugues, con evaluacion publicada sobre SQuAD v1 en portugues (2.000 preguntas, 2.067 fragmentos).
- Capacidad multilingue heredada del modelo base intfloat/multilingual-e5-small.
- Inferencia en CPU sin GPU mediante onnxruntime (CPUExecutionProvider).
- Compatibilidad declarada con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Busqueda semantica en portugues sobre corpus documentales: indexar fragmentos con el prefijo `passage: ` y consultar con `query: `; la ventana de 512 tokens encaja con fragmentos de parrafo y la mediana de 9,4 ms por consulta en CPU permite busqueda interactiva sin GPU.
- RAG (retrieval-augmented generation) on-premises: usar el modelo como recuperador en un pipeline cuyo generador corra en el mismo servidor; el peso de 449 MB (o 113 MB en INT8) permite convivir con el modelo generativo en maquinas modestas.
- Atencion al cliente y FAQ automatizada: emparejar preguntas de usuarios con respuestas de una base de conocimiento en portugues; el prefijo `query:`/`passage:` y la similitud coseno dan una puntuacion directa para umbralizar respuestas.
- Despliegue en dispositivos edge y servidores pequenos: la variante INT8 de 113 MB cabe en entornos con poca RAM y disco, a costa de unos 6 puntos de precision en primer lugar (60,5% frente a 66,7%).
- Deduplicacion y agrupacion de documentos: calcular embeddings de titulos o parrafos y agrupar por similitud coseno para detectar contenido duplicado o casi duplicado en portugues.
- Clasificacion y enrutado por similitud: comparar la consulta con prototipos de categoria (por ejemplo, tickets de soporte) y asignar la clase mas cercana sin entrenar un clasificador adicional.
- Filtrado de candidatos en pipelines de recuperacion: usar la variante FP32 como primera etapa de recuperacion y reservar un reranker mas costoso para el top-10, aprovechando su 94,0% de acierto en top-10.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 2.000 preguntas de SQuAD v1 en portugues, cada una buscada entre 2.067 fragmentos; tiempos medidos como mediana de 300 preguntas en un Mac con 1 hilo de CPU.

| Version | Tamano | Acierto en 1er lugar | Acierto en top-10 | Tiempo por pregunta (CPU, 1 hilo) |
|---|---|---|---|---|
| PyTorch original (referencia) | 449 MB | 66,7% | 94,0% | 30,7 ms |
| model.onnx (FP32) | 449 MB | 66,7% | 94,0% | 9,4 ms |
| model_int8.onnx (INT8) | 113 MB | 60,5% | 90,3% | 6,6 ms |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con onnxruntime (CPUExecutionProvider).
- Memoria y disco: 449 MB para model.onnx (FP32) y 113 MB para model_int8.onnx (INT8); el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: no aplica; no se documenta ejecucion en GPU.
- Cabe en cualquier equipo consumer: la variante INT8 de 113 MB es adecuada para dispositivos edge y servidores pequenos sin GPU.
- Opciones de despliegue: onnxruntime (Python, con AutoTokenizer de transformers), text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: 9,4 ms por pregunta en FP32 y 6,6 ms en INT8, mediana de 300 preguntas en un Mac con 1 hilo de CPU; el throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Embed-Edge (este) | no disponible (base small, 384 dim) | 512 tokens | 66,7% top-1 / 94,0% top-10 en SQuAD v1 pt (FP32); 60,5% / 90,3% (INT8) | MIT | ONNX en Hugging Face, 89 descargas |
| intfloat/multilingual-e5-small | no disponible (familia small, 384 dim) | 512 tokens | Referencia del test anterior: 66,7% top-1 / 94,0% top-10; 30,7 ms en CPU | MIT | PyTorch en Hugging Face |
| Otras alternativas de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion disponible no incluye datos de otros modelos de embeddings.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no puede responder preguntas ni generar texto.
- La calidad en portugues depende del modelo base; no hay evaluacion propia fuera de SQuAD v1 en portugues.
- La cuantizacion INT8 pierde unos 6 puntos de acierto en primer lugar (60,5% frente a 66,7%) y 3,7 puntos en top-10; debe elegirse solo cuando memoria y disco pesen mas que la precision.
- Requiere usar los prefijos `query: ` y `passage: `; omitirlos degrada la similitud respecto a la evaluacion publicada.
- Ventana de 512 tokens: los documentos mas largos deben trocearse antes de indexar.
- Riesgo de alucinacion no aplica al no generar texto, pero si el riesgo de recuperar pasajes irrelevantes cuando la similitud coseno supera un umbral mal calibrado.
- Sesgos: no se documentan sesgos especificos; los heredados del corpus de entrenamiento del modelo base no se detallan.
- Licencia MIT, permisiva para uso comercial, pero la model card declara propiedad intelectual del ajuste y los pesos a nombre de Mangaba AI (en constitucion, titularidad registrada a nombre del fundador, Dheiver Santos); conviene revisar la titularidad antes de un uso comercial.
- Repositorio con 89 descargas y 0 likes: ecosistema pequeno y poca validacion externa.
- La model card esta en portugues y la documentacion tecnica adicional es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Embed-Edge
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Coleccion de modelos de tarea de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
- Relatorio tecnico: https://www.mangaba.ia.br/artigos/busca-semantica-na-cpu-onnx
- Sitio web: https://www.mangaba.ia.br
