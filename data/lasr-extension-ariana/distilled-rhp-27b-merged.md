# lasr-extension-ariana/distilled-rhp-27b-merged

## Resumen
Distilled-rhp-27b-merged es un modelo multimodal de tipo image-text-to-text publicado por el usuario lasr-extension-ariana en Hugging Face. Se trata de una fusión (merge) de pesos derivada de la familia Qwen3.8, según indica la model card del autor, que titula el artefacto como "Qwen3.8-27B". El modelo combina un transformer causal con un codificador de visión, lo que le permite procesar imágenes y vídeos además de texto.

Con 27.781.427.952 parámetros reales (verificados en los safetensors) y un repositorio de 55,6 GB, es un modelo denso de tamaño medio-grande, orientado a despliegues autoalojados con requisitos de hardware moderados en comparación con modelos de centenares de miles de millones de parámetros. La model card declara una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.000.000, y soporte de razonamiento con control flexible mediante el modo de pensamiento.

El modelo es relevante por su combinación de visión nativa, contexto largo y control de razonamiento en un paquete de 27B, lo que lo sitúa en la franja de modelos que caben en una sola GPU de 80 GB o en configuraciones multi-GPU de consumo. La licencia Apache 2.0 facilita su uso comercial. No obstante, al ser un merge no oficial y sin descargas ni validación de la comunidad, conviene tratar sus capacidades declaradas con cautela hasta verificarlas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; capas híbridas Gated DeltaNet (atención lineal) y Gated Attention; MTP (Multi-Token Prediction) |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantización vía transformers/vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos técnicos declarados: dimensión oculta 5120, 64 capas, embedding de tokens 248.320 (con padding), FFN con dimensión intermedia 17.408. Gated DeltaNet con 48 cabezas lineales para V y 16 para QK, dimensión de cabeza 128. Gated Attention con 24 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de dimensión 64.

## Arquitectura y entrenamiento
La arquitectura combina capas de atención lineal Gated DeltaNet con capas de atención completa Gated Attention en un patrón de disposición oculta 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). Este diseño híbrido busca reducir el coste computacional en contextos largos manteniendo la calidad de atención completa en puntos clave. El modelo incorpora además un codificador de visión para entrada image-text-to-text y entrenamiento con Multi-Token Prediction (MTP) en varios pasos, lo que puede acelerar la decodificación.

La model card indica que el modelo pasó por preentrenamiento y postentrenamiento (incluyendo ajuste con datos de instrucciones y razonamiento), pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO de forma explícita. El autor describe mejoras en tareas de codificación, trabajo profesional, investigación y tareas agénticas de largo horizonte respecto a generaciones anteriores de la familia Qwen. Al tratarse de un merge, no hay información sobre el proceso exacto de fusión ni sobre los checkpoints de origen utilizados.

## Capacidades
- Generación de texto y razonamiento multi-paso con modo de pensamiento (thinking) activado por defecto y desactivable por petición.
- Control de profundidad de razonamiento mediante el parámetro `reasoning_effort` y retención del contexto de razonamiento histórico con `preserve_thinking`.
- Comprensión de imágenes y vídeos de forma nativa: diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Codificación y tareas de terminal agénticas (según benchmarks declarados por el autor).
- Planificación autónoma y manejo de retroalimentación del entorno para tareas de varios pasos.
- Compatibilidad con harnesses y herramientas de desarrollo populares (vLLM, SGLang, TokenSpeed, transformers).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica y la compatibilidad con endpoints lo sugieren.
- Capacidades multilingües: no detalladas en la información proporcionada.

## Casos de uso
- Análisis de documentos técnicos y diagramas: el modelo puede recibir imágenes de planos, gráficos o esquemas STEM y extraer conclusiones o generar explicaciones, gracias a su codificador de visión nativo y a su contexto de 262.144 tokens para adjuntar múltiples documentos en una sola sesión.
- Procesamiento de vídeo de larga duración: con soporte declarado para vídeos de hasta una hora, resulta adecuado para resumir reuniones, generar actas o extraer acciones a partir de grabaciones.
- Agentes autónomos de codificación: su orientación a tareas de terminal y planificación multi-paso permite integrarlo en pipelines de CI/CD o en asistentes que ejecutan comandos, interpretan la salida y corrigen errores de forma iterativa.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno con contexto largo e incorporar capturas de pantalla o imágenes enviadas por el usuario para resolver incidencias técnicas.
- Investigación asistida: con contexto extensible hasta 1.000.000 de tokens, es viable cargar corpus de artículos o informes completos y realizar preguntas de síntesis o comparación entre fuentes.
- Generación de código en producción: su compatibilidad con vLLM y SGLang permite desplegarlo como servicio de inferencia para autocompletado, revisión de código o generación de tests en entornos de desarrollo.
- Automatización de tareas de oficina: extracción de datos de documentos escaneados, tablas e imágenes para su volcado en sistemas estructurados.

