# entity2260/AetherLoop-1.5-4B-Think

## Resumen

AetherLoop-1.5-4B-Think es un modelo de generacion de texto de 4.000 millones de parametros desarrollado por entity2260, presentado como la version insignia de la familia AetherLoop bajo la arquitectura C-LPNCM v3 (Calibrated Looped-Pointer Next-Concept Model). El modelo parte de un backbone hibrido de 52 capas que combina mezcladores recurrentes lineales de tipo Gated DeltaProduct (GDP), atencion completa NoPE y MLPs con activacion Squared-ReLU, con una ventana de contexto nativa de 256.000 tokens.

Su propuesta tecnica consiste en injertar cuatro mecanismos sobre ese backbone mediante puertas residuales inicializadas a cero: un cuello de botella conceptual VQ de 16.384 entradas con actualizacion EMA, un nucleo recurrente elastico de 24 capas compartidas que puede ejecutarse con k = 1..4 bucles, un refinador de equilibrio con parada adaptativa (ACT), y una cabeza de copia literal Top-64 junto con un router de abstraccion calibrado por Brier que emite la etiqueta ABSTAIN cuando la confianza es baja. El modelo esta etiquetado para razonamiento y generacion de texto en ingles.

Es relevante ahora porque propone una via distinta a la escala bruta: computo de inferencia elastico sobre los mismos pesos (mas bucles para tareas de razonamiento, menos para chat rapido), contexto muy largo con mezcladores lineales, y un mecanismo explicito de absteccion que aborda la alucinacion en contextos sin evidencia. No obstante, el repositorio se publico el 30 de diciembre de 2026 con 0 descargas y 0 likes, y el tamano del repo figura como 0.0 GB, por lo que la disponibilidad efectiva de pesos no esta confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida C-LPNCM v3: 14 capas de entrada + 24 capas recurrentes compartidas (k = 1..4) + 14 capas de salida; GDP (Gated DeltaProduct) + atencion completa NoPE + MLP Squared-ReLU; d_model = 3072 |
| Parametros totales | 4B (aproximadamente 4.000 millones, segun el nombre del modelo y la model card) |
| Parametros activos | No disponible (no es MoE; el ahorro de computo proviene de la recurrencia elastica k = 1..4, no de mezcla de expertos) |
| Longitud de contexto | 256.000 tokens (256K), nativa |
| Tipos de cuantizacion | Existe una suite GGUF publicada en un repo hermano (entity2260/AetherLoop-1.5-4B-Think-GGUF); los niveles concretos no estan detallados en la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | other (no especificada en detalle en la model card) |
| Formato de pesos | Safetensors (libreria transformers); GGUF disponible en el repo GGUF |

Otros datos de la model card: 261 proyecciones LoRA de rango 16 sobre todas las capas lineales `.mixer.*` (atencion, GDP y MLP), con pesos base congelados; cuello de botella conceptual con codebook EMA de 16.384 entradas en espacio latente de 512 dimensiones; celda de equilibrio SwiGLU de 1024 dimensiones con ratio de contraccion de Banach rho = 0.85; cabeza de copia con Top-64 y sesgo inicial de -4.0 (g_copy aproximadamente 0.018 en el paso 0).

## Arquitectura y entrenamiento

El nucleo es un transformer hibrido de 52 capas organizadas en tres bloques: 14 capas de entrada, 24 capas recurrentes compartidas en peso que se ejecutan k veces (k entre 1 y 4) y 14 capas de salida. La mezcla de secuencia alterna Gated DeltaProduct (un mezclador recurrente lineal de tiempo lineal, acelerado con kernels Triton de Flash Linear Attention) con atencion completa sin codificacion posicional (NoPE), lo que sostiene la ventana de 256K tokens. Los pesos base permanecen congelados y se adaptan mediante 261 proyecciones LoRA de rango 16.

Sobre ese backbone se anaden cuatro pilares con puertas residuales inicializadas a cero, de modo que en el paso 0 el modelo es la identidad respecto al backbone preentrenado: (1) un cuantizador vectorial EMA de 16.384 entradas con suavizado de Laplace y revival de codigos muertos, mas una cabeza de politica de siguiente concepto; (2) el nucleo recurrente elastico con k configurable; (3) un refinador de equilibrio con inyeccion de anclas, regularizacion de contraccion de Banach (rho = 0.85) y parada adaptativa ACT de 1 a 4 iteraciones; y (4) la cabeza de copia literal dispersa Top-64 y el router de confianza Brier, entrenado con MSE de Brier sobre contextos con evidencia frente a contextos con la aguja eliminada, que dispara la etiqueta ABSTAIN cuando la confianza cae por debajo de un umbral tau_low.

