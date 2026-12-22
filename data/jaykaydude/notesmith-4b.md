# JayKayDude/Notesmith-4B

## Resumen

Notesmith-4B es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en la generación de notas estructuradas a partir de transcripciones de audio: reuniones, clases, charlas, conversaciones, sesiones de terapia y notas de voz. Lo desarrolla JayKayDude como fine-tuning del modelo TokenRhythm/NeoHorse-1-4B, que a su vez es un post-entrenamiento de Qwen/Qwen3.5-4B.

Su propuesta diferencial es la precisión factual: en lugar de resumir de forma genérica, el modelo está entrenado para conservar nombres, cifras, fechas y términos técnicos tal como aparecen en la transcripción, marcar lo ininteligible con "(unclear)" y abstenerse de inventar contenido no presente en las fuentes. Está pensado para ejecutarse íntegramente en dispositivo (la app iOS Notesmith), lo que motiva la publicación de variantes cuantizadas de 2,4 GB (MLX 4-bit) y 2,7 GB (GGUF Q4_K_M).

La arquitectura es la de Qwen3.5 con 32 capas, de las cuales 8 usan atención completa y 24 usan atención lineal (Gated DeltaNet). El entrenamiento se realizó con ejemplos de hasta 32K tokens, aunque la arquitectura admite hasta 262K. Se publica bajo licencia Apache 2.0 y soporta inglés y, de forma ligera, español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5: 32 capas (8 de atencion completa y 24 de atencion lineal Gated DeltaNet) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens en entrenamiento; la arquitectura admite hasta 262K |
| Tipos de cuantizacion | bf16 safetensors (completa), MLX 4-bit DWQ, GGUF Q4_K_M |
| Idiomas soportados | Ingles; espanol entrenado ligeramente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), MLX, GGUF |
| Modelo base | TokenRhythm/NeoHorse-1-4B (post-entrenamiento de Qwen/Qwen3.5-4B) |
| Modo de razonamiento | Desactivado en todas las tareas (etiquetas think desactivadas) |
| Tamano del repo | 8,4 GB (bf16) |

## Arquitectura y entrenamiento

Notesmith-4B hereda la arquitectura Qwen3.5, un transformer híbrido de 32 capas que combina 8 capas de atención completa con 24 capas de atención lineal basada en Gated DeltaNet. Esta mezcla reduce el coste computacional y de memoria en secuencias largas, lo que resulta coherente con el objetivo de ejecución en dispositivo y con el procesamiento de transcripciones extensas. El modelo se entrenó con ejemplos de hasta 32K tokens, aunque la arquitectura subyacente acepta hasta 262K.

El entrenamiento es un fine-tuning supervisado sobre TokenRhythm/NeoHorse-1-4B, orientado a una tarea muy concreta: convertir transcripciones (y documentos adjuntos opcionales) en notas estructuradas. El autor indica que el modelo se entrenó con un system prompt distinto por tipo de nota (meeting, lecture, talk, conversation, therapy, voice memo y general), y que el razonamiento explícito está desactivado en todas las tareas. No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de notas estructuradas a partir de transcripciones: resumen inicial de una o dos frases, secciones con encabezados cortos y viñetas.
- Extracción de decisiones y de action items con responsable y plazo en el formato `Owner: task (deadline)`.
- Notas de clases y conferencias: conceptos clave con definiciones breves, fórmulas, ejemplos resueltos, énfasis del ponente y tareas con fechas de entrega.
- Notas de voz: síntesis limpia de grabaciones divagantes.
- Fusión de transcripción y fuentes adjuntas (diapositivas, apuntes) sin confundir lo dicho con lo escrito.
- Fidelidad factual: conserva nombres, números, importes, fechas y términos técnicos tal como se dijeron; marca lo ininteligible como "(unclear)".
- Eliminación de ruido conversacional: saludos, charla trivial, muletillas, comprobaciones de grabación y repeticiones.
- Preguntas de seguimiento sobre una nota y edición de selecciones (ampliar, acortar, definir, extraer action items).
- Multilingüe limitado: inglés principal y español entrenado ligeramente.
- No se menciona soporte de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso

- Actas de reunión: el modelo recibe la transcripción turno a turno y devuelve un resumen del resultado principal, los temas tratados en orden, cada decisión con su responsable, las cifras y fechas relevantes, los desacuerdos que influyeron en el resultado y los action items con propietario y plazo. Es adecuado porque el prompt de sistema de tipo "Meeting" está específicamente entrenado para esa estructura.
- Notas de clase y conferencias: a partir de la transcripción de una clase, genera conceptos clave con definiciones breves, fórmulas, ejemplos resueltos, lo que el ponente destacó y los deberes con fecha de entrega, usando el prompt de tipo "Lecture".
- Notas de voz en el móvil: con la variante MLX 4-bit (2,4 GB) o GGUF Q4_K_M (2,7 GB), el modelo cabe en un iPhone o en un portátil modesto y convierte una grabación improvisada en una nota limpia sin salir del dispositivo.
- Apuntes con material de apoyo: cuando hay diapositivas o documentos adjuntos, se concatenan tras una línea `---` con su propio encabezado y el modelo integra ambas fuentes manteniendo separado lo dicho de lo escrito.
- Reuniones con cifras críticas: en contextos de presupuestos, precios o plazos, la conservación literal de números y fechas y el marcado "(unclear)" reducen el riesgo de que un dato inventado llegue a un acta oficial.
- Preguntas y edición posteriores: el modelo puede responder preguntas sobre una nota ya generada y reescribir una selección (ampliar, acortar, definir, extraer action items), lo que permite un flujo de trabajo iterativo sobre el documento.
- Documentación de sesiones de terapia o conversaciones sensibles: existe un prompt de tipo "Therapy" y otro de tipo "Conversation"; la ejecución local evita enviar transcripciones íntimas a servicios en la nube.

