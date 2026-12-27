# mangaba-ai/Mangaba-Embed-Edge

## Resumen

Mangaba-Embed-Edge es un modelo de embeddings de frases en portugues distribuido en formato ONNX por Mangaba AI, orientado a busqueda semantica en CPU y dispositivos sin GPU. Se obtiene por conversion a ONNX del modelo base intfloat/multilingual-e5-small (MIT), sin reentrenamiento adicional, y produce vectores de 384 dimensiones. El repositorio ocupa 0,6 GB e incluye dos variantes: `model.onnx` (449 MB, misma calidad que el original) y `model_int8.onnx` (113 MB, cuantizacion int8 con perdida de precision).

Su relevancia practica esta en el rendimiento en inferencia sobre CPU: segun las mediciones del autor, `model.onnx` mantiene la calidad del modelo PyTorch original (66,7 % de acierto en primer lugar y 94,0 % en top 10 sobre 2.000 preguntas de SQuAD v1 en portugues evaluadas contra 2.067 fragmentos) con un tiempo mediano de 9,4 ms por pregunta frente a 30,7 ms del original, es decir, 3,3 veces mas rapido. La variante int8 reduce el tamano 4 veces a costa de unos 6 puntos en el acierto en primer lugar.

El modelo esta pensado para escenarios de recuperacion de informacion y similitud semantica en portugues (pt-br), con licencia MIT y compatibilidad con endpoints de text-embeddings-inference. La model card indica que los pesos son propiedad intelectual de Mangaba AI y que el modelo base pertenece a sus autores bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), derivado de intfloat/multilingual-e5-small |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en el ejemplo de tokenizacion) |
| Tipos de cuantizacion | ONNX FP32 (`model.onnx`, 449 MB) e int8 (`model_int8.onnx`, 113 MB) |
| Idiomas soportados | Portugues (pt, pt-br) y multilingue (herencia de multilingual-e5-small) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, `model_int8.onnx`); dimension de embedding: 384 |

## Arquitectura y entrenamiento

Se trata de un modelo basado en un encoder transformer de la familia BERT, obtenido a partir de intfloat/multilingual-e5-small. La model card indica explicitamente que los pesos fueron convertidos a ONNX por Mangaba AI «sem novo treino», es decir, sin un proceso de entrenamiento adicional. Por tanto, no hay datos propios de preentrenamiento, fine-tuning, RLHF o DPO atribuibles a este repositorio; las caracteristicas del modelo son las del base.

La innovacion practica reside en la conversion y empaquetado para inferencia en CPU con ONNX Runtime: el ejemplo de uso aplica pooling medio sobre la salida del encoder ponderado por `attention_mask`, normalizacion L2 y los prefijos `query: ` y `passage: `, propios de la familia E5, para codificar preguntas y fragmentos respectivamente.

## Capacidades

- Generacion de embeddings de frases y fragmentos de texto en portugues con vectores de 384 dimensiones.
- Similitud semantica (`pipeline_tag: sentence-similarity`) y recuperacion semantica de fragmentos.
- Codificacion con prefijos `query: ` y `passage: ` para el patron consulta-documento de E5.
- Ejecucion en CPU mediante ONNX Runtime (`CPUExecutionProvider`), sin GPU.
- Dos perfiles de rendimiento: FP32 (misma calidad que el original) e int8 (menor huella, menor precision).
- Cobertura multilingue heredada del modelo base.
- No hay informacion de soporte de tool calling, agentes, modo de razonamiento, vision o audio en la informacion disponible.

## Casos de uso

- Busqueda semantica sobre documentos en portugues en servidores sin GPU: codificar consultas con `query: ` y fragmentos con `passage: `, y ordenar por similitud coseno; el soporte ONNX y la latencia de 9,4 ms por pregunta (CPU, 1 hilo) permiten servir la busqueda en hardware modesto.
- Sistemas de preguntas y respuestas extractivas (RAG) en portugues: recuperar los fragmentos mas relevantes antes de pasar la pregunta a un modelo generador, con la referencia del autor de 66,7 % de acierto en primer lugar y 94,0 % en top 10 sobre SQuAD v1 en portugues.
- Deduplicacion y agrupacion de contenido: comparar embeddings de articulos, tickets o descripciones para detectar duplicados por similitud.
- Clasificacion de texto por similitud a etiquetas: codificar etiquetas como fragmentos y asignar la de mayor similitud a cada documento.
- Despliegue en dispositivos edge o contenedores de baja memoria: la variante `model_int8.onnx` (113 MB) reduce 4 veces el tamano, adecuada cuando prima el consumo de memoria y disco sobre los ~6 puntos de precision en primer lugar.
- Filtrado de candidatos en pipelines de recuperacion: usar la variante int8 para una primera pasada rapida y el modelo FP32 para reordenar.
- Integracion en servicios compatibles con text-embeddings-inference mediante endpoints, segun las etiquetas del repositorio.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion con 2.000 preguntas del SQuAD v1 en portugues, cada una buscada entre 2.067 fragmentos; mediana sobre 300 preguntas en un Mac con 1 hilo):

