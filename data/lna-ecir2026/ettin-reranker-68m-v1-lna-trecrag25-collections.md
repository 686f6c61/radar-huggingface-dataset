# lna-ecir2026/ettin-reranker-68m-v1.lna-trecrag25-collections

## Resumen

ettin-reranker-68m-v1.lna-trecrag25-collections es un conjunto de clasificadores de nuggets publicados por el usuario lna-ecir2026 para la evaluacion de sistemas RAG, concretamente para la edicion TREC RAG 2024. No es un modelo generativo, sino una familia de cross-encoders derivados de cross-encoder/ettin-reranker-68m-v1 que reciben un par (nugget, respuesta) y devuelven la probabilidad de que la respuesta de un sistema RAG soporte el nugget. El objetivo es automatizar la evaluacion a nivel de nugget, sustituyendo parte del juicio humano en la comparacion de sistemas de recuperacion aumentada.

El repositorio contiene tres niveles de modelos: un modelo a nivel de dataset (D), 56 modelos a nivel de topico (DT) y 779 cabezas a nivel de nugget (DTN). Cada modelo DT reutiliza el backbone afinado del modelo D y anade una cabeza especifica de topico; cada DTN anade una cabeza especifica de nugget sobre el backbone del DT correspondiente. La arquitectura subyacente es un transformer encoder de 68 millones de parametros con pooling sobre el token CLS y una cabeza densa de dos capas.

El modelo es relevante para investigadores que necesiten metricas de soporte de nuggets a escala en entornos RAG, con la ventaja de que toda la jerarquia comparte tokenizer y backbone, lo que reduce el coste de despliegue. La licencia Apache 2.0 facilita su uso en investigacion y en produccion, aunque el alcance esta limitado al dominio y a los topicos cubiertos por TREC RAG 2024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (cross-encoder) con pooling CLS y cabeza densa |
| Parametros totales | 68 millones (backbone); cabezas adicionales de tamano no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (solo se trunca la respuesta) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y cabezas en .pt) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (backbone) y .pt (cabezas de topico y nugget) |

## Arquitectura y entrenamiento

El backbone es un transformer encoder de 68 millones de parametros (probablemente basado en la familia Ettin de cross-encoders) que procesa la concatenacion `[CLS] {nugget} [SEP] {answer} [SEP]` con un maximo de 1024 tokens, truncando unicamente la respuesta. Sobre la representacion del token CLS se aplica una cabeza compuesta por una capa densa sin sesgo, activacion GELU, LayerNorm y una capa densa final que produce un logit; la probabilidad se obtiene con sigmoid. La configuracion incluye parametros de RoPE global y local (full_attention y sliding_attention), lo que sugiere atencion con ventana deslizante en algunas capas.

El entrenamiento es jerarquico. El modelo D se afina completamente sobre el conjunto completo de datos de TREC RAG 2024. Los modelos DT se obtienen afinando completamente D sobre cada uno de los 56 topicos. Los modelos DTN anaden una cabeza especifica por nugget (779 en total) sobre el backbone del DT correspondiente. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un clasificador, lo habitual seria entrenamiento supervisado con etiquetas de soporte, soporte parcial y no soporte, pero este dato no esta confirmado.

## Capacidades

- Clasificacion binaria de soporte: dado un nugget y una respuesta completa de un sistema RAG, devuelve la probabilidad de que la respuesta soporte el nugget.
- Evaluacion a nivel de topico (DT): un unico modelo por topico puede juzgar cualquier nugget de ese topico.
- Evaluacion a nivel de nugget (DTN): cabeza especifica por nugget para mayor precision en la evaluacion fina.
- Soporte opcional de respuestas de referencia en el lado del nugget (variante ragtime), formateadas como `{nugget} (Reference answers: {a1}; {a2})`.
- Procesamiento por lotes con padding y truncacion controlada de la respuesta.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de scoring.
- Multilingue: no, solo ingles.

## Casos de uso

