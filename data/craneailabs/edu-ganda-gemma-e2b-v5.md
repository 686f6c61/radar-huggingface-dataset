# CraneAILabs/edu-ganda-gemma-e2b-v5

## Resumen

EduGanda-Gemma-4-E2B-v5 es un checkpoint experimental de generación de texto en luganda e inglés, desarrollado por Crane AI Labs en el marco de la Proposal 2 de la Fab AI Foundation, financiada por la Gates Foundation. Su objetivo es funcionar como asistente docente sin conexión para profesorado de primaria (grados P1 a P3) en África Oriental: planificar lecciones, practicar fonética, preparar y corregir evaluaciones y redactar mensajes a las familias, con un tamaño que permita ejecutarse en un teléfono.

Técnicamente es un modelo derivado de google/gemma-4-E2B-it mediante un merge SLERP a peso 0,5 entre dos checkpoints propios: v5-Polished (ajuste fino pedagógico seguido de aprendizaje por refuerzo contra bucles, para exactitud numérica y traducción) y v4 (línea entrenada con diccionario, que aporta vocabulario luganda y entrenamiento de estilo instruccional). El resultado es un transformer denso de 5.525.831.235 parámetros reales en safetensors, con licencia Apache 2.0 y pesos en formato safetensors.

Es relevante por tres motivos: demuestra una mejora sustancial en traducción luganda-inglés frente al modelo base (chrF++ de 48,4 frente a 17,6 en luganda→inglés), reduce de forma drástica los bucles de generación sin guardas (10,0 % frente a 70,0 % en ensayos con el base) y se distribuye con una configuración de servicio documentada (tokens de parada y guarda de repetición). No obstante, la calidad del luganda generado sigue siendo baja según la propia evaluación del autor (2,67 sobre 10), por lo que se trata de un artefacto de investigación, no de un producto listo para el aula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Gemma-4-E2B (merge SLERP de dos checkpoints); las 20 últimas capas comparten claves y valores con capas anteriores |
| Parametros totales | 5.525.831.235 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors; no se documentan GGUF ni AWQ) |
| Idiomas soportados | Luganda (lg), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 11,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer decoder-only de la familia Gemma 4. La peculiaridad estructural documentada es que las capas de lenguaje 15 a 34 comparten claves y valores con capas anteriores y nunca leen sus propias proyecciones `k_proj`, `v_proj` ni `k_norm`; por eso `transformers` puede avisar al cargar de tensores no usados o ausentes respecto al padre v4. El merge conserva los valores de v5-Polished para esos tensores y para la cabeza de salida no atada, lo que explica el salto de 5,10 a 5,53 mil millones de parámetros.

El entrenamiento es un pipeline en dos ramas. La rama v5-Polished aplica ajuste fino pedagógico y después aprendizaje por refuerzo orientado a tres objetivos: evitar bucles, obtener exactitud en aritmética y mejorar la traducción. La rama v4 proviene de una línea entrenada con diccionario, que aporta vocabulario luganda y estilo instruccional. Ambas se combinan con SLERP a peso 0,5. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del algoritmo de RL (por ejemplo, si es RLHF, DPO o una variante propia).

Como innovación operativa destacable, la model card especifica los tokens de parada correctos de Gemma 4 (`eos_token_id = [1, 106, 50]`, donde 106 es `<turn|>`) y una guarda de repetición concreta (`repetition_penalty=1.0` y `no_repeat_ngram_size=4`), que en un barrido mantuvo los bucles a cero con 68,3 % de acierto numérico y 70,8 % de adherencia a instrucciones, frente al 60,8 % y 63,3 % de la guarda anterior (1,15 / 3). También advierte de que la plantilla de chat ya inserta `<bos>` y de que hay que tokenizar con `add_special_tokens=False`.

## Capacidades

