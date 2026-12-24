# much1na/ettin-pruned-200m

## Resumen

`much1na/ettin-pruned-200m` es un modelo encoder de tipo ModernBERT derivado de `jhu-clsp/ettin-encoder-400m`, al que se ha aplicado una poda estructural hasta reducirlo a 14 capas y unos 199,8 millones de parametros. Lo publica el usuario `much1na` en Hugging Face bajo licencia MIT, con pipeline `fill-mask` y soporte exclusivo para ingles. El objetivo declarado en la model card es simplemente ofrecer una variante mas pequena del encoder Ettin original, manteniendo la arquitectura ModernBERT pero con menor profundidad.

La relevancia de este modelo es limitada y experimental: se trata de un checkpoint podado sin documentacion sobre el procedimiento de poda, sin datos de entrenamiento posterior (fine-tuning de recuperacion) ni resultados de evaluacion publicados. Su interes principal es como ejemplo de reduccion de tamano de un encoder ModernBERT para tareas de enmascaramiento de tokens y, potencialmente, como base para fine-tuning en tareas de comprension de lenguaje en ingles con requisitos de recursos reducidos.

Al no existir informacion sobre el proceso de poda ni sobre el rendimiento tras la misma, cualquier uso en produccion deberia ir precedido de una evaluacion propia en la tarea objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion eficiente y RoPE) |
| Parametros totales | 199.765.184 (~200 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Ettin soporta hasta 8.192 tokens, pero no se confirma para esta variante podada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, sin variantes publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas | 14 (segun la model card) |
| Modelo base | jhu-clsp/ettin-encoder-400m |
| Pipeline | fill-mask |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del encoder Ettin de 400 M de JHU CLSP: un transformer encoder con mejoras de eficiencia como atencion con rotatory position embeddings (RoPE), alternancia entre atencion global y local, y soporte nativo de secuencias largas. La unica modificacion documentada es la poda de profundidad: de la configuracion original se ha reducido el numero de capas hasta 14, lo que da lugar a los aproximadamente 200 M de parametros indicados en los metadatos del Hub.

No se dispone de informacion sobre el metodo de poda empleado (estructurada por capas, por cabezas, por neuronas, o mediante destilacion), ni sobre si hubo un proceso de recuperacion o fine-tuning tras la poda. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del corpus ni tecnicas de ajuste como RLHF o DPO, algo esperable en un encoder de tipo masked language modeling. No se han publicado innovaciones tecnicas adicionales en la model card.

## Capacidades

- Enmascaramiento de tokens (masked language modeling) en ingles, pipeline principal `fill-mask`.
- Representaciones contextuales de texto para tareas downstream de comprension (clasificacion, NER, QA extractiva) tras fine-tuning.
- Procesamiento de secuencias largas potencialmente, heredado de ModernBERT, aunque no confirmado para esta variante podada.
- No soporta generacion de texto autoregresiva.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no, solo ingles.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de vision o audio.

## Casos de uso

- Rellenado de huecos en textos en ingles: el modelo puede utilizarse directamente con el pipeline `fill-mask` de transformers para completar palabras enmascaradas en frases, util en herramientas de asistencia de escritura o en tareas de preprocesado linguistico.
- Clasificacion de texto tras fine-tuning: al ser un encoder de ~200 M de parametros, es adecuado para ajustar clasificadores de sentimiento, toxicidad o topicos en ingles con menos recursos que el modelo base de 400 M.
- Reconocimiento de entidades nombradas (NER): su tamano reducido permite desplegarlo en entornos con GPU modestas o incluso CPU para extraccion de entidades en documentos en ingles.
- Busqueda semantica y recuperacion de informacion: las representaciones del encoder pueden usarse para embeddings de frases o pasajes, siempre que se valide la calidad tras la poda frente al modelo original.
- Filtrado y moderacion de contenido: como encoder ligero, puede integrarse en pipelines de moderacion para clasificar comentarios o resenas en ingles con baja latencia.
- Investigacion sobre poda de modelos: sirve como caso de estudio para comparar el impacto de reducir capas en un encoder ModernBERT frente al checkpoint original de 400 M.
- Prototipado rapido en entornos de recursos limitados: para experimentos academicos o pruebas de concepto donde no se requiere el rendimiento maximo del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, GLUE, SuperGLUE ni de ninguna otra evaluacion, ni comparaciones con el modelo base `jhu-clsp/ettin-encoder-400m`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB para los pesos (200 M de parametros), mas overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 0,4 GB para los pesos.
- VRAM estimada en int8: aproximadamente 0,2 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente ONNX Runtime o TorchScript tras conversion; no se han publicado conversiones a GGUF ni integracion en Ollama.
- Latencia y throughput estimados: no disponibles; al tratarse de un encoder de 200 M, se espera baja latencia en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| much1na/ettin-pruned-200m | ~200 M | no disponible | en | MIT | no disponible |
| jhu-clsp/ettin-encoder-400m | ~400 M | hasta 8.192 tokens (segun documentacion del modelo base) | en | MIT | si (en la model card del original) |
| ModernBERT-base | ~149 M | hasta 8.192 tokens | en | MIT | si |
| BERT-base-uncased | ~110 M | 512 tokens | en | Apache 2.0 | si |

La comparativa se limita a modelos encoder en ingles de tamano similar. No hay datos de rendimiento del modelo podado que permitan establecer si mantiene la calidad del Ettin de 400 M o del ModernBERT-base.

## Limitaciones y advertencias

- No hay evaluacion publicada tras la poda: se desconoce la degradacion de calidad respecto al modelo base de 400 M.
- El procedimiento de poda no esta documentado, lo que dificulta reproducir o auditar el modelo.
- Solo soporta ingles; no es adecuado para tareas multilingues.
- No es un modelo generativo: no puede usarse para chat, generacion de codigo ni razonamiento.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir predicciones incorrectas en `fill-mask` sin calibracion.
- La licencia MIT permite uso comercial, pero al derivar de `jhu-clsp/ettin-encoder-400m` conviene verificar que la licencia del modelo base sea compatible (MIT segun los metadatos).
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se garantiza compatibilidad con versiones futuras de transformers si la configuracion de ModernBERT cambia.

## Enlaces

- Hugging Face: https://huggingface.co/much1na/ettin-pruned-200m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Repositorio ModernBERT (referencia de arquitectura): https://github.com/AnswerDotAI/ModernBERT
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper Ettin: no disponible en la informacion proporcionada
