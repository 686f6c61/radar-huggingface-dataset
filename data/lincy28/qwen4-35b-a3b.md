# Lincy28/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado en el Hub bajo el identificador Lincy28/Qwen4-35B-A3B, con licencia Apache 2.0 y pipeline `image-text-to-text`. Según la model card, se trata de un modelo de la arquitectura Qwen4, pensada para inferencia eficiente en despliegues locales y autoalojados, y está post-entrenado en formato Hugging Face Transformers, compatible con Transformers, vLLM, SGLang y TokenSpeed.

El modelo combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con una mezcla de expertos de 256 expertos, de los que se activan 8 enrutados más 1 compartido. La model card declara 35B parámetros con 3B activados, más 20B en embeddings n-gram y 2B en el módulo MTP; los metadatos del Hub indican 56.823.261.843 parámetros totales en los pesos, cifra coherente con la suma de esos componentes y no con los 35B del nombre. La ventana de contexto nativa es de 1.048.576 tokens y el repositorio ocupa 113,7 GB.

Su relevancia radica en la ventana de contexto de un millón de tokens con una huella de caché reducida y en el enfoque en tareas agénticas de largo horizonte, además de una supuesta reducción del coste por tarea mediante un modo de razonamiento más conciso. No obstante, el repositorio no presenta descargas ni métricas verificables externas, por lo que debe evaluarse con cautela.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con mezcla de expertos (MoE) y codificador de visión |
| Parametros totales | 35B en el modelo de lenguaje (3B activados) más 20B de embeddings n-gram y 2B de MTP; 56.823.261.843 en los metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido; 256 expertos totales) |
| Longitud de contexto | 1.048.576 tokens de forma nativa |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue un diseño de 40 capas con dimensión oculta de 2048 y un patrón repetido 10 veces: 3 bloques de (Gated DeltaNet → MoE) seguidos de 1 bloque de (Qwen Sparse Attention → MoE). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, dimensión de RoPE 64 y un indexador MQA con 4 cabezas de consulta y 1 de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens.

La mezcla de expertos cuenta con 256 expertos, 8 enrutados más 1 compartido por token y dimensión intermedia de 512. Se añaden embeddings n-gram de bigramas y trigramas en la capa 2 (10.000.000 de entradas), un residual con puerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos cuya actualización de diciembre de 2026 mejora la velocidad de generación sin cambiar los pesos principales. El vocabulario y la salida LM tienen 248.320 entradas (con relleno).

El entrenamiento declarado incluye pre-entrenamiento y post-entrenamiento, pero no se especifican el número de tokens, la composición del corpus ni el uso concreto de RLHF o DPO. La model card menciona niveles de esfuerzo de razonamiento mejor separados y una mayor eficiencia de tokens, aunque no publica cifras concretas.

## Capacidades

- Generación de texto y razonamiento en tareas de largo horizonte, con ventana nativa de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante un codificador de visión integrado.
- Capacidades agénticas: la model card destaca tareas mantenidas de larga duración y flujos de trabajo de conocimiento.
- Programación orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mediante un modo de razonamiento más conciso y niveles de esfuerzo diferenciados.
- Decodificación acelerada mediante el módulo MTP (Multi-Token Prediction).
- Compatibilidad con motores de servicio que soportan tool calling y agentes (vLLM, SGLang, TokenSpeed), aunque la model card no detalla el formato exacto de llamadas a herramientas.
- Idiomas soportados: no disponibles.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia sin truncar el contexto.
- Revisión de repositorios y documentación técnica extensa: el modelo puede ingerir árboles de código completos y guías de varios cientos de miles de tokens en una sola pasada gracias a la atención lineal y dispersa.
- Agentes de flujo de trabajo de conocimiento: la orientación a tareas de largo horizonte permite encadenar pasos con herramientas externas durante sesiones prolongadas.
- Desarrollo frontend asistido: con entrada de imágenes, puede interpretar capturas o maquetas y generar código de interfaz, integrándose en herramientas de desarrollo.
- Análisis de documentos escaneados y facturas: el pipeline image-text-to-text permite extraer información de imágenes y combinarla con texto de contexto.
- Procesamiento de vídeo o series de imágenes en tareas de videojuegos y 3D: la model card cita soporte para software profesional; el uso requiere validación por el desarrollador.
- Despliegue autoalojado en entornos con GPU de gran memoria: los pesos en safetensors permiten servir el modelo con vLLM o SGLang en infraestructura propia.
- Razonamiento con presupuesto de cómputo variable: los niveles de esfuerzo de razonamiento permiten ajustar la latencia y el coste por tarea.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no se proporcionan cifras numéricas en la información disponible. Los benchmarks mencionados son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (citado del leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con `min_pixels` de 4096×32×32). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- Los pesos completos ocupan 113,7 GB en safetensors, lo que exige, en precisión de 16 bits, una GPU o conjunto de GPU con al menos ~114 GB de VRAM más margen para el codificador de visión y la caché KV.
- La activación de 3B parámetros reduce el coste computacional por token, pero no la memoria necesaria para mantener los pesos; el módulo MTP y los embeddings n-gram de 20B contribuyen de forma significativa al tamaño total.
- Con cuantización de 8 bits el peso rondaría los 57 GB y con 4 bits unos 28 GB, estimaciones basadas en el tamaño del repositorio y no en datos publicados; no se ofrecen cuantizaciones oficiales.
- GPU recomendadas: configuraciones de múltiples A100 80 GB, H100 80 GB o similares para precisión completa; una única RTX 4090 (24 GB) no puede cargar los pesos completos, aunque podría servir una cuantización de 4 bits en escenarios muy ajustados si existiera una compatible.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que estos varían entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (Lincy28) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible |
| Qwen4-35B-A3B (API Qwen Cloud) | 35B (3B activos) | 1.048.576 | Servicio gestionado | Qwen Cloud |

No se dispone de datos verificables de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y solo 1 like, lo que indica que no existe validación comunitaria del comportamiento real de estos pesos.
- No se documentan los idiomas soportados ni la calidad multilingüe.
- No se publican cifras numéricas de benchmarks; las referencias a Terminal Bench, APEX-Agents y otros solo aparecen como enlaces a leaderboards externos.
- El nombre del modelo (35B) no coincide con el total de parámetros de los pesos (56,8B) ni con la suma de componentes de la model card (57B), por lo que conviene verificar el contenido del repositorio antes de usarlo en producción.
- La model card menciona RLHF/DPO de forma genérica sin detalle sobre datos de entrenamiento, sesgos o mitigaciones.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Los niveles de esfuerzo de razonamiento y la eficiencia de tokens se describen cualitativamente sin métricas que los respalden.
- Aunque la licencia es Apache 2.0, el modelo cita servicios y benchmarks de terceros; debe revisarse qué artefactos concretos cubre la licencia.
- El uso de una ventana de 1M tokens en producción exige infraestructura de memoria y latencia proporcional al contexto efectivo utilizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lincy28/Qwen4-35B-A3B
- Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
