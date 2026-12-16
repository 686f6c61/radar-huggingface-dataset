# kiteteam/Inkling-2-Mini-q3a6-MLX

## Resumen

Inkling 2 Mini q3a6 (MLX) es una cuantización mixta de precisión del modelo Inkling 2 Mini de Thinking Machines, un mixture of experts con bucle de 26,4B parámetros totales y 3,4B activos, adaptada específicamente para Macs con Apple Silicon de 24 GB o más de memoria unificada. La build la publica el usuario kiteteam dentro del proyecto Kite y parte de la conversión densa en BF16 de pipenetwork (Inkling-2-Mini-MLX-bf16).

El modelo resuelve el problema de ejecutar localmente un MoE grande con capacidades de visión, tool calling y razonamiento multi-paso en hardware de consumo Apple, reduciendo el peso en disco de 19,59 GB a 13,62 GB (−5,97 GB) mediante una receta de cuantización por capas: el núcleo con bucle (capas 6–17, tres visitas por token) se mantiene en NVFP4 nativo, las capas de salida (20–23) en 4 bits afín con group_size 64, las capas externas de una sola pasada (0–5 y 18–19) en 2 bits con Hessian-GPTQ de 48 visitas, y las proyecciones de atención, convolución corta y lm_head en 6 bits.

Es relevante ahora porque demuestra que se puede mantener un 94,1% de acuerdo top-1 con el modelo BF16 base (KLD de 0,02688) mientras se gana velocidad de decodificación (52,7 tok/s frente a 36,9 tok/s en un M4 Pro de 20 núcleos) y se reduce el pico de memoria en contexto largo de 24,05 GB a 16,00 GB a 96K tokens. La model card indica además que esta build ha quedado superada en Kite por Swift Inkling 2 Mini q3a6 (diciembre de 2026), que pasa el 71,7% de tareas frente al 68,9% de esta build con un 24% menos de tokens de salida por tarea resuelta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts con bucle (looped MoE), transformer con capas recurrentes en el núcleo |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | Hasta 96K tokens (verificado con 6/6 de recall a 96K en M4 Pro con KV en 4 bits) |
| Tipos de cuantizacion | Mixta: NVFP4 nativo en el núcleo con bucle, 4 bits afín g64 en capas 20–23, 2 bits afín g64 en capas 0–5 y 18–19, 6 bits afín g64 en atención/convolución corta/lm_head, 8 bits afín g64 en embeddings y torre de visión |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un mixture of experts con un núcleo de 12 capas (6–17) que se recorre tres veces por token, mientras que las 12 capas externas (0–5 y 18–23) se ejecutan una sola vez. El 75% del cómputo de expertos ocurre en el núcleo con bucle. La build q3a6 conserva ese núcleo en NVFP4 nativo para mantener los kernels de decodificación rápida fusionados y evitar la penalización de aproximadamente el 40% que supone el desempaquetado no alineado de expertos en 3 bits en MLX.

La cuantización se realizó con una receta reproducible de Kite (evals/local-models/quants/recipes/inkling-2-mini.json, quants.q3a6) a partir de la revisión 795acb02dcc72fc3714eb723e2bb4dff76a7a94e del modelo base. Las capas externas de una sola pasada y las capas de salida se cuantizaron con Hessian-GPTQ multidominio de 48 visitas (damp=0,025, als_iters=8), calibrado sobre secuencias de chat, código, tool calling y prosa. Mantener embed_tokens en 8 bits y lm_head en 6 bits reduce el KLD un 20% adicional a cambio de 372 MB. Las 140 proyecciones lineales de la torre de visión se cuantizaron a 8 bits/g64, lo que ahorra 296 MB y mantiene un 100/100 en la comprobación de entrada de imagen de Kite. Se conservan el tokenizador y la plantilla de chat del modelo base. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo original.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat compatible con el modelo base.
- Razonamiento multi-paso y uso de herramientas: la model card reporta un 87,9% de aprobados en el slice tool-heavy de Kite (90 casos, 132 ejecuciones).
- Entrada de imagen y texto (pipeline image-text-to-text) mediante torre de visión cuantizada a 8 bits.
- Ejecución de agentes locales con persistencia, historial y uso de ficheros, según las evaluaciones de Kite.
- Contexto largo de hasta 96K tokens con KV en 4 bits y 6/6 de recall verificado.
- Decodificación especulativa con DFlash 2 en 4 bits (alcanza 111,1 tok/s en M4 Pro, 3,01× frente al base).
- Soporte nativo de Apple Silicon vía MLX, con presupuesto de GPU de 18,08 GB en Macs de 24 GB.
- No se menciona soporte de audio ni modo de razonamiento extendido con etiquetas think en la información disponible.

## Casos de uso

- Agentes locales en Mac: ejecutar un agente con tool calling y persistencia de estado en un Mac de 24 GB, aprovechando el 87,9% de aprobados en tool-heavy y el pico de 16,86 GB con DFlash 2 a 95K de contexto.
- Asistente de código en el portátil: el modelo mantiene tool calling y contexto largo, lo que permite integrarlo en flujos de edición de ficheros y ejecución de comandos sin salir del equipo.
- Análisis de documentos extensos con imágenes: con 96K de contexto y entrada de imagen, se pueden procesar informes o capturas junto con texto largo en una sola pasada.
- Automatización de navegador: la model card reporta un 75,2% de acierto en el gate de pasos de navegador (407 pasos, 3 selecciones irreversibles), adecuado para tareas de crawling y rellenado de formularios con supervisión.
- Generación de texto y redacción asistida: el slice writing de Kite obtiene un 60,0% de aprobados y 83,1 de puntuación, útil para borradores y resúmenes en inglés.
- Despliegue en flota de Macs de 24, 32 y 48 GB o más: la build está pensada para ejecutarse localmente en esos tres rangos de memoria, lo que facilita distribuir un mismo modelo en equipos heterogéneos.
- Evaluación e investigación de cuantización: la receta reproducible y las métricas de KLD (0,02688) y acuerdo top-1 (94,1%) permiten reproducir el proceso y comparar variantes de precisión mixta.

