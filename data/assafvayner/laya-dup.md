# assafvayner/laya-dup

## Resumen

Laya es un modelo de decisión no autorregresivo y multilingüe desarrollado por assafvayner (con documentación y repositorio asociados al proyecto Laya). A diferencia de un modelo generativo, no produce texto: recibe un estado (texto libre, correo, ticket o JSON) junto con preguntas tipadas y devuelve respuestas tipadas acompañadas de probabilidades calibradas, todo en un único paso forward de aproximadamente 33 ms. Está pensado como un "System 1" de decisión rápida, orientado a tareas de clasificación, enrutamiento, scoring y guardarraíles.

El modelo se entrena con aprendizaje por refuerzo contra reglas de puntuación estrictamente propias (RLCD), de modo que la única forma de maximizar la recompensa es reportar probabilidades honestas y bien calibradas. Al no generar texto, elimina la necesidad de parsear la salida y reduce el riesgo de alucinación a nivel de contenido generado. El checkpoint identificado en el Hub, `assafvayner/laya-dup`, cuenta con 421.293.830 parámetros en formato safetensors y un repositorio de 2,4 GB.

La relevancia actual del modelo radica en su enfoque: sustituir llamadas a LLM generativos en tareas de decisión estructurada por un clasificador calibrado, más rápido y determinista en su formato de salida. La model card menciona soporte para más de 100 idiomas y una variante `laya-multilingual` con contexto de hasta 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo orientado a clasificación (System 1), segun la model card; detalles de capas y atencion no disponibles |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens en `laya-multilingual`; limite por defecto de 1.024 tokens |
| Tipos de cuantizacion | no disponible (la model card menciona ruta ONNX Runtime y ruta GPU TileLang, sin detallar cuantizaciones) |
| Idiomas soportados | mas de 100 idiomas segun la model card; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); soporte ONNX mencionado como extra |

## Arquitectura y entrenamiento

La model card describe Laya como un modelo de decisión no autorregresivo: dado un estado y un conjunto de preguntas tipadas (`choice`, `score`, `noul`), produce respuestas tipadas con probabilidades calibradas en un solo paso forward. El entrenamiento se realiza con aprendizaje por refuerzo contra reglas de puntuación estrictamente propias (RLCD, reinforcement learning with calibrated decisions), lo que incentiva la calibración matemática de las probabilidades. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de ajuste supervisado.

El sistema incluye un componente `Router` que detecta el script y el idioma del texto y enruta las peticiones al checkpoint adecuado (inglés o multilingüe). Se mencionan además optimizaciones de inferencia: una ruta rápida en GPU basada en TileLang, soporte de ONNX Runtime y un servidor HTTP (`laya-serve`) con pool de inferencia. La model card indica que los checkpoints publicados funcionan zero-shot, pero que el ajuste fino sobre decisiones del propio dominio es donde se produce la mayor mejora de precisión.

## Capacidades

- Clasificación de texto con salida tipada: preguntas de tipo `choice` (selección entre opciones), `score` (puntuación ordinal) y `noul` (probabilidad de sí/no).
- Probabilidades calibradas en una sola pasada forward, sin generación de texto ni parseo posterior.
- Enrutamiento y scoring: asignación de departamento, prioridad, riesgo de churn y otras etiquetas operativas.
- Guardarraíles y moderación: evaluación de contenido con probabilidades explícitas.
- Soporte multilingüe de más de 100 idiomas mediante el checkpoint `laya-multilingual`.
- Procesamiento de documentos largos de hasta 8.192 tokens con `max_len=8192`.
- Integraciones: servidor HTTP (`laya[serve]`), servidor MCP (`laya[mcp]`), LangChain y LangGraph (`laya[langchain]`), ONNX Runtime (`laya[onnx]`) y ruta GPU rápida (`laya[fast]`).
- No soporta tool calling generativo ni razonamiento multi-paso en el sentido de un LLM; su función es la decisión puntual sobre un estado dado.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y devuelve el departamento (`choice`) y la urgencia (`score`) con probabilidades calibradas, lo que permite umbrales de derivación automática y revisión humana solo en casos de baja confianza.
- Enrutamiento de correo entrante: clasificación en categorías operativas (facturación, técnico, otros) con una sola llamada de ~33 ms, adecuada para volúmenes altos donde un LLM generativo resultaría caro y lento.
- Detección de riesgo de churn: la pregunta `noul` devuelve la probabilidad de que el usuario amenace con cancelar, útil para activar flujos de retención con un umbral configurable.
- Moderación y guardarraíles: evaluación de mensajes de usuario contra criterios definidos, con probabilidad explícita en lugar de una salida de texto que requiera interpretación.
- Extracción de decisiones sobre JSON: al aceptar estados en formato JSON, puede clasificar registros estructurados en pipelines de datos sin necesidad de convertir todo a lenguaje natural.
- Procesamiento de documentos largos: con `max_len=8192` en `laya-multilingual`, puede decidir sobre contratos, informes o hilos de conversación extensos, aunque la propia model card advierte que la precisión decae más allá de unos 4.000 tokens y recomienda validar con datos propios.
- Integración en agentes LangChain/LangGraph: como nodo de decisión determinista en formato, puede sustituir llamadas a LLM en pasos de clasificación dentro de un grafo de agente.

