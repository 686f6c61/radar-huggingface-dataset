# beileng/rewrite4-medium-fp8

## Resumen

rewrite4-medium-fp8 es un modelo de lenguaje especializado en la reescritura de novelas web chinas para eliminar el "sabor a IA" de los textos generados por otros modelos. Lo desarrolla el autor independiente beileng sobre la base de Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros, y se distribuye en formato FP8 (W8A8) con un tamaño de 30,4 GB. Su función no es crear ni continuar ficción, sino recibir un texto ya generado, diagnosticar sus problemas de estilo (clichés, calcos de traducción, ritmo, descomposición artificial de acciones) y devolver una versión reescrita que conserve la trama y los personajes pero suene natural.

La arquitectura subyacente es un transformer denso de Qwen3.8-27B con 26.895.998.464 parámetros totales, ajustado mediante LoRA por capas con rango efectivo modulado por módulo sobre el dataset v15 (publicado como beileng/rewrite-v15). Incorpora una cabeza de decodificación especulativa MTP (multi-token prediction) reentrenada mediante destilación KL on-policy, lo que permite acelerar la inferencia con vLLM usando `qwen3_5_mtp` con 2 tokens especulativos. El contexto de entrenamiento e inferencia recomendado es de 16.384 tokens con `max_tokens` de salida de 10.240.

Es relevante ahora porque ataca un problema muy concreto del ecosistema de generación de ficción en chino: la uniformidad estilística de los modelos generalistas. La model card advierte explícitamente de que esta versión concreta muestra signos de sobreajuste y produce errores gramaticales en algunos escenarios, por lo que el autor recomienda no usarla todavía en producción. Es, por tanto, una instantánea de investigación más que un artefacto estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) con cabeza MTP de decodificación especulativa |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (configuración de servicio recomendada) |
| Tipos de cuantizacion | FP8 W8A8 (este repo); BF16, NVFP4, GGUF Q8_0, IQ4_XS, Q4_K_M en otros repos de la familia |
| Idiomas soportados | Chino (zh); mantiene el idioma y dialecto del texto de entrada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8, producido con NVIDIA ModelOpt) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parámetros, y se ajusta con una estrategia de LoRA estratificada en la que el rango efectivo se define por módulo según su relevancia en la tarea de reescritura. El entrenamiento se realizó sobre el dataset v15, dividido en cuatro dominios y publicado abiertamente, con un formato de entrada muy específico: el texto original va precedido por la instrucción completa de `INSTRUCTION.txt` y cada frase lleva una puntuación de probabilidad de "estilo IA" entre corchetes, generada por el clasificador jevnovel3 0.8B (o `【NA】` si no se dispone de él). La salida sigue el patrón de un razonamiento de edición seguido de la etiqueta de cierre think y el texto reescrito.

La innovación técnica más destacable es la cabeza MTP de predicción multi-token, reentrenada mediante destilación KL on-policy para servir como decodificador especulativo compatible con vLLM (`method: qwen3_5_mtp`, `num_speculative_tokens: 2`). El autor realizó una ablación controlada de 72 generaciones sobre cuatro textos reales de 1.259 a 2.997 caracteres para fijar los parámetros de muestreo, concluyendo que la penalización por repetición debe permanecer en 1.0 (incluso 1.02 provoca pérdida de caracteres y errores de concordancia) y que conviene usar `top_k=20` con `top_p=0.90` porque vLLM no admite `min_p` cuando la decodificación especulativa está activa.

## Capacidades

- Reescritura de ficción en chino con preservación de trama, personajes y ambientación.
- Generación de un razonamiento de edición previo (etiquetas think) que diagnostica clichés, calcos, ritmo y descomposición de acciones.
- Eliminación de estilo "IA" medible mediante el clasificador JEV: en la ablación del autor baja la puntuación media de 0,1662 a 0,1010 y la proporción de fragmentos con puntuación ≥0,3 del 21,1% al 8,7%.
- Especialización en contenido NSFW, según declara la model card.
- Preservación de formato frontend: mantiene sin pérdida barras de estado, etiquetas HTML y marcado del texto original.
- Consistencia multilingüe y de dialectos: conserva el idioma y el registro del texto de entrada.
- Procesamiento de textos largos: ventana de 16.384 tokens y salidas de hasta 10.240 tokens, suficiente para originales de 2.500 a 3.000 caracteres más su reescritura.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Limpieza de manuscritos generados por LLM en pipelines editoriales de novela web: el modelo recibe el texto marcado con puntuaciones JEV y devuelve una versión con menos fórmulas repetitivas, integrándose como etapa previa a la revisión humana.
- Investigación sobre estilometría y detección de texto sintético: el par formado por el clasificador jevnovel3 y este reescritor permite construir conjuntos de datos de pares "texto IA / texto humanizado" para estudiar qué rasgos estilísticos sobreviven a la reescritura.
- Evaluación de técnicas de alineación estilística: el dataset v15 y las ablaciones publicadas sirven como referencia reproducible para comparar LoRA estratificado frente a fine-tuning completo en tareas de estilo.
- Prototipado de asistentes de escritura para autores chinos: con la ventana de 16K tokens puede procesar un capítulo completo y devolver diagnóstico y reescritura en una sola pasada.
- Despliegue local con cuantización IQ4_XS en GPUs de 16 GB para experimentación sin infraestructura de datacenter, usando llama.cpp u Ollama.
- Servicio de inferencia a escala con vLLM y decodificación especulativa MTP k=2 sobre GPUs de 48 GB o 72 GB, aprovechando el formato FP8 W8A8 como peso principal de producción del autor.
- Conservación de maquetación en plataformas de publicación: la preservación de etiquetas HTML y barras de estado permite reescribir contenido sin romper el renderizado del sitio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta una ablación propia de parámetros de muestreo medida con el clasificador JEV sobre cuatro textos:

| Grupo de muestreo | Parámetros | Tasa de truncado | JEV medio (original 0,1662) | Proporción ≥0,3 (original 21,1%) |
|---|---|---|---|---|
| Línea base antigua | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3% |
| Sin penalización | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1% |
| Penalización ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2% |
| Baja temperatura | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0% |
| Recomendado | t=0,85, p=0,90, k=20, rp=1,00 | 0/12 | 0,1010 | 8,7% |

## Requisitos de hardware

- FP8 (este repo): 30,4 GB de pesos; recomendado para GPUs de 48 GB o 72 GB con margen para caché KV en FP8.
- BF16: 54,7 GB de pesos; requiere GPUs de 80 GB (A100, H100) o múltiples GPUs.
- NVFP4: 19,7 GB; exclusivo de GPUs Blackwell con vLLM.
- GGUF IQ4_XS: 14,4 GB; cabe en GPUs consumer de 16 GB (RTX 4060 Ti 16GB, RTX 4070 Ti Super, RTX 4080, RTX 4090) con llama.cpp u Ollama.
- GGUF Q8_0: 29,0 GB; requiere 32 GB de VRAM o más, o despliegue con offload a memoria del sistema.
- Despliegue recomendado: vLLM con `--max-model-len 16384`, `--max-num-seqs 32`, `--gpu-memory-utilization 0.85`, `--kv-cache-dtype fp8` y decodificación especulativa `qwen3_5_mtp` con 2 tokens.
- Variables de entorno necesarias en vLLM: `VLLM_USE_FLASHINFER_SAMPLER=0` y desactivación de los kernels `FlashInferCuteDslNvFp4LinearKernel` y `FlashInferCutlassNvFp4LinearKernel`.
- Latencia y throughput: no disponibles de forma numérica; la decodificación especulativa MTP k=2 está pensada para reducir la latencia frente a decodificación autoregresiva estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-fp8 | 26,9B denso | 16.384 | Reescritura de ficción china, antiestilo IA | Apache 2.0 | Hugging Face, FP8/BF16/NVFP4/GGUF |
| rewrite3 (generación anterior de beileng) | No disponible en la información | No disponible | Misma tarea, sin especialización NSFW ni MTP | No disponible | Hugging Face (familia rewrite) |
| Qwen3.8-27B (modelo base) | 27B denso | No disponible en la información | Modelo generalista de texto | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comunes que permitan una comparación cuantitativa de rendimiento entre estos modelos.

## Limitaciones y advertencias

- El propio autor advierte de signos de sobreajuste en esta versión: aparecen numerosos errores gramaticales en algunos escenarios y recomienda no usarla todavía.
- Modelo de investigación: la model card lo limita a fines de estudio y prohíbe usos ilegales o contrarios a la normativa.
- Especialización NSFW: puede generar contenido para adultos; requiere filtrado y control de acceso en cualquier despliegue público.
- Dependencia estricta del prompt: solo funciona correctamente con el `INSTRUCTION.txt` de este repositorio; mezclar el de rewrite3 o prescindir de él degrada notablemente el resultado.
- Dependencia del clasificador JEV: sin las puntuaciones de jevnovel3 0.8B (o el marcador `【NA】`) la calidad de la reescritura disminuye.
- Penalización por repetición contraindicada: incluso valores de 1,02 provocan pérdida de caracteres, sustituciones extrañas y errores de concordancia de género y de sujeto/objeto.
- Riesgo de truncado en textos largos: es necesario configurar `max_tokens` en 10.240 para originales de 2.500 a 3.000 caracteres.
- vLLM con MTP no admite `min_p` (devuelve error 400); hay que usar `top_k` y `top_p`.
- Idioma: el modelo está entrenado para chino y conserva el idioma de entrada, pero no hay evidencia de calidad en otros idiomas.
- Riesgo de alucinación y de alteración de hechos o de la personalidad de los personajes, documentado en la ablación del autor con penalizaciones mal configuradas.
- Licencia Apache 2.0 permite uso comercial, pero la advertencia de sobreajuste desaconseja producción sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-fp8
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
