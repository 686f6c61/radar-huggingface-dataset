# aikexue170/rewrite3-4b-shorter-nvfp4

## Resumen

rewrite3-exp-4B es un modelo de lenguaje especializado en la reescritura de textos de ficción web (网文) generados por IA, con el objetivo de hacerlos parecer escritos por humanos. Lo desarrolla el usuario aikexue170 y se distribuye en Hugging Face como un checkpoint experimental de la tercera generación de la familia rewrite. El modelo parte del底座 Qwen3.5-4B, se afina mediante LoRA SFT y posteriormente se fusiona, incorporando una cadena de pensamiento (CoT) entrenada de forma nativa que analiza cada frase antes de reescribirla.

La tarea concreta que resuelve es la "des-AIGC-ización" de prosa: detecta y elimina más de 100 patrones de estilo generado por IA (frases formulaicas, relleno explicativo, acumulación de paralelismos, exceso emocional) manteniendo el significado original. Esta versión concreta es la variante "shorter" (acortamiento), cuyo objetivo de entrenamiento es comprimir el texto de salida al 0,4-1,0 del original, con mediana en torno a 0,7, ya que el texto humano de referencia es sistemáticamente más denso y breve que el generado por IA.

El checkpoint aquí descrito es una cuantización ModelOpt NVFP4 W4A4 con calibración AWQ, en un único archivo safetensors de 4,2 GB, orientada a minimizar el uso de memoria en GPUs de gama baja. El modelo tiene 4.660.291.072 parámetros totales y una ventana de contexto de 32.768 tokens según la configuración de despliegue recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B), con cabeza MTP para decodificación especulativa |
| Parametros totales | 4.660.291.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según configuración de despliegue recomendada) |
| Tipos de cuantizacion | NVFP4 W4A4 (ModelOpt, calibración AWQ); cabeza MTP en bf16 sin cuantizar |
| Idiomas soportados | no disponible (la model card está en chino y el dominio es ficción web en chino) |
| Licencia | no disponible explícitamente; la model card indica que los pesos siguen la licencia de la base Qwen3.5 |
| Formato de pesos | safetensors (archivo único) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer decoder-only, mediante LoRA SFT seguido de fusión de pesos. La innovación principal es una cadena de pensamiento entrenada de forma explícita: el modelo no emite directamente la reescritura, sino que primero analiza el texto frase a frase (qué patrón de "八股" o estilo formulaico presenta, cuál es su grado de "maldad" o artificialidad, por qué y cómo se va a modificar) y después produce el texto reescrito. El análisis y el cuerpo se separan mediante la etiqueta think de cierre.

Los datos de entrenamiento se construyeron a partir de 20.000 textos humanos de ficción web de buena calidad (tanto SFW como NSFW). Sobre ellos se definieron más de 100 patrones de estilo AIGC (nivel de sintaxis, ritmo, tono, imaginería, transiciones, "explicacionitis") y se generaron pares (texto bueno, texto degradado) usando un modelo generador. A continuación, un modelo profesor de 27B (jevnovel3) puntuó cada frase del texto degradado con una probabilidad de "maldad" (烂完了), y finalmente un modelo de tercera parte encadenó texto degradado, tipo de patrón, puntuación y texto bueno para construir la cadena de análisis que se usó como CoT de entrenamiento. Además, se entrenó por separado una cabeza MTP (multi-token prediction) para decodificación especulativa, integrada en los pesos, con un top-1 teacher-forced del 72,8% y un accept_proxy del 83,7%.

## Capacidades

