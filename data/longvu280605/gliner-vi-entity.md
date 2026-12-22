# longvu280605/gliner-vi-entity

## Resumen

`longvu280605/gliner-vi-entity` es un ajuste fino (fine-tune) del modelo de extraccion de entidades GLiNER multi v2.1, orientado a la extraccion de entidades nombradas en vietnamita. Lo desarrolla el usuario `longvu280605` y se publica en Hugging Face como un modelo de token-classification con libreria `gliner`. El modelo parte del checkpoint `urchade/gliner_multi-v2.1` (encoder mDeBERTa-v3-base) y se ha entrenado para reconocer 27 tipos de entidades agrupadas en tres bloques: 10 tipos core, 8 de reglamento universitario y 9 de comercio electronico.

La relevancia practica del modelo es acotada: la propia model card indica que es de uso interno y no publico, porque los datos de entrenamiento incluyen documentos con derechos de autor de una empresa y las etiquetas fueron generadas por un LLM (Claude). Ademas, el modelo solo debe usarse con las 27 etiquetas entrenadas; para etiquetas nuevas el rendimiento cae a F1 entre 0,34 y 0,43. Es, por tanto, un modelo de proposito especifico para un pipeline concreto de extraccion de entidades en vietnamita, no un modelo generalista.

El repositorio ocupa 1,2 GB y se distribuye bajo licencia `other` (no estandar), lo que condiciona su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base) con cabecera GLiNER de extraccion de spans |
| Parametros totales | no disponible (repo de 1,2 GB; el backbone mDeBERTa-v3-base ronda los 280 M, pero no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (span maximo de 30 palabras, ampliado desde 12 en el modelo original) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | `other` |
| Formato de pesos | no disponible (libreria `gliner`, framework `pytorch`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLiNER: un encoder transformer (mDeBERTa-v3-base en la version multi) que proyecta representaciones de tokens y de etiquetas al mismo espacio para predecir spans de entidades mediante clasificacion por similitud, sin necesidad de una lista fija de clases en la cabeza. El ajuste fino amplia el span maximo de 12 a 30 palabras y congela los embeddings de tokens durante el entrenamiento. En cada ejemplo de entrenamiento se elimina aleatoriamente un subconjunto de etiquetas, una tecnica habitual en GLiNER para mejorar la generalizacion a etiquetas no vistas.

El entrenamiento se realizo con `gliner 0.2.26`, semilla 2, sobre 804 fragmentos (chunks) anotados por Claude Sonnet y procedentes de 12 dominios. Las 27 etiquetas se expresan como descripciones en vietnamita (por ejemplo, "to chuc / co quan"). Las anotaciones son sinteticas (generadas por LLM) y no han sido revisadas por anotadores humanos, lo que introduce ruido de etiquetado que conviene tener en cuenta.

## Capacidades

- Extraccion de entidades nombradas en vietnamita sobre 27 tipos predefinidos (10 core, 8 de reglamento universitario y 9 de comercio electronico).
- Prediccion de spans de hasta 30 palabras, util para entidades largas como nombres de organismos o denominaciones administrativas.
- Soporte de umbral de confianza configurable (`threshold`, recomendado 0,6; 0,8 en dominios con pack especifico) y modo `flat_ner=True` para evitar entidades solapadas.
- Capacidad de consultar etiquetas por descripcion en vietnamita en tiempo de inferencia.
- No es un modelo generativo: no hace tool calling, ni razonamiento multi-paso, ni agentes, ni vision, ni audio.

## Casos de uso

- Extraccion de entidades en documentos administrativos vietnamitas: el modelo identifica personas, organizaciones y unidades administrativas en textos de tramites, con spans de hasta 30 palabras que cubren denominaciones largas de organismos.
- Procesamiento de reglamentos universitarios: los 8 tipos especificos de este dominio permiten extraer entidades normativas de documentos academicos internos, con umbral recomendado de 0,8 si se dispone del pack del dominio.
- Analisis de documentos de comercio electronico: los 9 tipos de este bloque permiten estructurar informacion de pedidos, vendedores y productos en un pipeline de extraccion por lotes.
- Enriquecimiento de bases de datos documentales: dado un corpus de chunks, el modelo etiqueta entidades y alimenta indices de busqueda o grafos de conocimiento en vietnamita.
- Clasificacion previa a revision humana: con F1 de 0,801 en el conjunto agregado de 8 dominios, el modelo sirve como primera pasada de anotacion que luego revisa un humano.
- Extraccion en dominios regulados (y medico, fiscal, procedimientos administrativos): el modelo reporta F1 de 0,824, 0,675 y 0,785 respectivamente, por lo que es adecuado como apoyo en esos flujos, con especial cautela en el dominio fiscal por su F1 mas bajo.
- Integracion en pipelines de procesamiento de lenguaje natural en produccion interna: al ser un modelo de token-classification de 1,2 GB, se puede servir con la libreria `gliner` en un servicio interno de extraccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (F1 strict, tipos core, modelo solo, umbral 0,6):

| Conjunto | F1 |
|---|---|
| 8 dominios sin pack, agregado (240 chunks) | 0,801 |
| Y te / Thu te / Thu tuc hanh chinh | 0,824 / 0,675 / 0,785 |
| Tipos no entrenados (tipos YHCT) | 0,34 - 0,43 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica que el modelo es entre 5 y 20 veces mas lento que PhoBERT, con una latencia p95 en GPU de aproximadamente 318 ms por chunk.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,2 GB en pesos, por lo que en fp32 se situaria en torno a 1-2 GB y en fp16/bf16 por debajo de 1 GB (estimacion no confirmada por la model card).
- GPU recomendadas: no disponible. Por tamano del backbone (mDeBERTa-v3-base) cabe en GPU consumer de gama media y alta (por ejemplo, RTX 3060 en adelante), aunque no se especifica en la informacion.
- Cabe en GPU consumer: si, por el tamano del modelo, aunque no hay datos oficiales de despliegue.
- Opciones de despliegue: libreria `gliner` (unica documentada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p95 de aproximadamente 318 ms por chunk en GPU, segun la model card; entre 5 y 20 veces mas lento que PhoBERT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `longvu280605/gliner-vi-entity` | no disponible (backbone mDeBERTa-v3-base) | no disponible (span max 30 palabras) | F1 0,801 agregado en 8 dominios; 0,824 en y te; 0,675 en thu te | `other` (uso interno, no publico) | Hugging Face, 1 descarga |
| `urchade/gliner_multi-v2.1` (modelo base) | no disponible | no disponible (span max 12 palabras) | no disponible en la informacion | Apache-2.0 | Hugging Face publico |
| PhoBERT | no disponible | no disponible | no disponible; la model card solo indica que es 5-20 veces mas rapido | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido: la model card indica explicitamente "solo uso interno, no publico", por la presencia de documentos con derechos de autor de una empresa en los datos de entrenamiento.
- Licencia `other` no estandar: conviene revisar los terminos antes de cualquier uso comercial o redistribucion.
- Etiquetas generadas por LLM (Claude) y no revisadas por humanos: existe ruido de etiquetado y posible sesgo del anotador automatico.
- Rendimiento bajo en etiquetas no entrenadas: F1 entre 0,34 y 0,43; no debe usarse para preguntar por tipos nuevos.
- Rendimiento desigual entre dominios: F1 de 0,675 en el dominio fiscal frente a 0,824 en el dominio medico.
- Solo vietnamita: no se documenta soporte multilingue.
- Latencia elevada: 5-20 veces mas lento que PhoBERT, con p95 de unos 318 ms por chunk en GPU.
- Repositorio con muy poca traccion (1 descarga, 0 likes) y creado en diciembre de 2026: no hay evidencia de mantenimiento ni de validacion externa.
- Modelo de extraccion, no generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/longvu280605/gliner-vi-entity
- Modelo base: https://huggingface.co/urchade/gliner_multi-v2.1
