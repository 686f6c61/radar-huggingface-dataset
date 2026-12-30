# Beer-Gut-Boomer/Qwen3.5-2B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-2B-Pascal-sm61-GGUF es una re-cuantización comunitaria en formato GGUF del modelo base Qwen/Qwen3.5-2B, publicada por el usuario Beer-Gut-Boomer bajo la colección "Pascal Factory". Su propósito no es modificar el comportamiento del modelo original, sino adaptar sus pesos a los formatos lineales que aprovechan mejor la arquitectura NVIDIA Pascal (compute capability 6.1, `sm_61`), desde la GT 1030 hasta la Tesla P40, evitando formatos como BF16, F16 o cuantizaciones IQ que degradan rendimiento o precisión en dicha generación.

El repositorio agrupa cinco ficheros GGUF en distintos niveles de optimización: desde requantizaciones directas (Tier 1) hasta variantes que combinan calibración con `imatrix` en FP64 y ajuste con DoRA (Tier 3), con tamaños entre 1,15 GiB y 3,27 GiB. El modelo base tiene 1.881.825.088 parámetros y una ventana de contexto declarada por el autor de hasta 81.920 tokens en modo razonamiento y 32.768 por defecto.

Es relevante para desarrolladores que mantienen equipos con GPUs Pascal antiguas o hosts con soporte limitado de instrucciones AVX, ya que permite ejecutar un modelo de 2.000 millones de parámetros en VRAM muy reducida usando llama.cpp, con licencia Apache 2.0 tanto en el original como en la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 por defecto; 81.920 cuando el modo razonamiento está activado (según la model card) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (solo formatos lineales K-quant de ancho de bits par) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (safetensors no incluido) |

## Arquitectura y entrenamiento

No se han publicado en la información disponible detalles internos de la arquitectura del modelo base Qwen/Qwen3.5-2B (número de capas, dimensiones, tipo de atención o mecanismo SSM al que aluden las notas del autor al mencionar "norms/SSM"). El autor de la cuantización indica que no aplicó ningún entrenamiento con gradientes sobre el modelo original (`do_lora = False`), de modo que los pesos subyacentes son los de Qwen/Qwen3.5-2B sin modificaciones.