No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Los unicos procedimientos de ajuste descritos son el entrenamiento de los modulos injertados sobre pesos congelados y el uso de LoRA. Las referencias bibliograficas incluidas (arXiv:1909.01377, 1603.08983, 1807.03819, 2502.05171, 1711.00937, 2412.06464, 1704.04368, 2106.09685, 2409.02897) apuntan a componentes tecnicos como LoRA, mezcladores recurrentes lineales y tecnicas de calibracion, pero la model card no las asocia de forma explicita a cada modulo.

## Capacidades

- Generacion de texto en ingles con ventana nativa de 256.000 tokens.
- Razonamiento de multiples pasos con coste de computo ajustable: k = 1 para respuestas rapidas y k = 4 para razonamiento profundo, sin cambiar de pesos.
- Modo de pensamiento (etiquetas think en el nombre y en el caso de uso "reasoning"), segun la etiqueta `reasoning` del modelo.
- Matematica y programacion: la model card afirma preservar el conocimiento de mundo, matematicas, codigo y razonamiento de contexto largo del backbone de 4B.
- Extraccion literal de fragmentos: la cabeza de copia dispersa Top-64 permite reproducir texto verbatim del contexto (recuperacion tipo needle in a haystack).
- Absteccion calibrada: emite ABSTAIN en lugar de inventar cuando el router Brier detecta baja confianza, entrenado especificamente contra contextos sin la aguja.
- Modelado de conceptos discretos: cuantizacion VQ de 16.384 entradas con politica de siguiente concepto, orientada a representaciones semanticas discretas.
- No se menciona soporte de tool calling, function calling, uso de agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Recuperacion literal en documentos largos: con 256.000 tokens de contexto y una cabeza de copia verbatim Top-64, el modelo puede localizar y reproducir citas exactas de contratos, expedientes o codigo fuente sin parafrasear, reduciendo el riesgo de corrupcion de texto critico.
- Atencion al cliente con base de conocimiento extensa: el router de absteccion permite derivar a un humano cuando la respuesta no esta respaldada por el contexto, en lugar de alucinar, algo adecuado para conversaciones multi-turno sobre manuales o politicas internas.
- Analisis de codigo en repositorios completos: la ventana de 256K y los mezcladores lineales GDP permiten cargar varios ficheros en una sola pasada para tareas de revision, explicacion o refactorizacion; conviene fijar k = 3 o k = 4 para razonamiento sobre dependencias.
- Razonamiento matematico y problemas encadenados: con k = 4 el modelo dispone de mas iteraciones recurrentes y de refinamiento de equilibrio (1-4 iteraciones ACT), lo que resulta adecuado para problemas de varios pasos donde la precision importa mas que la latencia.
- Extraccion de datos estructurados de informes largos: la combinacion de copia literal y contexto de 256K permite devolver campos tal cual aparecen en el documento original, util en procesos de ingestion documental.
- Chat de baja latencia: en modo k = 1 se reduce el computo por token, apto para asistencia conversacional general donde no se requiere razonamiento profundo.
- Moderacion con absteccion: en escenarios donde el modelo no puede verificar una afirmacion contra el contexto, la emision de ABSTAIN actua como mecanismo de seguridad auditable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni otras evaluaciones comparativas para AetherLoop-1.5-4B-Think.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como orientacion generica para un modelo de 4B, la inferencia en bf16 requeriria del orden de 8-10 GB de VRAM (pesos mas cache KV), y en cuantizaciones de 4-8 bits alrededor de 3-5 GB; estas cifras son estimaciones de categoria, no datos publicados del modelo.
- El contexto de 256K implica un coste de cache KV significativo; conviene verificar el consumo real antes de desplegar en produccion.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con suficiente VRAM para 4B deberia ser suficiente; no hay recomendaciones oficiales.
- Compatibilidad con GPU de consumo: probable en tarjetas con 16-24 GB de VRAM (por ejemplo, gama RTX 4080/4090) para cuantizaciones y contextos moderados; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada), GGUF a traves del repo hermano (lo que habilita llama.cpp y Ollama), y compatibilidad con endpoints (`endpoints_compatible` en las etiquetas). No se mencionan vLLM ni TGI. Los kernels Triton de Flash Linear Attention son necesarios para el rendimiento previsto de los mezcladores GDP.
- Latencia y throughput: no disponibles. La model card menciona que k = 1 ofrece un modo "ultra-fast chat", pero sin cifras.

