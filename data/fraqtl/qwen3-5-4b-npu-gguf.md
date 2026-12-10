# fraQtl/Qwen3.5-4B-NPU-GGUF

## Resumen

Qwen3.5-4B-NPU-GGUF es una cuantización Q4_0 del modelo Qwen3.5-4B de Alibaba Qwen, publicada por el usuario fraQtl y optimizada específicamente para ejecutarse en la NPU Hexagon de los SoC Snapdragon de Qualcomm. El modelo base cuenta con 4.205.751.296 parámetros y el autor distribuye los pesos en formato GGUF para su uso con llama.cpp, con todas las operaciones ejecutándose en la NPU del dispositivo.

La relevancia de esta ficha no reside en el modelo base, sino en el trabajo de cuantización: el autor ha ajustado los pesos Q4_0 para minimizar la divergencia KL respecto al modelo original en bf16, reduciendo un 37,8 % la divergencia en tareas de instrucciones y tool calling y un 28,4 % en conocimiento y razonamiento respecto a la cuantización Q4_0 de unsloth, con un tamaño ligeramente inferior (41.024 bytes menos). Además, publica evaluaciones con BFCL v4 live, MMLU-Pro, GSM8K, IFEval y EvalPlus comparando su fichero con el de unsloth y con el original.

El repositorio incluye tres variantes: la v1 (Qwen3.5-4B-fraQtl-Q4_0.gguf), una versión con corrección de escala (Qwen3.5-4B-fraQtl-Q4_0-decline.gguf) y la v2 (b1f0dd85), que mejora el equilibrio entre llamadas correctas a herramientas y respuestas de rechazo correctas. El tamaño del repositorio es de 10,3 GB, la licencia es Apache 2.0 y el modelo está pensado para despliegue en dispositivos móviles con NPU Hexagon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; arquitectura exacta no disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF); el autor compara con IQ4_NL y AutoRound Q4_0 de terceros |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tamaño del fichero Q4_0: 2.583.180.384 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer de 4.205.751.296 parámetros desarrollado por Qwen (Alibaba). La información disponible no detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención, si emplea atención lineal o híbrida) ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se especifica la longitud de contexto nativa.

El trabajo de fraQtl consiste en una cuantización Q4_0 con corrección de escala, sin reentrenamiento ni ajuste fino supervisado. El autor reporta que la v1 reduce la divergencia KL respecto al bf16 original un 37,8 % en texto de tareas (instrucciones y tool calling) y un 28,4 % en texto general (conocimiento y razonamiento) frente a la Q4_0 de unsloth, medida sobre 144 ventanas congeladas con bootstrap pareado e intervalos de confianza al 95 %. La v2 mantiene el mismo tamaño de fichero (2.583.180.384 bytes) y logra una reducción de KL del 38,1 % en tareas y del 27,2 % en general respecto a unsloth Q4_0. La innovación técnica destacable es la optimización de los pesos cuantizados para preservar el comportamiento del modelo original, especialmente en la decisión de invocar o no una herramienta, y la ejecución íntegra en la NPU Hexagon de Snapdragon sin operaciones en CPU.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, heredadas del modelo base Qwen3.5-4B.
- Tool calling y function calling: el autor evalúa el modelo con el benchmark oficial BFCL v4 live (2.251 prompts), con resultados de 1.729 en la v2 y 1.753 en el fichero decline.
- Decisión de no invocar herramientas (irrelevance): la v2 acierta 654 respuestas de rechazo y el fichero decline 687, frente a 606 de unsloth Q4_0 y 691 del original bf16.
- Razonamiento matemático: GSM8K con 93,10 en la cuantización fraQtl, prácticamente idéntico al original (92,95).
- Generación de código: HumanEval+ con 75,61 y MBPP+ con 62,91.
- Seguimiento de instrucciones: IFEval prompt strict con 80,96.
- Conocimiento general: MMLU-Pro con 45,55.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: las evaluaciones se realizaron con thinking desactivado; no se detalla el comportamiento con thinking activo.

## Casos de uso

- Asistentes conversacionales en dispositivos móviles: el modelo está cuantizado a Q4_0 y optimizado para la NPU Hexagon de Snapdragon, lo que permite ejecutar un modelo de 4B parámetros en un teléfono de gama alta sin conexión a la nube, con todas las operaciones en la NPU.
- Agentes de tool calling en el borde: con 1.729 puntos en BFCL v4 live y una tasa de rechazo correcto de 654 sobre 884 prompts de irrelevancia, es adecuado para asistentes que deben decidir cuándo llamar a una API y cuándo responder directamente, por ejemplo en automatización de tareas del sistema operativo móvil.
- Automatización de atención al cliente con contexto multi-turno: el modelo base soporta conversación y el fichero cuantizado preserva el comportamiento del original en instrucciones (IFEval 80,96), lo que permite desplegarlo en centros de contacto con requisitos de privacidad que impiden enviar datos a servidores externos.
- Generación de código asistida en entornos con recursos limitados: HumanEval+ de 75,61 y MBPP+ de 62,91 permiten usar el modelo como autocompletado o generador de funciones en portátiles y dispositivos con NPU, integrándolo en editores o pipelines de CI/CD locales.
- Razonamiento matemático educativo: GSM8K de 93,10 lo hace apto para tutores de matemáticas de primaria y secundaria que resuelven problemas paso a paso en el dispositivo, sin latencia de red.
- Evaluación de cuantizaciones en investigación: el repositorio publica metodología reproducible de KL, BFCL v4 y MMLU-Pro con intervalos de confianza y pruebas pareadas, útil para investigadores que comparan técnicas de cuantización en modelos de 4B parámetros.
- Procesamiento de documentos y extracción de datos estructurados: la combinación de tool calling y seguimiento de instrucciones permite definir esquemas JSON y extraer campos de textos largos en aplicaciones de oficina sin conexión.