## Benchmarks y rendimiento

Evaluación sobre 60 grabaciones reservadas, repartidas entre los siete tipos de nota, con cada nota juzgada a ciegas contra su transcripción por un juez LLM que no sabía qué modelo la había escrito:

| Metrica | NeoHorse-1-4B (base) | Notesmith-4B |
|---|---|---|
| Cobertura de hechos clave | 89,6% | 93,5% |
| Errores por nota | 4,28 | 1,55 |
| Errores graves por nota | 0,82 | 0,18 |
| Afirmaciones inventadas (60 notas) | 81 | 6 |
| Utilidad (1-5) | 3,95 | 4,50 |
| Posicion media (de 4 modelos) | 2,12 | 1,10 |

La cobertura de hechos clave se define como la proporción de hechos de referencia de cada grabación que la nota menciona. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB en bf16 (pesos completos); alrededor de 2,4 GB con MLX 4-bit DWQ y 2,7 GB con GGUF Q4_K_M, más el espacio de la caché KV para el contexto utilizado.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo en bf16 cabe en una GPU de 12-16 GB (por ejemplo, RTX 4080/4090 o A100/H100 con holgura); las variantes cuantizadas caben en GPUs de 4-6 GB.
- Cabe en GPU de consumo: sí. La variante GGUF Q4_K_M (2,7 GB) y la MLX 4-bit (2,4 GB) caben en tarjetas de 4-6 GB y en Apple silicon; el autor indica explícitamente que la variante MLX está pensada para ejecutarse en un iPhone.
- Opciones de despliegue: llama.cpp / llama-server con GGUF, mlx_lm en Apple silicon, y Transformers con safetensors en bf16. El repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Ajustes de generación recomendados: thinking desactivado (`enable_thinking=False`), temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5, hasta 4.096 tokens nuevos (8.192 para grabaciones muy largas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Notesmith-4B | ~4,2B | 32K entrenamiento / 262K arquitectura | Notas estructuradas desde transcripciones, on-device | Apache 2.0 | HF: bf16, MLX 4-bit, GGUF |
| NeoHorse-1-4B (base) | ~4,2B | no disponible | Modelo base del que deriva el fine-tuning | no disponible | HF |
| Notesmith-Lite-1.7B | ~1,7B | no disponible | Variante reducida de la misma familia | no disponible | HF |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Modelo generalista subyacente | no disponible | HF |

En la evaluación del autor sobre 60 grabaciones, Notesmith-4B supera a su modelo base NeoHorse-1-4B en todas las métricas reportadas: cobertura de hechos clave (93,5% frente a 89,6%), errores por nota (1,55 frente a 4,28), errores graves (0,18 frente a 0,82), afirmaciones inventadas (6 frente a 81 en 60 notas) y utilidad (4,50 frente a 3,95). No hay datos comparativos publicados frente a otros modelos de resumen de reuniones.

## Limitaciones y advertencias

- El español está "entrenado ligeramente": la calidad en español puede ser inferior a la del inglés y no está cuantificada en la información disponible.
- El modelo está especializado en una única tarea (notas desde transcripciones); no se ha validado para generación general, código, matemáticas ni razonamiento abierto.
- El modo de razonamiento debe permanecer desactivado (`enable_thinking=False`); usarlo fuera de las condiciones de entrenamiento puede degradar la calidad.
- El modelo depende de un system prompt específico por tipo de nota; usar otro formato de prompt puede reducir la adherencia a la estructura esperada.
- Riesgo de alucinación: aunque el entrenamiento penaliza la invención (6 afirmaciones inventadas en 60 notas frente a 81 del modelo base), el riesgo no es cero, especialmente con transcripciones ruidosas o con nombres propios poco comunes.
- El contexto de entrenamiento es de 32K tokens; transcripciones más largas deben trocearse aunque la arquitectura admita hasta 262K.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (TokenRhythm/NeoHorse-1-4B) y Qwen/Qwen3.5-4B tienen sus propias condiciones que conviene verificar antes de desplegar en producción.
- El modelo tiene 14 descargas y 0 likes en el momento de la consulta: es un lanzamiento reciente con poca validación independiente de la comunidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face (bf16): https://huggingface.co/JayKayDude/Notesmith-4B
- Variante MLX 4-bit DWQ: https://huggingface.co/JayKayDude/Notesmith-4B-MLX-DWQ-4bit
- Variante GGUF: https://huggingface.co/JayKayDude/Notesmith-4B-GGUF
- Variante Lite 1.7B: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B
- Modelo base NeoHorse-1-4B: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