## Benchmarks y rendimiento

| Metrica | Base MLX (BF16 denso) | q3a6 |
|---|---:|---:|
| Peso en disco | 19,59 GB | 13,62 GB (−5,97 GB) |
| KLD en 511 filas retenidas frente al base | 0 | 0,02688 (mediana 0,01334) |
| Acuerdo top-1 con el base | 100% | 94,1% |
| Decodificación a 4K (M4 Pro 20 núcleos) | 36,9 tok/s (548 tok/s prefill) | 52,7 tok/s sin DFlash (1,43×) / 111,1 tok/s con DFlash 2 en 4 bits (3,01×) |
| Memoria y recall en contexto largo (KV 4 bits, M4 Pro) | 24,05 GB pico / 22,44 GB estable a 96K (6/6, 28,9 tok/s) | 15,57 GB a 64K / 16,00 GB a 96K sin DFlash (16,86 GB pico a 95K con DFlash 2; 6/6, 42,1 tok/s a 64K) |
| Kite broad agent set (181 casos, 295 ejecuciones) | 69,0% pass / 83,2 score | 75,1% pass / 85,9 score (0 errores, 0 harm) |
| Kite tool-heavy (90 casos, 132 ejecuciones) | 77,2% pass / 89,1 score | 87,9% pass / 90,9 score |
| Kite writing (8 casos, 32 ejecuciones) | 55,0% pass / 76,4 score | 60,0% pass / 83,1 score |
| Gate de pasos de navegador (crawl test_family, 407 pasos) | 75,7% correcto (5 irreversibles, 802/1468 ms; 26/27 fixture+sites) | 75,2% correcto (3 irreversibles) |

La model card también cita, para la build sucesora Swift q3a6, un 71,7% de aprobados frente al 68,9% de esta build en la evaluación de agentes de 190 tareas de Kite, con un 24% menos de tokens de salida por tarea resuelta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: presupuesto de GPU de 18,08 GB en Macs de 24 GB; pico de 15,57 GB a 64K, 16,00 GB a 96K sin DFlash y 16,86 GB a 95K con DFlash 2 en 4 bits.
- GPU recomendadas: Apple Silicon con 24 GB o más de memoria unificada (la build está pensada para Macs de 24, 32 y 48 GB o más); para Macs de 16 GB la model card remite a kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX.
- Cabe en GPU de consumo: sí, en Macs de 24 GB o más; no se menciona soporte para GPUs NVIDIA en esta build (especifica de MLX).
- Opciones de despliegue: librería MLX; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52,7 tok/s sin DFlash y 111,1 tok/s con DFlash 2 en 4 bits a 4K en un M4 Pro de 20 núcleos; prefill de 548 tok/s en el base; 42,1 tok/s a 64K en la build cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini q3a6 (MLX) | 26,4B totales / 3,4B activos | 96K | 75,1% pass en Kite broad agent; 94,1% acuerdo top-1 con BF16 | Apache 2.0 | MLX, Apple Silicon |
| Inkling-2-Mini-MLX-bf16 (base) | 26,4B totales / 3,4B activos | 96K | 69,0% pass en Kite broad agent; 24,05 GB pico a 96K | Apache 2.0 | MLX, Apple Silicon |
| Swift Inkling 2 Mini q3a6 | No disponible | No disponible | 71,7% pass en evaluación de 190 tareas; 24% menos tokens de salida | No disponible | MLX, Macs de 32 GB o más |
| Swift Inkling 2 Mini q2a6 | No disponible | No disponible | No disponible | No disponible | MLX, Macs de 24 GB |
| Swift Inkling 2 Mini q2ia6 | No disponible | No disponible | No disponible | No disponible | MLX, Macs de 16 GB |

## Limitaciones y advertencias

- Solo soporta inglés; no se menciona multilingüismo.
- La build está superada en Kite por Swift Inkling 2 Mini q3a6, que obtiene mejores resultados (71,7% frente a 68,9% en 190 tareas) con menos tokens de salida; conviene evaluar la sucesora antes de desplegar esta.
- La cuantización introduce degradación: 94,1% de acuerdo top-1 y KLD de 0,02688 frente al BF16, con un 60,0% de aprobados en el slice de redacción.
- El gate de navegador registra 3 selecciones irreversibles, lo que exige supervisión humana en acciones con efectos laterales.
- Es específica de Apple Silicon (MLX); no hay soporte documentado para GPUs NVIDIA ni para frameworks como vLLM o llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la receta de cuantización conviene verificarlos en sus repositorios originales.
- No se dispone de información sobre sesgos, datos de entrenamiento ni proceso de alineación del modelo original.
- La model card está truncada en la información proporcionada; las descripciones de los conjuntos de evaluación de Kite están incompletas.

## Enlaces

- Hugging Face: https://huggingface.co/kiteteam/Inkling-2-Mini-q3a6-MLX
- Modelo base MLX BF16: https://huggingface.co/pipenetwork/Inkling-2-Mini-MLX-bf16
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build sucesora q3a6: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q3a6-MLX
- Build sucesora q2a6: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q2a6-MLX
- Build para 16 GB: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
