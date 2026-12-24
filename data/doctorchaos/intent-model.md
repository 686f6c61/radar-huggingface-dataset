# DoctorChaos/intent-model

## Resumen

intent-model es un modelo de clasificacion y deteccion de intencion orientado a pipelines de text-to-SQL, publicado por el usuario DoctorChaos en Hugging Face. Se construye mediante fine-tuning de microsoft/deberta-v3-large, un transformer encoder-only de 304 millones de parametros, sobre datos de Spider y del split de entrenamiento de AmbiQT (derivado de Spider), complementados con preguntas generadas por un LLM para bases de datos del conjunto de entrenamiento de Spider. Su proposito es doble: etiquetar la intencion de la consulta y detectar ambiguedad antes de traducir lenguaje natural a SQL.

El modelo resulta relevante porque la deteccion de ambiguedad es una de las causas mas frecuentes de fallo en sistemas text-to-SQL en produccion: una pregunta ambigua genera una consulta SQL sintacticamente valida pero semanticamente incorrecta. Un modelo ligero de encoder que actue como filtro previo permite pedir aclaraciones al usuario en lugar de ejecutar SQL erroneo.

Es un modelo muy reciente (creado el 14 de diciembre de 2026, actualizado el 17 de diciembre de 2026) y con escasa traccion publica: 0 descargas y 0 likes en el momento de la consulta. No dispone de pipeline declarado ni de resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DeBERTa-v3-large, con disentangled attention y embedding-sharing) |
| Parametros totales | 304 millones (heredados del modelo base microsoft/deberta-v3-large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite del modelo base DeBERTa-v3-large) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | No disponible (repositorio de 2,5 GB; el formato concreto no se documenta en la model card) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-large, un transformer encoder-only de 304 millones de parametros que emplea attention disentangled (descompone la interaccion entre tokens en contenido y posicion relativa) y un esquema de embedding-sharing entre la capa de entrada y la de salida. Al ser un encoder-only, no genera texto: produce representaciones o logits de clasificacion, lo que lo hace adecuado para tareas de etiquetado (intencion y ambiguedad) y no para generacion de SQL por si mismo.

El entrenamiento se realizo sobre tres fuentes segun la model card: el dataset Spider (CC BY-SA 4.0), el split de entrenamiento de AmbiQT, construido a partir de Spider y dedicado a la deteccion de ambiguedad en text-to-SQL, y preguntas redactadas por un LLM para grupos de bases de datos del conjunto de entrenamiento de Spider. No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset, la duracion del entrenamiento, hiperparametros, ni si se aplico RLHF, DPO u otra tecnica de alineacion. Tampoco se detallan innovaciones adicionales mas alla del fine-tuning sobre el backbone DeBERTa.

## Capacidades

- Clasificacion de intencion en consultas en lenguaje natural orientadas a bases de datos relacionales.
- Deteccion de ambiguedad: identificacion de preguntas que admiten mas de una interpretacion SQL valida.
- Etiquetado de entrada para pipelines text-to-SQL (filtro previo a la generacion de SQL).
- Clasificacion de texto en ingles: el modelo esta entrenado y etiquetado unicamente para ingles.
- No dispone de generacion de texto autoregresiva, tool calling, function calling ni capacidades de agente.
- No dispone de soporte de vision, audio ni modo de razonamiento explicito (etiquetas think).
- Uso previsto como componente discriminativo dentro de un sistema mayor, no como modelo conversacional.

## Casos de uso

