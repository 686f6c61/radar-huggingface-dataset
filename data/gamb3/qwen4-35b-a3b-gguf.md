# Gamb3/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Qwen (Alibaba). La versión aquí descrita es una cuantización GGUF publicada por Gamb3, pensada para su uso con llama.cpp y optimizada específicamente para preservar la calidad en tareas de código y razonamiento. El modelo base emplea una arquitectura MoE (mezcla de expertos) con 56.376.690.560 parámetros totales, de los cuales aproximadamente 3 mil millones están activos por token (según la nomenclatura A3B), lo que permite un equilibrio entre capacidad y eficiencia computacional.

Esta cuantización resulta relevante porque ofrece dos variantes (Q4-code de ~30 GB e IQ2-code de ~20 GB) que permiten ejecutar un modelo de gran tamaño en hardware de consumo, manteniendo una fidelidad cercana al original bf16 en el caso de Q4-code. Incluye además el proyector de visión (mmproj) y la cabeza MTP (multi-token prediction) del modelo original, lo que la convierte en una opción práctica para desarrolladores que quieran desplegar localmente un modelo con capacidades de razonamiento, código y visión sin depender de infraestructura en la nube.

La licencia Apache 2.0 facilita su adopción tanto en entornos de investigación como comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal, hyper-connections y MTP (multi-token prediction) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B (según nomenclatura A3B; no confirmado explícitamente en la información) |
| Longitud de contexto | 32k tokens (configuración medida en llama.cpp con `-c 32768`) |
| Tipos de cuantizacion | Q4-code (4.25 bpw), IQ2-code (2.83 bpw); tipos mixtos por tensor: Q8_0, IQ4_NL, IQ3_S, IQ4_XS, Q6_K, Q2_0, IQ2_XS, IQ2_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de visión mmproj en f16 e imatrix separada |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención lineal, hyper-connections y una cabeza MTP (multi-token prediction) que acelera la decodificación. La cuantización GGUF preserva estos componentes: los tensores de atención, atención lineal, hyper-connections y expertos compartidos se fijan a Q8_0 en Q4-code (Q6_K en IQ2-code), mientras que los expertos enrutados se cuantizan de forma mixta (IQ3_S/IQ4_XS en Q4-code; IQ2_XS/IQ2_S/IQ3_S en IQ2-code). La tabla de embeddings n-gram (PLE) se cuantiza a IQ4_NL en Q4-code y Q2_0 en IQ2-code; el embedding de tokens y la cabeza de salida se mantienen en Q8_0 en ambas variantes.

