# alphaedge-ai/mmBERT-base-est-16384

## Resumen

mmBERT-base-est-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, adaptada especificamente para el idioma estonio (codigo `et`). El recorte se realiza mediante reduccion del vocabulario: se pasa de 256.000 tokens a 16.384 tokens, lo que elimina el 93,60% de las entradas del vocabulario y reduce el numero total de parametros del modelo de 306.939.648 a 122.914.560 (un 59,96% menos). El modelo lo publica la organizacion alphaedge-ai bajo licencia MIT.

La reduccion de vocabulario se apoya en un proceso de mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, que identifica los tokens realmente utiles para el estonio y descarta el resto. El resultado es un encoder de 122,9 millones de parametros con un consumo de memoria notablemente menor, pensado para tareas de extraccion de caracteristicas y fill-mask en estonio, con la contrapartida de que su rendimiento en otros idiomas se degrada al haber eliminado tokens no presentes en la lengua objetivo.

El modelo conserva la arquitectura ModernBERT del modelo base (encoder transformer con atencion de contexto largo) y se distribuye en formato safetensors compatible con la libreria transformers. Su relevancia practica radica en que permite desplegar un encoder multilingue moderno en entornos con recursos limitados cuando solo se necesita procesar estonio, reduciendo el tamano del repositorio a 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | estonio (et) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingue presentado en el articulo "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). Sobre esa base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens del vocabulario original de 256.000 entradas son relevantes para el estonio, se conservan 16.384 y se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni sobre si se aplico RLHF o DPO; el modelo es un encoder de tipo fill-mask y feature-extraction, no un modelo generativo, por lo que estos datos no aplican del mismo modo. La innovacion tecnica principal es la reduccion de vocabulario especifica por idioma, que disminuye el tamano del modelo un 59,96% manteniendo, segun el autor, un comportamiento similar al original en la lengua objetivo.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) para textos en estonio, adecuada para generar embeddings de frases o documentos.
- Rellenado de mascaras (fill-mask), util para prediccion de tokens enmascarados y tareas de lenguaje enmascarado.
- Procesamiento de texto en estonio como idioma principal.
- Encoder bidireccional apto para clasificacion de texto, similitud semantica y recuperacion de informacion.
- No dispone de generacion de texto autoregresiva, tool calling, soporte de agentes ni modo de razonamiento, al ser un encoder.
- No se indica soporte de vision ni audio.

## Casos de uso

- Clasificacion de texto en estonio: el modelo puede usarse como backbone para tareas de analisis de sentimiento, deteccion de spam o categorizacion de documentos en estonio, aprovechando su naturaleza de encoder y su menor huella de memoria frente al modelo original.
- Busqueda semantica y recuperacion de informacion: generar embeddings de documentos y consultas en estonio para sistemas RAG o motores de busqueda vectorial, con un coste de almacenamiento reducido al tener menos parametros.
- Rellenado de mascaras para asistencia de escritura: usar la tarea fill-mask para sugerir palabras enmascaradas en textos estonios, por ejemplo en correctores o herramientas de edicion.
- Sistemas de moderacion de contenido: clasificar comentarios y publicaciones en estonio con un modelo ligero desplegable en infraestructura modesta.
- Extraccion de caracteristicas para modelos downstream: servir como capa de representacion congelada o ajustada finamente para tareas especificas en estonio (NER, analisis de opiniones, etc.).
- Despliegue en entornos con recursos limitados: al reducir el repositorio a 0,5 GB y los parametros a 122,9 millones, es viable ejecutarlo en CPU o en GPU de gama baja para procesamiento por lotes de corpus estonios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 122,9 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,5 GB, y en fp16 aproximadamente 0,25 GB, cifras coherentes con el tamano del repositorio de 0,5 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es apto para GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, asi como para A100 o H100 en despliegues de mayor escala.
- Cabe en GPU consumer: si, dado su tamano reducido de 122,9 millones de parametros.
- Opciones de despliegue: transformers (libreria indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-est-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Otros encoders multilingues (p. ej. familia XLM-R o mBERT) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base jhu-clsp/mmBERT-base, del que este es una version recortada para estonio: reduce parametros un 59,96% y vocabulario un 93,60%, a cambio de perder cobertura en idiomas distintos del estonio. No se dispone de datos de rendimiento comparativo publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para estonio; el autor advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens no comunes en la lengua seleccionada.
- Al ser un encoder de fill-mask y feature-extraction, no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinacion: no aplica del mismo modo que en modelos generativos, pero la prediccion de tokens enmascarados puede producir sugerencias incorrectas en contextos ambiguos.
- No se han publicado benchmarks que verifiquen el rendimiento real del modelo recortado frente al original en estonio.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de mineria mas alla de los 200.000 textos de lbourdois/fineweb-2-trimming.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la informacion proporcionada.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar despliegues con textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-est-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo mmBERT: https://arxiv.org/abs/2509.06888
