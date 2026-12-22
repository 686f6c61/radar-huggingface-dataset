# JayKayDude/Notesmith-4B-GGUF

## Resumen

Notesmith-4B-GGUF es la versión cuantizada en formato GGUF (Q4_K_M) de Notesmith-4B, un modelo de lenguaje de 4.205.751.296 parámetros (~4,2 B) desarrollado por JayKayDude y especializado en la generación de notas estructuradas a partir de transcripciones de reuniones, clases, charlas, conversaciones y memorandos de voz. Deriva de TokenRhythm/NeoHorse-1-4B, que a su vez es un post-entrenamiento de Qwen/Qwen3.5-4B, y se distribuye bajo licencia Apache 2.0.

El modelo está diseñado para ejecutarse íntegramente en dispositivo (on-device), incluido un iPhone mediante la aplicación Notesmith, con un peso de 2,7 GB en el repositorio GGUF. Su propuesta diferencial no es la generación de texto generalista, sino la extracción fiel de hechos: nombres, cifras, fechas y términos técnicos tal como se dijeron, con instrucciones explícitas de no inventar contenido y marcar como "(unclear)" lo ininteligible.

Es relevante ahora porque cubre un nicho concreto —resumen de reuniones y apuntes con trazabilidad factual— en un tamaño que cabe en memoria de móvil y portátil, con contexto de entrenamiento de hasta 32K tokens y una arquitectura híbrida que reduce el coste de atención en secuencias largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida: 32 capas, 8 de atención completa y 24 de atención lineal (Gated DeltaNet) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens en entrenamiento; la arquitectura admite hasta 262K |
| Tipos de cuantizacion | Q4_K_M (GGUF); también existe versión MLX 4-bit DWQ y bf16 safetensors |
| Idiomas soportados | Inglés; español entrenado ligeramente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, 2,7 GB); safetensors bf16 (8,4 GB) y MLX 4-bit (2,4 GB) en repos separados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 de su cadena de ascendencia (Qwen/Qwen3.5-4B → TokenRhythm/NeoHorse-1-4B → Notesmith-4B). Se trata de un transformer híbrido de 32 capas en el que 8 capas emplean atención completa y 24 usan atención lineal basada en Gated DeltaNet, lo que reduce el coste computacional y de memoria en contextos largos respecto a un transformer de atención completa convencional. El contexto de entrenamiento alcanza ejemplos de hasta 32K tokens, aunque la arquitectura soporta ventanas de hasta 262K.

El post-entrenamiento se orientó a una tarea muy acotada: convertir transcripciones (con turnos de hablante por línea) y documentos adjuntos opcionales en notas estructuradas con resumen inicial, secciones temáticas, decisiones, elementos de acción con responsable y plazo, y conceptos clave con definiciones. El prompt de sistema varía según el tipo de grabación (meeting, lecture, talk, conversation, therapy, voice memo, general), cambiando únicamente las líneas posteriores a "Recording type". El modo de razonamiento (etiquetas think) está desactivado en todas las tareas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de notas estructuradas a partir de transcripciones: resumen de una o dos frases, encabezados temáticos y viñetas.
- Extracción de decisiones, responsables y elementos de acción con formato `Owner: task (deadline)`.
- Apuntes de clases y conferencias: conceptos clave con definiciones breves, fórmulas, ejemplos resueltos y tareas con fecha de entrega.
- Síntesis de memorandos de voz divagantes en una nota limpia.
- Combinación de transcripción y fuentes adjuntas (diapositivas, documentos) sin mezclar lo dicho con lo escrito.
- Fidelidad factual: conserva nombres, números, importes, fechas y términos técnicos tal como se pronunciaron; marca lo ininteligible como "(unclear)".
- Preguntas de seguimiento sobre una nota y edición de selecciones (ampliar, acortar, definir, extraer acciones).
- Soporte multilingüe limitado: inglés como idioma principal y español con entrenamiento ligero.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión ni audio; el modelo opera sobre texto (transcripciones) únicamente.

## Casos de uso

- Actas de reunión automatizadas: a partir de la transcripción con turnos de hablante, el modelo produce decisiones con su autor y elementos de acción con responsable y plazo, gracias al prompt de sistema específico de tipo "Meeting" y a su contexto de 32K tokens.
- Apuntes de clase y conferencias: procesa transcripciones de hasta 32K tokens para extraer conceptos clave, fórmulas y ejemplos resueltos, además de tareas con fecha de entrega, usando el prompt de tipo "Lecture".
- Notas de memorandos de voz: convierte una grabación larga y desordenada en una nota breve y limpia, filtrando saludos, charla trivial y repeticiones según las instrucciones del sistema.
- Documentación de reuniones con material de apoyo: combina la transcripción con documentos adjuntos (por ejemplo, un PDF de planificación) separados tras una línea `---`, manteniendo la distinción entre lo dicho y lo escrito.
- Asistente de notas en dispositivo móvil: con la cuantización Q4_K_M de 2,7 GB, el modelo cabe en memoria de un iPhone y se integra en la aplicación Notesmith para procesar grabaciones sin enviar datos a la nube.
- Preguntas y edición sobre notas existentes: permite responder consultas sobre una nota generada y reescribir selecciones (ampliar, acortar, definir, extraer acciones) dentro del flujo de la aplicación.
- Procesamiento local en portátiles sin GPU dedicada: la versión GGUF se ejecuta con llama.cpp o llama-server con `-c 32768`, adecuada para equipos con 8 GB de RAM o más.

