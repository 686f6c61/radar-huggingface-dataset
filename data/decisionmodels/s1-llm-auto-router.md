# decisionmodels/s1-llm-auto-router

## Resumen

s1-llm-auto-router es un modelo de decisión (clasificador de texto) publicado por decisionmodels que se utiliza como enrutador previo de peticiones a modelos de lenguaje: en una sola pasada de inferencia en CPU predice siete atributos de la petición (categoría, dificultad, riesgo, necesidad de herramientas, visión, contexto largo y seguimiento) que una política de enrutamiento puede usar para elegir qué LLM atenderá cada solicitud. Responde a un problema concreto de ingeniería: decidir qué modelo usar sin quemar tokens en un LLM juez, con latencia de milisegundos y sin GPU.

El modelo deriva de jhu-clsp/mmBERT-small (MIT), podado a 11 capas y destilado de un profesor mmBERT-base ajustado, con siete cabezas de clasificación calibradas individualmente. Se distribuye en ONNX con embeddings int8 (183 MB) y tokenizador rápido, por lo que no requiere PyTorch ni la librería transformers: solo onnxruntime, tokenizers, numpy y huggingface_hub.

Es relevante ahora porque el enrutamiento entre modelos se ha convertido en una palanca de coste y latencia en producción, y este modelo ofrece una alternativa local, CPU-only y de licencia MIT a los routers basados en LLMs pequeños con GPU o API de pago. La versión alojada en la API de Decision Models se retiró en diciembre de 2026 y los pesos siguen disponibles para ejecución local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder jhu-clsp/mmBERT-small podado a 11 capas, destilado de un profesor mmBERT-base, con 7 cabezas de clasificación |
| Parametros totales | No disponible (la model card no publica el recuento; el artefacto ONNX con embeddings int8 ocupa 183 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en total (turno del usuario + resumen de conversación opcional, del que se usan los primeros 600 caracteres) |
| Tipos de cuantizacion | Embeddings int8 en el paquete ONNX distribuido (model.gq.onnx) |
| Idiomas soportados | Multilingüe (el conjunto de evaluación cubre 22 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.gq.onnx) con tokenizer.json; librería onnxruntime |
| Tarea | text-classification (enrutamiento de peticiones a LLM) |
| Tamano del repositorio | 0,2 GB |
| Esquema de salida | category (9 clases), difficulty (5 niveles), stakes (4 niveles), needs_tools, needs_vision, needs_long_context, follow_up |
| Calibración | Temperaturas por cabeza en meta.json; ECE de 0,018 en categoría y 0,008-0,028 en las banderas |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-small (licencia MIT), una arquitectura Transformer encoder multilingüe, podada a 11 capas y destilada a partir de un profesor mmBERT-base ya ajustado. Sobre la representación del encoder se añaden siete cabezas de clasificación: una de elección múltiple para la categoría (coding, agentic, math, knowledge, long_context, tool_use, design, summarisation, general), dos de puntuación ordinal (dificultad con 5 niveles y stakes con 4) y cuatro binarias con salida de probabilidad (needs_tools, needs_vision, needs_long_context y follow_up). Cada cabeza cuenta con su propia temperatura de calibración almacenada en meta.json.

El entrenamiento usa unos 39.000 ejemplos sintéticos generados por LLM a partir de una rejilla persona × stack × tarea × idioma, con 22 idiomas y 29 stacks (incluidos SAP ABAP, PL/I y COBOL). No contiene tráfico real de usuarios ni datos de clientes. Las etiquetas de referencia de la evaluación provienen de un voto de pluralidad de hasta cinco LLMs abiertos (media de 4,0 votos por fila, y el autor de una petición nunca vota sobre ella). La model card no detalla si se usó RLHF o DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación de categoría de petición en 9 clases orientadas a enrutamiento (coding, agentic, math, knowledge, long_context, tool_use, design, summarisation, general).
- Estimación ordinal de dificultad en 5 niveles (trivial, easy, moderate, hard, frontier) y de stakes en 4 niveles (negligible, low, medium, high).
- Predicción de banderas booleanas con probabilidad calibrada: necesidad de herramientas, de visión, de contexto largo y si es un turno de seguimiento.
- Entrada multi-turno resumida: acepta el turno actual más un resumen de conversación (primeros 600 caracteres).
- Ejecución íntegra en CPU con ONNX Runtime, sin dependencias de PyTorch ni transformers.
- Salidas calibradas por cabeza, aptas para umbrales por confianza.
- No es un modelo generativo: no produce texto libre, no responde preguntas ni ejecuta tool calling. La cover card lo describe explícitamente como un clasificador de esquema fijo.
- Multilingüe, con evaluación en 22 idiomas.

## Casos de uso

- Enrutamiento de coste en una pasarela de LLM: clasificar cada petición antes de llamar al modelo para enviar tareas triviales a modelos pequeños y reservar los grandes para dificultad hard/frontier y stakes altos; el modelo corre en CPU con 14-26 ms de p50 y evita usar un LLM juez.
- Gatekeeping de visión y contexto largo: usar las banderas needs_vision y needs_long_context para derivar solo las peticiones que realmente lo requieren a modelos multimodales o de ventana extendida, reduciendo gasto.
- Triaje de tareas de código: la clase coding junto con difficulty permite canalizar consultas de código a un modelo especializado en programación y a un agente con acceso a repositorio según el nivel.
- Activación de herramientas y agentes: needs_tools y la clase tool_use o agentic indican cuándo habilitar el bucle de function calling o, por el contrario, responder con un modelo sin herramientas para no incurrir en latencia de agente.
- Detección de riesgo para compliance: la puntuación stakes sirve para marcar peticiones de stakes medium/high para revisión humana, registro reforzado o modelos con mayor alineación.
- Ahorro en conversaciones de seguimiento: la bandera follow_up ayuda a decidir si se necesita el historial completo o si basta una respuesta aislada, reduciendo tokens de entrada.
- Normalización de datos de evaluación: usar la categoría predicha para estratificar conjuntos de test o para etiquetar logs de peticiones sin anotación manual.
- Selección de modelo símbolo a símbolo en investigación sobre enrutamiento: su licencia MIT y su salida probabilística calibrada permiten reproducir políticas de ruteo en local y comparar cabezas de decisión.

## Benchmarks y rendimiento

Conjunto de test retenido de n = 2.175 peticiones sintéticas en 22 idiomas, con etiquetas de referencia por voto de pluralidad de hasta cinco LLMs abiertos. "Routing agreement" indica la proporción de peticiones en las que la política del auto-model-router de código abierto elige el mismo modelo con las etiquetas predichas y con las de referencia.

| Sistema | Categoria | Banderas (media) | 7 exactas | Routing agreement | p50 latencia |
|---|---|---|---|---|---|
| s1-llm-auto-router | 0,898 | 0,974 | 0,819 | 0,742 | 26 ms CPU (4 threads, Xeon E5-2680 v4) |
| Jev 1.13 (hosted, TypeSafe) | 0,845 | 0,935 | 0,603 | 0,630 | 247 ms API |
| Winnow-12B (GPU pod propio) | 0,841 | 0,928 | 0,608 | 0,577 | 671 ms GPU |
| Weiche-395M fp16 | 0,784 | 0,903 | 0,553 | 0,622 | 499 ms CPU |

Conjunto independiente de 100 peticiones etiquetadas a ciegas por Claude Opus (no usado en entrenamiento):

| Sistema | Categoria | Routing agreement |
|---|---|---|
| s1-llm-auto-router | 0,88 | 0,60 |
| Jev 1.13 (hosted, TypeSafe) | 0,80 | 0,57 |
| Winnow-12B | 0,75 | 0,35 |

La model card advierte que en n = 100 la incertidumbre es de aproximadamente ±8 puntos, que Jev 1.13 es un modelo general de decisiones tipadas (tarea fuera de su objetivo) y que la comparación la realizó el propio vendedor. Latencia medida en el motor: 14 ms p50 y 47 ms p99 en 4 núcleos fijados de un AMD EPYC 9555, y 26 ms p50 en 4 hilos de un Xeon E5-2680 v4. En la API alojada (retirada) la latencia extremo a extremo fue de 93 ms p50. Calibración (ECE, conjunto de test): 0,018 en categoría y 0,008-0,028 en las banderas.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia solo en CPU con ONNX Runtime.
- Huella en disco: 0,2 GB (ONNX int8 de 183 MB más tokenizador y meta.json).
- CPU: varios núcleos con AVX2/AVX512; las mediciones usan 4 hilos en Xeon E5-2680 v4 y 4 núcleos fijados en AMD EPYC 9555.
- GPU: no es necesaria y la model card no publica mediciones en GPU. Una GPU consumer (RTX 4090, etc.) solo serviría si se integra en un servicio que ya tiene GPU ociosa.
- Latencia: 14 ms p50 y 47 ms p99 por decisión (las siete respuestas) en EPYC 9555 con 4 núcleos fijados; 26 ms p50 en Xeon E5-2680 v4 con 4 hilos. No se publica throughput.
- Despliegue: onnxruntime (CPUExecutionProvider) con tokenizers y numpy; se puede descargar con huggingface_hub.snapshot_download. El repositorio incluye example.py como referencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no aplican por ser un clasificador ONNX.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Categoria | Routing agreement | Latencia p50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| s1-llm-auto-router | Clasificador fijo de 7 preguntas, ONNX int8 | No disponible (repo 0,2 GB) | 0,898 | 0,742 | 26 ms CPU | MIT | Pesos en Hugging Face; API alojada retirada |
| Jev 1.13 (hosted, TypeSafe) | Modelo de decisiones tipadas general | No disponible | 0,845 | 0,630 | 247 ms API | No disponible | API de pago |
| Winnow-12B | Modelo de decisión de 12B | 12B (según nombre) | 0,841 | 0,577 | 671 ms GPU | No disponible | GPU pod propio |
| Weiche-395M fp16 | Router local pequeño | 395M | 0,784 | 0,622 | 499 ms CPU | No disponible | Inferencia local fp16 |

La comparativa se limita a los sistemas presentes en la propia model card; el autor advierte de que es un resultado de vendedor y que Jev 1.13 no está diseñado para esta tarea fija. No hay más modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- Esquema fijo: solo responde las siete preguntas definidas. No es un clasificador de propósito general ni un modelo de decisiones tipadas arbitrarias, y no lee el texto de las preguntas (según la model card).
- Datos sintéticos: el entrenamiento se generó con LLM a partir de una rejilla de persona, stack, tarea e idioma; no hay tráfico real, por lo que la distribución real puede diferir de la de entrenamiento.
- Etiquetas generadas por LLM: la referencia de evaluación es un voto de pluralidad de hasta cinco LLMs, con posibles sesgos compartidos con los datos de entrenamiento.
- Rendimiento en test independiente más bajo: con 100 peticiones etiquetadas a ciegas por Claude Opus, el routing agreement baja a 0,60 y la incertidumbre es de ±8 puntos.
- Resultados autoinformados: la comparación con Jev 1.13, Winnow-12B y Weiche-395M la realizó el propio autor y debe interpretarse con cautela.
- Ventana de 512 tokens: peticiones más largas se truncan (estrategia only_second) y el resumen de conversación se limita a 600 caracteres, lo que puede perder información relevante.
- Idiomas: la evaluación cubre 22 idiomas, pero la model card no publica el desglose por idioma ni garantiza el rendimiento fuera de los idiomas de la rejilla de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones de atribución, pero conviene conservar el aviso de copyright y el texto de la licencia.
- Retirada del servicio alojado: el identificador s1-llm-auto-router en la API de Decision Models devuelve HTTP 410 (model_retired) y no hay sucesor alojado; es necesario ejecutar los pesos en local.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir etiquetas erróneas con alta confianza; conviene aplicar umbrales sobre las probabilidades calibradas y auditar las cabezas en tráfico propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decisionmodels/s1-llm-auto-router
- Paper referenciado (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Política de enrutamiento de código abierto auto-model-router: https://github.com/fstandhartinger/auto-model-router
- Catálogo de Decision Models: https://decisionmodels.io/models?utm_source=huggingface&utm_medium=model-card&utm_campaign=listing-huggingface&utm_content=s1-llm-auto-router
