# mangaba-ai/Mangaba-Embed-Edge

## Resumen

Mangaba-Embed-Edge es un modelo de embeddings de frases (sentence-similarity) publicado por Mangaba AI, un proyecto brasileño en fase de constitucion. Se trata de una conversion a ONNX de los pesos de `intfloat/multilingual-e5-small` (licencia MIT), sin reentrenamiento adicional, orientada a ejecutar busqueda semantica en CPU, servidores modestos y dispositivos sin GPU. Genera vectores densos de 384 dimensiones y se distribuye en dos variantes: `model.onnx` (449 MB, precision completa) y `model_int8.onnx` (113 MB, cuantizacion int8).

El modelo resuelve un problema muy concreto: desplegar recuperacion semantica multilingue (con foco declarado en portugues) en entornos de borde donde no hay acelerador hardware. La model card reporta que la version ONNX de precision completa reproduce exactamente los resultados del original en PyTorch (66,7 % de acierto en primer puesto y 94,0 % en top-10 sobre un test de 2.000 preguntas de SQuAD v1 en portugues) con una latencia de 9,4 ms por consulta frente a 30,7 ms del original, es decir, 3,3 veces mas rapido en una sola hebra de CPU.

Es relevante ahora por su tamano reducido (repo de 0,6 GB), su licencia permisiva y su compatibilidad con `text-embeddings-inference` y endpoints, lo que lo hace util para prototipos de RAG ligeros, busqueda documental interna y sistemas embebidos. No es un modelo generativo: solo produce representaciones vectoriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), heredada de intfloat/multilingual-e5-small |
| Parametros totales | no disponible (modelo base de tipo "small"; el repo pesa 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncacion configurada en el ejemplo de uso) |
| Tipos de cuantizacion | FP32 (`model.onnx`) e int8 (`model_int8.onnx`) |
| Idiomas soportados | portugues (pt) y multilingue (heredado del modelo base) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`); tokenizer de Transformers |
| Dimension del embedding | 384 |
| Prefijos requeridos | `query: ` para consultas, `passage: ` para pasajes |
| Libreria | onnxruntime (Python), `library_name: onnx` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT multilingue pequeno, tomado directamente de `intfloat/multilingual-e5-small`. Mangaba AI no realizo ningun entrenamiento nuevo: la model card indica explicitamente que son "los pesos del intfloat/multilingual-e5-small convertidos para ONNX sin nuevo entrenamiento". Por tanto, las caracteristicas de entrenamiento (datos, tokens vistos, uso de pares de texto, posible entrenamiento contrastivo) corresponden al modelo original de intfloat, no documentadas en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la conversion y el empaquetado: exportacion a ONNX para ejecucion en `CPUExecutionProvider`, pooling medio ponderado por la mascara de atencion y normalizacion L2, tal como muestra el codigo de la model card. Se ofrecen dos variantes con un compromiso explicito entre precision y tamano: la version FP32 conserva los resultados del original (66,7 % top-1, 94,0 % top-10) con una ganancia de 3,3x en latencia, mientras que la int8 reduce el tamano 4x (113 MB) a costa de unos 6 puntos en top-1 (60,5 %) y 3,7 puntos en top-10 (90,3 %).

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones para similitud semantica y recuperacion.
- Busqueda semantica en portugues y otros idiomas cubiertos por el modelo base multilingue.
- Recuperacion densa (dense retrieval) con prefijos `query:` y `passage:` para separar consultas y documentos.
- Ejecucion en CPU sin GPU mediante ONNX Runtime.
- Compatibilidad declarada con `text-embeddings-inference` y endpoints compatibles.
- Dos niveles de cuantizacion para ajustar precision frente a memoria y disco.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de representaciones.

## Casos de uso

- Busqueda semantica en documentacion legal o administrativa en portugues: el modelo indexa fragmentos con el prefijo `passage:` y responde consultas con `query:`; la model card lo demuestra con preguntas sobre plazos de recurso de multas.
- RAG ligero en servidores sin GPU: al ejecutarse en CPU con 9,4 ms por consulta (1 hebra), se puede integrar como etapa de recuperacion en un pipeline de preguntas y respuestas sobre una base documental interna.
- Busqueda en dispositivos de borde o embebidos: la variante int8 de 113 MB cabe en dispositivos con poca memoria y permite busqueda semantica offline sin conexion.
- Deduplicacion y agrupacion de documentos: los embeddings permiten calcular similitud entre textos para detectar duplicados o agrupar contenidos por tema.
- Clasificacion y enrutado de tickets de soporte: comparar el embedding de un ticket entrante con embeddings de categorias predefinidas para asignar cola o prioridad.
- Filtrado previo en sistemas multilingues: usar el modelo como primera etapa de recuperacion barata antes de un reranker mas costoso, gracias a su baja latencia.
- Moderacion o deteccion de contenido similar: comparar mensajes nuevos contra una base de casos conocidos mediante similitud coseno.

## Benchmarks y rendimiento

Datos reportados en la model card sobre 2.000 preguntas de SQuAD v1 en portugues, cada una buscada entre 2.067 fragmentos (mediana de 300 preguntas, Mac, 1 hebra de CPU):

| Variante | Tamano | Acierto en 1er puesto | Acierto en top-10 | Tiempo por consulta |
|---|---|---|---|---|
| PyTorch original (referencia) | 449 MB | 66,7 % | 94,0 % | 30,7 ms |
| `model.onnx` (FP32) | 449 MB | 66,7 % | 94,0 % | 9,4 ms |
| `model_int8.onnx` | 113 MB | 60,5 % | 90,3 % | 6,6 ms |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: es el caso de uso principal; funciona con ONNX Runtime y `CPUExecutionProvider`.
- VRAM: no requiere GPU; en CPU el consumo de memoria es bajo (modelo de 449 MB en FP32 o 113 MB en int8, mas el tokenizer y los tensores de activacion).
- GPU: no necesaria; no se documentan requisitos ni aceleracion GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles modestos y dispositivos de borde; la variante int8 esta pensada para entornos con poca memoria y disco.
- Despliegue: onnxruntime en Python, `text-embeddings-inference` y endpoints compatibles segun los tags del repo.
- Latencia: 9,4 ms por consulta con FP32 y 6,6 ms con int8 en una sola hebra de CPU (Mac), segun la model card. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Mangaba-Embed-Edge | no disponible (base small) | 512 | 384 | MIT | ONNX (FP32/int8) | Conversion ONNX de e5-small, enfocada a CPU |
| intfloat/multilingual-e5-small | no disponible (small) | 512 | 384 | MIT | safetensors/PyTorch | Modelo base original; misma calidad en FP32 |
| intfloat/multilingual-e5-base | no disponible (base) | 512 | 768 | MIT | safetensors/PyTorch | Mayor capacidad y dimension, mas coste en CPU |

La comparativa se limita al ecosistema E5 porque la informacion proporcionada no incluye otros modelos de embeddings de referencia (por ejemplo, de la familia BGE o MiniLM) con datos verificables.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni produce texto, solo embeddings.
- La variante int8 pierde precision de forma medible: unos 6 puntos en top-1 y 3,7 en top-10 frente a FP32.
- El contexto esta limitado a 512 tokens; los documentos mas largos deben fragmentarse.
- El foco declarado es el portugues; aunque hereda capacidades multilingues del modelo base, no se documenta su rendimiento en castellano ni en otros idiomas.
- Riesgo de sesgos y alucinaciones heredado del modelo base y de sus datos de entrenamiento, no documentados en la informacion disponible.
- La model card menciona que la titularidad esta registrada a nombre del fundador hasta la constitucion de la empresa; conviene verificar la cadena de titularidad antes de un uso comercial, aunque la licencia declarada es MIT.
- El modelo tiene muy poca traccion (58 descargas, 0 likes) y fue creado en noviembre de 2026; no hay validacion externa independiente de los resultados reportados.
- Para produccion, conviene evaluar la variante FP32 frente a int8 con el propio corpus antes de elegir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Embed-Edge
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Informe tecnico del autor: https://www.mangaba.ia.br/artigos/busca-semantica-na-cpu-onnx
- Sitio de Mangaba AI: https://mangaba.ia.br
