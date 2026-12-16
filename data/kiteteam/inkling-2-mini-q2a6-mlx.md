# kiteteam/Inkling-2-Mini-q2a6-MLX

## Resumen

Inkling-2-Mini-q2a6-MLX es una compilación cuantizada en formato MLX del modelo Inkling 2 Mini de Thinking Machines, un mixto de expertos (MoE) con bucle de 26,4 mil millones de parámetros totales y 3,4 mil millones activos. La publica el usuario kiteteam y está diseñada específicamente para ejecutarse en Macs con Apple Silicon de 16 GB de memoria unificada, un nicho donde pocos modelos de esta capacidad caben con contexto largo.

El modelo parte de la conversión densa en BF16 de pipenetwork y aplica una cuantización mixta de precisión 2/3/6 bits con cuantización afín estándar de MLX (group_size=64), sin necesidad de kernels personalizados. El resultado reduce el peso en disco de 19,59 GB a 9,63 GB (9,26 GB solo texto) y permite mantener una ventana de chat completa de 64K tokens dentro de un presupuesto de GPU de 11,63 GB en un Mac de 16 GB.

Es relevante ahora porque demuestra que es posible comprimir agresivamente un MoE con capas en bucle sin destruir la estabilidad del enrutado, usando GPTQ multi-dominio con Hessianos ponderados por visitas del bucle, descenso de coordenadas y curación KL. La model card indica que esta versión ha sido superada por Swift Inkling 2 Mini en las releases actuales de Kite, pero se mantiene publicada para versiones antiguas y cargadores estándar de mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped mixture of experts), 12 capas externas y 12 capas de núcleo con 3 visitas por token |
| Parametros totales | 26,4 mil millones (según model card) |
| Parametros activos | 3,4 mil millones |
| Longitud de contexto | 64K tokens (verificado con 6/6 de recuerdo en la evaluación del autor) |
| Tipos de cuantizacion | Afín mixta 2/3/4/6/8 bits, group_size=64 en todas las proyecciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano en disco | 9,63 GB (9,26 GB solo texto) |
| Modelo base | pipenetwork/Inkling-2-Mini-MLX-bf16 (revisión 795acb02dcc72fc3714eb723e2bb4dff76a7a94e) |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Descargas | 167 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es un MoE con bucle: 12 capas externas (0-5 y 18-23) se ejecutan una vez por token, mientras que 12 capas de núcleo (6-17) se visitan tres veces. Esta estructura de bucle permite aumentar la profundidad efectiva sin añadir parámetros, a costa de mayor coste computacional por token. El modelo incluye torre de visión, lo que habilita el pipeline image-text-to-text, y proyecciones de convolución corta junto a las de atención.

La cuantización se hizo con una estrategia de precisión mixta guiada por el papel de cada tensor en el bucle: las proyecciones de atención y convolución corta se mantienen a 6 bits, los expertos `down_proj` del núcleo en bucle se mantienen a 3 bits, los expertos `gate_up_proj` del núcleo y las capas externas bajan a 2 bits, `embed_tokens` a 3 bits, `lm_head` a 4 bits y las proyecciones lineales de la torre de visión a 8 bits. Los routers y las puertas de mensaje del bucle quedan sin cuantizar en float32. El proceso de compresión emplea GPTQ multi-dominio con 48 visitas, descenso de coordenadas ponderado por Hessianos exactos y curación KL en dos épocas sobre normas compartidas, puertas y escalas/sesgos de cuantización. El bloque `quantization` de `config.json` registra cada anulación por capa, de modo que los cargadores estándar de MLX manejan las precisiones mixtas sin cambios.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat preservada del modelo base.
- Razonamiento y resolución de tareas de agente multi-paso, evaluado con el conjunto de 181 casos de Kite (69,0 % de aprobación).
- Uso intensivo de herramientas (tool-heavy): 79,4 % de aprobación en el subconjunto de 90 casos de Kite.
- Capacidad de visión: pipeline image-text-to-text con torre de visión cuantizada a 8 bits.
- Escritura de texto (writing): 45,6 % de aprobación en el subconjunto de 8 casos de Kite.
- Navegación web por pasos (browser-steps gate): 74,9 % correctas, con 27/27 en `fixture+sites`.
- Soporte de contexto largo: 64K tokens con 6/6 de recuerdo verificado en el presupuesto de 16 GB.
- Capacidad multilingüe limitada al inglés según la metadata del modelo.

