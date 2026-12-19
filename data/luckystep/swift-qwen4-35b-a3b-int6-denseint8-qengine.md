# LuckyStep/Swift-Qwen4-35B-A3B-INT6-DenseINT8-QEngine

## Resumen

Swift-Qwen4-35B-A3B-INT6-DenseINT8-QEngine es un checkpoint cuantizado del fine-tune Swift-Qwen4-35B-A3B, derivado a su vez de Qwen4-35B-A3B, un modelo MoE multimodal de Qwen. El modelo lo publica el usuario LuckyStep y combina dos linajes: los pesos BF16 del fine-tune de ukisai, orientado a reducir el "overthinking" (menos tokens de razonamiento con puntuaciones iguales o mejores), y la receta de cuantización A-INT6 (INT6-DenseINT8) del checkpoint oficial de bpx03 para QEngine.

La relevancia de esta ficha es acotada pero importante: el checkpoint solo funciona en QEngine, un motor de inferencia propio, y su formato de pesos es incompatible con llama.cpp, vLLM y otros motores. La cuantización A-INT6 es la de mayor calidad de las cuatro recetas oficiales de Qwen4 (KL de 0,041 frente a BF16, aproximadamente la mitad de error que las variantes INT4), a cambio de un coste de velocidad del 8-10 % en un flujo y del 25 % con cuatro conversaciones simultáneas frente a A-KF.