- Evaluacion automatica de sistemas RAG en TREC RAG 2024: permite calcular la cobertura de nuggets de las respuestas de un sistema sin anotacion humana, usando el modelo DT del topico correspondiente para juzgar cada nugget.
- Comparacion de pipelines de recuperacion: dado un conjunto de respuestas generadas por distintos recuperadores o generadores, el modelo puntua cada par (nugget, respuesta) y permite agregar metricas de soporte por sistema.
- Analisis de errores a nivel de nugget: con las cabezas DTN se identifica que nuggets concretos no cubre un sistema, lo que orienta mejoras en el recuperador o en el prompt.
- Monitorizacion en produccion de asistentes documentales: se puede muestrear respuestas y comprobar con el modelo DT si cubren los nuggets esperados para cada consulta, detectando regresiones.
- Investigacion en metricas de evaluacion: sirve como juez automatico para estudiar la correlacion entre juicios automaticos y humanos en tareas de nugget evaluation.
- Filtrado de respuestas candidatas en pipelines de generacion: la probabilidad de soporte puede usarse como señal de re-ranking de respuestas antes de entregarlas al usuario.
- Construccion de datasets de evaluacion: el modelo puede preetiquetar pares (nugget, respuesta) para revision humana posterior, reduciendo el coste de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 68 millones de parametros en fp32 ocupa aproximadamente 272 MB; en fp16 unos 136 MB. Las cabezas anaden un coste despreciable. El repositorio completo ocupa 16,1 GB por incluir los 56 modelos DT y las 779 cabezas DTN, pero en inferencia solo se carga el topico y la cabeza necesarios.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para lotes moderados.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: el codigo de la model card usa transformers y torch directamente; tambien es posible exportar a ONNX o usar Text Embeddings Inference si se adapta la cabeza. vLLM y llama.cpp no aplican a este tipo de modelo de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ettin-reranker-68m-v1.lna-trecrag25-collections | 68 M (backbone) | 1024 tokens | Clasificacion de soporte de nuggets | apache-2.0 | Hugging Face |
| cross-encoder/ettin-reranker-68m-v1 | 68 M | no disponible | Re-ranking de pares consulta-documento | no disponible | Hugging Face |
| DylanJHJ/ettin-reranker-68m-v1.lna-trecrag25-D | 68 M | 1024 tokens | Clasificacion de soporte a nivel de dataset | no disponible | Hugging Face |

La comparativa con otros jueces de nuggets o modelos de evaluacion RAG de proposito general no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado para TREC RAG 2024; su comportamiento fuera de ese dominio o de esos 56 topicos no esta garantizado.
- Solo soporta ingles; las respuestas en otros idiomas pueden producir puntuaciones poco fiables.
- La ventana de 1024 tokens trunca la respuesta, por lo que respuestas largas pueden perder evidencia relevante para el nugget.
- Es un clasificador binario de soporte; no genera explicaciones ni justifica la puntuacion, lo que limita la auditoria de sus decisiones.
- Riesgo de sesgo hacia los estilos de respuesta presentes en el conjunto de entrenamiento; puede penalizar respuestas correctas pero formuladas de forma atipica.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos o negativos en la clasificacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de TREC RAG 2024 pueden tener condiciones adicionales que conviene revisar.
- El repositorio es muy grande (16,1 GB) por la cantidad de cabezas; el despliegue debe cargar solo el subdirectorio necesario para evitar descargas y uso de disco innecesarios.
- No se han publicado benchmarks ni metricas de correlacion con juicios humanos en la informacion disponible, por lo que su fiabilidad como juez automatico no esta cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lna-ecir2026/ettin-reranker-68m-v1.lna-trecrag25-collections
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- Modelo a nivel de dataset (D): https://huggingface.co/DylanJHJ/ettin-reranker-68m-v1.lna-trecrag25-D
- Coleccion LNA ECIR 2026: https://huggingface.co/collections/lna-ecir2026/lna-6aff27c627a3d3478f245a88
