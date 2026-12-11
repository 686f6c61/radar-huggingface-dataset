# augen6/Qwen3-Coder-Next-Uncensored-Heretic-GGUF

## Resumen

Qwen3-Coder-Next-Uncensored-Heretic-GGUF es una cuantización en formato GGUF del modelo llmfan46/Qwen3-Coder-Next-Uncensored-Heretic, que a su vez es una versión "descensurada" (mediante la herramienta Heretic) del modelo oficial Qwen/Qwen3-Coder-Next de Alibaba. El modelo base es un transformer híbrido con arquitectura de mezcla de expertos (MoE) de 80.000 millones de parámetros totales y solo 3.000 millones activos por token, disenado específicamente para agentes de programación y desarrollo local. Esta versión GGUF, publicada por el usuario augen6, permite ejecutar el modelo en herramientas compatibles como llama.cpp, LM Studio u Ollama.

La relevancia de esta ficha radica en dos factores: por un lado, el modelo original destaca por su eficiencia (3B activos rinden como modelos de 10 a 20 veces más parámetros activos) y su contexto nativo de 262.144 tokens; por otro, esta variante elimina la mayor parte de los rechazos de contenido (de 100/100 a 8/100 según el autor) con una divergencia KL de 0,1488 respecto al original, lo que la hace atractiva para casos donde las restricciones de contenido del modelo base resultan un obstáculo.

El repositorio ocupa 640,3 GB e incluye múltiples cuantizaciones, desde BF16 hasta Q3_K_S, lo que permite desplegar el modelo en hardware muy diverso. La licencia declarada es Apache 2.0, heredada del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (Gated DeltaNet + Gated Attention) |
| Parametros totales | 79.674.391.296 (aprox. 80B) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-Next emplea una arquitectura causal híbrida con 48 capas organizadas en un patrón de 12 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet (atención lineal) seguidas de una subcapa de Gated Attention clásica, todas ellas intercaladas con capas MoE. La dimensión oculta es de 2048, con 16 cabezas de atención para Q y 2 para KV (head dimension 256, RoPE de 64 dimensiones). La Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128. El MoE cuenta con 512 expertos, de los cuales se activan 10 más 1 compartido, con dimensión intermedia de 512 por experto.

El modelo original fue entrenado en dos fases (pretraining y post-training) e incluye un recetario de entrenamiento orientado a razonamiento de largo horizonte, uso complejo de herramientas y recuperación ante fallos de ejecución. Esta variante concreta aplica la herramienta Heretic para reducir rechazos, con una divergencia KL de 0,1488 respecto al modelo original. No se dispone de información sobre el número de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada. El modelo opera únicamente en modo no-thinking y no genera bloques de etiquetas think en su salida.

## Capacidades

- Generación de texto y código especializado en tareas de programación.
- Razonamiento de largo horizonte y recuperación ante errores de ejecución.
- Uso avanzado de herramientas (tool calling / function calling) y agentes multi-paso.
- Integración con entornos IDE y CLI (Claude Code, Qwen Code, Qoder, Kilo, Trae, Cline).
- Adaptabilidad a distintas plantillas de scaffold.
- Contexto largo de 262.144 tokens para manejar repositorios completos.
- Modo no-thinking exclusivamente (no genera bloques de etiquetas think).
- Capacidades multilingües: no disponible en la información proporcionada.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Agentes de programación autónomos: el modelo puede planificar y ejecutar tareas de codificación multi-paso con recuperación ante fallos, gracias a sus 3B parámetros activos y su entrenamiento específico para razonamiento de largo horizonte.
- Integración en IDEs y CLIs: se puede conectar a herramientas como Claude Code, Cline o Qwen Code mediante sus plantillas de scaffold adaptables, ofreciendo asistencia de código contextualizada.
- Refactorización de repositorios grandes: el contexto de 262.144 tokens permite cargar módulos completos o múltiples archivos y realizar cambios coherentes entre ellos.
- Generación de código en pipelines CI/CD: el soporte de tool calling permite invocar linters, tests y comandos de build dentro de un flujo automatizado.
- Desarrollo local sin conexión: las cuantizaciones Q4_K_M y Q3 permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo, preservando la privacidad del código.
- Atención al cliente técnica: el modelo puede gestionar conversaciones multi-turno con contexto largo para resolver dudas de desarrollo o diagnóstico de errores.
- Generación de documentación técnica: a partir de código fuente y comentarios, el modelo puede producir documentación estructurada gracias a su ventana de contexto extendida.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Qwen3-Coder-Next) |
|---|---|---|
| Divergencia KL | 0,1488 | 0 (por definición) |
| Rechazos | 8/100 | 100/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, SWE-bench) en la información disponible para esta variante concreta. El modelo original referencia gráficas de benchmarks y SWE-bench Pro en su model card, pero los valores numéricos no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 160 GB; Q8_0 en torno a 85 GB; Q6_K cerca de 65 GB; Q5_K_M alrededor de 55 GB; Q4_K_M aproximadamente 45 GB; Q3_K_S en torno a 35 GB (estimaciones orientativas basadas en el tamaño de parámetros, no confirmadas en la información).
- GPU recomendadas: para BF16 y Q8_0, múltiples A100 80GB o H100; para Q4_K_M, una A100 40GB o dos RTX 4090; para Q3, una RTX 4090 o RTX 3090 con 24 GB podría ser insuficiente para el modelo completo, requiriendo offloading a RAM.
- Cabe en GPU de consumo: las cuantizaciones Q3 y Q4 podrían caber en configuraciones multi-GPU de consumo (por ejemplo, 2x RTX 4090) o en una sola GPU con offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y otras herramientas compatibles con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-Uncensored-Heretic-GGUF | 80B | 3B | 262.144 | Apache 2.0 | GGUF |
| Qwen3-Coder-Next (original) | 80B | 3B | 262.144 | Apache 2.0 | Safetensors |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada. La comparación principal es con el modelo original del que deriva, que comparte arquitectura y tamaño pero difiere en el nivel de rechazos y en la divergencia KL.

## Limitaciones y advertencias

- La versión "uncensored" reduce los rechazos pero puede generar contenido inapropiado, ofensivo o inseguro; requiere supervisión en producción.
- La divergencia KL de 0,1488 indica una degradación medible respecto al modelo original, con posible pérdida de calidad en tareas sensibles.
- El modelo solo opera en modo no-thinking, lo que limita su uso en tareas que se beneficien de cadenas de razonamiento explícitas.
- No se dispone de información sobre sesgos conocidos ni sobre el rendimiento multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dominios no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por la variante descensurada puede contravenir políticas de plataformas o normativas locales.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria documentada.
- El tamaño del repo (640,3 GB) y la naturaleza del proyecto (límite de almacenamiento gratuito del autor) pueden afectar a la disponibilidad futura de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/augen6/Qwen3-Coder-Next-Uncensored-Heretic-GGUF
- Modelo base en Hugging Face: https://huggingface.co/llmfan46/Qwen3-Coder-Next-Uncensored-Heretic
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
- Heretic Project: https://heretic-project.org/
- Ko-fi del autor del modelo base: https://ko-fi.com/llmfan46