## Comparativa con modelos similares

| Modelo | Generacion | Backbone y contexto | Cuello de botella conceptual | Recurrencia latente | Copia literal | Absteccion Brier |
|---|---|---|---|---|---|---|
| AetherLoop-3B-Think | C-LPNCM v2 | 36L GQA puro, 128K, entrenado desde cero | VQ serial duro de 16K | 4L con pesos atados (1-8x) | Top-64 | Si |
| AetherLoop-4B-Think | AetherLoop v3 | Transformer denso de 4B, 128K | No | Adaptador de equilibrio injertado (1-8x) | No | Si |
| AetherLoop-1.5-4B-Think | C-LPNCM v3 | 52L hibrido GDP + atencion, 256K | VQ residual EMA de 16K + politica | 24L elastico nativo (k = 1..4) + refinador | Top-64 disperso causal | Si |
| Modelos abiertos de 3-4B de gran difusion (p. ej. familias Llama 3.x 3B, Qwen2.5 3B/7B) | no aplica | Transformer denso, 32K-128K segun version | No | No | No | No |

Los datos de la generacion C-LPNCM v3 proceden de la tabla comparativa de la propia model card. Para las familias de gran difusion no se dispone de datos verificados en la informacion proporcionada, por lo que la comparacion de rendimiento no puede completarse: no hay benchmarks publicados de AetherLoop-1.5-4B-Think.

## Limitaciones y advertencias

- Repositorio con 0 descargas, 0 likes y un tamano de repo de 0.0 GB en el momento de la consulta: no se confirma que los pesos esten efectivamente disponibles. Verificar antes de planificar cualquier despliegue.
- Licencia "other" sin texto de licencia en la model card: no se puede determinar si el uso comercial esta permitido ni bajo que condiciones. Es imprescindible consultar el fichero de licencia del repositorio antes de produccion.
- Solo ingles: no hay soporte multilingue declarado, por lo que no es apta para contenido en castellano o al menos no de forma garantizada.
- Sin benchmarks: no existen datos publicados de MMLU, HumanEval, GSM8K ni de evaluacion de contexto largo; las afirmaciones de "preservar el conocimiento del backbone" no estan respaldadas por mediciones publicas.
- Riesgo de alucinacion: el router Brier solo dispara ABSTAIN cuando la confianza cae por debajo de tau_low; fuera de ese umbral el modelo genera de forma normal y puede alucinar. No se publican tasas de absteccion, de falsos positivos ni de falsos negativos.
- El comportamiento de la cabeza de copia en textos no presentes en el contexto no esta evaluado; su sesgo inicial de -4.0 hace que la contribucion sea pequena en el paso 0, pero se desconoce tras el ajuste.
- Las capacidades de razonamiento dependen de k y de las iteraciones ACT, sin validacion publicada de los efectos de cada configuracion sobre la calidad.
- Dependencia de kernels Triton personalizados (Flash Linear Attention) y de 261 adaptadores LoRA: el despliegue con herramientas genericas puede requerir trabajo adicional, y la cuantizacion a GGUF puede degradar los componentes VQ y de equilibrio.
- Coste de contexto: 256K tokens implican cache KV considerable y, con mezcladores hibridos, un perfil de memoria y latencia poco documentado.
- No hay informacion sobre sesgos conocidos ni sobre composicion del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/entity2260/AetherLoop-1.5-4B-Think
- Coleccion C-LPNCM: https://huggingface.co/collections/entity2260/c-lpncm-next-concept-modeling
- Repositorio GGUF: https://huggingface.co/entity2260/AetherLoop-1.5-4B-Think-GGUF
- Modelo hermano AetherLoop-3B-Think: https://huggingface.co/entity2260/AetherLoop-3B-Think
- Modelo hermano AetherLoop-4B-Think: https://huggingface.co/entity2260/AetherLoop-4B-Think
- Referencias arXiv citadas en las etiquetas:
  - https://arxiv.org/abs/1909.01377
  - https://arxiv.org/abs/1603.08983
  - https://arxiv.org/abs/1807.03819
  - https://arxiv.org/abs/2502.05171
  - https://arxiv.org/abs/1711.00937
  - https://arxiv.org/abs/2412.06464
  - https://arxiv.org/abs/1704.04368
  - https://arxiv.org/abs/2106.09685
  - https://arxiv.org/abs/2409.02897