El trabajo de Beer-Gut-Boomer consiste en tres procesos: calibración con `llama-imatrix` sobre un corpus propio de aproximadamente 630.000 tokens (40 % Python/C++17/CUDA, 25 % tool calling y JSON, 20 % matemáticas y razonamiento, 15 % prosa), cuantización estricta a formatos `Q4_K`, `Q6_K` y `Q8_0` con normas y routers en F32, y auditoría mediante `pascal_gguf_audit.py` con verificación SHA256. En el nivel Tier 3 se añade un ajuste DoRA en BF16 con rango 32 y alfa 64 fusionado en FP64, más una matriz de importancia calculada también en FP64 antes de la requantización. La model card indica además la existencia de metodologías Tier 4 con poda REAP, aunque no se listan ficheros que las apliquen en este repositorio.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Modo razonamiento con presupuesto de contexto ampliado (81.920 tokens) y modo no razonamiento por defecto.
- Soporte de tool calling y salida en JSON, reforzado en la calibración del `imatrix`.
- Generación y asistencia en código (Python, C++17, CUDA en el corpus de calibración).
- Resolución de problemas matemáticos y de razonamiento multi-paso.
- Ejecución optimizada en GPU NVIDIA Pascal (`sm_61`) mediante llama.cpp.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible` del Hub).

## Casos de uso

- Asistente de programación en estación local con GPU Pascal: el modelo puede generar y revisar fragmentos de Python y C++ en un servidor doméstico con GTX 1050 Ti o Tesla P40, aprovechando los ficheros Q4_K_M de 1,15 GiB o Q6_K de 2,96 GiB según la VRAM disponible.
- Automatización de agentes con tool calling: la calibración específica sobre JSON y etiquetas de llamada a herramientas hace que el modelo mantenga una tasa de formato correcto superior en escenarios de función-calling en comparación con cuantizaciones genéricas.
- Atención conversacional de contexto largo en entornos con pocos recursos: la ventana efectiva de hasta 81.920 tokens permite procesar documentos extensos o historiales de conversación largos en una máquina con 4 GB de VRAM.
- Extracción estructurada de datos: el modelo puede transformar texto libre en JSON validado en aplicaciones de parsing de facturas, correos o registros, integrándose en pipelines de backend locales.
- Entorno educativo y de investigación de cuantización: el repositorio sirve como referencia reproducible de un flujo completo de cuantización con `imatrix` en FP64, DoRA y auditoría SHA256, útil para estudiantes de ML que estudien el impacto de la cuantización en modelos pequeños.
- Despliegue en infraestructura heredada con instrucciones AVX1: los hosts con procesadores Ivy Bridge pueden ejecutar variantes GGUF lineales sin recurrir a cuantizaciones IQ, reduciendo la latencia por token en ausencia de cuantizaciones optimizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta puntuaciones de MMLU, HumanEval, GSM8K ni evaluaciones comparativas frente a cuantizaciones estándar.

## Requisitos de hardware

- VRAM mínima estimada: entre 1,15 GiB (Q4_K_M Tier 1) y 3,27 GiB (Q8_0 Tier 3), dependiendo del fichero elegido; el Tier 3 Q6_K ocupa 2,96 GiB y el Q4_K_M 2,70 GiB.
- GPUs objetivo: NVIDIA Pascal (`sm_61`), incluidas GT 1030, GTX 1050 Ti, GTX 1060, Quadro P2200, GTX 1070/1080, Quadro P5000, Tesla P40 y Quadro P6000 (listado en la model card).
- Compatibilidad con GPU de consumo: sí. Cabe en tarjetas con 2 a 4 GB de VRAM usando los ficheros Tier 1 (por ejemplo, GT 1030 con el Q4_K_M de 1,15 GiB), y en tarjetas con 6 GB o más con los ficheros Tier 3.
- Stack de controladores requerido: Driver 580 LTS (o nvdriver P2P) y CUDA 12.6 a 12.9, inferior a 13.0.
- Formatos GGUF v3 compatibles con llama.cpp; la model card menciona `llama-imatrix` y llama.cpp como herramientas del flujo, pero no especifica soporte explícito para vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Pascal-sm61-GGUF | 1.881.825.088 | 32.768 / 81.920 | Apache 2.0 | Hugging Face, 5.411 descargas | Cuantización Pascal con imatrix y DoRA |
| Qwen/Qwen3.5-2B | No disponible | 32.768 / 81.920 | Apache 2.0 | Hugging Face | Modelo base en safetensors/BF16, sin optimización específica para sm_61 |
| Cuantizaciones GGUF comunitarias de Qwen3.5-2B (por ejemplo, `Qwen3.5-2B-GGUF`) | No disponible | No disponible | Apache 2.0 | Hugging Face (no confirmado en la información) | Sin auditoría `sm_61` ni calibración orientada a Pascal |

No se han proporcionado datos comparativos de rendimiento entre estas alternativas; los parámetros del modelo base coinciden con la versión cuantizada porque no se aplicó poda ni ajuste con gradientes.

## Limitaciones y advertencias

- Sesgos: al no realizarse ajuste con gradientes, el modelo hereda todos los sesgos y comportamientos del Qwen/Qwen3.5-2B original; no se ha aplicado ninguna mitigación adicional.
- Riesgo de alucinación: inherente al tamaño de 2.000 millones de parámetros; la cuantización con `imatrix` puede afectar la precisión numérica y ampliar este riesgo en tareas de razonamiento complejo o cálculo con decimales.
- Limitación de contexto: la ventana de 81.920 tokens solo está disponible cuando se activa el modo razonamiento; el valor por defecto es 32.768 tokens.
- Idioma: la model card no declara idiomas soportados; el corpus de calibración es fundamentalmente en inglés (Python, C++, JSON), por lo que no se puede asumir cobertura multilingüe de calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución siempre que se conserve el aviso de licencia y la atribución.
- Requisitos de driver y CUDA: la model card restringe la ejecución a Driver 580 LTS y CUDA 12.6–12.9; versiones posteriores como CUDA 13.0 no están validadas.
- Auditoría: el autor afirma que `pascal_gguf_audit.py` pasa con cero tensores BF16, F16, IQ, Q3_K, Q5_K y MXFP4, pero la verificación por parte de terceros no está documentada en la información proporcionada.
- Calibración orientada a código: el corpus de `imatrix` enfatiza tareas de programación y tool calling; tareas fuera de este dominio (por ejemplo, conversación en otros idiomas o generación literaria) pueden resentirse frente a una cuantización genérica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-2B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Guía de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Hub visual y buscador de GPU: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Documentación del pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección Pascal Factory Starter HomeLab Tier: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Colección completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