El proceso de cuantización utilizó una importance matrix (imatrix) generada a partir de 1,15 millones de tokens de conversaciones producidas por el propio modelo original: 615 conversaciones de código (Python, JS/TS, SQL, Java, C/C++, Rust, Go, shell, C#, PHP y otros) y 390 generales con peso hacia el razonamiento (150 problemas matemáticos estilo GSM8K, 60 preguntas de ciencia ARC-Challenge, 160 instrucciones generales, 20 historias). Aproximadamente la mitad usó esfuerzo de razonamiento alto (515 alto / 286 bajo / 204 desactivado), de modo que las trazas de pensamiento están bien representadas en la matriz. La selección de tipos por tensor se realizó con `llama-quantize --target-size`, optimizando el error contra la imatrix. Los pesos base son los oficiales de Qwen, incluyendo la actualización MTP del 2026-12-07, sin modificaciones.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) y control de esfuerzo de razonamiento (`reasoning_effort`: high, low, off).
- Generación y compleción de código en múltiples lenguajes (Python, JavaScript/TypeScript, SQL, Java, C/C++, Rust, Go, shell, C#, PHP, entre otros).
- Razonamiento matemático (resultados en MATH-500 y GSM8K) y resolución de problemas científicos (ARC-Challenge).
- Capacidades de visión: pipeline image-text-to-text, con proyector mmproj incluido, lo que permite entrada de imágenes junto con texto.
- Decodificación multi-token (MTP) para acelerar la generación.
- Soporte de conversación multi-turno en formato chat (con plantilla jinja en llama.cpp).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no confirmado explícitamente; el razonamiento multi-paso y el modo de pensamiento son compatibles con flujos agénticos, pero no se documenta integración específica.

## Casos de uso

- Asistencia de código en local: con Q4-code (30 GB) se obtiene una calidad cercana a bf16 en HumanEval (0.835 frente a 0.863) y MBPP (0.576 frente a 0.577), lo que permite usarlo como asistente de programación en un equipo con 16 GB de VRAM usando `--n-cpu-moe 16`. Es adecuado para autocompletado, generación de funciones y revisión de código sin enviar datos a la nube.

- Razonamiento matemático y resolución de problemas: los resultados en MATH-500 (96,6 con Q4-code) y GSM8K (0.860 estricto) lo hacen útil para tutoría automática, verificación de soluciones y generación de problemas con solución paso a paso, controlando el esfuerzo de razonamiento según la dificultad.

- Análisis de imágenes con texto (visión): al incluir el proyector mmproj, puede procesar capturas de pantalla, diagramas o documentos escaneados y responder preguntas sobre ellos, integrándose en herramientas de accesibilidad o extracción de información.

- Despliegue en estaciones de trabajo con GPU de consumo: la variante IQ2-code (20 GB) permite ejecutarse en 16 GB de VRAM con `--n-cpu-moe 8` (13,3 GiB) y esfuerzo de razonamiento bajo, adecuada para prototipado rápido y entornos con memoria limitada.

- Generación de código en pipelines de CI/CD: con llama-server y la API compatible con endpoints, se puede integrar en flujos automatizados para generar tests, revisar diffs o documentar cambios, aprovechando la ventana de 32k tokens para contexto de repositorio.

- Investigación en eficiencia de cuantización: la disponibilidad de imatrix, métricas de divergencia KL y comparativas bf16 frente a Q4/IQ2 lo convierten en un caso de estudio para evaluar el impacto de la cuantización en modelos MoE multimodales.

- Chat conversacional con contexto largo: la ventana de 32k tokens y el formato chat con plantilla jinja permiten gestionar conversaciones multi-turno extensas, útil para atención al cliente técnica o soporte interno.

## Benchmarks y rendimiento

| Benchmark | bf16 original | Q4-code (30 GB) | IQ2-code (20 GB) |
|---|---|---|---|
| Divergencia KL en código (con trazas de pensamiento) | 0 | 0.048 | 0.137 |
| Mismo token top que bf16 | 100% | 93.5% | 89.2% |
| Perplejidad en código | 1.768 | +2.8% | +9.7% |
| HumanEval pass@1 | 0.863 | 0.835 | 0.729 |
| MBPP pass@1, 3-shot | 0.577 | 0.576 | 0.567 |
| GSM8K 5-shot, estricto / flexible | 0.868 / 0.850 | 0.860 / 0.851 | 0.822 / 0.802 |
| Tareas difíciles de código, esfuerzo alto: respuesta alcanzada / finalizadas en 12k tokens | 11/12 / 5/12 | 11/12 / 10/12 | 7/12 / 4/12 |
| Mismas tareas, esfuerzo bajo | — | — | 12/12 / 11/12 (mediana 2.3k tokens) |

Comparativa con modelos conocidos (Q4-code, esfuerzo bajo, frente a puntuaciones reportadas por los proveedores):

| Benchmark | Este GGUF (Q4-code) | Claude 3 Opus | Claude 3.5 Sonnet (jun 2024) | Claude 3.5 Sonnet (oct 2024) | GPT-4o | Gemini 1.5 Pro (002) | Llama 3.1 405B |
|---|---|---|---|---|---|---|---|
| MATH | 96.6 (MATH-500) | 60.1 | 71.1 | 78.3 | 76.6 | 86.5 (4-shot CoT) | 73.8 |
| MMLU-Pro | 84.3 (subconjunto de 560 preguntas) | 67.9 | 75.1 | 78.0 | — | 75.8 | 73.3 |
| HumanEval | 83.5 (sin pensamiento) | 84.9 | 92.0 | 93.7 | 90.2 | — | 89.0 |

Notas: decodificación greedy, llama.cpp `b3dceab`; promedios de 2 ejecuciones (bf16 GSM8K: 1 ejecución). Errores estándar: HumanEval ±2.8 puntos, MBPP ±2.2, GSM8K ±1.0. MMLU-Pro con error estándar de ±1.5 puntos; asignaturas más débiles: historia 25/40, derecho 29/40, ingeniería y salud 30/40. HumanEval de este GGUF es estilo compleción sin pensamiento, mientras que los modelos de referencia se evaluaron como chat, lo que subestima a este modelo en la comparación.

## Requisitos de hardware

- VRAM estimada (32k contexto, flash attention, proyector de visión cargado):
  - Q4-code: 5,3 GiB con todos los expertos en RAM (`--n-cpu-moe 40`); 12,3 GiB con `--n-cpu-moe 20`; 13,7 GiB con `--n-cpu-moe 16` (recomendado para 16 GB); 15,1 GiB con `--n-cpu-moe 12`.
  - IQ2-code: 4,9 GiB con `--n-cpu-moe 40`; 11,2 GiB con `--n-cpu-moe 16`; 13,3 GiB con `--n-cpu-moe 8` (recomendado para 16 GB); 15,2 GiB con todo en GPU (ajustado junto a un escritorio).
- GPU recomendadas: no se especifican modelos concretos en la información; los datos de VRAM permiten inferir que una GPU de 16 GB (por ejemplo, RTX 4080/4090 o A4000) es suficiente para ambas variantes con la configuración recomendada.
- Cabe en GPU de consumo: sí, con 16 GB de VRAM usando `--n-cpu-moe` para mantener parte de los expertos en RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-quantize`); compatible con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI en la información.
- Latencia y throughput: no disponibles de forma numérica; se indica que menos expertos en CPU implica generación más rápida pero más VRAM. El modo de esfuerzo bajo reduce el tiempo al limitar las trazas de pensamiento (mediana de 2,3k tokens en IQ2-code para tareas difíciles).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este GGUF) | 56,4B totales, ~3B activos | 32k | Apache 2.0 | GGUF | Multimodal (visión), MTP, cuantización optimizada para código |
| Llama 3.1 405B | 405B | no disponible | Llama 3.1 Community License | safetensors, GGUF | Mucho mayor tamaño; HumanEval 89.0, MATH 73.8 reportados |
| Claude 3.5 Sonnet (oct 2024) | no disponible | no disponible | Propietaria | API | HumanEval 93.7, MATH 78.3 reportados |
| GPT-4o | no disponible | no disponible | Propietaria | API | HumanEval 90.2, MATH 76.6 reportados |

La comparación con modelos propietarios debe tomarse como referencia aproximada, ya que los arneses y prompts difieren. Frente a Llama 3.1 405B, este modelo ofrece un tamaño mucho menor con resultados superiores en MATH y MMLU-Pro según los datos reportados, aunque HumanEval es inferior (83.5 frente a 89.0) y la comparación no es directa por diferencias de evaluación.

## Limitaciones y advertencias

- La variante IQ2-code presenta degradación real en código y matemáticas: HumanEval cae 11 puntos (0.729 frente a 0.863) y GSM8K baja a 0.822/0.802; requiere esfuerzo de razonamiento bajo para funcionar bien en tareas difíciles.
- Q4-code está dentro del ruido estadístico respecto a bf16 en la mayoría de benchmarks, pero la divergencia KL (0.048) y la coincidencia de token top (93.5%) indican pequeñas diferencias que pueden acumularse en generaciones largas.
- Riesgo de alucinación: no se documenta mitigación específica; como todo modelo generativo, puede producir contenido incorrecto, especialmente en dominios con asignaturas débiles (historia, derecho).
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe adecuado sin evaluación adicional.
- Soporte de tool calling y agentes no confirmado en la información; verificar antes de usarlo en pipelines agénticos.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B; conviene revisar la licencia del modelo original por si añade restricciones.
- El despliegue con expertos en CPU (`--n-cpu-moe`) reduce la velocidad de generación; el rendimiento depende del ancho de banda de memoria del sistema.
- La información de benchmarks proviene del autor de la cuantización y no de una evaluación independiente; los resultados con otros arneses pueden variar.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/Gamb3/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Claude 3 model card addendum (referencia de benchmarks): https://assets.anthropic.com/m/61e7d27f8c8f5919/original/Claude-3-Model-Card.pdf