- Reescritura de prosa de ficción: reorganiza el lenguaje manteniendo el significado original y eliminando patrones de estilo generado por IA.
- Análisis frase a frase previo a la reescritura, con cadena de pensamiento entrenada (no inyectada por prompt).
- Compresión de texto: la variante "shorter" reduce la longitud de salida a entre 0,4 y 1,0 veces la de entrada, con mediana en torno a 0,7.
- Aprovechamiento de puntuaciones externas de artificialidad por frase (formato 【0.04】 o 【NA】) para calibrar la agresividad de la reescritura.
- Generalización de longitud: acepta textos de varios miles de caracteres sin segmentación previa, aunque el autor recomienda segmentar textos muy largos.
- Decodificación especulativa mediante cabeza MTP integrada.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso general: no disponible (la CoT está especializada en análisis de estilo).
- Capacidades multilingües: no disponible; el dominio y los datos son en chino.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Limpieza de manuscritos de ficción web generados por IA: el modelo recibe el texto con puntuaciones de artificialidad por frase y devuelve una versión reescrita más breve y con estilo humano, que el autor revisa y ajusta manualmente. Es el caso de uso central y para el que fue entrenado.
- Preprocesado en plataformas editoriales de webnovel: integrar el modelo en el pipeline de recepción de originales para pasar un primer filtro de estilo antes de la revisión humana, reduciendo el tiempo de edición por capítulo.
- Herramienta de asistencia al autor: editor que muestra el análisis frase a frase (qué patrón se detecta y por qué) junto a la propuesta de reescritura, permitiendo al autor aceptar o rechazar cambios con criterio.
- Detección y corrección de relleno: gracias al objetivo de acortamiento (0,4-1,0 del original), sirve para comprimir capítulos con "agua" (注水) sin perder la trama, útil en serialización con fechas de entrega ajustadas.
- Normalización de estilo en series largas: aplicar el modelo a capítulos escritos por distintos colaboradores o generadores para homogeneizar el registro y eliminar inconsistencias de estilo AIGC.
- Despliegue en GPUs de consumo: la cuantización NVFP4 y la cabeza MTP permiten ejecutar el modelo en tarjetas de gama media-baja con decodificación especulativa, lo que lo hace viable para talleres pequeños o uso individual.
- Compatibilidad con proyectos heredados: al ser un checkpoint "exp" congelado, sirve para reproducir resultados de proyectos antiguos que dependían de esta versión concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas internas de la cabeza MTP: teacher-forced top-1 del 72,8% y accept_proxy del 83,7% para decodificación especulativa. No hay datos de MMLU, HumanEval, GSM8K ni de calidad de reescritura medidos con métricas estándar.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,2 GB en pesos NVFP4 W4A4; con overhead de runtime y caché KV para 32.768 tokens, se puede estimar un consumo en torno a 6-10 GB según lote y longitud de contexto (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el autor orienta esta cuantización a "tarjetas de gama baja"; encaja en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. Para producción con contexto completo y lotes mayores, A100 o H100.
- Cabe en GPU de consumo: sí, gracias a la cuantización NVFP4 y al archivo único de 4,2 GB.
- Opciones de despliegue: vLLM >= 0.28 con soporte de MTP para Qwen3.5 (comando de ejemplo en la model card); llama.cpp server (el autor describe el parseo de los campos `reasoning_content` y `content`); otros motores no están documentados para esta cuantización NVFP4.
- Latencia y throughput: no disponibles. La cabeza MTP está pensada para acelerar la decodificación especulativa en GPUs modestas, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B (este) | 4,66 B | 32.768 | NVFP4 W4A4 | no disponible (hereda Qwen3.5) | Hugging Face, 48 descargas |
| rewrite2-4b | no disponible | no disponible | GGUF disponible | no disponible | Hugging Face (aikexue170/rewrite2-4b-gguf) |
| Qwen3.5-4B (base) | ~4 B | no disponible | múltiples | licencia Qwen3.5 | Hugging Face |

La comparación con modelos de propósito general no es significativa porque rewrite3-exp-4B está especializado en una tarea de nicho (reescritura de estilo de ficción web en chino). Frente a rewrite2-4b, la diferencia principal es la incorporación de CoT entrenada, que mejora la generalización de longitud y elimina la necesidad de segmentar la entrada. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Modelo experimental y congelado: el autor indica que la versión oficial de rewrite3 está próxima y mejora claramente los resultados; esta versión no recibirá actualizaciones.
- Sesgo de longitud: la variante "shorter" siempre produce salidas más cortas que la entrada (0,4-1,0 del original). No es adecuada si se necesita preservar la longitud del texto.
- Dependencia de puntuaciones externas: sin las puntuaciones de artificialidad por frase (formato 【0.04】), el modelo tiende a reescribir con menor agresividad. El flujo óptimo requiere ejecutar además el modelo jev-novel-3-0.8b-fp8.
- Dominio restringido: entrenado sobre ficción web en chino, con contenido SFW y NSFW; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación y de alteración de la trama: al reescribir y comprimir, puede modificar detalles o eliminar información que el autor consideraba relevante; requiere revisión humana.
- Parseo obligatorio de la salida: es necesario separar el análisis del cuerpo mediante la etiqueta think de cierre; si se usa un cliente que no lo hace, la salida mezcla ambas partes.
- Parámetros de muestreo sensibles: con `max_tokens` insuficiente (por debajo de 6144) la CoT puede consumir toda la generación y dejar el cuerpo vacío.
- Licencia: no declarada explícitamente en el repositorio; la model card remite a la licencia de Qwen3.5. Verificar antes de uso comercial.
- Idiomas: no se documenta soporte multilingüe; no se recomienda su uso en castellano sin validación previa.
- Contenido NSFW en los datos de entrenamiento: puede reproducir registros o temas no aptos para todos los públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aikexue170/rewrite3-4b-shorter-nvfp4
- Modelo de puntuación de artificialidad (jev-novel-3-0.8b-fp8): https://huggingface.co/aikexue170/jev-novel-3-0.8b-fp8
- Generación anterior (rewrite2-4b GGUF): https://huggingface.co/aikexue170/rewrite2-4b-gguf
