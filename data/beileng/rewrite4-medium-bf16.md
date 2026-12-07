# beileng/rewrite4-medium-bf16

## Resumen

`rewrite4-medium` es un modelo de 27B parámetros desarrollado por el usuario `beileng` y especializado en la reescritura de prosa de novelas web chinas para eliminar el llamado "sabor a IA" (去 AI 味). No es un modelo de generación creativa desde cero ni de continuación de texto: su tarea es recibir un fragmento de ficción generado por otro LLM, analizarlo mediante una cadena de pensamiento de edición y devolver una versión reescrita que preserve la trama y los personajes pero con un registro más natural y humano. Está afinado sobre `Qwen/Qwen3.8-27B`, un transformer denso del que hereda la arquitectura y el tokenizador.

La versión publicada en este repositorio es el checkpoint en BF16 (26.896 millones de parámetros, 54,7 GB de pesos), pensado como referencia de calidad y como base para cuantizaciones posteriores. El autor distribuye además variantes FP8, NVFP4 y GGUF (Q8_0, Q4_K_M, IQ4_XS, Q3_K_M), siendo IQ4_XS la recomendada para equipos con 16 GB de VRAM y FP8 la usada en producción. La licencia es Apache 2.0.

Es relevante ahora porque aborda un nicho muy concreto del ecosistema de escritura asistida en chino: el post-procesado estilístico de texto sintético. Incorpora un cabezal de decodificación especulativa MTP reentrenado, preservación de formato de front-end (etiquetas HTML, barras de estado) y un modo de pensamiento largo que puede extenderse entre 6.000 y 10.000 caracteres. El propio autor advierte en la model card de que esta versión muestra signos de sobreajuste y desaconseja su uso en producción hasta que se corrija.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con cabezal MTP de decodificación especulativa |
| Parámetros totales | 26.895.998.464 (≈26,9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en la configuración de servicio recomendada (`--max-model-len 16384`) |
| Tipos de cuantización | BF16 (este repo), FP8 W8A8, NVFP4, GGUF Q8_0, Q4_K_M, IQ4_XS, Q3_K_M |
| Idiomas soportados | Chino (zh); mantiene el idioma y dialecto del texto de entrada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); GGUF en los repos derivados |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de 27B parámetros, y se afina mediante una combinación de LoRA estratificado con rangos efectivos ajustados por módulo y destilación KL on-policy para el cabezal MTP de decodificación especulativa. El conjunto de entrenamiento es el dataset `v15` (publicado como `beileng/rewrite-v15`), orientado a la reescritura de novelas web chinas con etiquetas de puntuación JEV por frase. La cuantización NVFP4 y las GGUF emplean un conjunto de calibración de cuatro dominios derivado de v15.

La innovación principal es el flujo de trabajo "JEV-driven": el texto de entrada llega con una probabilidad de "cliché de IA" anotada por frase entre corchetes (`【0.xxx】`, generada por el scorer `jevnovel3 0.8B`, o `【NA】` si no hay scorer). El modelo produce primero una cadena de pensamiento de edición que diagnostica fórmulas vacías, calcos del inglés, descomposición mecánica de acciones y problemas de ritmo, y después emite el texto reescrito tras la etiqueta de cierre de pensamiento. Según el autor, esta generación incorpora mejoras específicas en expresión NSFW, preservación de etiquetas HTML y barras de estado, y consistencia multilingüe y dialectal respecto a `rewrite3`.

## Capacidades

- Reescritura estilística de prosa de ficción en chino con preservación de trama, personajes y ambientación.
- Cadena de pensamiento de edición extensa (habitualmente 6.000-10.000 caracteres) con diagnóstico explícito por párrafo.
- Modo de razonamiento largo con etiquetas think y salida estructurada en dos fases (pensamiento y texto final).
- Conservación de formato de front-end: etiquetas HTML, barras de estado y marcado estructural del texto original.
- Mantenimiento de idioma y dialecto de la entrada, incluida consistencia multilingüe.
- Expresión de contenido NSFW (capacidad declarada explícitamente por el autor).
- Decodificación especulativa MTP con `num_speculative_tokens=2` para acelerar la inferencia en vLLM.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Post-procesado de pipelines de generación de novelas web: el modelo se inserta al final de una cadena en la que un LLM generalista produce el borrador y `jevnovel3 0.8B` lo puntúa; `rewrite4-medium` reescribe el resultado para eliminar fórmulas repetitivas antes de la publicación.
- Edición asistida para autores de ficción serializada: el escritor envía capítulos con marcas de cliché y recibe una versión reescrita que respeta el canon y el estilo del personaje, gracias al modo de pensamiento que diagnostica cada párrafo.
- Migración de catálogos de ficción sintética: reescritura masiva de textos generados por modelos anteriores para reducir la detección de autoría artificial en plataformas que penalizan contenido "de IA".
- Preservación de maquetación en publicaciones web: la capacidad de mantener etiquetas HTML y barras de estado permite reescribir el cuerpo del texto sin romper el renderizado del sitio.
- Adaptación de registro y dialecto: normalización de diálogos al registro o variante lingüística objetivo manteniendo coherencia a lo largo de textos largos.
- Investigación sobre detección y mitigación de estilo sintético: el modelo sirve como herramienta experimental para estudiar qué rasgos lingüísticos identifican la prosa generada por LLM y cómo se pueden eliminar mediante edición supervisada.
- Servicio de reescritura por API: con la variante FP8 y MTP k=2 en vLLM, el modelo puede atender peticiones concurrentes de reescritura de capítulos de 2.500-3.000 caracteres con un `max_tokens` de 10.240.