| Variante | Tamano | Acierto en primer lugar | Entre los 10 primeros | Tiempo por pregunta (CPU, 1 hilo) |
|---|---|---|---|---|
| PyTorch original (referencia) | 449 MB | 66,7 % | 94,0 % | 30,7 ms |
| `model.onnx` | 449 MB | 66,7 % | 94,0 % | 9,4 ms |
| `model_int8.onnx` | 113 MB | 60,5 % | 90,3 % | 6,6 ms |

Segun el autor, `model.onnx` reproduce el resultado del original y es 3,3 veces mas rapido; `model_int8.onnx` es 4 veces menor y pierde aproximadamente 6 puntos en el acierto en primer lugar. No se han publicado otros resultados de benchmarks (como MMLU o MTEB) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime (`CPUExecutionProvider`), sin necesidad de GPU.
- Huella de disco: 449 MB para `model.onnx` y 113 MB para `model_int8.onnx`; repositorio de 0,6 GB en total.
- VRAM estimada: no disponible; el modelo esta disenado para funcionar en CPU.
- GPU recomendadas: no disponibles; no se documenta uso en GPU.
- Cabe en cualquier equipo de escritorio, portatil o dispositivo edge por su tamano (en especial la variante int8).
- Despliegue: ONNX Runtime en Python (ejemplo con `onnxruntime` y `AutoTokenizer`); etiquetas del repo indican text-embeddings-inference y compatibilidad con endpoints.
- Rendimiento medido en CPU (1 hilo, Mac): 9,4 ms por pregunta (FP32) y 6,6 ms (int8); el original PyTorch requiere 30,7 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Mangaba-Embed-Edge (`model.onnx`) | no disponible | 512 tokens | ONNX | MIT | 66,7 % top-1 / 94,0 % top-10 (SQuAD pt); 9,4 ms por pregunta en CPU |
| intfloat/multilingual-e5-small (base) | no disponible | 512 tokens | PyTorch/safetensors (no detallado en la ficha) | MIT | 66,7 % top-1 / 94,0 % top-10 (SQuAD pt, referencia); 30,7 ms por pregunta en CPU |
| Mangaba-Embed-Edge (`model_int8.onnx`) | no disponible | 512 tokens | ONNX int8 | MIT | 60,5 % top-1 / 90,3 % top-10 (SQuAD pt); 6,6 ms por pregunta en CPU |

El unico comparable documentado es el propio modelo base; no hay datos en la informacion disponible para comparar con otras familias de modelos de embeddings.

## Limitaciones y advertencias

- Al ser una conversion sin reentrenamiento, cualquier sesgo o limitacion del modelo base intfloat/multilingual-e5-small se hereda.
- La variante `model_int8.onnx` pierde aproximadamente 6 puntos de acierto en primer lugar; no es adecuada si priman el ranking top-1.
- La evaluacion publicada se limita a SQuAD v1 en portugues con fragmentos de un corpus concreto (2.067 fragmentos); no hay datos de rendimiento en otros dominios ni en otros idiomas.
- No hay informacion disponible sobre sesgos, riesgo de alucinacion en tareas generativas (el modelo no es generativo) ni sobre calidad de los vectores en usos fuera de recuperacion.
- El ejemplo de uso fija `max_length=512`; textos mas largos se truncan en la tokenizacion.
- Para mantener el rendimiento esperado es necesario respetar los prefijos `query: ` y `passage: `; el uso sin ellos no esta documentado.
- Licencia MIT para los pesos; la model card atribuye los derechos del ajuste y los pesos resultantes a Mangaba AI y los del modelo base a sus autores bajo MIT. No se identifican restricciones de uso comercial adicionales en la informacion disponible.
- No hay informacion sobre evaluaciones independientes del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Embed-Edge
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Coleccion Models de tarefa (Mangaba AI): https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Informe del autor sobre busca semantica en CPU con ONNX: https://www.mangaba.ia.br/artigos/busca-semantica-na-cpu-onnx
- Sitio de Mangaba AI: https://mangaba.ia.br
- Todos los modelos y bases: https://huggingface.co/mangaba-ai
