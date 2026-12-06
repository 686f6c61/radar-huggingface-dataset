# caveman-so/caveling-2-mini-GGUF

## Resumen

Caveling 2 Mini GGUF es la versión cuantizada del modelo multimodal Caveling 2 Mini desarrollado por caveman-so. Se trata de un modelo de arquitectura MoE (mixture of experts) con 26.070.390.272 parámetros totales, orientado a tareas de razonamiento eficiente y procesamiento de imagen y texto (pipeline image-text-to-text). Esta distribución GGUF está pensada para su ejecución con llama.cpp, lo que facilita el despliegue en hardware de consumo y en entornos sin GPU de datacenter.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas, y está etiquetado como compatible con endpoints. Su enfoque en "reasoning-efficiency" sugiere un diseño que busca reducir el coste computacional del razonamiento sin sacrificar capacidad, algo relevante en el contexto actual de modelos que priorizan la eficiencia en inferencia.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo paquete: naturaleza MoE, capacidades multimodales (image-text-to-text) y una distribución GGUF lista para llama.cpp. Esto lo sitúa como candidato para prototipado rápido y despliegues en local, si bien la información pública disponible sobre detalles de entrenamiento y benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal image-text-to-text |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, q4_k_m (mencionado en tags), nvfp4 (mencionado en tags) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantización); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que Caveling 2 Mini emplea una arquitectura MoE (mixture of experts) de tipo transformer con capacidades multimodales, dado que su pipeline es image-text-to-text. Los tags del repositorio mencionan explícitamente "moe", "multimodal" y "reasoning-efficiency", lo que apunta a un diseño que activa solo una fracción de los parámetros por token para reducir el coste de inferencia. El modelo base es caveman-so/caveling-2-mini, del que esta distribución es una cuantización.

No se dispone de información pública en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. Tampoco se detalla el número de parámetros activos ni la configuración de expertos. Estos datos figuran como no disponibles.

## Capacidades

- Generación de texto conversacional (tag "conversational").
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), lo que permite entrada conjunta de imágenes y prompts textuales.
- Razonamiento eficiente (tag "reasoning-efficiency"), orientado a reducir coste computacional en tareas de razonamiento.
- Compatibilidad con llama.cpp para inferencia local.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de cuantización q4_k_m y nvfp4 según los tags del repositorio.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local de asistentes multimodales: al estar en formato GGUF y ser compatible con llama.cpp, permite levantar un asistente que reciba imágenes y texto en una máquina de desarrollo sin necesidad de GPUs de datacenter, útil para validar flujos antes de escalar.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite procesar capturas, diagramas o páginas escaneadas junto a preguntas en lenguaje natural, adecuado para tareas de extracción de información en entornos de investigación.
- Despliegue en entornos con recursos limitados: la cuantización q4_k_m reduce el peso del modelo respecto al safetensors original, lo que facilita su ejecución en hardware de consumo y en servidores sin aceleradores dedicados.
- Evaluación comparativa de modelos MoE: al ser un MoE de 26B parámetros totales, sirve como referencia para medir el equilibrio entre calidad y coste de activación frente a modelos densos de tamaño similar.
- Integración en pipelines de CI/CD para pruebas de regresión multimodal: la compatibilidad con endpoints permite automatizar pruebas de calidad sobre entradas de imagen y texto en cada iteración del proyecto.
- Investigación sobre eficiencia de razonamiento: el enfoque declarado en "reasoning-efficiency" lo hace útil como banco de pruebas para estudiar el coste de inferencia en tareas de razonamiento con arquitecturas MoE.
- Chat conversacional en inglés: dado que el modelo está etiquetado únicamente para inglés, encaja en productos o demos orientados a ese idioma, con la salvedad de validar el comportamiento multimodal antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 26B parámetros totales en cuantización q4_k_m requiere del orden de 13-16 GB de memoria si se cargan todos los pesos en VRAM, aunque el número exacto depende de la configuración de expertos y del offloading.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar compatibilidad con GPUs de 24 GB (RTX 3090, RTX 4090) en cuantizaciones agresivas, y con A100/H100 para despliegues de mayor throughput, pero esto no está confirmado por el autor.
- ¿Cabe en GPU de consumo? Probablemente en GPUs de 24 GB con q4_k_m, sujeto a verificación empírica; no confirmado oficialmente.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extensión herramientas compatibles como Ollama o servidores basados en llama.cpp. Compatibilidad con vLLM o TGI no está indicada en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (contexto, parámetros activos) de Caveling 2 Mini como para establecer una comparativa rigurosa con alternativas de la misma categoría. Se indica "no disponible".

| Modelo | Parámetros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Caveling 2 Mini GGUF | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Datos de entrenamiento no públicos: se desconoce la composición del dataset, lo que impide evaluar sesgos conocidos o cobertura temática.
- Riesgo de alucinación: inherente a los modelos generativos; no hay documentación específica sobre mitigaciones en la información disponible.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Parámetros activos no documentados: al ser MoE, el coste real por token depende de la configuración de expertos, que no se detalla.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base.
- Repositorio de cuantización: esta ficha describe la distribución GGUF; para detalles de entrenamiento y evaluación conviene consultar el modelo base caveman-so/caveling-2-mini.
- Fecha de creación futura en los metadatos (2026-11-30): conviene verificar la vigencia y el estado del repositorio antes de adoptarlo en producción.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
