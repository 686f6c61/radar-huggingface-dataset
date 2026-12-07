# hommy25/loop-transformer-qwen3-0.6B-repro

## Resumen

LoopRes Qwen3-0.6B es una reproducción no oficial del método LoopRes aplicado sobre el modelo base Qwen3-0.6B-Base. Lo desarrolla el usuario hommy25 a partir del artículo LoopRes (arXiv:2611.31094) y del código oficial del NUS-HPC-AI-Lab. El modelo resuelve el problema de mejorar el razonamiento matemático y la generación de código en un backbone de tamaño muy reducido mediante el reciclado de capas (looping), una técnica que reutiliza bloques del transformer varias veces en lugar de añadir parámetros nuevos.

La relevancia de esta ficha es doble. Por un lado, demuestra que el reciclado de capas aporta ganancias medibles en un modelo de 0,6B de parámetros, un tamaño que el artículo original no cubre (su backbone más pequeño es de 1,7B). Por otro, documenta con rigor un protocolo de evaluación y una corrección de errores previos, lo que lo convierte en un caso útil para quienes reproducen resultados científicos.

El checkpoint tiene 596.267.008 parámetros, 28 capas, hidden de 1024 y 16 cabezas de atención con 8 KV. Se entrenó durante 12.000 pasos sobre 572.442 preguntas de matemáticas y código, con un presupuesto de contexto de 16.384 tokens empaquetados. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopResForCausalLM (transformer con reciclado de capas), 28 capas, hidden 1024, 16 cabezas / 8 KV |
| Parametros totales | 596.267.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento; ventana de evaluación de 32.768 tokens nuevos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base y aplica la receta LoopRes: un transformer de 28 capas dividido en prelude, core y coda (7/14/7), donde las capas del core se reciclan. La configuración concreta es `steps=3`, `loop_layers=[7, 21]`, `attn_res_blocks=2` y `previous_step=1`. Esto significa que el bloque central se ejecuta tres veces, reutilizando los pesos en cada pasada y añadiendo conexiones residuales entre pasos. El resultado es un modelo con el mismo número de parámetros que el base pero con una profundidad efectiva mayor.

El entrenamiento usó 12.000 pasos con muestras empaquetadas de 16.384 tokens, batch global de 16, learning rate de 3e-5 con warmup del 3 % y decaimiento coseno hasta un mínimo del 0,1 %, optimizador AdamW (0.9, 0.95), weight decay de 0,01, clipping de 1,0 y semilla 42. Se ejecutó sobre 8 GPUs con pesos maestros en fp32 y cómputo en bf16. Los datos provienen del dataset `oahzxl/LoopRes-Qwen3-SFT`, con 572.442 preguntas de matemáticas y código; para este checkpoint se usó el subconjunto respondido por Qwen3-235B-A22B, mientras que el artículo original usó el de Qwen3-8B para su run de 1,7B. No se documenta RLHF ni DPO; el ajuste es supervisado (SFT) sobre respuestas filtradas por un juez.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat y modo thinking activable.
- Razonamiento matemático: resolución de problemas de competición (AIME, AMC, OlympiadBench, MATH-500) con cadenas de razonamiento largas.
- Generación de código: resolución de problemas de programación evaluados con HumanEval+ y MBPP+.
- Modo thinking: el tokenizador admite `enable_thinking=True` para forzar razonamiento explícito antes de la respuesta.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo thinking permite cadenas largas, pero no hay integración de agentes descrita.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: reciclado de capas que incrementa la profundidad efectiva sin añadir parámetros.

## Casos de uso

- Evaluación de técnicas de reciclado de capas: el checkpoint sirve como referencia reproducible para comparar LoopRes frente a SFT plano en un backbone de 0,6B, con protocolo y métricas documentados.
- Investigación en eficiencia de parámetros: útil para estudiar cuánta capacidad de razonamiento se gana reutilizando capas en lugar de escalar el modelo, con un delta medio de +7,71 puntos en siete benchmarks.
- Generación de código en entornos con recursos limitados: el modelo cabe en una GPU consumer y puede resolver problemas tipo HumanEval+ (38,41 %) en pipelines de validación automática, aunque con precisión moderada.
- Tutoría matemática automatizada de nivel escolar y preuniversitario: con MATH-500 al 58,40 % y OlympiadBench al 26,22 %, puede generar soluciones paso a paso para problemas de dificultad media, siempre con revisión humana.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat y el modo thinking permiten construir demos multi-turno sin infraestructura grande.
- Reproducción de resultados científicos: el repositorio incluye `provenance.json` con hash de configuración y huella de pesos, lo que facilita auditorías y réplicas de experimentos.
- Fine-tuning posterior sobre dominios específicos: al ser Apache-2.0 y de tamaño reducido, es viable ajustarlo en una sola GPU para tareas de matemáticas o código acotadas.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando SFT plano (0.6B) frente a LoopRes (0.6B) con el mismo presupuesto de pasos y protocolo de evaluación (32.768 tokens nuevos, temperatura 0,6, top-p 0,95, top-k 20, thinking on):

