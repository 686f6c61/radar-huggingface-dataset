# kurolace/kurolace-embed-small-zh-v1

## Resumen

Kurolace Embed Small ZH v1 es un modelo de embeddings de frases en chino, derivado por ajuste fino de BAAI/bge-small-zh-v1.5, desarrollado por el usuario kurolace. Su proposito es servir como codificador de texto ultraligero para busqueda semantica y recuperacion aumentada por generacion (RAG) en entornos con recursos muy limitados, especialmente dispositivos moviles y telefonos de gama baja. Con 23,9 millones de parametros totales, produce vectores de 512 dimensiones y se distribuye en tres formatos: pesos PyTorch FP32 (91,4 MB), ONNX FP16 (~46 MB) y ONNX INT8 (22,9 MB).

La propuesta de valor del modelo es el rendimiento en CPU: segun la model card, la variante ONNX INT8 ejecuta una inferencia de frase en aproximadamente 1,8 ms con 4 hilos de CPU, lo que lo hace viable para memoria de largo plazo de asistentes conversacionales y busqueda offline en Android. El autor declara que el ajuste fino se realizo exclusivamente con datos publicos de dialogo en chino, y lo orienta a investigacion, aprendizaje y proyectos personales de IA acompanante.

Es relevante ahora porque cubre un nicho concreto: embeddings chinos de calidad razonable que caben en un paquete de 23 MB y funcionan sin GPU. No compite en precision con modelos grandes, pero mejora de forma medible a su modelo base en las tareas de recuperacion que el autor reporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, 4 capas segun la model card) |
| Parametros totales | 23.953.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (safetensors), FP16 (ONNX), INT8 (ONNX cuantizado) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 (modelo base BAAI/bge-small-zh-v1.5 bajo licencia MIT) |
| Formato de pesos | safetensors, ONNX (FP16 e INT8) |
| Dimension de embedding | 512 |
| Tamano del repositorio | 0,2 GB |
| Libreria | sentence-transformers, transformers, ONNX Runtime, text-embeddings-inference |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 4 capas con salida de embedding de 512 dimensiones, heredado de la arquitectura de BAAI/bge-small-zh-v1.5 y ajustado por el autor. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; unicamente indica que el ajuste fino se hizo con datos publicos de dialogo en chino al 100 %. No se documentan innovaciones arquitectonicas propias mas alla del ajuste fino y la cuantizacion.

La innovacion practica esta en el empaquetado: el autor publica pesos en FP32, FP16 e INT8, con la variante INT8 optimizada para CPU en Android. El modelo forma parte de un ecosistema mas amplio descrito en el repositorio del autor (kurolace-memory-models), que incluye un modelo principal de 768 dimensiones con cuantizacion consciente del entrenamiento (QAT-INT8) y un reranker mini de 23 MB para un pipeline de dos etapas de recuperacion y reordenacion.

## Capacidades

- Generacion de embeddings de frases en chino para similitud semantica y recuperacion densa.
- Extraccion de caracteristicas (feature-extraction) compatible con sentence-transformers.
- Busqueda semantica y recuperacion para RAG sobre corpus en chino.
- Memoria de largo plazo para asistentes conversacionales: recuperacion de recuerdos por similitud coseno.
- Inferencia en CPU de dispositivos moviles mediante ONNX Runtime INT8.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio: es un modelo puramente de embeddings.
- Capacidad multilingue limitada al chino; no se declaran otros idiomas.

## Casos de uso

- Memoria de largo plazo en asistentes conversacionales moviles: el modelo indexa turnos de conversacion como vectores de 512 dimensiones y recupera recuerdos relevantes por similitud coseno. Su tamano de 22,9 MB en INT8 y su latencia de ~1,8 ms por consulta en CPU lo hacen adecuado para ejecutarse en el propio telefono sin conexion.
- RAG offline en aplicaciones Android: indexacion de documentacion o notas del usuario en el dispositivo, con recuperacion local antes de llamar a un LLM remoto, reduciendo coste de tokens y preservando privacidad.
- Filtrado y deduplicacion de dialogos en chino: comparacion de pares de frases para detectar duplicados o conversaciones redundantes en pipelines de limpieza de datos.
- Busqueda semantica en bases de conocimiento pequenas: catalogos de preguntas frecuentes, manuales o articulos en chino donde el coste de un modelo grande no se justifica.
- Prototipado rapido de sistemas de recuperacion: al caber en cualquier portatil y ejecutarse en CPU, permite validar arquitecturas RAG antes de invertir en modelos mayores.
- Clasificacion y agrupamiento de textos por similitud: clustering de consultas de usuarios o etiquetado semantico de tickets de soporte en chino.
- Segunda etapa ligera en pipelines de recuperacion: combinado con el reranker mini del mismo autor para reordenar candidatos recuperados por un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando con el modelo base BAAI/bge-small-zh-v1.5 en CPU con ONNX INT8:

