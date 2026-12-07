# exalandru/Qwen4-35B-A3B-Dflash2-MLX-5bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-5bit es un modelo borrador (*drafter*) de decodificación especulativa, no un modelo de lenguaje autónomo. Lo publica el usuario exalandru en Hugging Face como cuantización afín de 5 bits del modelo RadixArk/Qwen4-35B-A3B-Dflash2, un drafter DFlash2 diseñado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B. Su función es proponer bloques de tokens candidatos que el modelo grande verifica en una sola pasada, de modo que la salida final es idéntica a la del modelo objetivo pero se genera en menos tiempo.

El modelo tiene 395 millones de parámetros y se compone de cinco capas GQA con ventana deslizante que leen las activaciones de las capas 19, 23, 27, 31 y 35 del modelo objetivo. Reutiliza los embeddings, la cabeza de salida y el tokenizador del modelo grande, por lo que su tamaño reducido (439 MB en esta cuantización) lo convierte en un complemento ligero y desplegable junto al modelo principal.

Su relevancia es práctica: en el runtime oMLX sobre Apple Silicon, el uso de este drafter eleva el throughput de decodificación entre 1,65x y 2,2x respecto a la inferencia sin especulación, con picos de hasta 2,9x en tareas matemáticas. Es una pieza de infraestructura para optimizar latencia, no un modelo para generar contenido por sí solo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash2: 5 capas GQA con ventana deslizante (decodificación especulativa) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la del modelo objetivo Qwen4-35B-A3B) |
| Tipos de cuantizacion | Afín de 5 bits, group size 64 (checkpoint ya cuantizado); codebooks del selector y normas en BF16 |
| Idiomas soportados | no disponible (hereda el tokenizador del modelo objetivo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El drafter es un transformer ligero de cinco capas con atención GQA de ventana deslizante. En lugar de procesar el prompt completo, lee las representaciones internas de las capas 19, 23, 27, 31 y 35 del modelo objetivo Qwen4-35B-A3B y propone bloques de 8 tokens (un token ancla más 7 propuestas). Reutiliza los embeddings, la cabeza de salida y el tokenizador del modelo grande, lo que explica su reducido número de parámetros (395M) frente al modelo objetivo.

El entrenamiento se realizó sobre el Qwen4-35B-A3B original; el autor advierte que al emparejarlo con fine-tunes (como las variantes uncensored oQ5h/oQ6h/oQ8h/oQ4h) la tasa de aceptación puede ser inferior a las cifras publicadas por RadixArk. Según la model card del modelo base, RadixArk reporta una longitud media de aceptación de 4,35 tokens por paso de verificación (4,66 en modo greedy) medida en SGLang sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench. Esta versión MLX-5bit aplica cuantización afín de 5 bits con group size 64 a las 47 capas lineales (fc, atención q/k/v/o, MLP gate/up/down, proyecciones del kernel de convolución y proyección del selector); los dos codebooks del selector de candidatos (2 × 248.320 × 256, 254 MB) y las normas se mantienen en BF16, lo que limita la reducción de tamaño entre niveles de cuantización.

## Capacidades

- Decodificación especulativa: propone bloques de 8 tokens que el modelo objetivo verifica en una sola pasada, manteniendo exactamente la misma salida que la inferencia sin especulación.
- Aceleración de inferencia: incrementa el throughput de decodificación del modelo objetivo entre 1,65x y 2,2x en las configuraciones medidas, con variación según el tipo de prompt (desde ~1,3x en prosa hasta ~2,9x en matemáticas).
- Compatibilidad con múltiples cuantizaciones del objetivo: funciona con oQ8h, oQ6h, oQ5h y oQ4h de Qwen4-35B-A3B-Uncensored.
- Integración con el runtime oMLX (versión 0.8.6 o superior) en Apple Silicon.
- No es un modelo generativo autónomo: no produce texto por sí mismo ni soporta tool calling, agentes, visión o audio de forma independiente.
- Capacidades multilingües: no disponibles de forma explícita; dependen del tokenizador y embeddings del modelo objetivo.

## Casos de uso

- Aceleración de asistentes conversacionales en local: desplegado junto a Qwen4-35B-A3B en oMLX sobre un Mac con Apple Silicon, reduce la latencia de respuesta en conversaciones multi-turno sin alterar el contenido generado.
- Generación de código en entornos de desarrollo locales: con ganancias de hasta 2,2x en prompts de código, acelera la autocompletación y la generación de fragmentos en IDE sin cambiar la salida del modelo grande.
- Razonamiento matemático interactivo: en prompts de matemáticas el autor reporta aceleraciones de hasta 2,9x, útil para herramientas de resolución paso a paso donde la latencia percibida importa.
- Servicio de inferencia con restricciones de latencia: en un servidor Apple Silicon con oMLX, permite atender más peticiones por unidad de tiempo al reducir el coste por token generado del modelo objetivo.
- Evaluación y benchmarking de modelos: al garantizar salidas idénticas al modelo objetivo, permite comparar configuraciones de especulación (MTP, DFlash con distintos niveles de cuantización) sin introducir variación en los resultados.
- Prototipado de pipelines de decodificación especulativa: sirve como referencia para integrar DFlash2 en runtimes MLX y medir tasas de aceptación con distintos fine-tunes del modelo objetivo.

## Benchmarks y rendimiento

Datos de velocidad medidos en oMLX 0.8.6rc1 sobre Apple Silicon (petición única, greedy, 3 prompts de código, explicación y matemáticas, media de tok/s de decodificación sobre 448 tokens, una ejecución por configuración):

| Configuracion | Objetivo oQ8h | Objetivo oQ6h | Objetivo oQ4h |
|---|---:|---:|---:|
| Sin especulacion | 64 (1.0x) | 81 (1.0x) | 85 (1.0x) |
| MTP integrado | 99 (1.55x) | 112 (1.4x) | 129 (1.5x) |
| DFlash, drafter BF16 | 117 (1.8x) | 140 (1.7x) | 156 (1.8x) |
| DFlash, drafter 8 bits | 132 (2.1x) | 148 (1.8x) | 157 (1.85x) |
| DFlash, drafter 6 bits | 139 (2.2x) | 139 (1.7x) | 154 (1.8x) |
| DFlash, drafter 5 bits | 140 (2.2x) | 134 (1.65x) | 157 (1.85x) |
| DFlash, drafter 4 bits | 143 (2.2x) | 135 (1.65x) | 158 (1.85x) |

Las diferencias entre niveles de cuantización del drafter están dentro del ruido entre ejecuciones. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este checkpoint en la información disponible; la longitud media de aceptación reportada por RadixArk para el modelo base es de 4,35 tokens por paso (4,66 en greedy) en SGLang.

## Requisitos de hardware

- VRAM/almacenamiento del drafter: 439 MB en esta cuantización de 5 bits (790 MB en BF16 original); el repositorio ocupa 0,4 GB.
- Hardware objetivo: Apple Silicon (runtime oMLX 0.8.6 o superior); no está pensado para GPU NVIDIA ni CUDA.
- Cabe holgadamente en cualquier Mac con Apple Silicon, ya que el drafter es un complemento del modelo objetivo Qwen4-35B-A3B, cuyos requisitos de memoria son los dominantes.
- Opciones de despliegue: exclusivamente oMLX (según la model card); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks; el autor reporta ganancias de 1,3x en prosa hasta 2,9x en matemáticas según el prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-MLX-5bit (este) | 395M | Drafter especulativo MLX 5 bits | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395M | Drafter especulativo DFlash2 (BF16) | no disponible | no disponible | Hugging Face |
| MTP integrado en Qwen4-35B-A3B | no disponible | Especulación nativa del objetivo | no disponible | no disponible | Integrado en oMLX |

No se dispone de información sobre otros drafters comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin el modelo objetivo Qwen4-35B-A3B no produce salidas útiles.
- La tasa de aceptación puede degradarse al emparejarlo con fine-tunes del objetivo (por ejemplo, variantes uncensored) respecto a las cifras de RadixArk medidas sobre el modelo original.
- Requiere oMLX 0.8.6 o superior y desactivar MTP en el modelo objetivo (oMLX ejecuta un solo método de especulación a la vez).
- Solo funciona en Apple Silicon; no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama o TGI.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor y al modelo base.
- Idiomas soportados no disponibles de forma explícita; dependen del tokenizador del objetivo.
- Las mediciones de velocidad son de una sola ejecución por configuración y el propio autor indica que las diferencias entre niveles de cuantización están dentro del ruido.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo, no del drafter, ya que la salida final la determina el modelo grande.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-5bit
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime oMLX: https://github.com/jundot/omlx
- Objetivo oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Objetivo oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Objetivo oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Objetivo oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