- Filtro de ambiguedad en asistentes de consulta a bases de datos: antes de invocar un generador text-to-SQL, el modelo clasifica la pregunta y, si la marca como ambigua, el sistema pide aclaracion al usuario en lugar de ejecutar una consulta potencialmente incorrecta.
- Enrutamiento de intenciones en chatbots de analitica: clasificar si la consulta del usuario corresponde a una peticion de datos (text-to-SQL), a una pregunta informativa o a una accion distinta, y dirigirla al modulo adecuado.
- Higiene de pipelines de BI conversacional: preprocesar preguntas de negocio para detectar consultas que mencionan tablas o metricas ambiguas antes de generar SQL, reduciendo ejecuciones erroneas sobre datos de produccion.
- Control de calidad de datasets text-to-SQL: puntuar de forma automatica un conjunto de preguntas y etiquetar cuales son ambiguas, para curar o ampliar corpus de evaluacion.
- Clasificacion previa en entornos con presupuesto de computo limitado: al ser un encoder de 304 millones de parametros, puede ejecutarse en CPU o en GPU consumer como etapa barata de filtrado antes de modelos generadores mas costosos.
- Extraccion de etiquetas para analitica de consultas: agrupar las preguntas recibidas por tipo de intencion y detectar patrones de ambiguedad recurrente para mejorar la documentacion de los esquemas de datos.
- Modulo de seguridad de consultas: marcar preguntas que, por su ambiguedad o intencion, requieran revision humana antes de lanzar consultas sobre bases de datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un encoder de 304 millones de parametros, la inferencia es ligera en comparacion con modelos generadores: en precision fp32 se estiman del orden de 1,2 GB solo para pesos, y en fp16/bf16 aproximadamente 0,6 GB, mas el coste de las activaciones segun el tamano de lote y la longitud de secuencia (hasta 512 tokens).
- Cabe en GPU consumer: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; en CPU es viable para cargas de baja concurrencia.
- GPU de centro de datos (A100, H100, L40S, T4) no son necesarias, aunque permiten mayor throughput por lotes.
- Opciones de despliegue: al ser un transformer estandar de Hugging Face, es compatible con transformers, Text Embeddings Inference (TEI), ONNX Runtime y Triton; vLLM, llama.cpp, Ollama y TGI estan orientados a modelos generadores y no son el camino natural para este modelo, aunque no se documenta compatibilidad explicita en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoctorChaos/intent-model | 304 M (DeBERTa-v3-large) | 512 tokens | Clasificacion de intencion y deteccion de ambiguedad text-to-SQL | CC BY-SA 4.0 | Hugging Face, 0 descargas |
| microsoft/deberta-v3-large (modelo base) | 304 M | 512 tokens | Modelo de representacion generico en ingles | MIT | Hugging Face, ampliamente usado |
| Modelos especificos de AmbiQT | No disponible | No disponible | Deteccion de ambiguedad en text-to-SQL | No disponible | No disponible |
| Generadores text-to-SQL basados en LLM (por ejemplo, variantes de T5 o CodeLlama ajustadas a Spider) | Variable | Variable | Generacion de SQL | Variable | Disponible en Hugging Face, sin datos comparativos concretos en esta ficha |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible; el modelo es una especializacion de DeBERTa-v3-large y no se han publicado metricas que permitan situarlo frente a otros detectores de ambiguedad.

## Limitaciones y advertencias

- Solo soporta ingles: las preguntas en castellano u otros idiomas no estan cubiertas por el entrenamiento declarado.
- Ventana de contexto limitada a 512 tokens, insuficiente para esquemas de base de datos extensos o dialogos largos si se concatenan en la entrada.
- Modelo encoder-only: no puede generar SQL ni texto; debe combinarse con un generador u otro componente en el pipeline.
- Riesgo de alucinacion de etiquetas: como cualquier clasificador, puede asignar intencion o ambiguedad incorrectamente en dominios alejados de Spider.
- Sesgos conocidos: no documentados en la informacion disponible; los sesgos del modelo base DeBERTa-v3-large no se analizan en la model card.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribucion y share-alike; los productos derivados que redistribuyan el modelo o adaptaciones deben publicarse bajo la misma licencia. Conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- Traccion minima: 0 descargas y 0 likes, sin pipeline declarado ni evaluacion publicada; no hay evidencia independiente de su calidad en produccion.
- El repositorio ocupa 2,5 GB, coherente con pesos de un modelo de 304 millones en varios formatos o precisiones, pero el formato concreto no se especifica.
- Al estar construido sobre datos de Spider y preguntas generadas por un LLM, puede heredar errores de etiquetado de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DoctorChaos/intent-model
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543 (referencia del backbone; no enlazado en la model card)
- Dataset Spider: no disponible enlace en la informacion proporcionada
- Dataset AmbiQT: no disponible enlace en la informacion proporcionada
- Repositorio de codigo del modelo: no disponible
- Demo: no disponible