| Modelo | NaturalConv R@1 | SoulChat R@1 | Composite Memory Top-1 / MRR | FP Gate ROC-AUC |
|---|---|---|---|---|
| BAAI/bge-small-zh-v1.5 (INT8) | 21,0 % | 11,7 % | 5/10 (0,6256) | 0,8859 |
| kurolace-embed-small-zh-v1 (INT8, 22,9 MB) | 26,0 % | 16,3 % | 7/10 (0,7645) | 0,9321 |

La mejora es consistente en las cuatro metricas, con incrementos de 5,0 y 4,6 puntos en recall@1 sobre los conjuntos de dialogo y de 2 aciertos en la tarea compuesta de memoria. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en FP32 ocupa aproximadamente 96 MB de memoria, en INT8 unos 24 MB.
- GPU recomendadas: ninguna imprescindible. Funciona en CPU; en GPU puede ejecutarse en cualquier tarjeta con al menos 1 GB de memoria (GTX 1050, RTX 3060, A100, H100), aunque no aporta ventaja frente a CPU por el tamano del modelo.
- Cabe en cualquier GPU de consumo e incluso en telefonos moviles de gama baja.
- Opciones de despliegue: ONNX Runtime (recomendado para INT8 en movil), sentence-transformers, transformers, text-embeddings-inference, endpoints de Hugging Face.
- Latencia declarada: ~1,8 ms por frase con 4 hilos de CPU en la variante INT8. No se publican cifras de throughput por lote ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| kurolace-embed-small-zh-v1 | 23,9 M | 512 | no disponible | Apache-2.0 | Chino, movil, ONNX INT8 |
| BAAI/bge-small-zh-v1.5 | ~24 M | 512 | 512 tokens | MIT | Chino, uso general |
| BAAI/bge-base-zh-v1.5 | ~102 M | 768 | 512 tokens | MIT | Chino, mayor precision |
| kurolace-embed-base-zh-v1 | no disponible | 768 | no disponible | no disponible | Version principal del mismo autor con QAT-INT8 |

El modelo supera a su base en las tareas reportadas por el autor, a costa de un ajuste especifico a dialogo. Frente a bge-base-zh-v1.5, de mayor tamano, no hay comparacion publicada; se espera menor precision general pero una huella mucho menor. La longitud de contexto de los modelos bge-small/base es de 512 tokens, dato que la model card de kurolace no confirma explicitamente.

## Limitaciones y advertencias

- Solo soporta chino; no se ha validado su comportamiento en otros idiomas.
- El ajuste fino se orienta a dialogo y memoria conversacional; su rendimiento en dominios tecnicos, juridicos o cientificos puede degradarse.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez; al entrenarse con datos publicos de dialogo, puede heredar sesgos presentes en ellos.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero la recuperacion puede devolver pasajes irrelevantes con alta similitud coseno.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara que el modelo esta pensado principalmente para investigacion, aprendizaje y proyectos personales; conviene revisar la atribucion al modelo base MIT.
- No se especifica la longitud maxima de contexto; asumir 512 tokens como en el modelo base es una precaucion razonable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los benchmarks reportados.
- La fecha de creacion indicada (2026-12-05) es futura respecto a la mayoria de referencias; verificar la vigencia del repositorio antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1
- Repositorio del autor (esquema completo, reranking en dos etapas y guia de portabilidad a movil): https://github.com/bxybfy-hash/kurolace-memory-models
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Version principal del autor (768 dimensiones, QAT-INT8): kurolace-embed-base-zh-v1
- Reranker mini del autor (23 MB): kurolace-reranker-tiny-zh-v1
