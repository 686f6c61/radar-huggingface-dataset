# mikan-research/massive-qwen3-0.6b-grpo-lora

## Resumen

massive-qwen3-0.6b-grpo-lora es un adaptador LoRA de 40 MB que se acopla al modelo base abierto Qwen/Qwen3-0.6B para realizar una tarea estrecha y bien definida: el análisis semántico (semantic parsing) de peticiones dirigidas a un asistente de voz. A partir de una frase como "remind me about the party tomorrow", el modelo produce una salida JSON estructurada con la intención (una de 60 posibles, como calendar_set o transport_taxi) y los slots necesarios para ejecutarla (fecha, hora, lugar, nombre de evento, etc.). Lo desarrolla mikan-research dentro del proyecto abierto Mikan, cuyo objetivo es destilar una capacidad concreta de un modelo grande en uno pequeño y verificar de forma estadísticamente rigurosa que la calidad se mantiene.

El modelo resuelve un problema práctico: los asistentes de voz necesitan convertir lenguaje natural en acciones ejecutables, y hacerlo con un LLM grande resulta caro, lento y obliga a enviar el texto del usuario a servidores de terceros. Este adaptador, sobre un modelo de 0,6 mil millones de parámetros (unas 50 veces menor que el modelo profesor, Qwen3-30B-A3B), permite ejecutar el parser en hardware propio, incluso en una GPU de consumo, manteniendo una precisión prácticamente idéntica a la del modelo grande (64,8 % frente a 64,4 % de coincidencia exacta de frame en el test de MASSIVE en-US).