## Casos de uso

- Agentes autónomos en local para Macs de 16 GB: el modelo cabe en el presupuesto de GPU de 11,63 GB con 64K de contexto y mantiene 6/6 de recuerdo, por lo que puede ejecutar bucles de agente con memoria de conversación larga sin salir a la nube.
- Asistente con uso intensivo de herramientas en escritorio: su 79,4 % de aprobación en el subconjunto tool-heavy de Kite lo hace adecuado para flujos donde el modelo encadena llamadas a funciones (calendario, ficheros, búsqueda local) con varias iteraciones.
- Automatización de navegación web: el 74,9 % de acierto en el gate de browser-steps y el 27/27 en `fixture+sites` permiten usarlo en tareas de scraping guiado o rellenado de formularios con supervisión humana en los pasos irreversibles.
- Análisis de imágenes con texto en local: al incluir torre de visión, puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos sin enviar datos a servicios externos.
- Desarrollo y depuración de pipelines MLX: al usar cuantización afín estándar con `group_size=64` y registrar las anulaciones en `config.json`, sirve como referencia reproducible para estudiar cómo la cuantización agresiva afecta a un MoE con bucle.
- Evaluación comparativa de calidad de cuantización: sus métricas publicadas (KLD de 0,1229 frente al BF16, acuerdo top-1 del 87,5 %) permiten usarlo como punto de partida para comparar estrategias de compresión en Apple Silicon.
- Generación de texto en aplicaciones de escritorio con presupuesto de memoria ajustado: 9,26 GB solo texto deja margen para el sistema operativo y otras aplicaciones en un Mac de 16 GB.

## Benchmarks y rendimiento

| Metrica | Base MLX (BF16 denso) | q2a6 |
|---|---:|---:|
| Peso en disco | 19,59 GB | 9,63 GB (−9,96 GB; 9,26 GB solo texto) |
| KLD en 511 filas retenidas frente al base | 0 | 0,1229 (0,0998 en las primeras 64 filas) |
| Acuerdo top-1 con el base | 100 % | 87,5 % |
| Velocidad de decodificación a 4K (M4 Pro 20 núcleos) | 36,9 tok/s (548 tok/s prefill) | 55,8 tok/s (1,51×; 559 tok/s prefill) |
| Memoria y recuerdo en contexto largo (KV a 4 bits, M4 Pro) | 24,05 GB pico / 22,44 GB estable a 96K (6/6 recordados, 28,9 tok/s) | 11,6 GB pico / 10,74 GB estable a 64K (presupuesto de 16 GB, 6/6 recordados, 18,4 tok/s) |
| Kite broad agent set (`local-quality`, 181 casos, 295 ejecuciones) | 69,0 % aprobación / 83,2 puntuación (0 errores/timeout) | 69,0 % aprobación / 80,2 puntuación (0 errores/timeout, 0 daños) |
| Kite `tool-heavy` (90 casos, 132 ejecuciones) | 77,2 % aprobación / 89,1 puntuación | 79,4 % aprobación / 86,5 puntuación |
| Kite `writing` (8 casos, 32 ejecuciones) | 55,0 % aprobación / 76,4 puntuación | 45,6 % aprobación / 75,6 puntuación |
| Browser-steps gate | no disponible | 74,9 % correctas, 3 elecciones irreversibles, 27/27 en `fixture+sites` |

## Requisitos de hardware

