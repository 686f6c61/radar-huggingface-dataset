# Chickenhog/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo licencia Apache 2.0 y distribuido en el repositorio de Hugging Face Chickenhog/Qwen4-35B-A3B. Según la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), además de una capa de mezcla de expertos (MoE) y embeddings de n-gramas. El modelo está pensado para cargas de trabajo agénticas de largo horizonte y para tareas que combinan texto e imagen.

La arquitectura declara 35B de parámetros con 3B activados por token, más 20B adicionales correspondientes a los embeddings de n-gramas y 2B para el módulo MTP (multi-token prediction). El contexto nativo anunciado es de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de ventana ultralarga. El repositorio ocupa 113,7 GB y los pesos en safetensors suman 56.823.261.843 parámetros reales, un dato que no coincide con la cifra de 35B de la model card y que conviene verificar antes de desplegarlo.

La relevancia de esta ficha es doble: por un lado, documenta las capacidades declaradas de un modelo de la familia Qwen4 orientado a agentes y a eficiencia de inferencia; por otro, advierte de que el repositorio no presenta descargas ni interacciones y de que parte de la información técnica (idiomas, benchmarks numéricos, límites de licencia comercial) no está disponible o es contradictoria. Cualquier evaluación en producción debería validar los pesos y la configuración antes de asumir las cifras de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention; MoE con 256 expertos; embeddings de n-gramas; MTP de 1 capa |
| Parametros totales | 35B declarados en la model card; 56.823.261.843 según safetensors (dato contradictorio) |
| Parametros activos | 3B activados por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers, vLLM, SGLang y TokenSpeed) |

## Arquitectura y entrenamiento

La model card describe un modelo causal con codificador de visión y un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048, el embedding de tokens tiene 248.320 entradas (con padding) y el embedding de n-gramas contiene 10.000.000 de bigramas y trigramas aplicados en la capa 2. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. El bloque de residual con compuerta tiene 4 ramas y rango de cuello de botella 256. La salida LM tiene 248.320 entradas y el módulo MTP consta de 1 capa entrenada con múltiples pasos. La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. Tampoco se especifican las técnicas de alineación ni los datos de visión empleados.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con niveles de esfuerzo de pensamiento que la model card describe como más concisos y mejor separados entre sí.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Capacidades agénticas de largo horizonte: la model card menciona mejoras en tareas que requieren entrega sostenida de trabajo y en flujos de conocimiento profesional.
- Codificación orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más breve en cada ronda según el autor.
- Compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed, y con Transformers.
- Soporte de etiquetas think para modos de razonamiento, según el patrón habitual de la familia Qwen (no confirmado explícitamente en la información proporcionada).
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistentes de conocimiento profesional de largo horizonte: el contexto nativo de 1.048.576 tokens permite mantener el estado de un proyecto completo (documentos, correos, historial de decisiones) en una sola ventana y reducir rondas de interacción, algo que la model card sitúa como objetivo central del modelo.
- Desarrollo frontend asistido: el modelo puede generar y revisar componentes de interfaz a partir de capturas o maquetas gracias al codificador de visión y a su orientación a entregables creativos; encaja en flujos donde se alternan imágenes de referencia y código.
- Modelado 3D y prototipado de videojuegos: la model card menciona explícitamente estas áreas, de modo que el modelo puede usarse para generar scripts de herramientas profesionales, descripciones de escenas y lógica de juego a partir de material visual.
- Análisis de documentos extensos con imágenes: informes, planos o contratos con gráficos pueden procesarse en una única pasada gracias a la ventana ultralarga y al codificador de visión, sin necesidad de trocear el contenido.
- Agentes autónomos de automatización de tareas: la arquitectura MoE con 3B activos reduce el coste por token y el caché de atención híbrida disminuye la huella de memoria en secuencias largas, lo que facilita ejecutar bucles de agente con muchas iteraciones.
- Servicio de inferencia autohospedado: al ser compatible con vLLM, SGLang y TokenSpeed y publicarse en safetensors, puede integrarse en infraestructura propia para cargas de alta concurrencia con cuantización (previa validación de los formatos disponibles).
- Evaluación de eficiencia de tokens en pipelines de producción: los niveles de esfuerzo de pensamiento permiten ajustar el coste por tarea según la criticidad, útil en sistemas con presupuesto de latencia variable.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) y cita como fuentes Artificial Analysis, el leaderboard de Mercor y un benchmark propio. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado, por lo que no se pueden reproducir en esta ficha.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo con 56.823.261.843 parámetros en safetensors requiere aproximadamente 114 GB en precisión de 16 bits solo para los pesos, antes de caché KV y activaciones; la cifra de 35B de la model card implicaría alrededor de 70 GB en bf16, pero la discrepancia con el dato de safetensors obliga a medir el repositorio real antes de dimensionar.
- GPU recomendadas: no especificadas en la información proporcionada. Por el volumen de pesos, un despliegue en bf16 requeriría múltiples GPU de 80 GB (A100, H100) o GPUs con memoria unificada; no se confirma compatibilidad con GPUs de consumo.
- ¿Cabe en GPU de consumo? No disponible. Con cuantizaciones agresivas podría plantearse, pero no hay formatos ni requisitos publicados.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card afirma mejoras de eficiencia por la atención híbrida y el menor caché, pero no aporta cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos numéricos de modelos comparables de la misma categoría (MoE con visión y contexto ultralargo) que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Discrepancia entre los 35B declarados en la model card y los 56.823.261.843 parámetros de los safetensors: hay que verificar la configuración y el contenido real del repositorio antes de asumir cifras de memoria o rendimiento.
- El repositorio registra 0 descargas y 0 interacciones en el momento de la consulta, lo que impide validar la calidad o la integridad de los pesos mediante uso comunitario.
- No se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano u otras lenguas distintas del inglés.
- No se detallan los datos de entrenamiento, el volumen de tokens ni los métodos de alineación (RLHF/DPO), lo que limita la evaluación de sesgos y de riesgo de alucinación.
- No se confirma el soporte de tool calling ni de function calling, pese a la orientación agéntica del modelo.
- La licencia Apache 2.0 permite uso comercial, pero los términos de la model card y de los servicios asociados (Qwen Cloud) deben revisarse por si imponen condiciones adicionales.
- El contexto de 1.048.576 tokens es una cifra declarada; el rendimiento efectivo en secuencias muy largas no está cuantificado en la información disponible.
- Al ser un modelo con codificador de visión, los sesgos visuales y los errores de OCR o de interpretación de gráficos son un riesgo adicional en producción.
- La model card referencia un servicio en la nube y enlaces externos; conviene verificar que las URLs y los identificadores sean correctos antes de integrarlos en un pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Chickenhog/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks citada en la model card: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