## Benchmarks y rendimiento

Evaluación sobre 60 grabaciones reservadas (held-out) repartidas entre los siete tipos de nota, con cada nota juzgada a ciegas por un juez LLM que desconocía el modelo autor:

| Métrica | NeoHorse-1-4B (base) | Notesmith-4B |
|---|---|---|
| Cobertura de hechos clave | 89,6 % | 93,5 % |
| Errores por nota | 4,28 | 1,55 |
| Errores graves por nota | 0,82 | 0,18 |
| Afirmaciones inventadas (60 notas) | 81 | 6 |
| Utilidad (1–5) | 3,95 | 4,50 |
| Posición media (de 4 modelos) | 2,12 | 1,10 |

La cobertura de hechos clave mide la proporción de hechos de referencia de cada grabación que la nota enuncia (el enunciado completo cuenta como acierto). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,7 GB para la cuantización Q4_K_M (GGUF), 2,4 GB para MLX 4-bit DWQ y 8,4 GB para bf16 safetensors.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 4 GB o más de VRAM puede ejecutar la versión Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 y superiores); también en Apple silicon vía MLX y en iPhone mediante la aplicación Notesmith.
- Opciones de despliegue: llama.cpp / llama-server (GGUF), MLX (Apple silicon), Transformers (bf16) y cualquier runtime compatible con GGUF (por ejemplo, Ollama o vLLM si admite el formato, aunque no se documenta en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de generación recomendados: temperatura 0,7, top-p 0,8, top-k 20, penalización de presencia 1,5, hasta 4.096 tokens nuevos (8.192 para grabaciones muy largas) y razonamiento desactivado (`enable_thinking=False`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Notesmith-4B-GGUF | ~4,2 B | 32K entrenamiento / 262K arquitectura | Notas estructuradas desde transcripciones | Apache 2.0 | GGUF, MLX 4-bit, bf16 |
| NeoHorse-1-4B (base) | ~4 B | no disponible | Modelo base de propósito general | no disponible | Hugging Face |
| Notesmith-Lite-1.7B | ~1,7 B | no disponible | Notas estructuradas, versión reducida | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (origen) | ~4 B | no disponible | Modelo generalista | no disponible | Hugging Face |

En la evaluación interna de la model card, Notesmith-4B supera a su base NeoHorse-1-4B en todas las métricas de calidad de notas (cobertura 93,5 % frente a 89,6 %; errores por nota 1,55 frente a 4,28; afirmaciones inventadas 6 frente a 81 en 60 notas). No hay datos comparativos con modelos de resumen de terceros en la información disponible.

## Limitaciones y advertencias

- El español está entrenado "ligeramente"; la calidad de las notas en español puede ser inferior a la del inglés.
- Riesgo de alucinación reducido pero no nulo: la evaluación reporta 6 afirmaciones inventadas en 60 notas, frente a 81 del modelo base.
- Requiere respetar el formato de prompt de sistema por tipo de nota; usar otro formato puede degradar la calidad de la salida.
- El modo de razonamiento (etiquetas think) debe permanecer desactivado; activarlo no está documentado ni validado.
- El modelo está especializado en notas desde transcripciones y no está pensado para generación de texto generalista, código, matemáticas ni otras tareas fuera de su dominio.
- No hay soporte documentado de tool calling, agentes, visión ni audio; el audio debe transcribirse previamente.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantía; revisar las obligaciones de la licencia en producción.
- El repositorio tiene un número muy bajo de descargas (22) y likes (0) en el momento de la consulta, por lo que la validación comunitaria es escasa.
- No se han publicado datos de latencia, throughput ni requisitos de hardware detallados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/JayKayDude/Notesmith-4B-GGUF
- Modelo completo (bf16 safetensors): https://huggingface.co/JayKayDude/Notesmith-4B
- Versión MLX 4-bit DWQ: https://huggingface.co/JayKayDude/Notesmith-4B-MLX-DWQ-4bit
- Versión Lite 1.7B: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B
- Modelo base NeoHorse-1-4B: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Modelo de origen Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
