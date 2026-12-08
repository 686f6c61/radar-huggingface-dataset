# aikexue170/rewrite3-4b-shorter-fp8

## Resumen

rewrite3-exp-4B es un modelo de lenguaje especializado en la reescritura de textos de ficción web (网文) generados por IA para acercarlos al estilo de la escritura humana. Lo desarrolla el usuario aikexue170 y se distribuye como una versión experimental (exp) previa a la publicación de la versión oficial rewrite3. El modelo parte de la base Qwen3.5-4B, sobre la que se aplica un ajuste supervisado con LoRA que después se fusiona en los pesos.

El problema que aborda es concreto: en la industria de la ficción web abundan los textos generados o reescritos por IA con patrones repetitivos, explicaciones redundantes, paralelismos forzados y exceso de carga emocional que delatan su origen artificial. En lugar de que el autor reescriba manualmente, el modelo hace una primera pasada para devolver el lenguaje a un registro más humano, dejando al autor solo una revisión ligera.

La innovación principal frente a la generación anterior (rewrite2-4b) es un razonamiento en cadena (CoT) entrenado de forma nativa: el modelo analiza primero, frase a frase, qué patrón artificial detecta, su grado de gravedad y cómo piensa corregirlo, y solo después produce el texto reescrito. Esta versión experimental está definida como "modo acortamiento": la salida siempre es más corta que la entrada, con un objetivo de entre 0,4 y 1,0 veces la longitud original y una mediana en torno a 0,7. Los pesos publicados en este repositorio son una cuantización ModelOpt FP8 W8A8 de un solo archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con cabeza MTP para decodificación especulativa |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 W8A8 (ModelOpt); la cabeza MTP se mantiene en bf16 sin cuantizar |
| Idiomas soportados | No disponible (la model card está en chino y el dominio de uso es ficción web en chino) |
| Licencia | No disponible explícitamente; los pesos siguen la licencia de la base Qwen3.5 |
| Formato de pesos | safetensors (cuantización FP8, archivo único) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 4,66 mil millones de parámetros construido sobre Qwen3.5-4B. Sobre esa base se aplica un ajuste supervisado con LoRA que se fusiona en los pesos finales. Además, se entrena por separado una cabeza MTP (multi-token prediction) para decodificación especulativa que queda embebida en los pesos; según la model card alcanza un 72,8 % de acierto top-1 en modo teacher-forced y un accept_proxy del 83,7 %. En esta versión FP8, la cabeza MTP se mantiene en bf16 (excluida de la cuantización mediante la lista de ignore `mtp.*`), por lo que la aceleración por decodificación especulativa sigue disponible.

El entrenamiento se apoya en un corpus de 20.000 textos originales de ficción web humana (tanto SFW como NSFW) seleccionados por su buena acogida en distintas plataformas. A partir de ellos se catalogaron más de 100 patrones de "estilo IA" (a nivel de sintaxis, ritmo, tono, imágenes, transiciones y tendencia a la explicación) y se generaron pares (texto bueno, texto degradado) usando deepseek v4.1 flash 1017 para producir la versión artificial. Un modelo profesor jevnovel3 27B puntuó cada frase del texto degradado con una probabilidad de "frase arruinada", y finalmente gemini 4 argon construyó la cadena de análisis que conecta texto degradado, tipo de patrón, puntuación jevnovel y texto bueno. Esa cadena de razonamiento se usa como CoT de entrenamiento junto con el resultado de la reescritura.

## Capacidades

- Reescritura de ficción web: reorganiza el texto preservando el significado original y eliminando patrones de estilo generado por IA.
- Razonamiento en cadena nativo (etiquetas think): analiza frase a frase antes de reescribir, indicando el tipo de patrón artificial, su gravedad y la estrategia de corrección.
- Modo acortamiento: comprime el texto a entre 0,4 y 1,0 veces la longitud de entrada (mediana ≈ 0,7), aumentando la densidad informativa.
- Integración de puntuaciones externas: acepta una puntuación jevnovel por frase en formato 【0.04】 o 【NA】 para modular la agresividad de la corrección.
- Generalización de longitud: acepta pasajes de varios miles de caracteres sin segmentación previa, aunque el autor recomienda dividir textos muy largos.
- Decodificación especulativa: cabeza MTP embebida que acelera la inferencia en GPUs de gama baja.
- Capacidades multilingües: no disponibles (el dominio y los datos de entrenamiento son en chino).
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.

## Casos de uso