| Benchmark | SFT (0.6B) | LoopRes (0.6B) | Delta |
|---|---|---|---|
| AIME 2025 | 1,46 | 3,96 | +2,50 |
| AIME 2026 | 0,42 | 2,71 | +2,29 |
| AMC 2023 | 21,72 | 30,78 | +9,06 |
| OlympiadBench | 16,30 | 26,22 | +9,93 |
| MATH-500 | 46,00 | 58,40 | +12,40 |
| HumanEval+ (plus) | 29,12 | 38,41 | +9,30 |
| MBPP+ (plus) | 32,80 | 41,27 | +8,47 |
| Media de 7 benchmarks | 21,12 | 28,82 | +7,71 |

El bootstrap emparejado sobre preguntas (4.000 remuestreos) sitúa los intervalos de confianza del 95 % estrictamente por encima de cero para AMC 2023, OlympiadBench, MATH-500, HumanEval+ y MBPP+. Los dos intervalos de AIME tocan cero, por lo que esas dos mejoras deben leerse como direccionalmente positivas pero no significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bf16/fp16 para los pesos (596M parámetros); en fp32 serían unos 2,4 GB. El repo ocupa 1,2 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; una RTX 3060, RTX 4060 o superior es suficiente. Para evaluación con 32.768 tokens de generación conviene una GPU con 8-16 GB para manejar el KV cache.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 6 GB o más.
- Opciones de despliegue: el autor usa `minisgl` para servir el modelo. Al ser una arquitectura personalizada registrada por el paquete `loopres`, no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin adaptación. Requiere `transformers` más el paquete `loopres` instalado desde el repositorio oficial.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor reporta 1.721 peticiones por modelo sobre 8 GPUs, pero sin cifras de latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LoopRes Qwen3-0.6B (este) | 596M | 16.384 (entrenamiento) | 58,40 | 38,41 | Apache-2.0 | Hugging Face |
| Qwen3-0.6B-Base (SFT plano) | 596M | 16.384 | 46,00 | 29,12 | Apache-2.0 | Hugging Face |
| Qwen3-1.7B (referencia del artículo) | 1.700M | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación directa más relevante es contra el SFT plano del mismo backbone, que es el baseline que el propio autor reporta. El checkpoint de 1,7B del artículo original se menciona como referencia de escala, pero no se publican sus métricas en esta ficha. No se dispone de datos de otros modelos de 0,6B comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint oficial: es una extrapolación fuera del artículo original, cuyo backbone más pequeño es de 1,7B. Los números deben tratarse como reproducción no validada por los autores del paper.
- Puntuaciones absolutas bajas: en AIME 2025 y 2026 los resultados son inferiores al 4 %, y el 44 % de las respuestas de LoopRes alcanzan el límite de 32k tokens sin converger.
- La métrica `math_verify` puede acreditar respuestas sin `\boxed{}`; un recuento estricto reduce ambas columnas (MATH-500 de 46,0 a 39,0 en SFT y de 58,4 a 53,2 en LoopRes) y amplía la diferencia.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3-0.6B-Base, hereda los sesgos del corpus original, no analizados aquí.
- Riesgo de alucinación: alto en un modelo de 0,6B, especialmente en problemas matemáticos de competición donde el razonamiento puede divagar sin llegar a una respuesta correcta.
- Limitaciones de idioma: solo inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una reproducción no oficial conviene revisar la licencia del modelo base y del dataset de entrenamiento antes de desplegarlo en producción.
- Dependencia de una arquitectura personalizada: requiere el paquete `loopres` y no funciona con stacks de inferencia estándar sin adaptación, lo que complica el despliegue en producción.
- Advertencia de corrección: una ejecución interna anterior reportó erróneamente una regresión grave (54,73 frente a 28,82) por un fallo de evaluación que servía el checkpoint oficial de 1,7B en lugar del modelo evaluado; los números actuales provienen de una re-ejecución con verificación de identidad del servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hommy25/loop-transformer-qwen3-0.6B-repro
- Artículo LoopRes: https://arxiv.org/abs/2611.31094
- Código oficial de LoopRes: https://github.com/NUS-HPC-AI-Lab/LoopRes
- Dataset de entrenamiento: https://huggingface.co/datasets/oahzxl/LoopRes-Qwen3-SFT
- Dataset de procedencia de preguntas (AM): https://huggingface.co/datasets/a-m-team/AM-Qwen3-Distilled
- Dataset de procedencia de preguntas (UltraData): https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
