# alphaedge-ai/mmBERT-base-che-16384

## Resumen

mmBERT-base-che-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, adaptada especificamente al idioma checheno (codigo ISO `ce`) mediante reduccion del vocabulario. El modelo lo publica alphaedge-ai y deriva del trabajo original de JHU CLSP sobre mmBERT, un encoder moderno multilingue presentado en el paper arXiv:2509.06888. La operacion de trimming reduce el vocabulario de 256.000 a 16.384 tokens, lo que elimina el 93,60% de las entradas del vocabulario y recorta el numero de parametros de 306.939.648 a 122.914.560 (una reduccion del 59,96%).

El modelo conserva la tarea de `fill-mask` y la extraccion de caracteristicas (`feature-extraction`) propias de un encoder tipo ModernBERT, pero con una huella de memoria mucho menor: el repositorio ocupa 0,5 GB en formato safetensors. Es relevante ahora porque el trimming se ha consolidado como una tecnica practica para desplegar encoders multilingues en entornos con recursos limitados o para lenguas de bajos recursos como el checheno, donde un vocabulario de 256.000 tokens resulta desproporcionado.

La contrapartida es explicita en la model card: al eliminar los tokens poco frecuentes en checheno, el modelo deja de ser util para otros idiomas. Se trata, por tanto, de un modelo especializado y de nicho, con licencia MIT y 28 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base_model jhu-clsp/mmBERT-base) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en precision estandar) |
| Idiomas soportados | checheno (`ce`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 0,5 GB, libreria `transformers`, pipeline `fill-mask`, tags `trimmed` y `endpoints_compatible`, creado el 2026-03-18 y actualizado el 2026-12-15.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mmBERT, un encoder multilingue moderno descrito en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (Marone et al., 2025, arXiv:2509.06888). Se trata de un transformer encoder orientado a representaciones y tareas de comprension, no a generacion autoregresiva. La model card no detalla el numero de capas, dimensiones ocultas ni la longitud de contexto del modelo base, por lo que esos datos figuran como no disponibles.

El proceso de adaptacion es un trimming de vocabulario: se minaron 25.249 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en checheno y se conservaron unicamente 16.384 entradas del vocabulario original de 256.000. No se indica que se haya realizado un reentrenamiento adicional de los pesos tras el recorte, ni datos sobre RLHF, DPO o ajuste fino supervisado; la model card solo afirma que el modelo recortado "deberia comportarse de forma similar al original" en el idioma objetivo. No se especifica el numero de tokens de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Relleno de mascaras (`fill-mask`): predice el token enmascarado en una secuencia, util para tareas de comprension y para evaluar la calidad linguistica del modelo.
- Extraccion de caracteristicas (`feature-extraction`): genera embeddings de frases o documentos para clasificacion, similitud semantica, recuperacion y clustering.
- Procesamiento de texto en checheno con un vocabulario compacto y especializado.
- Encoder bidireccional: adecuado para tareas de comprension (clasificacion, NER, QA extractivo) mas que para generacion.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; al ser un encoder, estas capacidades no aplican.
- Capacidad multilingue limitada: la model card advierte explicitamente de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en checheno.

## Casos de uso

- Clasificacion de textos en checheno: usar los embeddings de `feature-extraction` como entrada de un clasificador ligero (regresion logistica o una cabeza lineal) para moderacion de contenido, deteccion de temas o analisis de sentimiento en corpus chechenos.
- Busqueda semantica y recuperacion de documentos: indexar documentos en checheno con los embeddings del modelo y construir un sistema de recuperacion densa con un indice vectorial, aprovechando el bajo coste de almacenamiento de un encoder de 123 millones de parametros.
- Extraccion de entidades nombradas (NER): ajustar una cabeza de clasificacion de tokens sobre el encoder para reconocer personas, lugares y organizaciones en noticias o textos administrativos en checheno.
- Evaluacion linguistica y educativa: emplear `fill-mask` para generar ejercicios de completar frases o para medir la probabilidad de construcciones gramaticales en checheno, util en materiales de aprendizaje.
- Deduplicacion y agrupamiento de corpus: calcular similitudes entre textos chechenos para eliminar duplicados o agrupar documentos por tematica en pipelines de curación de datos.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB en disco y tener un vocabulario de 16.384 tokens, el modelo cabe en CPU y en GPUs de gama baja, lo que permite servir tareas de comprension en checheno sin infraestructura dedicada.
- Respuesta a preguntas extractiva: combinado con un modulo de recuperacion, localizar la respuesta a una pregunta dentro de un pasaje en checheno mediante una cabeza de QA sobre el encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" en checheno, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones especificas de tareas en checheno.

## Requisitos de hardware

- VRAM estimada para inferencia: con 122.914.560 parametros en precision float32 se necesitan aproximadamente 0,5 GB de memoria para los pesos; en float16 o bfloat16, unos 0,25 GB. La memoria total dependera del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe sobradamente en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas son innecesarias para su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: `transformers` (libreria indicada en la model card), exportacion a ONNX o uso con servidores de inferencia de encoders; no se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-che-16384 | 122.914.560 | 16.384 | no disponible | checheno | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| mBERT (bert-base-multilingual-cased) | ~178 millones | 119.547 | 512 | multilingue | Apache 2.0 (segun conocimiento general, no verificado en esta busqueda) | Hugging Face |

El modelo recortado reduce un 59,96% los parametros y un 93,60% el vocabulario respecto a mmBERT-base, a cambio de perder cobertura multilingue. Frente a mBERT, ofrece una arquitectura mas moderna (ModernBERT) y una huella menor, pero esta especializado en un unico idioma. No hay datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo es adecuado para checheno; la model card advierte de que puede rendir mal en otros idiomas al haberse eliminado tokens de su vocabulario.
- Riesgo de alucinacion: al ser un encoder de `fill-mask` y no un generador, no produce texto libre, pero las predicciones de tokens enmascarados pueden ser incorrectas o sesgadas segun el corpus de minado.
- Sesgos: el vocabulario se selecciono a partir de 25.249 textos de fineweb-2, por lo que los sesgos de ese corpus pueden reflejarse en las representaciones; no se documenta ningun analisis de sesgo.
- Datos incompletos: no se especifican longitud de contexto, detalles de arquitectura (capas, dimension oculta), regimen de entrenamiento ni resultados de evaluacion; cualquier uso en produccion deberia ir precedido de una evaluacion propia en el dominio objetivo.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no aparece en la informacion proporcionada.
- Madurez: el repositorio tiene 28 descargas y 0 likes, sin evidencia de adopcion ni mantenimiento continuado; la fecha de actualizacion es posterior a la de creacion, pero no se detalla que cambios se hicieron.
- Compatibilidad de despliegue: al ser un encoder, las herramientas habituales para LLM generativos (vLLM, llama.cpp, Ollama) no son la via natural de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-che-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
