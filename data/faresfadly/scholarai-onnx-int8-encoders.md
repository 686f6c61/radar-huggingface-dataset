# faresfadly/scholarai-onnx-int8-encoders

## Resumen

ScholarAI ONNX int8 encoders es un paquete de tres modelos de codificacion (encoders) cuantizados a int8 en formato ONNX, publicados por el desarrollador faresfadly como artefacto de despliegue del proyecto ScholarAI, un asistente de busqueda de becas con generacion aumentada por recuperacion (RAG). No se trata de un modelo entrenado desde cero, sino de una redistribucion cuantizada de tres encoders de terceros: dos bi-encoders para recuperacion densa (BAAI/bge-small-en-v1.5 e intfloat/e5-small-v2) y un cross-encoder para reordenamiento (cross-encoder/ms-marco-MiniLM-L-6-v2).

El objetivo declarado es reducir el consumo de memoria del pipeline de recuperacion lo suficiente como para ejecutarlo en una instancia gratuita de 512 MB, ya que las exportaciones fp32 originales no cabian. La cuantizacion se realizo con `quantize_dynamic` de onnxruntime, con pesos int8 simetricos y una escala por canal de salida, manteniendo las activaciones cuantizadas en tiempo de ejecucion.

Su relevancia es practica mas que cientifica: demuestra un flujo de compresion reproducible (revisiones fijadas, hashes SHA-256, manifiesto) con una evaluacion de paridad frente a PyTorch que conserva las metricas de recuperacion del pipeline completo. El tamano total del repositorio es de 0,1 GB y los tres ficheros suman unos 87 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like) para los tres componentes: dos bi-encoders y un cross-encoder |
| Parametros totales | no disponible (los tres modelos son de tipo small; no se indica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 dinamica (pesos int8 simetricos, una escala por canal de salida; activaciones cuantizadas en ejecucion) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT para bge-small-en-v1.5 y e5-small-v2; Apache-2.0 para ms-marco-MiniLM-L-6-v2 (agregada como mit-and-apache-2.0) |
| Formato de pesos | ONNX (un fichero por modelo); los tokenizers no se incluyen |

Detalle de ficheros:

| Fichero | Origen (revision fijada) | Licencia | Tamano |
|---|---|---|---:|
| `bge-small-en-v1.5-int8.onnx` | BAAI/bge-small-en-v1.5 @ `5c38ec7c405e` | MIT | 32,4 MB |
| `e5-small-v2-int8.onnx` | intfloat/e5-small-v2 @ `ffb93f3bd404` | MIT | 32,4 MB |
| `ms-marco-MiniLM-L-6-v2-int8.onnx` | cross-encoder/ms-marco-MiniLM-L-6-v2 @ `233902d25c44` | Apache-2.0 | 22,1 MB |

## Arquitectura y entrenamiento

Los tres componentes son encoders Transformer de tipo BERT en su variante small, heredados de sus repositorios de origen y sin reentrenamiento por parte del autor. El autor no entreno ningun modelo: el trabajo consiste exclusivamente en la exportacion ONNX ya publicada por cada proveedor y su posterior cuantizacion dinamica a int8 con onnxruntime. El pooling sigue la configuracion de Sentence-Transformers de cada modelo: CLS para bge-small-en-v1.5 y media (mean) para e5-small-v2, con normalizacion L2 en ambos casos.

La innovacion tecnica reseñable es la eleccion de cuantizacion por canal frente a por tensor, decidida unicamente sobre 50 preguntas de desarrollo porque se acercaba mas a los vectores PyTorch (coseno minimo de consulta 0,9935 frente a 0,9599 en bge). El autor documenta explicitamente que el conjunto de test congelado se habia ejecutado antes sobre la variante por tensor y que los resultados de test se reportan, no se ajustaron sobre ellos. El paquete incluye `manifest.json` con ficheros de origen, revisiones y hashes, y un `NOTICE` que documenta que la unica modificacion es la cuantizacion int8. No se copian los tokenizers: deben tomarse del repositorio de origen en la misma revision.

## Capacidades

- Generacion de embeddings de frases para recuperacion densa (bi-encoders bge-small-en-v1.5 y e5-small-v2), con pooling CLS o media segun el modelo y normalizacion L2.
- Reordenamiento de pares consulta-pasaje mediante cross-encoder (ms-marco-MiniLM-L-6-v2), pensado para refinar el top-k de una busqueda inicial.
- Extraccion de caracteristicas (`feature-extraction`) como tarea de pipeline declarada.
- Ejecucion en CPU con onnxruntime, sin dependencia de GPU.
- Integracion en pipelines RAG de dos etapas: recuperacion hibrida seguida de reranking.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: son exclusivamente encoders.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica de becas en produccion con presupuesto minimo: el paquete permite servir recuperacion densa y reranking en una instancia de 512 MB, con un pico medido de 411 MB de RSS en el escenario de referencia.
- RAG sobre documentacion administrativa o bases de convocatorias: los dos bi-encoders generan vectores de consulta y pasaje, y el cross-encoder reordena los candidatos antes de pasarlos a un modelo generador.
- Despliegue en entornos sin GPU o en funciones serverless con limites estrictos de memoria, donde una exportacion fp32 no encaja.
- Deduplicacion y agrupacion de fragmentos de texto por similitud coseno, usando los embeddings normalizados.
- Filtrado previo de candidatos en un sistema de preguntas y respuestas: recuperar 30 pasajes con el bi-encoder y reordenarlos uno a uno con el cross-encoder, tal como se evaluo.
- Sustitucion directa de los modelos PyTorch en un pipeline existente de Sentence-Transformers, manteniendo los vectores de pasaje ya indexados y aplicando la cuantizacion solo a consultas y reranking.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye metricas de paridad y scripts de evaluacion que sirven como referencia metodologica.

## Benchmarks y rendimiento

Paridad de embeddings frente a los modelos PyTorch (coseno minimo / medio):

| Bi-encoder | Coseno consulta (min / medio) | Coseno pasaje (min / medio) |
|---|---:|---:|
| BAAI/bge-small-en-v1.5 | 0,9935 / 0,9972 | 0,9915 / 0,9972 |
| intfloat/e5-small-v2 | 0,9972 / 0,9981 | 0,9952 / 0,9977 |

Reordenador: orden top-5 identico en 26 de 30 consultas; diferencia absoluta media de logits de 0,0860956 y maxima de 0,357846.

Pipeline completo de recuperacion (busqueda hibrida mas reranking) sobre 30 preguntas de test congeladas:

| Metrica | PyTorch fp32 | Conjunto int8 |
|---|---:|---:|
| precision | 0,3267 | 0,3267 |
| hit | 0,8333 | 0,8333 |
| recall | 0,6496 | 0,6496 |
| mrr | 0,6483 | 0,6500 |
| ndcg | 0,5699 | 0,5708 |

Fragmentos citados en el top-5 identicos en 16 de 30 preguntas. Memoria residente pico de la API durante una pregunta completa: 411 MB con estos ficheros frente a 544 MB con las exportaciones fp32 (RSS de proceso en macOS).

## Requisitos de hardware

- Inferencia en CPU: los tres ficheros ocupan unos 87 MB en disco y el pico medido del pipeline completo es de 411 MB de memoria residente.
- GPU no necesaria; el paquete esta pensado para onnxruntime en CPU. Cabe en cualquier GPU consumer con holgura si se desea acelerar, aunque no se aportan datos de latencia en GPU.
- Cabe en instancias de 512 MB de RAM, que es precisamente el objetivo de diseno.
- Despliegue mediante onnxruntime directamente; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de encoders.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ScholarAI int8 set (este paquete) | no disponible (tres encoders small) | no disponible | ONNX int8 | MIT + Apache-2.0 | Cuantizado, ~87 MB, paridad casi total con PyTorch |
| BAAI/bge-small-en-v1.5 (original) | no disponible | no disponible | PyTorch / ONNX fp32 | MIT | Modelo de origen del bi-encoder; referencia de calidad |
| intfloat/e5-small-v2 (original) | no disponible | no disponible | PyTorch / ONNX fp32 | MIT | Modelo de origen del segundo bi-encoder |
| cross-encoder/ms-marco-MiniLM-L-6-v2 (original) | no disponible | no disponible | PyTorch / ONNX fp32 | Apache-2.0 | Modelo de origen del reranker |

La comparacion relevante es contra los originales en fp32: mismo comportamiento con aproximadamente un 25 % menos de memoria pico en el escenario medido (411 MB frente a 544 MB). No se dispone de comparacion con otros paquetes cuantizados equivalentes.

## Limitaciones y advertencias

- Solo ingles: los tres encoders estan entrenados y evaluados en ingles; su uso en castellano degradara la calidad de recuperacion.
- No son modelos generativos: no producen texto ni soportan tool calling, agentes, vision o audio.
- La evaluacion se realizo sobre 30 preguntas de test y 50 de desarrollo, un tamano muestral reducido; las conclusiones sobre paridad deben tomarse con cautela.
- El orden del top-5 del reranker no es identico en 4 de 30 consultas y los fragmentos citados difieren en 14 de 30, lo que puede afectar a sistemas que dependan de citas exactas.
- La eleccion de cuantizacion por canal se baso en el conjunto de desarrollo, no en el de test; el autor lo declara explicitamente.
- Los tokenizers no se incluyen: es obligatorio tomarlos del repositorio de origen en la revision indicada para evitar desajustes.
- Licencias heredadas: MIT para bge y e5, Apache-2.0 para el reranker. Cualquier uso comercial debe respetar ambas, y el paquete agregado se declara como `mit-and-apache-2.0`.
- Riesgo de alucinacion: no aplica directamente al ser encoders, pero un generador aguas abajo puede alucinar sobre pasajes mal recuperados.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sinvalidacion externa por parte de la comunidad.
- No hay datos publicados de latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faresfadly/scholarai-onnx-int8-encoders
- Repositorio ScholarAI: https://github.com/faresfadly1/ScholarAI
- BAAI/bge-small-en-v1.5: https://huggingface.co/BAAI/bge-small-en-v1.5/tree/5c38ec7c405ec4b44b94cc5a9bb96e735b38267a
- intfloat/e5-small-v2: https://huggingface.co/intfloat/e5-small-v2/tree/ffb93f3bd4047442299a41ebb6fa998a38507c52
- cross-encoder/ms-marco-MiniLM-L-6-v2: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2/tree/233902d25c440f23af6f7d6e94d2946bac0bee0a
