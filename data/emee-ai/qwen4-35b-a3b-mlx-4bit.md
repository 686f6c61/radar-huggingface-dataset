# emee-ai/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales, de los cuales solo 3.000 millones se activan por token, lo que lo sitúa en la gama de modelos eficientes para inferencia local. La versión aquí documentada, `emee-ai/Qwen4-35B-A3B-MLX-4bit`, es una cuantización a 4 bits en formato MLX realizada por el usuario emee-ai a partir del modelo base `Qwen/Qwen4-35B-A3B`, orientada a su ejecución en hardware Apple Silicon.

El modelo se apoya en una arquitectura híbrida de atención lineal y atención dispersa que reduce drásticamente la huella de caché y permite una ventana de contexto nativa de 1.000.000 de tokens. Incorpora además 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (multi-token prediction) para decodificación especulativa, lo que acelera la generación.

Su relevancia actual radica en que combina capacidades agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y eficiencia de tokens, todo bajo licencia Apache 2.0, lo que facilita su adopción tanto en investigación como en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con atención híbrida (lineal + dispersa) y codificador de visión; embeddings n-gram y módulo MTP |
| Parametros totales | 35B (más 20B en embeddings n-gram y 2B en MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, sobre una dimensión oculta de 2048 y un vocabulario de 248.320 tokens. La innovación principal es la combinación de atención lineal y atención dispersa, que reduce el coste computacional y la memoria de caché en secuencias largas, habilitando el contexto nativo de un millón de tokens. A esto se suman los embeddings n-gram (10.000 entradas, 20.000 millones de parámetros) que mejoran la calidad sin incrementar el cómputo ni la memoria del acelerador, y un módulo MTP de 2.000 millones de parámetros que permite decodificación especulativa opcional para acelerar la inferencia.

El modelo ha pasado por fases de preentrenamiento y postentrenamiento, según la model card. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La model card menciona mejoras en eficiencia de tokens y en capacidades agénticas de largo horizonte, pero no aporta cifras sobre el proceso de alineación.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, con modo de pensamiento (etiquetas think) activable mediante `enable_thinking=True`.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a su codificador de visión.
- Generación de código, con especial énfasis en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución de tareas sostenidas en múltiples pasos y rondas de interacción.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Decodificación especulativa mediante MTP integrado en cada cuantización.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de conocimiento de largo horizonte: el modelo puede gestionar flujos de trabajo completos que requieren mantener el estado durante muchas interacciones, gracias a su contexto de 1.000.000 de tokens y a sus capacidades agénticas.
- Desarrollo frontend asistido: generación de componentes y maquetación con conocimiento de herramientas profesionales, adecuado por su entrenamiento específico en entregables visuales.
- Modelado 3D y desarrollo de videojuegos: el modelo está orientado a flujos de trabajo con software profesional, lo que permite asistir en la creación de assets y lógica de juego.
- Análisis de documentos extensos con imágenes: la combinación de codificador de visión y contexto de un millón de tokens permite procesar informes, planos o capturas junto con texto largo en una sola pasada.
- Despliegue local en Apple Silicon: la cuantización MLX a 4 bits y la posibilidad de descargar los embeddings n-gram a SSD (vía Unsloth Desktop) permiten ejecutarlo en equipos con 24 GB de RAM unificada.
- Automatización de tareas multi-paso en entornos de productividad: con razonamiento conciso y menos rondas, reduce el coste por tarea completada en pipelines agénticos.
- Prototipado rápido de asistentes multimodales: al ser Apache 2.0 y estar disponible en MLX, sirve para experimentación local sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una gráfica comparativa de divergencia KL entre la cuantización MLX 4 bits y GGUF, pero no se aportan valores numéricos de MMLU, HumanEval, GSM8K ni otras métricas en el texto proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 35,5 GB en formato MLX 4 bits; según la model card, la descarga de embeddings n-gram a SSD permite ejecutar la cuantización 4 bits MLX en 24 GB de RAM.
- GPU recomendadas: no se especifican GPU NVIDIA concretas; el formato MLX está orientado a Apple Silicon (memoria unificada).
- Compatibilidad con GPU de consumo: sí, en equipos Apple con al menos 24 GB de memoria unificada según la model card; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo en la información disponible.
- Opciones de despliegue: Unsloth Desktop, llama.cpp y mlx-lm (requiere el parche `mlx_qwen4_moe.py` del repositorio de Unsloth).
- Latencia y throughput: no disponibles; la model card menciona que MTP acelera la inferencia, pero sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoría que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión respecto al modelo base; la model card muestra una gráfica de divergencia KL frente a GGUF, pero sin valores numéricos que permitan cuantificar el impacto.
- No se detallan los idiomas soportados, por lo que el rendimiento en castellano u otras lenguas distintas del inglés no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos conocidos: no disponibles en la model card.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo deriva de `Qwen/Qwen4-35B-A3B`; conviene verificar las condiciones del modelo base y de los componentes de terceros (Unsloth) antes de desplegarlo en producción.
- El formato MLX limita el despliegue a hardware Apple Silicon; para otras plataformas sería necesario recurrir al modelo base o a otras cuantizaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.
- El recuento de parámetros indicado no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/emee-ai/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP (decodificación especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