- Preliminar de edición para autores de ficción web: el autor introduce el capítulo con las puntuaciones jevnovel por frase y el modelo devuelve una versión más densa y con menos patrones artificiales, que el autor revisa y pule.
- Limpieza de catálogos generados por IA: editoriales o plataformas con grandes volúmenes de texto sintético pueden pasar los capítulos por el modelo para reducir la huella estilística de la IA antes de publicar.
- Detección y análisis de estilo artificial: la salida de análisis (antes de las etiquetas think) sirve como informe de qué frases y patrones concretos delatan el texto generado.
- Ajuste de densidad narrativa: gracias al modo acortamiento (0,4-1,0×), sirve para comprimir capítulos con relleno y elevar la información por párrafo.
- Compatibilidad con proyectos heredados: al conservar el formato de entrada de la familia rewrite, se puede integrar en pipelines existentes que ya usaban rewrite2-4b sin cambiar el esquema de datos.
- Despliegue en hardware modesto: la cuantización FP8 y la cabeza MTP permiten servir el modelo en una sola GPU con decodificación especulativa, útil para prototipos y herramientas de escritura en local.
- Investigación sobre estilos generativos: el par (texto degradado, texto humano) y la cadena de análisis permiten estudiar qué rasgos concretos distinguen la escritura humana de la generada por IA en ficción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de la cabeza MTP: teacher-forced top-1 del 72,8 % y accept_proxy del 83,7 %.

## Requisitos de hardware

- VRAM estimada: al tratarse de pesos FP8 de un modelo de 4,66B, el peso ocupa en torno a 4,7 GB; con overhead de contexto (hasta 32.768 tokens) y caché KV, se recomienda reservar al menos 8-12 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para producción con contexto completo; RTX 4090 y RTX 3090 para desarrollo.
- GPU de consumo: cabe en GPUs consumer con 8 GB o más (RTX 3060 Ti/4060 Ti en adelante), especialmente con decodificación especulativa MTP activada.
- Despliegue: vLLM >= 0.28 (soporta decodificación especulativa MTP de Qwen3.5), con la configuración `--speculative-config '{"method":"mtp","num_speculative_tokens":2}' --max-model-len 32768 --gpu-memory-utilization 0.85`. También puede servirse con llama.cpp server, que expone la salida de análisis en `reasoning_content` y el texto reescrito en `content`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B (FP8) | 4,66B | 32.768 | Reescritura de ficción web con CoT y modo acortamiento | Base Qwen3.5 | Hugging Face |
| rewrite2-4b | ≈4B | No disponible | Reescritura de ficción web sin CoT | No disponible | Hugging Face (GGUF) |
| Qwen3.5-4B | ≈4B | No disponible | Modelo generalista base | No disponible | Hugging Face |

La comparación con modelos generalistas de tamaño similar no resulta directa porque rewrite3-exp-4B está especializado en una única tarea (reescritura de ficción web en chino) y no publica resultados en benchmarks estándar como MMLU o HumanEval.

## Limitaciones y advertencias

- Versión experimental: el autor indica que la versión oficial de rewrite3 mejorará de forma notable y que esta rama no recibirá más actualizaciones; se recomienda migrar cuando esté disponible.
- Modo acortamiento obligatorio: la salida siempre es más corta que la entrada (0,4-1,0×, mediana 0,7); no es posible conservar la longitud original con esta versión.
- Dependencia de las puntuaciones jevnovel: sin puntuaciones por frase (todo 【NA】), el modelo corrige con menos agresividad y la calidad baja.
- Dominio restringido: entrenado sobre ficción web en chino, incluyendo contenido NSFW; no hay evidencia de buen rendimiento en otros géneros o idiomas.
- Riesgo de alucinación: al reescribir puede alterar detalles del original; conviene revisión humana antes de publicar.
- Sesgos: los datos de entrenamiento provienen de obras seleccionadas por su popularidad en plataformas, lo que puede introducir sesgos de estilo y de contenido.
- Licencia: no disponible explícitamente en el repositorio; los pesos siguen la licencia de la base Qwen3.5, que debe verificarse antes de uso comercial.
- Formato de salida: requiere separar análisis y texto por las etiquetas think (o por el campo `reasoning_content` en llama.cpp server); el parseo incorrecto puede mezclar ambos.
- Parámetros de muestreo: el autor recomienda `temperature=0.9, top_p=0.95, repetition_penalty=1.05, max_tokens=6144`; con `max_tokens` bajo el CoT consume toda la salida y no se genera texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aikexue170/rewrite3-4b-shorter-fp8
- Modelo anterior rewrite2-4b (GGUF): https://huggingface.co/aikexue170/rewrite2-4b-gguf
- Modelo de puntuación jevnovel 0.8B: https://huggingface.co/aikexue170/jev-novel-3-0.8b-fp8
