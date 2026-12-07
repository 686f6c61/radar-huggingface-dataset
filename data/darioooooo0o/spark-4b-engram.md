# darioooooo0o/spark-4b-engram

## Resumen

DeepSeek Engram (Coding-Specialized) on Spark-X2.5-4B es un artefacto de investigación experimental publicado por el usuario darioooooo0o en Hugging Face. Implementa el mecanismo de memoria condicional mediante búsqueda escalable (Engram) descrito en el paper arXiv:2601.07372 sobre un backbone Spark-X2.5-4B de 4.110 millones de parámetros, que permanece completamente congelado. El módulo Engram añade 826,24 millones de parámetros entrenables de memoria externa, lo que supone un 20,09% adicional sobre el modelo base.

El modelo aborda un problema concreto: mejorar la generación de código y el razonamiento algorítmico sin modificar los pesos del transformer subyacente, evitando así el olvido catastrófico de las capacidades conversacionales originales. Para ello utiliza tablas hash de n-gramas de órdenes (2, 3, 4) con 262.144 slots primos por cabeza y 8 cabezas por orden, que actúan como banco de memoria de idioms sintácticos y plantillas de recursión en Python, C++, Java, JavaScript, C#, SQL, Bash y Rust.

Es relevante ahora porque explora una vía alternativa al fine-tuning y a LoRA: la augmentación de un modelo congelado mediante lookup O(1) de memoria condicional. El autor advierte explícitamente de que el módulo está fuertemente infrentrenado (solo 25 millones de tokens de código) y que los pesos deben tratarse como resultados preliminares de investigación, no como un lanzamiento maduro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con backbone congelado (Spark-X2.5-4B) + módulo Engram de memoria condicional por lookup hash de n-gramas |
| Parametros totales | 4.110M (backbone) + 826,24M (Engram) = aproximadamente 4.936M |
| Parametros activos | No aplica (no es MoE); el módulo Engram añade 826,24M parámetros, un 20,09% del backbone |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y código (Python, C++, Java, JavaScript, C#, SQL, Bash, Rust, PHP) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (módulo Engram de 3,1 GB) y .pt (mapa de tokenizer canónico de 1,1 MB) |

## Arquitectura y entrenamiento

El backbone es un transformer denso Spark-X2.5-4B de 4.110 millones de parámetros que permanece 100% congelado: ningún peso fue modificado, fine-tuneado ni adaptado con LoRA. Sobre él se acopla un módulo Engram que modela contexto de n-gramas en órdenes (2, 3, 4) con 8 cabezas por orden (24 cabezas por capa), cada una con 262.144 slots primos coprimos para eliminar colisiones entre cabezas. Las representaciones tienen dimensión 64 y el módulo se inserta en las capas 2 y 18, una topología de doble capa (superficial y media) seleccionada por barrido empírico.

El entrenamiento usó 25 millones de tokens multilingües de código: aproximadamente 12M de nickrosh/Evol-Instruct-Code-80k-v1 (problemas algorítmicos y de programación competitiva), unos 3M de sahil2801/CodeAlpaca-20k más iamtarun/python_code_instructions (completado de tareas e implementación docstring-a-código) y unos 10M de codeparrot/codeparrot-clean (código real de repositorios). El tokenizer se comprime de 131.072 a 100.096 claves mediante canonicalización NFKC + NFD + eliminación de acentos + minúsculas, una reducción del 23,6%. El gating de contexto usa una puerta de raíz cuadrada con signo, sigmoid(sign(S) * sqrt(|S|)), con RMSNorm en FP32, y una convolución temporal causal ShortConv (kernel=4, dilation=2) con padding izquierdo estricto, activación SiLU y conexión residual. No se documenta RLHF ni DPO.

## Capacidades

- Generación de código en Python, C++, Java, JavaScript, C#, SQL, Bash, Rust y PHP, con énfasis en patrones sintácticos, plantillas de recursión e idioms de biblioteca estándar.
- Razonamiento algorítmico y resolución de problemas de programación competitiva y estructuras de datos.
- Completado de código a partir de docstrings e implementación de one-liners idiomáticos.
- Recuperación O(1) de memoria condicional: el módulo Engram inyecta patrones memorizados directamente en el residual stream mediante el gating de contexto.
- Conservación de las capacidades generales y conversacionales del backbone, al no haberse modificado sus pesos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües de lenguaje natural: limitadas a inglés; el multilingüismo documentado es de lenguajes de programación.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente de código en producción para Python y JavaScript: el módulo Engram recupera idioms de biblioteca estándar y patrones de recursión memorizados, lo que permite completar funciones a partir de docstrings en pipelines de generación de código.
- Resolución de problemas algorítmicos en entornos educativos: con un 72% de pass rate en HumanEval de 50 problemas, es adecuado para generar soluciones candidatas a ejercicios de estructuras de datos y programación competitiva que luego se validan con tests unitarios.
- Migración entre lenguajes: el banco de memoria cubre Python, C++, Java, JavaScript, C#, SQL, Bash y Rust, lo que permite traducir fragmentos idiomáticos entre estos lenguajes manteniendo las convenciones de cada ecosistema.
- Generación de consultas SQL y scripts de automatización: los patrones de SQL y Bash memorizados facilitan la producción de scripts de operaciones y consultas sobre esquemas descritos en el prompt.
- Prototipado de investigación sobre memoria condicional: sirve como banco de pruebas reproducible para estudiar el acoplamiento entre tablas hash agnósticas de vocabulario y proyecciones densas ligadas a la geometría del hidden state del modelo base.
- Evaluación comparativa de augmentación sin fine-tuning: útil para medir el impacto de añadir un 20% de parámetros de memoria sobre un backbone congelado frente a alternativas de fine-tuning completo o LoRA, sin riesgo de olvido catastrófico.
- Asistente conversacional de propósito general con refuerzo en código: al conservarse intacto el backbone, el modelo mantiene sus habilidades de diálogo y añade capacidad de código, lo que permite usarlo en un único endpoint para tareas mixtas.

## Benchmarks y rendimiento

Evaluación greedy (temperature=0.0, max_new_tokens=150) contra tests unitarios estándar check(entry_point) sobre un subconjunto de 50 problemas de HumanEval.

| Configuracion | Backbone | Parametros Engram | HumanEval (50 problemas) | Pass rate | Ganancia neta |
|---|---|---|---|---|---|
| Stock Spark-1.7B | 1,7B | 0M | 11/50 | 22,0% | Baseline |
| Spark-1.7B + Engram 20% (adaptado desde 4B, zero-shot) | 1,7B | ~820M | 0/50 | 0,0% | -22,0% |
| Stock Spark-4B | 4,1B | 0M | 15/50 | 30,0% | Baseline |
| Spark-4B + Engram 20% (nativo) | 4,1B | 826,2M | 36/50 | 72,0% | +42,0% |

El autor reporta que el módulo resuelve 21 problemas que el Spark-4B original fallaba. También documenta un hallazgo de acoplamiento asimétrico: las tablas hash (tables.weight, 805M parámetros) son dependientes del vocabulario pero agnósticas de arquitectura, mientras que las proyecciones densas (W_q, W_v) están fuertemente acopladas a la geometría del hidden state del modelo concreto, lo que explica el fallo del trasvase zero-shot desde 4B a 1,7B. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,3 GB, con pesos Engram de 3,1 GB en safetensors; sumado al backbone de 4,11B en FP16 (aproximadamente 8,2 GB) el total ronda los 11-12 GB en FP16, y aproximadamente 6-7 GB en cuantización de 8 bits.
- GPU recomendadas: A100 40GB o H100 para FP16 sin compromisos; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para FP16; GPUs de 12-16 GB requieren cuantización del backbone.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 4080 con cuantización; en 12 GB (RTX 4070 Ti, RTX 3060 12GB) solo con cuantización agresiva del backbone.
- Opciones de despliegue: transformers (librería declarada, con custom_code), vLLM y TGI si se valida la compatibilidad del módulo custom; llama.cpp y Ollama requerirían conversión a GGUF del backbone más integración del módulo Engram, no documentada.
- Latencia y throughput estimados: no disponible; el coste del lookup hash O(1) es marginal frente a la inferencia del backbone, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spark-4b-engram | 4,11B + 826M Engram | No disponible | 72,0% (50 problemas) | Apache 2.0 | Hugging Face, experimental |
| Spark-X2.5-4B (base) | 4,11B | No disponible | 30,0% (50 problemas) | No disponible | Hugging Face |
| Spark-1.7B (base) | 1,7B | No disponible | 22,0% (50 problemas) | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de la misma categoría (asistentes de código de 4B) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio ecosistema Spark evaluadas por el autor.

## Limitaciones y advertencias

- Artefacto de investigación experimental: el propio autor califica el módulo de fuertemente infrentrenado y pide tratar los pesos y resultados como preliminares, no como un lanzamiento maduro.
- Los resultados de HumanEval se limitan a 50 problemas, no al conjunto completo, y se obtuvieron con decodificación greedy y un máximo de 150 tokens nuevos, lo que puede infraestimar o sobreestimar el rendimiento real.
- Riesgo de alucinación en código: la memoria de idioms puede recuperar patrones sintácticamente plausibles pero semánticamente incorrectos, especialmente en APIs poco representadas en el corpus de 25M de tokens.
- El trasvase zero-shot del módulo a otros backbones falla estrepitosamente (0% en Spark-1.7B), lo que indica una fuerte dependencia de la geometría del hidden state del modelo base y limita la portabilidad.
- Idiomas de lenguaje natural limitados al inglés; el soporte multilingüe se refiere a lenguajes de programación.
- Longitud de contexto no documentada, lo que impide garantizar el comportamiento en conversaciones o ficheros de código largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validación en producción desaconsejan su uso directo en entornos críticos sin evaluación propia.
- Requiere cargar código personalizado (custom_code) en transformers, lo que implica revisar y confiar en la implementación del módulo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darioooooo0o/spark-4b-engram
- Árbol de ficheros y versiones: https://huggingface.co/darioooooo0o/spark-4b-engram/tree/main
- Pesos Engram 20% entrenados (safetensors, 3,1 GB): https://huggingface.co/darioooooo0o/spark-4b-engram/resolve/main/engram_layer_weights_spark4b_20pct_25m.safetensors
- Mapa de tokenizer canónico (.pt, 1,1 MB): https://huggingface.co/darioooooo0o/spark-4b-engram/resolve/main/compression_map.pt
- Paper Conditional Memory via Scalable Lookup (Engram): https://arxiv.org/abs/2601.07372
- Modelo base Spark-X2.5-4B: https://huggingface.co/XHToken/Spark-X2.5-4B
- Perfil del autor en X: https://x.com/imdariotoo