El repositorio ocupa 55,0 GB e incluye la torre de visión, un drafter DFlash2 opcional y un parche de pesos que reduce los bucles de razonamiento. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capas densas, Gated DeltaNet y cabeza MTP; torre de vision incluida |
| Parametros totales | 35B (denominacion del modelo; no verificado) |
| Parametros activos | A3B, aproximadamente 3B activos (denominacion del modelo; no verificado) |
| Longitud de contexto | Hasta 1M con `--max-ctx 1M` en dos tarjetas; por encima de 256K activa escalado YaRN de RoPE |
| Tipos de cuantizacion | A-INT6 (INT6-DenseINT8): expertos enrutados INT6 con escala fp16 por grupo de 128 y redondeo GPTQ; experto compartido, claves/valores de embedding por capa y capas densas en INT8; cabeza MTP sin cuantizar; torre de vision incluida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato propietario de QEngine (no carga en llama.cpp ni vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con aproximadamente 35B de parámetros totales y unos 3B activos por token, que combina capas de atención con proyecciones Gated DeltaNet y una cabeza de predicción multi-token (MTP). Sobre esa base, ukisai publica el fine-tune Swift, cuyo objetivo declarado es reducir los tokens de razonamiento sin degradar el rendimiento: según su model card, mejora 7 de 8 benchmarks con reducciones de entre el 25,5 % y el 48,2 % en tokens medios. Después, LuckyStep convierte los pesos BF16 con `qengine-convert r6.1` en modo rápido con reutilización de deltas, usando como plantilla de cuantización el checkpoint oficial A-INT6 de bpx03.

La receta A-INT6 aplica INT6 a los expertos enrutados (escala fp16 por grupo de 128, redondeo GPTQ) e INT8 al experto compartido, a las claves y valores de embedding por capa y a las capas densas (atención y proyecciones Gated DeltaNet). La cabeza MTP se conserva tal como la distribuye el modelo original. El checkpoint hereda además el parche de pesos del checkpoint oficial A-INT6 (revisión de 2026-12-11) que reduce los bucles de razonamiento: en las pruebas del autor de QEngine, los bucles en 6 prompts propensos con contexto de 111K-207K pasan de 42 de 48 a 1 de 24, y las respuestas que agotaban el límite de razonamiento de 22K tokens pasan de 30 de 48 a 0 de 24. La fidelidad de la receta A-INT6 medida sobre el modelo base es de KL de 0,041 frente a BF16 y una concordancia top-1 del 92 %; la del modelo Swift cuantizado no se ha medido por separado, aunque con reutilización de deltas la mayoría de tensores conservan los bytes del A-INT6 oficial.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con límite de razonamiento configurable.
- Generación de código y matemáticas: los benchmarks del fine-tune Swift incluyen LiveCodeBench, DeepSWE v1.1, Terminal-Bench 2.1 y AIME 2026.
- Capacidades de agente y razonamiento multi-paso: Terminal-Bench 2.1 y DeepSWE evalúan tareas de agente en terminal y de ingeniería de software.
- Soporte multimodal imagen-texto: la torre de visión está incluida en el checkpoint y se activa con `--vision 1`.
- Seguimiento de instrucciones: IFBench forma parte de la evaluación del fine-tune.
- Multilingüe: no disponible (el modelo base Qwen4 suele cubrir varios idiomas, pero la información proporcionada no lo detalla).
- Decodificación especulativa: cabeza MTP integrada (hasta 2 tokens por paso) y drafter DFlash2 opcional (hasta 7 tokens por paso).
- Contexto largo: hasta 1M de tokens con escalado YaRN por encima de 256K.

## Casos de uso

- Agentes de terminal y automatización de tareas de ingeniería: el modelo obtiene un 77,12 % en Terminal-Bench 2.1 con un 48,2 % menos de tokens que la base, lo que lo hace adecuado para bucles de agente largos donde el coste por paso importa. Requiere QEngine como motor.
- Generación y revisión de código en pipelines: LiveCodeBench sube de 65,03 % a 72,16 % con un 40,5 % menos de tokens; el drafter DFlash2 añade hasta un 28 % de velocidad en código y matemáticas.
- Razonamiento matemático con presupuesto de tokens ajustado: AIME 2026 alcanza el 95,33 % con un 30,6 % menos de tokens medios, útil en entornos donde el límite de razonamiento es un coste real.
- Atención al cliente o asistentes multi-turno con contexto muy largo: el pool de KV de aproximadamente 900K tokens por tarjeta en dos RTX 3090 permite conversaciones de cientos de miles de tokens; el prefill de un prompt de 90K tarda 6,3 s hasta el primer token.
- Procesamiento de documentos con imagen: la torre de visión incluida permite tareas imagen-texto (pipeline declarado image-text-to-text) en el mismo checkpoint, activando `--vision 1`.
- Despliegue en servidores con dos GPU de consumo: con 2 × RTX 3090 se obtienen 368 tok/s en narrativa y 563 tok/s en código en un flujo, y 643 tok/s con cuatro conversaciones simultáneas, lo que permite servir varios usuarios con hardware asequible.
- Evaluación comparativa de cuantizaciones: al ser un derivado de la receta A-INT6 con reutilización de deltas, sirve para medir el impacto de la cuantización en un fine-tune concreto frente al checkpoint oficial.

## Benchmarks y rendimiento

Resultados del fine-tune Swift (BF16) frente a la base Qwen4-35B-A3B, según la model card del autor del fine-tune:

| Benchmark | Base | Swift | Tokens medios |
|---|---|---|---|
| Terminal-Bench 2.1 | 70,11 % | 77,12 % | -48,2 % |
| DeepSWE v1.1 | 52,21 % | 53,39 % | -25,5 % |
| GPQA-Diamond | 87,07 % | 87,17 % | -26,0 % |
| MMLU-Pro | 84,91 % | 84,48 % | -32,9 % |
| C-Eval | 91,77 % | 92,20 % | -27,9 % |
| IFBench | 43,80 % | 44,60 % | -38,5 % |
| AIME 2026 | 94,00 % | 95,33 % | -30,6 % |
| LiveCodeBench | 65,03 % | 72,16 % | -40,5 % |

Fidelidad de la cuantización A-INT6 medida sobre el modelo base: KL de siguiente token frente a BF16 de aproximadamente 0,041 y concordancia top-1 del 92 %. No se ha medido la fidelidad del modelo Swift cuantizado por separado.

Rendimiento en 2 × RTX 3090 con los valores por defecto del servidor:

| Metrica | 2 tarjetas |
|---|---|
| Un flujo, narrativa / codigo (tok/s) | 368 / 563 |
| 4 conversaciones (tok/s) | 643 |
| Prefill de 10K / 90K tokens, tiempo hasta el primer token | 0,76 s / 6,3 s |

## Requisitos de hardware

- El repositorio ocupa 55,0 GB, por lo que la inferencia requiere al menos dos GPU con memoria suficiente para repartir los pesos; el autor lo ejecuta en 2 × RTX 3090 (24 GB cada una).
- No cabe en una única GPU de consumo de 24 GB con esta receta; las variantes INT4 oficiales (A y B) están pensadas para una o dos tarjetas.
- GPU recomendadas: 2 × RTX 3090 como configuración de referencia; por tamaño, cabría en configuraciones con 48 GB o más repartidos en dos tarjetas (A6000, L40S, A100 de 40/80 GB, H100), aunque no se han publicado mediciones en esas GPU.
- Motor de despliegue: exclusivamente QEngine (versión 2.1.0 o posterior; 2.2.0 añade una protección contra repetición en el razonamiento activada por defecto). No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- El drafter DFlash2 se carga automáticamente si está presente en `dflash2/` y puede desactivarse con `FLASH_DFLASH=0`.
- Con los expertos INT6 más grandes no queda espacio para D3 (prefill paralelo en dos tarjetas), por lo que los prompts largos nuevos usan tensor parallelism simple; la memoria liberada se destina al pool de KV (aproximadamente 900K tokens por tarjeta).
- Latencia y throughput: ver la tabla de la sección de benchmarks (368-643 tok/s según escenario, primer token en 0,76-6,3 s para prompts de 10K-90K).

## Comparativa con modelos similares

Checkpoints oficiales de Qwen4-35B-A3B para QEngine, según las mediciones del autor de QEngine:

| Checkpoint | Expertos | KL vs BF16 | Velocidad | Tarjetas |
|---|---|---|---|---|
| A-KF | rejilla kf de 4 bits | 0,072 | referencia | 1 o 2 |
| A-INT6 (esta receta) | 6 bits | 0,041 | -8-10 % (1 conversacion), -25 % (4 a la vez) vs A-KF | 2 |
| A | INT4 | 0,088 | mas rapido que A-INT6 | 1 o 2 |
| B | INT4, denso INT4 | 0,131 | el mas rapido | 1 o 2 |

Frente a ellos, este checkpoint añade el fine-tune Swift (mejores puntuaciones y menos tokens en 7 de 8 benchmarks) manteniendo la fidelidad de la receta A-INT6, y hereda el parche de bucles de razonamiento de la revisión oficial. La comparación con modelos de otros motores (llama.cpp, vLLM) no es aplicable porque el formato de pesos es propietario de QEngine.

## Limitaciones y advertencias

- Compatibilidad restringida: el checkpoint solo carga en QEngine; no funciona en llama.cpp, vLLM ni otros motores.
- Los bucles de razonamiento se reducen pero no desaparecen: tras el parche quedan 1 de 24 casos de bucle en prompts propensos y 18 de 100 de repetición de un solo token a temperatura 0,6 (10 de 100 a temperatura 1,0).
- La fidelidad de la cuantización del modelo Swift no se ha medido por separado; las cifras de KL de 0,041 corresponden al modelo base con la misma receta.
- El parche de bucles movió el KL en +0,005 en los checkpoints A-KF, A y B; no se midió por separado en esta revisión.
- El escalado YaRN de RoPE se activa por encima de 256K de contexto con `--max-ctx 1M`; el comportamiento más allá de esa longitud no está documentado en la información disponible.
- El drafter DFlash2 puede ser más lento que la cabeza MTP en prosa no inglesa; el motor mide la velocidad por conversación y vuelve a la MTP cuando conviene, pero el ajuste automático depende de esa medición.
- Idiomas soportados no disponibles en la información proporcionada; no se puede confirmar la cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los derivados pueden tener condiciones adicionales no detalladas aquí.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de razonamiento con modo de pensamiento, el límite de razonamiento y la temperatura afectan a la estabilidad de las respuestas.
- El recuento de parámetros (35B totales, 3B activos) procede de la denominación del modelo y no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/LuckyStep/Swift-Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Modelo base (fine-tune Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Plantilla de cuantizacion A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor QEngine: https://github.com/bpx03/QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Checkpoint A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Checkpoint A: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Checkpoint B: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