## Benchmarks y rendimiento

La model card proporciona un dato de precisión sobre el benchmark de decisiones tipadas (2.000 decisiones en cuatro flujos de trabajo):

| Modelo | Precision en typed-decisions |
|---|---|
| `laya-typed-decisions` (ajustado) | 0,766 |
| Checkpoint base en inglés | 0,362 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas con otros modelos. La model card sí indica latencias: aproximadamente 33 ms por paso forward y alrededor de 1,7 s para una entrada de 4.000 tokens en una GPU de Apple.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 421 millones de parámetros, los pesos en fp32 ocupan aproximadamente 1,7 GB y en fp16 unos 0,85 GB, a lo que hay que sumar memoria de activaciones y del runtime.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona una ruta rápida en GPU con TileLang y el cuaderno de ajuste fino se ejecuta en 2x T4 de Kaggle, lo que sugiere que cabe en GPUs de gama media.
- GPU de consumo: por tamaño, es probable que quepa en tarjetas consumer con suficiente VRAM, aunque no se detalla una lista oficial.
- Opciones de despliegue: paquete `laya` con `Router`, servidor HTTP `laya-serve`, servidor MCP, integración LangChain/LangGraph, ONNX Runtime y ruta GPU TileLang.
- Latencia y throughput: ~33 ms por decisión en el caso general; ~1,7 s para 4.000 tokens en GPU de Apple. El throughput agregado no está disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con modelos de clasificación o decisión comparables (parámetros, contexto, rendimiento, licencia y disponibilidad). La model card únicamente compara el checkpoint base con su propia versión ajustada (`laya-typed-decisions`). Por tanto, la comparativa con alternativas externas se considera no disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni admite tool calling generativo; su salida se limita a las preguntas tipadas definidas.
- La precisión en documentos largos decae: la model card indica que más allá de unos 4.000 tokens los resultados varían y recomienda validar con datos propios.
- El límite por defecto es de 1.024 tokens; es necesario pasar `max_len=8192` explícitamente para documentos largos, y nombrar el checkpoint `multilingual` para textos largos mayoritariamente en inglés.
- El rendimiento zero-shot es limitado: el checkpoint base obtiene 0,362 de precisión en el benchmark de decisiones tipadas, frente a 0,766 del ajustado, lo que hace recomendable el ajuste fino por dominio.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento; las probabilidades deben validarse antes de usarse como umbrales en producción.
- Sesgos conocidos: no se documentan en la información disponible.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- [Hugging Face: assafvayner/laya-dup](https://huggingface.co/assafvayner/laya-dup)
- [Checkpoint ajustado laya-typed-decisions](https://huggingface.co/convaiinnovations/laya-typed-decisions)
- [Repositorio GitHub de Laya](https://github.com/NandhaKishorM/laya)
- [Documentación de Laya](https://nandhakishorm.github.io/laya/)
- [Referencia de la API](https://nandhakishorm.github.io/laya/reference/)
- [Guía de hooks de predicción](https://nandhakishorm.github.io/laya/hooks/)
- [Decisiones guiadas por esquema](https://nandhakishorm.github.io/laya/structured/)
- [Guía de Docker](https://nandhakishorm.github.io/laya/docker/)
- [Integración con LangChain y LangGraph](https://nandhakishorm.github.io/laya/langchain/)
- [Cuaderno de ajuste fino en Kaggle](https://github.com/NandhaKishorM/laya/blob/main/notebooks/laya_finetune_typed_decisions_2xT4_kaggle.ipynb)
- [Script de benchmark de contexto largo](https://github.com/NandhaKishorM/laya/blob/main/research/scripts/bench_long_context.py)
