# ericlewis/herb-150m-int8

## Resumen

herb-150m-int8 es la versión cuantizada a INT8 del modelo ericlewis/herb-150m, un encoder de tipo UltraBERT especializado en una tarea poco convencional: la extracción de decisiones tipadas (typed decisions) a partir de texto. No es un modelo generativo ni un LLM conversacional, sino un extractor de características (feature-extraction) que, dado un estado textual y un conjunto de preguntas con tipos definidos (booleano, elección múltiple, etc.), devuelve respuestas estructuradas. Lo desarrolla el usuario ericlewis y se publica bajo licencia Apache 2.0.

El modelo base cuenta con 151.173.888 parámetros (aproximadamente 150M) y esta diseñado exclusivamente para inglés. Esta variante INT8 aplica cuantización automática por canal de salida en las 168 capas lineales del encoder, manteniendo los embeddings y las normas en bfloat16 y la cabeza de decisión (HybridSetAttentionHead) estrictamente en float32 para preservar la precisión de la clasificación final. El resultado es un paquete de aproximadamente 1,3 GB que elimina la dependencia de torchao y se integra de forma nativa con transformers >= 5.24.

Su relevancia actual radica en que ofrece una alternativa ligera y determinista a los LLM para tareas de extracción estructurada, con un consumo de recursos muy inferior y una interfaz específica (`pipeline("decision", ...)`) que devuelve decisiones tipadas en lugar de texto libre. Es útil en pipelines donde se necesita clasificar o decidir sobre estados de negocio sin recurrir a la generación autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UltraBERT (encoder transformer) con HybridSetAttentionHead para decisiones; capas lineales cuantizadas INT8 por canal de salida |
| Parametros totales | 151.173.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 por canal de salida en 168 capas lineales; embeddings y normas en bfloat16; cabeza de decisión en float32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye joint_head.safetensors), ONNX, transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura UltraBERT, un encoder transformer orientado a la extracción de representaciones, al que se añade una cabeza denominada HybridSetAttentionHead que opera sobre conjuntos de preguntas tipadas. La variante INT8 cuantiza 168 capas lineales con escalas float32 por canal de salida, mientras que los embeddings y las normas permanecen en bfloat16 y la cabeza de decisión se mantiene en float32 para no degradar la precisión de las decisiones. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal es el soporte nativo de dos interfaces: `AutoModelForMultipleChoice` a través de `HerbForDecisions` y el pipeline nativo `pipeline("decision", ..., trust_remote_code=True)` de transformers >= 5.24 mediante `HerbForDecision`. Además, la cuantización elimina la dependencia de torchao, simplificando el despliegue. No se detallan otras innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de decisiones tipadas: dado un estado textual y un conjunto de preguntas con tipos (por ejemplo, `noul` para booleano y `choice` para elección múltiple), devuelve respuestas estructuradas.
- Clasificación booleana y de elección múltiple sobre texto en inglés.
- Extracción de características (feature-extraction) mediante el encoder UltraBERT.
- Soporte de `AutoModelForMultipleChoice` y del pipeline `decision` con `trust_remote_code=True`.
- No dispone de generación de texto libre, razonamiento multi-paso, tool calling ni capacidades de agente.
- No soporta visión, audio ni modo thinking.
- Multilingüismo limitado al inglés.

## Casos de uso

- Clasificación de estados de facturas: el modelo puede determinar si una factura está impaga y el método de pago a partir de un texto como "Invoice #418 ($240.00) was paid on 2026-11-26 via ACH", devolviendo decisiones booleanas y de elección múltiple de forma determinista.
- Enrutamiento de tickets de soporte: dado el texto de una incidencia, extraer decisiones tipadas (categoría, urgencia, requiere escalado) para dirigir el ticket al equipo adecuado.
- Validación de formularios y documentos: comprobar condiciones booleanas sobre campos textuales (por ejemplo, si un contrato contiene una cláusula de renovación automática) sin necesidad de un LLM generativo.
- Extracción de atributos en pipelines ETL: clasificar registros textuales en categorías predefinidas con criterios explícitos, integrándose en procesos batch gracias a su bajo coste computacional.
- Moderación o filtrado por reglas: evaluar si un texto cumple una serie de condiciones tipadas (spam, contenido sensible, idioma) y devolver un veredicto estructurado.
- Preprocesamiento para sistemas mayores: usar las decisiones tipadas como señal de entrada para un LLM o un sistema de reglas posterior, reduciendo la carga del modelo generativo.
- Despliegue en entornos con recursos limitados: al ser un modelo de 150M en INT8, puede ejecutarse en CPU o en GPUs de gama baja para tareas de clasificación de alto volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,3 GB; en INT8 con pesos en safetensors, la huella en memoria es de aproximadamente 1-2 GB, incluyendo la cabeza en float32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. También puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (>= 5.24) con `trust_remote_code=True`, pipeline `decision`, `AutoModelForMultipleChoice`; también hay pesos ONNX en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ericlewis/herb-150m-int8 | 151M | no disponible | Decisiones tipadas / feature-extraction | Apache 2.0 | Hugging Face |
| ericlewis/herb-150m (base) | 151M | no disponible | Decisiones tipadas / feature-extraction | Apache 2.0 | Hugging Face |
| Encoders tipo BERT base (p. ej. bert-base-uncased) | 110M | 512 tokens | Clasificación / feature-extraction | Apache 2.0 | Hugging Face |

La comparación con encoders genéricos es aproximada, ya que herb-150m-int8 incorpora una cabeza específica para decisiones tipadas que no está presente en los encoders estándar. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- No es un modelo generativo: no produce texto libre ni razona de forma multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero puede producir decisiones incorrectas si el estado textual es ambiguo o está fuera de la distribución de entrenamiento.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- La longitud de contexto no está especificada; textos largos pueden truncarse o degradar el rendimiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene revisarlo antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base y de los datos de entrenamiento.
- La cuantización INT8 puede introducir pequeñas pérdidas de precisión frente al modelo base, aunque la cabeza se mantiene en float32 para mitigarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ericlewis/herb-150m-int8
- Modelo base: https://huggingface.co/ericlewis/herb-150m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