- VRAM/unified memory: 11,6 GB pico y 10,74 GB estable a 64K con KV a 4 bits en un Mac de 16 GB; presupuesto de GPU de 11,63 GB.
- GPU recomendadas: Apple Silicon M4 Pro (20 núcleos) es la plataforma de referencia medida; cualquier Mac con 16 GB o más de memoria unificada debería poder cargarlo según el autor.
- Cabe en GPU de consumo: sí, en Macs de 16 GB con Apple Silicon; no está pensado para GPUs NVIDIA por ser un build MLX.
- Opciones de despliegue: mlx-lm estándar (sin kernels personalizados de expertos GGML), y las releases antiguas de Kite. Para Macs de 24 GB o más, el autor recomienda `kiteteam/Inkling-2-Mini-q3a6-MLX`.
- Latencia y throughput: 55,8 tok/s de decodificación a 4K y 559 tok/s de prefill en M4 Pro; 18,4 tok/s con 64K de contexto y KV a 4 bits.
- Alternativa en 16 GB: el autor indica que `kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX` (9,18 GB, MLX + GGML IQ2_XXS/Q2_0) mejora el ajuste a 64K con borrador especulativo DFlash 2 a 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-q2a6-MLX (este) | 26,4B totales / 3,4B activos | 64K | Kite local-quality 69,0 % / 80,2; KLD 0,1229 vs BF16 | Apache 2.0 | MLX, 9,63 GB |
| Inkling-2-Mini-MLX-bf16 | 26,4B totales / 3,4B activos | 96K medido | Kite local-quality 69,0 % / 83,2; referencia KLD 0 | Apache 2.0 (heredada) | MLX, 19,59 GB |
| Inkling-2-Mini-q3a6-MLX | 26,4B totales / 3,4B activos | no disponible | no disponible | Apache 2.0 | MLX, recomendado para 24 GB+ |
| Swift-Inkling-2-Mini-q2a6-MLX | 26,4B totales / 3,4B activos | no disponible | 68,0 % en 190 tareas de agente, 44 % menos tokens de salida por tarea aprobada | Apache 2.0 | MLX, sucesor en Kite |
| Swift-Inkling-2-Mini-q2ia6-MLX | 26,4B totales / 3,4B activos | 64K en 16 GB | KLD 0,0710; writing 67,5 % / 82,2; local-quality 81,7 | Apache 2.0 | MLX + GGML, 9,18 GB |

## Limitaciones y advertencias

- Modelo superado: la model card indica que Swift Inkling 2 Mini, q2a6 lo supera en la evaluación de 190 tareas de agente (68,0 % frente a 59,9 %) con un 44 % menos de tokens de salida por tarea aprobada; esta build se mantiene solo para versiones antiguas de Kite y cargadores mlx-lm sin kernels GGML de expertos.
- Pérdida de fidelidad por cuantización: KLD de 0,1229 frente al BF16 y acuerdo top-1 del 87,5 %, lo que implica divergencias notables en la distribución de salida respecto al modelo original.
- Regresión en escritura: el subconjunto `writing` de Kite cae de 55,0 % / 76,4 en el base a 45,6 % / 75,6 en esta build.
- Solo inglés: la metadata declara únicamente `en`; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad o tasas de alucinación; el KLD elevado sugiere mayor probabilidad de desviaciones respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo original de Thinking Machines y de la conversión BF16 de pipenetwork.
- Dependencia de plataforma: al ser un build MLX, no es directamente desplegable en GPUs NVIDIA ni en entornos CUDA; requiere Apple Silicon.
- Memoria en contexto largo: a 64K con KV a 4 bits el pico es de 11,6 GB, muy cerca del presupuesto de 11,63 GB de un Mac de 16 GB; otras aplicaciones abiertas pueden provocar swap.
- Sin datos de benchmarks estándar: no hay resultados publicados de MMLU, HumanEval o GSM8K en la información disponible; las métricas proceden de evaluaciones propias del autor (Kite).

## Enlaces

- Hugging Face: https://huggingface.co/kiteteam/Inkling-2-Mini-q2a6-MLX
- Modelo base BF16: https://huggingface.co/pipenetwork/Inkling-2-Mini-MLX-bf16
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build recomendada para 24 GB+: https://huggingface.co/kiteteam/Inkling-2-Mini-q3a6-MLX
- Sucesor en Kite: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q2a6-MLX
- Alternativa para 16 GB con GGML: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
