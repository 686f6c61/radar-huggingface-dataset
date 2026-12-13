# Gamb3/Qwen4-35B-Q4-Coder

## Resumen

Qwen4-35B-Q4-Coder es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Gamb3 en Hugging Face. Se trata de una version optimizada para llama.cpp que preserva las capacidades de codigo y razonamiento del modelo original, incluyendo su cabecera MTP (multi-token prediction) y el proyector de vision opcional. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 56.376 millones de parametros totales, del que se activan aproximadamente 35.000 millones (segun la nomenclatura A3B del nombre), y que admite entrada de imagen y texto.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de gran tamano en hardware de consumo: gracias a la cuantizacion mixta Q4-code (4,25 bits por peso, 29,96 GB) y a la posibilidad de mantener los expertos enrutados en RAM del sistema, el modelo puede correr con apenas 13,7 GiB de VRAM en una GPU de 16 GB usando `--n-cpu-moe 16`. La model card documenta con detalle la fidelidad respecto al bf16 original (divergencia KL de 0,048, 93,5% de coincidencia en el token top, perplejidad +2,8%) y benchmarks de codigo y matematicas.

El modelo se distribuye bajo licencia Apache-2.0, igual que el modelo base, y esta pensado para tareas de generacion de codigo, razonamiento multi-paso y comprension de imagenes. Su publicacion es reciente (diciembre de 2026) y acumula ya mas de 6.400 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con attention lineal, hyper-connections y cabecera MTP |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | Aproximadamente 35 mil millones (denominacion A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia en llama.cpp) |
| Tipos de cuantizacion | Q4-code (4,25 bpw, mixta: Q8_0, IQ4_NL, IQ3_S, IQ4_XS); proyector de vision f16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts que incorpora mecanismos de attention lineal, hyper-connections y una cabecera de multi-token prediction (MTP). La model card de esta cuantizacion indica que los pesos son los oficiales sin modificar, incluida la actualizacion MTP de Qwen del 7 de diciembre de 2026. La cuantizacion se realizo con `llama-quantize --target-size` y una importance matrix generada a partir de 1,15 millones de tokens de conversaciones producidas por el propio modelo original: 615 conversaciones de codigo (Python, JS/TS, SQL, Java, C/C++, Rust, Go, shell, C#, PHP y otros) y 390 generales con enfasis en razonamiento (150 de matematicas estilo GSM8K, 60 de ciencia ARC-Challenge, 160 instrucciones generales y 20 historias). Aproximadamente la mitad de las muestras usaron esfuerzo de razonamiento alto (515 alto, 286 bajo, 204 desactivado), de modo que las trazas de pensamiento estan bien representadas.

La asignacion de tipos de cuantizacion es mixta y se eligio por tensor: attention, attention lineal, hyper-connections y experto compartido fijados en Q8_0; tabla de embeddings n-gram (PLE) en IQ4_NL; compuertas y proyecciones up de expertos enrutados mayoritariamente en IQ3_S; proyecciones down mayoritariamente en IQ4_XS; embedding de tokens y cabeza de salida en Q8_0. El archivo incluye la cabecera MTP y se acompana de un proyector de vision f16 opcional (0,90 GB) y la importance matrix (0,40 GB).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables (alto por defecto, bajo para tareas simples).
- Generacion y completado de codigo en multiples lenguajes: Python, JavaScript/TypeScript, SQL, Java, C/C++, Rust, Go, shell, C#, PHP y otros.
- Razonamiento matematico, incluyendo problemas de competicion (MATH-500) y aritmetica de varios pasos (GSM8K).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el proyector de vision opcional.
- Capacidades conversacionales multi-turno.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o terminales mediante llama-server para autocompletar y generar funciones completas, aprovechando su rendimiento en HumanEval (83,5% pass@1 sin pensamiento) y su ventana de 32k tokens para contexto de repositorio.
- Razonamiento matematico asistido: con un 96,6% en MATH-500, resulta adecuado para tutoria o verificacion de problemas matematicos paso a paso, usando el modo de pensamiento con esfuerzo alto.
- Revision de codigo y deteccion de errores: su capacidad de razonamiento multi-paso y su contexto largo permiten analizar diffs o ficheros completos y explicar problemas de logica o seguridad.
- Procesamiento de documentacion tecnica con imagenes: gracias al proyector de vision, puede extraer y explicar diagramas, capturas de pantalla o tablas incluidas en manuales y tickets.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: con `--n-cpu-moe 16` ocupa 13,7 GiB, lo que permite ejecutar un modelo de 56 mil millones de parametros en una GPU de consumo manteniendo calidad cercana a bf16.
- Generacion de tests y datos sinteticos: puede producir casos de prueba y conversaciones de entrenamiento en dominios de codigo y matematicas, funcion que ya se uso para construir su propia importance matrix.
- Analisis de SQL y pipelines de datos: la cobertura de SQL en el dataset de calibracion y su capacidad de razonamiento lo hacen util para generar y depurar consultas complejas.

## Benchmarks y rendimiento

Resultados de la cuantizacion Q4-code frente al bf16 original (llama.cpp, decodificacion greedy, medias de 2 ejecuciones):

| Metrica | bf16 original | Q4-code (30 GB) |
|---|---|---|
| Divergencia KL en codigo reservado (con trazas de pensamiento) | 0 | 0,048 |
| Mismo token top que bf16 | 100% | 93,5% |
| Perplejidad en codigo reservado | 1,768 | +2,8% |
| HumanEval pass@1 | 0,863 | 0,835 |
| MBPP pass@1, 3-shot | 0,577 | 0,576 |
| GSM8K 5-shot, estricto / flexible | 0,868 / 0,850 | 0,860 / 0,851 |
| Tareas de codigo dificiles, esfuerzo alto: respondidas / terminadas en 12k tokens | 11/12 / 5/12 | 11/12 / 10/12 |

Comparativa con modelos de referencia segun puntuaciones reportadas por los proveedores (no es una comparacion directa; los arneses y prompts difieren):

| Benchmark | Este GGUF (Q4-code) | Claude 3 Opus | Claude 3.5 Sonnet (jun 2024) | Claude 3.5 Sonnet (oct 2024) | GPT-4o | Gemini 1.5 Pro (002) | Llama 3.1 405B |
|---|---|---|---|---|---|---|---|
| MATH | 96,6 (MATH-500) | 60,1 | 71,1 | 78,3 | 76,6 | 86,5 (4-shot CoT) | 73,8 |
| MMLU-Pro | 84,3 (subconjunto de 560 preguntas) | 67,9 | 75,1 | 78,0 | no disponible | 75,8 | 73,3 |
| HumanEval | 83,5 (sin pensamiento) | 84,9 | 92,0 | 93,7 | 90,2 | no disponible | 89,0 |

Notas: MATH-500 se evaluo 0-shot con respuesta final en `\boxed{}` y correccion con `math-verify` (483/500; 7 de los 17 fallos alcanzaron el limite de 8k tokens). MMLU-Pro uso 40 preguntas aleatorias por asignatura (14 asignaturas, semilla 0, 10 opciones, 0-shot; error estandar de ±1,5 puntos). HumanEval se midio en estilo completado sin pensamiento, lo que infravalora el modelo frente a las referencias evaluadas como chat. Los errores estandar son: HumanEval ±2,8 puntos, MBPP ±2,2, GSM8K ±1,0.

## Requisitos de hardware

- VRAM medida con llama.cpp `b3dceab`, contexto de 32k, flash attention y proyector de vision cargado: 5,3 GiB con `--n-cpu-moe 40` (todos los expertos en RAM), 12,3 GiB con 20, 13,7 GiB con 16 (recomendado para 16 GB) y 15,1 GiB con 12.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o cualquier GPU con 16 GB o mas de VRAM; A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, con 16 GB de VRAM usando `--n-cpu-moe 16`; con menos VRAM se puede aumentar el numero de capas cuyos expertos residen en RAM.
- Opciones de despliegue: llama.cpp (llama-server, con soporte `--jinja`), y por formato GGUF es compatible con el ecosistema llama.cpp; no se documenta soporte nativo en vLLM, TGI u Ollama en la informacion disponible.
- Comando de referencia: `llama-server -m Qwen4-35B-A3B-Q4-code.gguf --mmproj mmproj-Qwen4-35B-A3B-f16.gguf -ngl 99 --n-cpu-moe 16 -c 32768 -fa on --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica que menos expertos en CPU implica generacion mas rapida y mas VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-Q4-Coder (este) | 56,4 B totales (MoE) | 32k | 83,5 | Apache-2.0 | GGUF |
| Claude 3.5 Sonnet (oct 2024) | no disponible | no disponible | 93,7 | propietaria | API |
| GPT-4o | no disponible | no disponible | 90,2 | propietaria | API |
| Llama 3.1 405B | 405 B | no disponible | 89,0 | licencia comunitaria Llama | safetensors, GGUF |

La comparacion con modelos propietarios debe leerse como referencia aproximada, ya que los arneses y prompts difieren. Frente a Llama 3.1 405B, este modelo ofrece una huella de memoria mucho menor (30 GB en GGUF frente a cientos de GB) y una licencia permisiva Apache-2.0.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: divergencia KL de 0,048, 93,5% de coincidencia en el token top y perplejidad +2,8% respecto a bf16; en tareas dificiles de codigo con esfuerzo alto, termino dentro de 12k tokens en 10/12 casos frente a 5/12 del bf16, una diferencia que la model card atribuye en parte al ruido de muestreo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de razonamiento largo o con contexto insuficiente.
- Sesgos conocidos: no documentados en la informacion disponible; los puntos debiles observados en MMLU-Pro son historia (25/40), derecho (29/40) e ingenieria y salud (30/40).
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingue.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- El rendimiento depende fuertemente de la configuracion de llama.cpp: el numero de expertos en CPU afecta a la latencia, y con menos de 16 GB de VRAM la generacion se ralentiza.
- El modo de pensamiento puede consumir muchos tokens; en tareas simples conviene usar `reasoning_effort: "low"` para evitar latencias innecesarias.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gamb3/Qwen4-35B-Q4-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Claude 3 model card addendum (referencia de benchmarks): https://assets.anthropic.com/m/61e7d27f8c8f5919/original/Claude-3-Model-Card.pdf