## Benchmarks y rendimiento
La model card incluye una tabla de resultados comparativos, aunque la información proporcionada está truncada y no permite extraer todos los valores numéricos. Los benchmarks mencionados son Terminal Bench 2.1 (Terminus) para codificación agéntica en terminal, junto con comparaciones frente a Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max. No se dispone de los valores completos de MMLU, HumanEval o GSM8K en la información accesible.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | No disponible (tabla truncada) | No disponible | No disponible | No disponible | No disponible |

No se han podido verificar resultados numéricos adicionales en la información disponible. Se recomienda consultar la model card original para los valores completos.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16/FP16: aproximadamente 55,6 GB de pesos, por lo que se necesitan al menos 64 GB de VRAM (por ejemplo, una A100 80 GB o H100 80 GB) para cargar el modelo completo sin cuantizar.
- Cuantización a 8 bits: alrededor de 28-30 GB, viable en una RTX 4090 (24 GB) solo con cuantización a 4 bits (~14-16 GB) o en GPUs de 32 GB como la RTX 5090.
- Cuantización a 4 bits (GGUF/AWQ/GPTQ): aproximadamente 14-16 GB, cabe en GPUs de consumo de 16-24 GB (RTX 4080, 4090, 5090) con margen limitado para el contexto.
- GPUs recomendadas: A100 80 GB o H100 80 GB para BF16 con contexto largo; H200 para contextos de 1M tokens; configuraciones multi-GPU (2× RTX 4090) para FP16 sin cuantizar.
- Opciones de despliegue: transformers, vLLM, SGLang, TokenSpeed (según la model card); llama.cpp/Ollama no confirmados para este formato.
- Latencia y throughput: no disponibles en la información proporcionada. El uso de MTP y atención lineal Gated DeltaNet sugiere mejoras de throughput en secuencias largas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Visión | Disponibilidad |
|---|---|---|---|---|---|
| distilled-rhp-27b-merged (Qwen3.8-27B) | 27B denso | 262.144 (hasta 1M) | Apache 2.0 | Sí (imagen y vídeo) | Hugging Face, 0 descargas |
| Qwen3.6-27B | 27B (no confirmado) | No disponible | No disponible | No disponible | Referenciado en la model card |
| Muse Glimmer-30B | 30B (no confirmado) | No disponible | No disponible | No disponible | Referenciado en la model card |
| Opus4.6 Max | No disponible | No disponible | Propietaria | No disponible | Servicio propietario |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos independientes de rendimiento ni de especificaciones verificadas de los competidores en la información proporcionada.

## Limitaciones y advertencias
- Modelo sin descargas ni likes en el momento de la consulta: no hay validación de la comunidad ni informes independientes de calidad.
- Es un merge no oficial: el proceso de fusión y los checkpoints de origen no están documentados, lo que puede introducir degradaciones o inconsistencias respecto al modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo de pensamiento activado por defecto puede aumentar la latencia y el consumo de tokens.
- Idiomas soportados no especificados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- La tabla de benchmarks está truncada en la información disponible, por lo que las afirmaciones de rendimiento no son verificables.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias de los modelos de origen del merge antes de un uso comercial en producción.
- El contexto de 1.000.000 de tokens es una extensión declarada, no nativa; su calidad en esa longitud no está verificada.
- No se detalla el soporte de tool calling de forma explícita, lo que puede afectar a integraciones agénticas que dependan de function calling estandarizado.

## Enlaces
- Hugging Face: https://huggingface.co/lasr-extension-ariana/distilled-rhp-27b-merged
- Qwen Cloud (servicio oficial mencionado en la model card): https://www.qwencloud.com
- Overview de Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
