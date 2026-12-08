# ciruai/M5-Ultra-256-CVQ-Inkling-2-Small

## Resumen

M5-Ultra-256-CVQ-Inkling-2-Small es una cuantización del modelo Thinking Machines Inkling-2-Small-MXFP8, publicada por el usuario ciruai bajo el formato propietario CVQ-v2.3 (Ciru Vector Quantization, variante Slab-128 H512 Trellis). El modelo base es un Mixture-of-Experts de 594B parámetros totales y 17B activos, con 48 capas y 384 expertos enrutados por capa, distribuidos en 40 capas de atención local y 8 de atención global. Esta versión comprime los pesos del MoE a 2,80 bits por peso efectivos, reduciendo el peso en disco de los 393,5 GB del original W8+BF16 a 207,46 GiB.

La relevancia de esta ficha es acotada y muy específica: el resultado solo es ejecutable en Apple Silicon de gama M5/M6 mediante el motor propietario Ciru RCS sobre Metal 4.1. No carga en Transformers, MLX ni llama.cpp. Su objetivo declarado es permitir ejecutar un MoE de 594B con contexto completo de 256K en un único Mac M5 Ultra de 256 GiB de memoria unificada, algo imposible con el checkpoint original, que exigía 512 GiB.

La cuantización preserva la calidad con una divergencia KL media de 0,02242 sobre 65.472 tokens de evaluación en cuatro dominios (código, matemáticas, chat/tool y prosa), con un 95,94% de coincidencia Top-1 y un incremento de perplejidad del 0,90% respecto a la referencia MXFP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (48 capas, 384 expertos enrutados por capa, 40 capas de atención local + 8 global) |
| Parametros totales | 594B (modelo base); 6.654.606.336 tensores almacenados en safetensors del repo |
| Parametros activos | 17B |
| Longitud de contexto | 256K (hasta 512K en Macs de 512 GiB) |
| Tipos de cuantizacion | CVQ-v2.3 (`inkling2_cvq_v23_h512_slab128`), trellis V=2 L=15, LUT int8 de 256B, pre-rotación Hadamard H512, Slab-128 con tasas mixtas R ∈ {4,5,6,7,8}, W8 sin pérdida en capas no-MoE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors propietario CVQ (48 shards MoE + 48 shards no-MoE + root.safetensors + mtp.safetensors); no compatible con Transformers, MLX ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Small es un transformer Mixture-of-Experts con 48 capas, 384 expertos enrutados por capa y 17B parámetros activos sobre 594B totales. La arquitectura combina 40 capas de atención local con 8 capas de atención global, lo que permite gestionar contextos largos con un coste de atención reducido en la mayoría de capas. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las fases de alineación (RLHF/DPO) del modelo original en la información proporcionada.

La innovación técnica de esta ficha es el formato CVQ-v2.3, que aplica cuantización vectorial por trellis sobre los pesos del MoE con tasas mixtas por slab (R de 4 a 8 bits) y pre-rotación Hadamard H512 para reducir la varianza. Las capas no-MoE se mantienen en W8 sin pérdida. El paquete incluye DSpark depth-7, un mecanismo de decodificación especulativa empaquetado en `mtp.safetensors`, con una tasa de aceptación de borradores del 79-89%. La inferencia usa FlashDecoding-NAX con KV en INT8 para la atención global.

## Capacidades

- Generación de texto conversacional y continuaciones de prosa.
- Razonamiento matemático (evaluado con KL de 0,01400 y 98,06% Top-1 frente a la referencia).
- Generación de código (KL de 0,01018 y 97,54% Top-1).
- Soporte de chat y tool calling (dominio Chat/Tool evaluado con 95,59% Top-1).
- Contexto largo de hasta 256K tokens (512K en configuraciones de 512 GiB).
- Decodificación especulativa integrada DSpark depth-7 con aceptación del 79-89%.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento explícito.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de código en local para un único desarrollador: el modelo mantiene un 97,54% de Top-1 en el dominio de código con 256K de contexto, suficiente para cargar un repositorio mediano completo y razonar sobre él sin salir del Mac.
- Análisis de documentos largos y contractos: con 256K tokens de ventana y atención local/global, se puede procesar un expediente completo y hacer preguntas multi-turno sobre él en una sola sesión.
- Automatización de tareas de agente con tool calling: el dominio Chat/Tool conserva un 95,59% de Top-1, lo que permite integrar el modelo en flujos de llamadas a funciones y razonamiento multi-paso ejecutados en local.
- Razonamiento matemático asistido: útil para validación de cálculos, generación de demostraciones y resolución de problemas paso a paso, con un 98,06% de Top-1 en el dominio de matemáticas.
- Procesamiento por lotes de textos largos (resúmenes, extracción de entidades) en un solo nodo Apple Silicon: el prefill de 2.511 tok/s a 4K permite digerir documentos extensos con una latencia de primer token de 1,63 s.
- Prototipado de investigación en cuantización: sirve como referencia práctica para estudiar el impacto de la cuantización vectorial trellis a 2,8 bpw sobre un MoE grande, con métricas KL publicadas por dominio.
- Despliegue de un asistente conversacional privado sin conexión: al ejecutarse íntegramente en un Mac M5 Ultra, no requiere enviar datos a la nube.

