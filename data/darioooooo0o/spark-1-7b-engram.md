# darioooooo0o/spark-1.7b-engram

## Resumen

Spark-1.7b-engram es un artefacto de investigación experimental publicado por el usuario independiente darioooooo0o que implementa el mecanismo de memoria condicional mediante búsqueda escalable (Engram) descrito en el paper arXiv:2601.07372 sobre un backbone Spark-X2.5-1.7B de 1.700 millones de parámetros, el cual permanece completamente congelado. El módulo Engram añade 420,5 millones de parámetros entrenables (aproximadamente el 24,7 % del tamaño del modelo base) organizados en tablas hash de n-gramas que actúan como banco de memoria externo para patrones sintácticos y modismos de lenguajes de programación.

El modelo aborda un problema concreto: mejorar la generación de código y el razonamiento algorítmico de un modelo compacto sin modificar sus pesos ni provocar olvido catastrófico de sus capacidades conversacionales originales. Para ello combina un transformer congelado de 28 capas con un módulo de lookup O(1) que almacena patrones multi-token en 131.072 slots primos por cabeza, con tres órdenes de n-gramas (2, 3 y 4) y ocho cabezas por orden.

Es relevante ahora porque explora una vía alternativa a los fine-tunes convencionales y a LoRA: la memoria condicional como capa externa enchufable. No obstante, el propio autor advierte que el módulo está fuertemente infraentrenado (solo 25 millones de tokens) y que los resultados deben tratarse como preliminares, no como un lanzamiento maduro. La licencia Apache 2.0 y el formato safetensors facilitan su inspección, pero el soporte de despliegue es todavía muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone congelado (Spark-X2.5-1.7B, 28 capas) + módulo Engram de memoria condicional por lookup hash de n-gramas |
| Parametros totales | 1.700 M (backbone) + 420,51 M (módulo Engram) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Weight-only GPTQ / AWQ / INT4 / INT8 sobre el backbone; el módulo Engram permanece en bfloat16/float32; GGUF no soportado |
| Idiomas soportados | Inglés y código (Python, C++, Java, JavaScript, C#, SQL, Bash, PHP, Rust) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,6 GB) + mapa de tokenizer en .pt (1,1 MB) |

## Arquitectura y entrenamiento

El backbone es un transformer de 28 capas y 1.700 millones de parámetros que se mantiene íntegramente congelado: no se aplicó fine-tuning ni LoRA. Sobre él se inserta un módulo Engram en las capas 2 y 14, con tres órdenes de n-gramas (2, 3 y 4), ocho cabezas por orden (24 cabezas por capa) y 131.072 slots primos coprimos por cabeza para eliminar colisiones entre cabezas. Cada embedding tiene dimensión 64. La compresión del tokenizer reduce el espacio de 131.072 a 100.096 claves mediante canonicalización NFKC + NFD + eliminación de acentos + minúsculas (−23,6 %). La puerta de contexto usa una raíz cuadrada con signo, `sigmoid(sign(S) * sqrt(|S|))`, con RMSNorm en FP32, y una convolución causal corta (kernel 4, dilatación 2) con activación SiLU y conexión residual.

El entrenamiento del módulo Engram se realizó sobre 25 millones de tokens de código: aproximadamente 12 M de `nickrosh/Evol-Instruct-Code-80k-v1` (problemas algorítmicos y de programación competitiva multilingüe), 3 M de `sahil2801/CodeAlpaca-20k` e `iamtarun/python_code_instructions` (instrucciones y docstring-to-code) y 10 M de `codeparrot/codeparrot-clean` (código real de repositorios). No se documenta RLHF ni DPO. La innovación principal es el lookup O(1) de memoria condicional que actúa como banco externo de idiomas de programación sin tocar el backbone, preservando así las capacidades generales del modelo original.

## Capacidades

- Generación de texto conversacional heredada del backbone Spark-X2.5-1.7B, sin degradación por olvido catastrófico al no modificarse sus pesos.
- Generación de código en Python, C++, Java, JavaScript, C#, SQL, Bash, PHP y Rust.
- Razonamiento algorítmico y resolución de problemas de programación competitiva y estructuras de datos.
- Recuperación de modismos de librería estándar, plantillas de recursión y patrones sintácticos multi-token desde el banco de memoria Engram.
- Implementación docstring-to-code e instrucciones de código de una línea idiomáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá de lo que aporte el backbone.
- Capacidades multilingües limitadas a inglés y código; no se declaran otros idiomas naturales.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Asistente de código en el IDE: el módulo Engram recupera patrones sintácticos y modismos de la librería estándar en varios lenguajes, lo que permite autocompletar fragmentos idiomáticos con bajo coste de inferencia al no requerir reentrenamiento del backbone.
- Generación de algoritmos y estructuras de datos: entrenado sobre Evol-Instruct-Code, resulta adecuado para producir implementaciones de problemas algorítmicos y de programación competitiva en Python, C++ o Java.
- Traducción entre lenguajes de programación: el banco de memoria multilingüe almacena equivalencias de sintaxis entre los nueve lenguajes cubiertos, útil para portar fragmentos entre Python, JavaScript, C# o Rust.
- Docstring-to-code en pipelines de documentación: a partir de una descripción en inglés puede generar la implementación correspondiente, integrándose en herramientas que autogeneran ejemplos a partir de docstrings.
- Prototipado de investigación sobre memoria condicional: sirve como banco de pruebas reproducible para estudiar el efecto del lookup Engram sobre un backbone congelado, con métricas de pérdida y perplejidad publicadas.
- Generación de código SQL y Bash para automatización: el modelo cubre ambos lenguajes y puede asistir en la redacción de consultas y scripts de shell en entornos de desarrollo.
- Base para experimentos de cuantización: al ser compatible con GPTQ/AWQ sobre el backbone, permite estudiar el comportamiento del módulo Engram acoplado a un backbone cuantizado a INT4/INT8.

## Benchmarks y rendimiento

| Benchmark | Spark-X2.5-1.7B base | Spark-1.7B + Engram (25 M tokens) | Diferencia |
|---|---|---|---|
| HumanEval (pass rate, greedy, temperature=0.0) | 7/20 (35,0 %) | 10/20 (50,0 %) | +15,0 puntos absolutos |
| Validation loss (shard de 1 M, held-out) | 1,5396 (PPL 4,66) | 1,2275 (PPL 3,41) | −0,3121 (−26,8 % perplejidad) |

Los datos provienen del shard de validación de 1 M de tokens y de una evaluación HumanEval de 20 problemas en decodificación greedy. El autor no publica comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el backbone en bfloat16 ocupa aproximadamente 3,4 GB; el módulo Engram en safetensors pesa 1,6 GB. En total, alrededor de 5 GB en precisión nativa.
- Con cuantización weight-only del backbone a INT4/INT8, la VRAM del backbone baja a aproximadamente 1,0 GB, manteniendo el módulo Engram en bfloat16/float32.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para precisión nativa; A100, H100 o RTX 4090 para experimentación con lotes mayores. Cabe en GPU de consumo como RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB.
- Opciones de despliegue: transformers con `enable_engram()` sobre el backbone; compatible con GPTQ/AWQ para el backbone. GGUF y llama.cpp no están soportados actualmente por requerir kernels GGML personalizados para el hashing XOR multi-cabeza, la búsqueda en slots primos y la convolución causal corta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-1.7b-engram | 1.700 M + 420,51 M Engram | No disponible | 50,0 % (10/20) | Apache 2.0 | Hugging Face, transformers |
| Spark-X2.5-1.7B (base) | 1.700 M | No disponible | 35,0 % (7/20) | No disponible en la información | Hugging Face (XHToken) |
| Alternativas de ~1,5-2 B para código | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparativa se limita al backbone original.

## Limitaciones y advertencias

- Artefacto de investigación experimental: el propio autor califica el módulo como fuertemente infraentrenado (25 M de tokens) y los resultados como preliminares.
- La evaluación HumanEval se realizó sobre solo 20 problemas, lo que da un margen de error elevado y no permite conclusiones robustas.
- El modelo solo declara inglés y código; no hay soporte documentado de otros idiomas naturales.
- No se documenta la longitud de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Riesgo de alucinación no cuantificado; al ser un modelo de 1,7 B, la fidelidad factual y la corrección de código complejo son limitadas.
- No hay soporte de GGUF ni llama.cpp, lo que restringe el despliegue en entornos de inferencia ligera y en CPU.
- El módulo Engram requiere código personalizado (`custom_code`) y la llamada `enable_engram()`; no funciona como un transformer estándar de transformers sin esa integración.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y la falta de garantías desaconsejan su uso en producción sin validación adicional.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/darioooooo0o/spark-1.7b-engram
- Pesos Engram (descarga directa): https://huggingface.co/darioooooo0o/spark-1.7b-engram/resolve/main/engram_layer_weights_spark1.7b_25m.safetensors
- Mapa de tokenizer canónico: https://huggingface.co/darioooooo0o/spark-1.7b-engram/resolve/main/compression_map.pt
- Métricas de entrenamiento y evaluación: https://huggingface.co/darioooooo0o/spark-1.7b-engram/resolve/main/metrics_spark1.7b_25m.json
- Árbol de archivos: https://huggingface.co/darioooooo0o/spark-1.7b-engram/tree/main
- Paper Engram (arXiv:2601.07372): https://arxiv.org/abs/2601.07372
- Modelo base Spark-X2.5-1.7B: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Perfil del autor en X: https://x.com/imdariotoo