La relevancia actual reside en su enfoque metodológico: combina destilación de datos generados por un modelo grande, entrenamiento LoRA eficiente y un ajuste posterior con GRPO (Group Relative Policy Optimization) guiado por recompensas hacia las respuestas del profesor. Además, el autor fija de antemano un criterio de aceptación estadístico (no ser más de 3 puntos peor que el profesor con un 95 % de confianza) y lo evalúa sobre un conjunto de test reservado de 2.974 peticiones anotadas por humanos, lo que aporta una trazabilidad poco habitual en adaptadores de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-0.6B); adaptador LoRA de ~40 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no declarada en la model card) |
| Tipos de cuantización | El adaptador se distribuye en safetensors (fp); existen variantes del mismo proyecto en GGUF 4-bit y w4a16 |
| Idiomas soportados | no disponible (entrenado y evaluado sobre MASSIVE en-US, inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA para PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El entrenamiento se realizó en tres fases. Primero, un modelo profesor (Qwen3-30B-A3B, un MoE de 30 mil millones de parámetros totales) respondió a 11.255 peticiones de voz de ejemplo, generando las etiquetas de destilación sin anotación humana manual. Segundo, el modelo pequeño aprendió a reproducir esas respuestas mediante LoRA, entrenando únicamente un adaptador de pequeño tamaño en lugar de todos los pesos, lo que permite entrenar en una sola GPU gratuita. Tercero, se aplicó GRPO: para cada petición el modelo genera varias respuestas candidatas y recibe recompensa según su cercanía a la respuesta del profesor, refinando así la precisión.

La innovación destacable no está en la arquitectura (es un transformer estándar con LoRA) sino en el protocolo de evaluación: antes de entrenar se fijó por escrito una regla de aceptación (el modelo pequeño pasa si, con un 95 % de confianza, es como máximo 3 puntos menos preciso que el profesor), y ambos se evaluaron una sola vez sobre 2.974 peticiones de test con respuestas verificadas por humanos que ninguno había visto. La métrica es de coincidencia exacta de frame: un solo detalle erróneo o ausente invalida toda la respuesta, lo que explica puntuaciones moderadas incluso para el modelo grande. El prompt de inferencia es un mensaje de sistema corto, sin listas de intenciones ni slots, y con el modo de razonamiento (thinking) desactivado.

## Capacidades

- Análisis semántico de intención y slots: convierte una frase en JSON con `intent` (60 clases) y lista de `slots` tipados (fecha, hora, lugar, nombre de evento, tipo de transporte, etc.).
- Generación de texto estructurado en formato JSON directamente consumible por una aplicación.
- Slot filling con extracción literal de valores del enunciado del usuario.
- Clasificación de intención entre 60 categorías del esquema MASSIVE.
- Inferencia con modo de razonamiento desactivado (thinking off), optimizada para respuestas cortas y deterministas.
- No se declaran capacidades de tool calling, agentes multi-paso, visión, audio ni otras tareas generales; el adaptador está especializado en una única tarea.
- Capacidades multilingües: no disponibles; el modelo se entrena y evalúa solo en inglés (en-US).

## Casos de uso

- Asistentes de voz embebidos: el parser traduce la petición hablada (previamente transcrita) a una acción estructurada, ejecutable localmente en el dispositivo sin enviar el texto a la nube, gracias a su tamaño reducido.
- Automatización del hogar: frases como "turn off the kitchen lights at ten" se convierten en JSON con intención y slots que un motor de reglas puede despachar directamente.
- Reservas y transporte: extracción de destino, tipo de transporte y franja horaria ("book me a taxi to leith in half an hour") para integrarse en APIs de reserva.
- Gestión de calendario y recordatorios: identificación de evento, fecha y hora para crear entradas automáticamente en aplicaciones de agenda.
- Enrutado de intenciones en chatbots: clasificación previa de la petición del usuario para dirigirla al flujo conversacional o al backend adecuado, con coste de inferencia mínimo.
- Preprocesado en pipelines de datos: etiquetado masivo de transcripciones de voz con intención y slots para análisis o entrenamiento de otros sistemas, ejecutable en CPU con la variante GGUF del mismo proyecto.
- Base para ajuste fino adicional: al ser un adaptador LoRA sobre un modelo abierto, un equipo puede continuar el entrenamiento con su propio esquema de intenciones y slots en Python con transformers y peft.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Semantic parsing (intención y slots) | MASSIVE en-US, test (2.974 ítems) | Exact frame match | 64,8 % |

Referencia del modelo profesor citada en la model card: 64,4 % en el mismo test. El criterio de aceptación fijado de antemano (no más de 3 puntos por debajo del profesor con 95 % de confianza) se cumple.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA (40 MB) se suma al modelo base Qwen3-0.6B; en precisión completa (fp16/bf16) el conjunto ocupa aproximadamente 1,2-1,5 GB, y menos de 1 GB con cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el modelo base en fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft para el adaptador; para producción existen variantes del mismo proyecto en GGUF 4-bit (llama.cpp, CPU) y w4a16 (vLLM, GPU). También es viable servir el modelo base con TGI o vLLM y cargar el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por petición en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Base | Formato | Exact match (MASSIVE en-US) | Licencia |
|---|---|---|---|---|
| massive-qwen3-0.6b-grpo-lora (este) | Qwen3-0.6B | LoRA, 40 MB | 64,8 % | Apache 2.0 |
| massive-qwen3-0.6b-grpo-gguf | Qwen3-0.6B | GGUF 4-bit, 397 MB | 64,1 % | Apache 2.0 |
| massive-qwen3-0.6b-grpo-w4a16 | Qwen3-0.6B | 4-bit, 850 MB | 63,4 % | Apache 2.0 |
| massive-qwen3-1.7b-grpo-lora | Qwen3-1.7B | LoRA, 70 MB | 65,7 % | Apache 2.0 |
| massive-qwen3-1.7b-grpo-w4a16 | Qwen3-1.7B | 4-bit, 1,97 GB | 65,4 % | Apache 2.0 |
| Qwen3-30B-A3B (profesor) | — | completo | 64,4 % | no disponible en la información |

No se dispone de comparación con otros parsers semánticos de la literatura en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: solo realiza análisis semántico de intención y slots según el esquema MASSIVE; no es un modelo de propósito general y fallará en tareas fuera de dominio.
- Idioma: entrenado y evaluado únicamente en inglés (en-US); el rendimiento en otros idiomas no está caracterizado.
- Precisión moderada en términos absolutos: un 64,8 % de coincidencia exacta implica que aproximadamente una de cada tres peticiones contiene algún error en intención o en algún slot; para producción conviene añadir validación o fallback.
- Riesgo de alucinación en slots: al generar JSON libremente, puede inventar valores no presentes en el enunciado o producir JSON malformado; es recomendable validar la salida contra un esquema.
- Sesgos: no se documentan análisis de sesgo; al derivarse de datos sintéticos generados por un modelo grande, puede heredar sesgos del profesor y del dataset MASSIVE.
- Requiere cargar el modelo base Qwen3-0.6B por separado; el adaptador por sí solo no es autónomo y hay que respetar la licencia del base.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrecen garantías ni soporte; los resultados de benchmarks son declarados por el autor y no verificados de forma independiente.
- El modo de razonamiento debe permanecer desactivado; activarlo puede degradar el formato de salida esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante GGUF 4-bit: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-gguf
- Variante w4a16: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-w4a16
- Variante LoRA sobre 1.7B: https://huggingface.co/mikan-research/massive-qwen3-1.7b-grpo-lora
- Variante w4a16 sobre 1.7B: https://huggingface.co/mikan-research/massive-qwen3-1.7b-grpo-w4a16
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Proyecto Mikan: https://github.com/mikan-research/mikan
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset de destilación: https://huggingface.co/datasets/mikan-research/massive-distill