- Generación de texto conversacional multi-turno en luganda e inglés, con plantilla de chat propia.
- Planificación de lecciones para docentes de primaria (P1 a P3), incluyendo artefactos completos como lecciones, canciones y pasajes.
- Práctica de fonética y ejercicios de lectoescritura.
- Creación y corrección de evaluaciones, con especial atención a la aritmética elemental (72,0 % en 150 problemas retenidos).
- Traducción bidireccional luganda↔inglés (chrF++ 48,4 y 41,9 en MAFAND-MT).
- Redacción de mensajes a familias y comunicación escolar.
- Seguimiento de instrucciones programáticamente verificable (72,3 % en 220 prompts comprobados por programa).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; si existe, no está en la información proporcionada.

## Casos de uso

- Asistente docente sin conexión en teléfono: el modelo está dimensionado explícitamente para ejecutarse en un dispositivo móvil, de modo que un profesor de P1 a P3 puede generar planes de lección y materiales en aulas sin conectividad, en luganda o inglés.
- Preparación de clases de fonética: se le pide un ejercicio completo de sonidos y palabras en luganda; conviene solicitar el artefacto entero en lugar de una respuesta concisa, porque el modelo respeta mucho las instrucciones de brevedad.
- Generación de evaluaciones de aritmética: con 72,0 % de acierto en problemas retenidos, es utilizable como borrador de hojas de ejercicios y claves de corrección, siempre con revisión humana de los resultados.
- Traducción de materiales escolares entre luganda e inglés: con chrF++ de 48,4 en luganda→inglés, sirve para pre-traducir guías y notas para familias, que después un hablante nativo revisa.
- Redacción de comunicaciones a padres y tutores: borradores de circulares y mensajes escolares en luganda, aprovechando el seguimiento del sistema prompt y la ventana conversacional.
- Investigación en adaptación de modelos pequeños a lenguas de bajos recursos: el checkpoint, con sus métricas comparadas contra el base y sus dos ramas de entrenamiento, es un punto de partida reproducible para experimentos de merge y RL en lenguas africanas.
- Evaluación comparativa de técnicas de merge: al publicar resultados de SLERP frente a los padres, permite estudiar el compromiso entre calidad de instrucciones en inglés y fidelidad lingüística en luganda.

## Benchmarks y rendimiento

Resultados declarados por el autor, en modo greedy y sin guardas:

