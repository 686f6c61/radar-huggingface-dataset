# drawthingsai/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba) y publicado en Hugging Face bajo el identificador `drawthingsai/Qwen4-35B-A3B`. Pertenece a la serie abierta Qwen4, construida sobre la misma arquitectura y técnicas de entrenamiento que el modelo insignia Qwen4-Max, y está diseñado específicamente para inferencia eficiente en despliegues locales y autoalojados. Combina una arquitectura híbrida de atención lineal y atención dispersa con un esquema Mixture of Experts (MoE) de 35B parámetros totales y solo 3B activados por token.

La innovación principal es su ventana de contexto nativa de 1.048.576 tokens, habilitada por Gated DeltaNet (atención lineal) combinada con Qwen Sparse Attention, lo que reduce drásticamente la huella de caché KV en secuencias largas. Además incorpora embeddings n-gram (bigramas y trigramas) de 10.000 millones de entradas que mejoran la calidad sin coste adicional de cómputo ni memoria, y un módulo Multi-Token Prediction (MTP) de 2B parámetros que acelera la generación.

El modelo está orientado a tareas agénticas de horizonte largo, generación de código para entregables visuales y creativos (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo profesionales. Se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parámetros totales | 35B (más 20B de embeddings n-gram y 2B de MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang, TokenSpeed |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado como 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64, y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida de dimensión 128, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incorpora además un mecanismo de residual con compuertas (Gated Residual) de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (bigramas y trigramas) se sitúan en la capa 2 con 10.000.000 de entradas. El módulo MTP consta de una capa entrenada con múltiples pasos y fue actualizado el 2026/12/07 para mejorar la velocidad de generación sin alterar los pesos principales ni la calidad de salida.

El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La model card menciona que la arquitectura incorpora mejoras de eficiencia en tokens (menos rondas de interacción y razonamiento más conciso) y niveles de esfuerzo de pensamiento mejor separados.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo de pensamiento configurables.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante codificador de visión integrado.
- Generación de código, incluido código para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de horizonte largo: ejecución sostenida de tareas de productividad y flujos de trabajo profesionales.
- Uso de herramientas y funciones (tool calling / function calling), con herramientas integradas oficiales disponibles a través de la API de Qwen Cloud.
- Razonamiento multi-paso y agentes autónomos.
- Contexto ultralargo de 1.048.576 tokens para documentos y conversaciones extensas.
- Decodificación especulativa mediante módulo MTP para acelerar la generación.
- Capacidades multilingües: no se detallan los idiomas soportados en la información disponible.

## Casos de uso

- Agentes de productividad de horizonte largo: el modelo puede mantener tareas de conocimiento sostenidas durante muchas interacciones gracias a su contexto de 1M tokens y a su entrenamiento específico en flujos de trabajo profesionales, reduciendo el número de rondas necesarias para completar un encargo.
- Desarrollo frontend asistido: genera componentes y aplicaciones web completas integrando visión (capturas de diseño) y código, adecuado para pipelines donde se parte de un mockup y se produce código listo para revisión.
- Modelado 3D y desarrollo de videojuegos: la model card destaca competencia en software profesional de creación; puede usarse para generar scripts, escenas y lógica de juego dentro de herramientas con API.
- Análisis de documentos extensos: con 1M tokens de contexto nativo y caché KV reducida, permite resumir, extraer y razonar sobre contratos, informes o bases de código completas sin fragmentación.
- Automatización de atención al cliente multi-turno: gestiona conversaciones largas con historial extenso y tool calling para consultar sistemas internos, con coste de inferencia bajo por los 3B parámetros activos.
- Asistente de investigación con visión: procesa figuras, tablas y gráficos junto con texto para tareas de análisis científico-técnico, aprovechando el pipeline image-text-to-text.
- Despliegue local autoalojado: su naturaleza MoE de 3B activos y su compatibilidad con vLLM, SGLang y TokenSpeed lo hacen viable para servir en infraestructura propia con throughput alto y latencia contenida.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) pero no tabula los valores numéricos en el texto. Las métricas mencionadas son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (citadas de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels de 4096×32×32). No se han publicado los valores numéricos de estos benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 35B parámetros totales, en FP16/BF16 se requieren aproximadamente 70 GB solo para pesos; en cuantización de 8 bits, unos 35 GB; en 4 bits, unos 18-20 GB. Estas cifras son estimaciones por tamaño, no datos publicados.
- GPU recomendadas: para BF16 sin cuantizar, A100 80GB o H100 80GB. Para cuantizaciones de 8 bits, A100 40GB o L40S. Para 4 bits, RTX 4090 (24 GB) podría alojar los pesos, aunque el contexto de 1M tokens exige memoria adicional de caché.
- Cabe en GPU de consumo: probablemente en RTX 4090 con cuantización de 4 bits para contextos moderados; el contexto completo de 1M tokens requeriría hardware de mayor capacidad.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto throughput). No se menciona soporte explícito de llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura está optimizada para eficiencia en secuencias largas (caché KV reducida) y el módulo MTP acelera la decodificación, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmark numéricos ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, la model card menciona Qwen4-Max (modelo insignia ultradisperso de la misma serie, orientado a aplicaciones agénticas de horizonte largo) y Qwen3.8-Flash-Next (release anterior de la familia). No se han publicado tablas comparativas con parámetros, contexto, rendimiento ni licencia de alternativas en la información disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información disponible; como todo modelo entrenado con datos web a gran escala, es probable que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- Idiomas soportados no especificados: se desconoce el grado de competencia fuera de los idiomas principales de entrenamiento.
- Aunque el contexto nativo es de 1M tokens, el rendimiento efectivo en ventanas extremas puede degradarse; no se publican evaluaciones específicas de recuperación en contextos largos.
- El módulo MTP fue actualizado tras la publicación inicial; conviene verificar la versión de los pesos y del framework para reproducir resultados.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero se recomienda revisar los términos de la API oficial de Qwen Cloud si se opta por el servicio gestionado.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicación muy reciente o de baja difusión; la validación comunitaria es aún limitada.

## Enlaces

- Hugging Face: https://huggingface.co/drawthingsai/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
