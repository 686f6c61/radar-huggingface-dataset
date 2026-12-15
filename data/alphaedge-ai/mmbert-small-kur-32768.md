# alphaedge-ai/mmBERT-small-kur-32768

## Resumen

mmBERT-small-kur-32768 es una version recortada (trimmed) del modelo encoder jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada especificamente para el idioma kurdo (codigo `ku`). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 32.768 tokens, lo que elimina el 87,20% de las entradas del vocabulario y reduce el numero de parametros de 140.493.696 a 54.772.608 (una reduccion del 61,01% en tamano). El resultado es un modelo de extraccion de caracteristicas y fill-mask con una huella de memoria mucho menor, adecuado para despliegues en entornos con recursos limitados.

La relevancia de este modelo radica en que permite ejecutar un encoder multilingue moderno en hardware modesto cuando la aplicacion solo necesita procesar texto en kurdo. Al eliminar los tokens no utilizados por ese idioma, se reduce el tamano del embedding y de la matriz de salida, manteniendo un rendimiento esperado similar al del modelo original para el idioma objetivo. Esta publicado bajo licencia MIT, con pesos en formato safetensors y compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kurdo (`ku`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Vocabulario | 32.768 tokens (reducido desde 256.000) |
| Tarea | feature-extraction, fill-mask |
| Modelo base | jhu-clsp/mmBERT-small |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer multilingue presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre el transformer clasico como atencion con rotacion posicional (RoPE), atencion alterna local/global y capas de normalizacion modernas, orientadas a un rendimiento eficiente en tareas de comprension.

El entrenamiento de este modelo concreto no parte de cero: es un proceso de trimming aplicado sobre el modelo base. Se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens del vocabulario original son relevantes para el kurdo, y se eliminaron los restantes. El vocabulario se reduce a 32.768 tokens, lo que implica recortar las matrices de embedding y de proyeccion de salida, reduciendo el total de parametros en un 61,01%. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF ni ajuste fino especifico para este modelo.

## Capacidades

- Extraccion de caracteristicas (embeddings) para texto en kurdo, util para tareas downstream como clasificacion, similitud semantica o recuperacion de informacion.
- Relleno de mascaras (fill-mask): prediccion de tokens ocultos en una frase, util para evaluacion de modelos de lenguaje enmascarados.
- Procesamiento de texto en kurdo como idioma principal.
- Compatible con la libreria transformers y con endpoints de Hugging Face.
- No soporta generacion de texto autoregresiva, tool calling, agentes ni capacidades multimodales (vision, audio), dado que es un encoder de tipo fill-mask y feature-extraction.
- El rendimiento en otros idiomas distintos del kurdo puede degradarse significativamente, ya que los tokens no usados en kurdo fueron eliminados del vocabulario.

## Casos de uso

- Clasificacion de textos en kurdo: el modelo genera embeddings que pueden alimentar un clasificador ligero para tareas como deteccion de spam, analisis de sentimiento o categorizacion de documentos, con una huella de memoria reducida que facilita su despliegue en servidores modestos.
- Busqueda semantica y recuperacion de informacion en kurdo: los embeddings del modelo permiten construir indices vectoriales para motores de busqueda que necesiten comprender consultas y documentos en kurdo, aprovechando el menor tamano del modelo para reducir costes de almacenamiento y computo.
- Relleno de mascaras para asistencia de escritura: la tarea fill-mask permite sugerir palabras faltantes en frases en kurdo, util en correctores ortograficos o herramientas de autocompletado.
- Sistemas de recomendacion basados en contenido en kurdo: los embeddings de documentos o articulos permiten calcular similitud entre elementos y generar recomendaciones sin necesidad de un modelo generativo grande.
- Analisis de resenas y feedback de usuarios en kurdo: el modelo puede procesar grandes volumenes de texto para extraer representaciones que alimenten paneles de analisis de opinion o deteccion de temas.
- Prototipado rapido en entornos de investigacion con recursos limitados: al ocupar solo 0,2 GB en disco y requerir poca VRAM, es adecuado para experimentos academicos sobre procesamiento del lenguaje natural en kurdo donde no se dispone de GPUs de gran capacidad.
- Deteccion de duplicados y agrupamiento de documentos en kurdo: los embeddings permiten calcular distancias entre textos para deduplicar corpus o agrupar documentos por tematica en pipelines de procesamiento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,7 millones de parametros en precision completa (fp32), el peso ronda los 0,22 GB; en fp16 aproximadamente 0,11 GB. La VRAM necesaria para inferencia es muy baja, inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas NVIDIA RTX 3060, RTX 4060, RTX 4090, asi como GPUs de datacenter como A100 o H100 si se busca maximo throughput. Tambien puede ejecutarse en CPU con rendimiento aceptable para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM, e incluso en CPUs.
- Opciones de despliegue: transformers (libreria nativa), endpoints de Hugging Face, y potencialmente ONNX Runtime o TorchScript para optimizacion. No se mencionan despliegues especificos con vLLM, llama.cpp, Ollama o TGI en la informacion disponible, aunque al ser un encoder pequeno podria adaptarse a algunos de estos entornos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-kur-32768 | 54,77 M | no disponible | kurdo (`ku`) | MIT | Version trimmed de mmBERT-small, vocabulario de 32.768 tokens |
| jhu-clsp/mmBERT-small | 140,49 M | no disponible | multilingue | no disponible en la informacion | Modelo base original, vocabulario de 256.000 tokens |
| Otros encoders multilingues (p. ej. XLM-R base) | no disponible | no disponible | multilingue | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa directa mas relevante es con el modelo base jhu-clsp/mmBERT-small: el modelo trimmed reduce parametros en un 61,01% y vocabulario en un 87,20%, a costa de perder cobertura para idiomas distintos del kurdo.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens no usados en kurdo, por lo que el rendimiento en otros idiomas puede degradarse de forma notable; no es un modelo multilingue general.
- Al ser un modelo de tipo fill-mask y feature-extraction, no genera texto de forma autoregresiva ni soporta tareas conversacionales, tool calling o agentes.
- No se han publicado resultados de benchmarks que permitan verificar el rendimiento real frente al modelo original; la afirmacion de rendimiento similar es una expectativa del autor.
- No se dispone de informacion sobre sesgos especificos, riesgo de alucinacion (limitado en tareas de fill-mask, pero presente en predicciones de tokens) ni sobre la longitud de contexto soportada.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la informacion proporcionada.
- El modelo tiene pocas descargas (30) y ningun like en el momento de la consulta, lo que sugiere una validacion limitada por parte de la comunidad.
- No se especifican detalles sobre el proceso de trimming mas alla del dataset utilizado (200.000 textos de lbourdois/fineweb-2-trimming), lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-kur-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