| Medida | v5 | v5-Polished | v4 | Gemma-4-E2B (base) |
|---|---|---|---|---|
| Juez (Gemini 3.7 Flash, media de tres pasadas): todas las instrucciones seguidas, banco de 25 tareas docentes | 74,7 % | 65,3 % | 64,0 % | 81,3 % |
| Juez: calidad de tarea, 0 a 10 | 6,13 | 5,43 | 4,95 | 7,53 |
| Juez: luganda escrito, de las 6 tareas que lo piden | 5 | 5 | 6 | 5 |
| Juez: calidad del luganda, 0 a 10 | 2,67 | 0,50 | 3,90 | 0,28 |
| Adherencia a instrucciones, 220 prompts verificados por programa | 72,3 % | 70,5 % | 63,6 % | 59,1 % |
| Aritmética, 150 problemas retenidos | 72,0 % | 68,7 % | 73,3 % | 48,7 % |
| Traducción MAFAND-MT (1.500 frases), chrF++ luganda→inglés | 48,4 | 47,8 | 48,9 | 17,6 |
| Traducción MAFAND-MT, chrF++ inglés→luganda | 41,9 | 41,5 | 44,1 | 14,6 |
| Bucles sin guarda, 60 prompts de redacción / 60 de ejercicios | 10,0 % / 28,3 % | 5,0 % / 33,3 % | 13,3 % / 41,7 % | 70,0 % / 16,7 % |
| Fab AI Foundation LLPK, luganda / inglés | 76 / 90 | 79 / 88 | 12 / 73 | 62 / 91 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,53 mil millones de parámetros, en bfloat16 el peso ocupa aproximadamente 11,1 GB, por lo que se necesitan alrededor de 12-13 GB de VRAM contando caché de activaciones y contexto. En cuantización de 8 bits bajaría a unos 6 GB y en 4 bits a unos 3-4 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: A100, H100 o L40S para servicio en bfloat16 con concurrencia; RTX 4090 (24 GB) para desarrollo e inferencia en bfloat16 de una sola petición.
- Cabe en GPU de consumo: sí en RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti Super en bfloat16; en tarjetas de 8-12 GB requiere cuantización, no disponible en el repo.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` es la vía documentada. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no haber GGUF no es desplegable directamente en llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El autor solo indica decodificación greedy y el uso de la guarda de repetición `no_repeat_ngram_size=4`, que añade coste de cómputo en la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| EduGanda-Gemma-4-E2B-v5 | 5,53 B | No disponible | Apache 2.0 | Asistente docente luganda/inglés, merge SLERP | Hugging Face, 36 descargas |
| CraneAILabs/edu-ganda-gemma-e2b-v4 | 5,10 B | No disponible | Apache 2.0 | Rama de lenguaje entrenada con diccionario | Hugging Face |
| google/gemma-4-E2B-it | No disponible en la información | No disponible | Términos de Gemma | Modelo base generalista e instruccional | Hugging Face |
| v5-Polished (interno, `a065_polished_v2`) | No disponible | No disponible | No disponible | Rama pedagógica con RL | No publicado como checkpoint independiente |

La comparación interna más informativa es la del propio autor: v5 supera a v4 en adherencia a instrucciones (72,3 % frente a 63,6 %) y en traducción luganda→inglés (48,4 frente a 48,9, prácticamente empatados), pero v4 obtiene mejor chrF++ inglés→luganda (44,1 frente a 41,9) y mejor calidad juzgada de luganda (3,90 frente a 2,67). Frente al base Gemma-4-E2B-it, v5 es claramente superior en traducción y en control de bucles, pero el base gana en las medidas del juez con respuestas largas en inglés (81,3 % frente a 74,7 %). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Errores de contenido en luganda en una minoría de tareas: glosas incorrectas, reglas fonéticas falsas y respuestas en inglés cuando se pide luganda. La calidad juzgada del luganda es de 2,67 sobre 10. Revisar el contenido en luganda antes de usarlo con estudiantes.
- El modelo base, sin ajustar, puntúa más alto en las medidas de instrucciones y calidad del juez porque responde largo y mayoritariamente en inglés; esa ventaja no implica mejor luganda.
- Respuestas demasiado cortas ante un system prompt de "sé conciso": hay que pedir el artefacto completo (lección, canción, pasaje) en lugar de una respuesta breve.
- Bucles de generación sin guarda en algunos prompts de ejercicios (28,3 %); es obligatorio aplicar `repetition_penalty=1.0` con `no_repeat_ngram_size=4`.
- Riesgo de alucinación en contenidos pedagógicos y traducciones no verificado de forma exhaustiva; no hay datos publicados sobre sesgos específicos más allá de los errores lingüísticos señalados.
- Configuración de parada delicada: usar `<end_of_turn>` de Gemma 3 como stop token no funciona porque no existe en el vocabulario de Gemma 4; hay que dejar el `eos_token_id` del `generation_config` o incluir el id 106.
- La plantilla de chat ya inserta `<bos>`; tokenizar con `add_special_tokens=False` para evitar duplicarlo.
- Licencia Apache 2.0 permite uso comercial, pero el autor califica el checkpoint como investigación experimental y recomienda revisión humana del contenido en luganda antes de cualquier despliegue con aprendices.
- Longitud de contexto no documentada: no se puede planificar el diseño de prompts largos o documentos completos sin verificarla empíricamente.
- Sin pesos cuantizados publicados, el despliegue en hardware de gama baja requiere cuantizar por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CraneAILabs/edu-ganda-gemma-e2b-v5
- Modelo padre v4: https://huggingface.co/CraneAILabs/edu-ganda-gemma-e2b-v4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