## Benchmarks y rendimiento

Evaluación KL sobre 65.472 tokens retenidos (64 × 1.024), cuatro dominios, cabeza de referencia BF16:

| Dominio | Tokens | KL medio | KL mediana | Top-1 | Top-10 | PPL ref | PPL CVQ | Δ PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Código | 16.368 | 0,01018 | 0,00066 | 97,54% | 100,00% | 2,8907 | 2,8718 | -0,65% |
| Matemáticas | 16.368 | 0,01400 | 0,00018 | 98,06% | 99,99% | 1,8829 | 1,8919 | +0,48% |
| Chat / Tool | 16.368 | 0,01556 | 0,00442 | 95,59% | 100,00% | 3,4439 | 3,4441 | +0,005% |
| Prosa | 16.368 | 0,04992 | 0,01102 | 92,57% | 100,00% | 3,5333 | 3,6688 | +3,84% |
| Global | 65.472 | 0,02242 | 0,00207 | 95,94% | 99,998% | 2,8528 | 2,8785 | +0,90% |

Rendimiento en Apple M5 Ultra (256 GiB, Metal 4.1):

| Métrica | Valor |
|---|---|
| Decodificación autorregresiva simple | 53,2-53,4 tok/s |
| Decodificación híbrida DSpark depth-7 + ContextCopy | 98,4-100,9 tok/s (código/matemáticas) |
| Aceptación de borradores DSpark | 79-89% |
| Prefill 4K | 2.511 tok/s (TTFT 1,63 s) |
| Memoria cableada (256K, 8 slots) | 218,54 GiB simple / 223,08 GiB con DSpark |
| Tiempo de carga | ~30 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; solo se reportan métricas de divergencia KL frente al modelo base.

## Requisitos de hardware

- Memoria unificada mínima: 256 GiB en un Apple M5 Ultra de serie (macOS 27.2 o superior). La configuración con contexto de 512K requiere un Mac de 512 GiB.
- VRAM estimada: no aplica en el sentido tradicional; se usan 218,54 GiB cableados en modo simple y 223,08 GiB con DSpark activado.
- GPU recomendadas: Apple M5 Ultra (256 GiB) o M6; no hay soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no. El modelo no cabe en ninguna GPU consumer ni en configuraciones multi-GPU convencionales con este formato.
- Opciones de despliegue: exclusivamente Ciru RCS 0.2.0-beta.27 o superior sobre Metal 4.1. No es compatible con vLLM, llama.cpp, Ollama, TGI, MLX ni Transformers.
- Latencia y throughput: 53,2-53,4 tok/s en autorregresivo simple; 98,4-100,9 tok/s con DSpark; 2.511 tok/s de prefill a 4K; TTFT de 1,63 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5-Ultra-256-CVQ-Inkling-2-Small (esta ficha) | 594B totales / 17B activos | 256K (512K en 512 GiB) | CVQ-v2.3, solo Ciru RCS en Apple M5/M6 | Apache 2.0 | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Small-MXFP8 (base) | 594B totales / 17B activos | 256K | MXFP8 + BF16, requiere 512 GiB | Apache 2.0 | Hugging Face |
| M5-Ultra-256-CVQ-Inkling-2-Mini | no disponible | no disponible | CVQ, Ciru RCS | Apache 2.0 | Hugging Face (repo hermano) |
| M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash | no disponible | no disponible | CVQ, Ciru RCS | Apache 2.0 | Hugging Face (repo hermano) |

No se dispone de datos de rendimiento comparativo (benchmarks estándar) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El formato CVQ-v2.3 es propietario y solo se ejecuta en Ciru RCS sobre Apple M5/M6; no carga en Transformers, MLX, llama.cpp, vLLM ni Ollama, lo que limita drásticamente su portabilidad.
- Requiere hardware muy específico: un Mac M5 Ultra de 256 GiB como mínimo. No hay alternativa en GPU NVIDIA o AMD.
- La cuantización introduce degradación medible: KL media de 0,02242 y +0,90% de perplejidad global, con un sesgo mayor en prosa (+3,84% PPL, 92,57% Top-1), el dominio más afectado.
- No se han publicado evaluaciones estándar (MMLU, HumanEval, GSM8K) ni datos de sesgos, alucinación o seguridad del modelo base en la información disponible.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento multilingüe.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas declaradas.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del motor Ciru RCS y de hardware Apple Silicon condiciona la viabilidad en producción.
- El tamaño del repo (222,8 GB) y la memoria cableada (más de 218 GiB) impiden su uso en entornos con menos de 256 GiB de memoria unificada.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Small
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Página de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guía y descargas de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Repo hermano M5 Ultra 512 - CVQ-v2.3 - Amazon Ergo 1.1T: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- Repo hermano M5 Ultra 256 - CVQ-v2 - DeepSeek-V4.1-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash
- Repo hermano M5 Ultra 256 - CVQ - GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Repo hermano M5 Ultra 256 - CVQ - Inkling 2 Mini: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