## Benchmarks y rendimiento

Resultados publicados por el autor. Greedy, thinking desactivado, misma ejecución para todos los ficheros. Los valores de MMLU-Pro, GSM8K, IFEval y EvalPlus se midieron sobre el fichero decline (v1 con corrección de escala); la v2 da respuestas idénticas salvo IFEval ±1.

| Benchmark | fraQtl Q4_0 | unsloth Q4_0 | Original bf16 | Diferencia fraQtl − unsloth (IC 95 %, p) |
|---|---|---|---|---|
| BFCL v4 live, total (2.251) | 1.729 (v2) / 1.753 (decline) | 1.681 | 1.751 | +48 en v2 |
| BFCL v4 live, tool calls (1.351) | 1.063 (v2) / 1.054 (decline) | 1.063 | 1.048 | 0 en v2 |
| BFCL v4 live, no llamar (884) | 654 (v2) / 687 (decline) | 606 | 691 | +48 en v2 |
| MMLU-Pro (12.032) | 45,55 | 45,23 | 46,82 | +0,32 [−0,25, +0,90], p 0,28 |
| GSM8K (1.319) | 93,10 | 92,95 | 92,95 | +0,15 [−1,09, +1,39], p 0,91 |
| IFEval prompt strict (541) | 80,96 | 80,59 | 83,18 | +0,37 [−2,34, +3,08], p 0,89 |
| HumanEval+ (164) | 75,61 | 73,78 | 78,66 | +1,83 [−3,90, +7,55], p 0,68 |
| MBPP+ (399) | 62,91 | 60,65 | 61,90 | +2,26 [−1,38, +5,89], p 0,28 |

Divergencia KL respecto al bf16 original (menor es mejor), 144 ventanas congeladas:

| Fichero | Bytes | KL tareas | KL general |
|---|---|---|---|
| unsloth Q4_0 | 2.583.221.408 | 0,04641 | 0,02874 |
| AutoRound 0.16.1 Q4_0 | 2.611.782.976 | 0,03634 | 0,02130 |
| fraQtl Q4_0 v1 | 2.583.180.384 | 0,02888 | 0,02058 |
| fraQtl Q4_0 v2 | 2.583.180.384 | 0,02874 | 0,02092 |

En MMLU-Pro, la cuantización fraQtl cambia 2.092 respuestas del original frente a 2.616 de unsloth Q4_0 (p 6e-27). En BFCL v4 live, la v2 rompe 89 respuestas correctas del original frente a 148 de unsloth.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_0 ocupa 2.583.180.384 bytes (unos 2,58 GB); se necesita al menos esa cantidad de memoria más overhead de contexto y runtime.
- NPU objetivo: Qualcomm Hexagon en Snapdragon 8 Elite Gen 5; el autor reporta la misma velocidad que la Q4_0 de unsloth con todas las operaciones en la NPU.
- GPU de sobremesa y servidor: al ser un GGUF de 2,58 GB, cabe en cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.); también en Apple Silicon y en CPU con llama.cpp.
- Despliegue: llama.cpp (formato nativo GGUF) y, presumiblemente, Ollama y otros frontends compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. No se menciona soporte de vLLM ni TGI para este fichero.
- Latencia y throughput: no disponibles de forma numérica; el autor solo indica "misma velocidad" que la Q4_0 de unsloth en la NPU Snapdragon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fraQtl Qwen3.5-4B-NPU-GGUF (este) | 4,21 B | no disponible | Apache 2.0 | GGUF Q4_0 | Optimizado para NPU Hexagon; mejor KL que unsloth Q4_0 |
| unsloth Qwen3.5-4B-GGUF | 4,21 B | no disponible | Apache 2.0 | GGUF Q4_0 / IQ4_NL | Referencia de cuantización estándar; peor KL y peor BFCL que fraQtl |
| AutoRound Qwen3.5-4B Q4_0 (Intel) | 4,21 B | no disponible | Apache 2.0 | GGUF Q4_0 | 2.611.782.976 bytes; KL tareas 0,03634, peor que fraQtl v1 (0,02888) |
| Qwen3.5-4B original (bf16) | 4,21 B | no disponible | Apache 2.0 | safetensors | Referencia de calidad; BFCL 1.751, MMLU-Pro 46,82 |

## Limitaciones y advertencias

- El modelo base Qwen3.5-4B tiene un tamaño moderado (4,21 B parámetros); su MMLU-Pro de 46,82 en bf16 y 45,55 en esta cuantización lo sitúa por debajo de modelos de mayor escala en conocimiento general.
- La cuantización Q4_0 introduce pérdida de precisión: en MMLU-Pro la cuantización fraQtl cambia 2.092 respuestas del original y en BFCL rompe 89 respuestas correctas del original (frente a 148 de unsloth).
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe de esta cuantización.
- Longitud de contexto: no disponible; conviene verificarla en el modelo base antes de desplegar casos de uso con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-4B por si imponen condiciones adicionales.
- El ajuste está orientado a la NPU Hexagon de Snapdragon; el rendimiento en otras plataformas (GPU, CPU) no está documentado y podría no aprovechar las optimizaciones.
- Las evaluaciones se hicieron con thinking desactivado; el comportamiento con thinking activo no está reportado.
- El repositorio tiene 0 likes y 1.575 descargas en la fecha de consulta; es un trabajo de un autor individual, no una cuantización oficial de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fraQtl/Qwen3.5-4B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantización de referencia unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Imagen del repositorio: https://huggingface.co/fraQtl/Qwen3.5-4B-NPU-GGUF/resolve/main/Qwen3.5-4B-NPU-GGUF.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BFCL (Berkeley Function Calling Leaderboard): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