## Benchmarks y rendimiento

El autor publica una ablación de parámetros de muestreo sobre 4 textos reales de alta dificultad (1.259-2.997 caracteres), 6 configuraciones × 3 repeticiones = 72 generaciones, medidas con el scorer JEV (menor es mejor):

| Grupo de muestreo | Configuración | Tasa de truncado | JEV medio ↓ (original 0,1662) | Proporción ≥0,3 ↓ (original 21,1%) |
|---|---|---|---|---|
| Línea base antigua | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3% |
| Solo sin penalización | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1% |
| Penalización ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2% |
| Baja temperatura | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0% |
| **Recomendada** | **t=0,85, p=0,90, k=20, rp=1,00** | **0/12** | **0,1010** | **8,7%** |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La métrica JEV es específica del proyecto y no es comparable con evaluaciones generales.

## Requisitos de hardware

- BF16 (este repositorio): 54,7 GB de pesos; requiere al menos 64 GB de VRAM o descarga por capas en CPU. Recomendado en A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- FP8 W8A8: 30,4 GB; indicado para GPUs de 48 GB o 72 GB (L40S, A6000, H100). Es el peso usado en producción.
- NVFP4: 19,7 GB; requiere GPUs Blackwell (B200, RTX 50xx) y vLLM.
- GGUF Q8_0: 29,0 GB; para 32 GB o más de VRAM o despliegue con gran cantidad de RAM.
- GGUF Q4_K_M: 17,0 GB; cabe en GPUs de 24 GB (RTX 3090, 4090).
- GGUF IQ4_XS: 14,4 GB; opción recomendada por el autor para 16 GB de VRAM (RTX 4060 Ti 16 GB, 4070 Ti Super, etc.).
- Despliegue: vLLM con `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":2}'`, `--kv-cache-dtype fp8` y `--gpu-memory-utilization 0.90`; llama.cpp/Ollama para las GGUF. Con MTP activo en vLLM no se admite `min_p` (devuelve error 400); usar `top_k=20` + `top_p=0.90`.
- No se publican cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor sitúa el modelo en una familia propia (`rewrite3`, `rewrite4-small`, `rewrite4-large`, `rewrite4-fast`) y no ofrece comparaciones con alternativas externas. Los datos de la ablación JEV solo permiten comparar configuraciones de muestreo del mismo modelo, no frente a terceros.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rewrite4-medium (este) | 26,9B denso | 16.384 tokens | Apache 2.0 | BF16, FP8, NVFP4, GGUF |
| rewrite3 | no disponible | no disponible | no disponible | no disponible |
| rewrite4-small (planificado) | ~9B denso (Loop Transformer de SenseTime) | no disponible | no disponible | no publicado |
| rewrite4-fast (planificado) | MoE 35B-A3B sobre Qwen4 | no disponible | no disponible | no publicado |

## Limitaciones y advertencias

- El autor advierte explícitamente de signos de sobreajuste en esta versión: aparecen numerosos errores gramaticales en algunos escenarios y recomienda no usarla todavía en producción.
- El modelo es específico para chino y para la tarea de reescritura de ficción; no es un modelo generalista ni un asistente conversacional.
- Requiere el `INSTRUCTION.txt` exacto de este repositorio. Mezclar el prompt de `rewrite3`, omitirlo o alterarlo degrada gravemente el resultado.
- Es imprescindible mantener `repetition_penalty=1.0`: incluso 1,02 provoca pérdida de palabras, sustituciones extrañas y errores de concordancia y de pronombres.
- Riesgo de truncado en textos largos si `max_tokens` es inferior a 10.240; el propio autor documenta tasas de truncado de hasta 3/12 en configuraciones alternativas.
- Riesgo de alucinación y de alteración de hechos o de la personalidad de los personajes, especialmente con penalizaciones de repetición activas.
- Capacidad NSFW declarada: requiere filtrado y políticas de contenido adecuadas si se despliega en un servicio público.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que conviene verificar.
- No se documentan sesgos específicos más allá de los inherentes al corpus de novelas web chinas y al modelo base.

## Enlaces

- Repositorio Hugging Face (BF16): https://huggingface.co/beileng/rewrite4-medium-bf16
- Dataset de entrenamiento v15: https://huggingface.co/datasets/beileng/rewrite-v15
- Variante FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Variante NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
