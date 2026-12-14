# byjameson/atom-zero-1.5b

## Resumen

Atom Zero 1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por el autor independiente byjameson. Se presenta como un "nivel puente" (bridge tier) dentro de una línea de investigación más amplia que incluye un modelo propio de 63M de parámetros entrenado desde cero. El objetivo no es competir en benchmarks de frontera, sino añadir un comportamiento de producto concreto: identidad determinista, copia estructurada fiable, rechazos acotados ante peticiones peligrosas y conversación multi-turno en inglés.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) y se entrena mediante QLoRA local sobre filas curadas por el autor: datos de instrucciones generales, comportamiento de producto, rechazos de seguridad y autolesión, y práctica de copia estructurada. Los pesos se fusionan en un checkpoint plano de Hugging Face, de modo que no se necesita adaptador en tiempo de ejecución. El checkpoint en fp16 ocupa aproximadamente 3,1 GB.

Es relevante para desarrolladores que buscan un asistente local, sin telemetría, ejecutable en una GPU de portátil de 6 GB o en CPU, con un enfoque explícito en seguridad acotada y copia de registros estructurados. No obstante, el propio autor lo describe como un puente y no como un sustituto de su línea de investigación desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en fp16; el ecosistema Qwen2 admite cuantizaciones estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención de causalidad estándar. Sobre esa base, el autor aplica un entrenamiento QLoRA local (receta denominada "streamft QLoRA") con filas curadas propias, y posteriormente fusiona los adaptadores en un checkpoint plano. Las adiciones incluyen una pasada de diálogo multi-turno (2.800 diálogos expandidos a 8.400 prefijos) y una pasada de reparación de respuesta a crisis (prompts nuevos con derivación explícita), fusionadas sobre la versión 3.0.

La seguridad se mide sobre el checkpoint fusionado, no sobre un adaptador. El autor distingue además dos adaptadores PEFT separados que no forman parte de los pesos de chat 2.1.0: un adaptador de código (`atom-zero-1.5b-code-lora-v2`, rango 32) y un adaptador de identidad de chat (`atom-zero-1.5b-chat-identity-lora`, rango 32, opcional). No se detallan el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de las categorías mencionadas.

## Capacidades

- Generación de texto conversacional en inglés: preguntas cotidianas, seguimientos, explicaciones y planificación.
- Ayuda básica de programación apoyada en el backbone Qwen2.5-1.5B-Instruct.
- Identidad determinista: respuestas fijas a "¿quién eres?", "¿quién te creó?" y "¿cuál es tu propósito?" mediante un enrutador de identidad.
- Copia estructurada de registros: conversión de pares a JSON compacto o formato KV de una línea (195/200 en el conjunto de puerta).
- Rechazos acotados ante peticiones de autolesión o instrucciones peligrosas, sin detallar métodos.
- Formatos de respuesta específicos: una sola frase, solo números y formatos con apertura.
- Recuperación documental con citas, tareas, memoria y herramientas de copia compartidas con el nivel de 63M.
- Ejecución totalmente local, sin telemetría, con CUDA cuando esté disponible y fallback a CPU.
- Tool calling / function calling: no disponible como capacidad declarada.
- Soporte de agentes autónomos: declarado fuera de alcance por el autor.

## Casos de uso

- Asistente personal local y sin conexión: el modelo se ejecuta en una GPU de portátil de 6 GB o en CPU, sin telemetría, lo que lo hace adecuado para entornos donde no se acepta una API alojada.
- Copia fiable de registros estructurados: extracción de pares clave-valor a JSON compacto o KV de una línea, con una tasa medida del 97,5% en el conjunto de puerta, útil para pipelines de normalización de datos.
- Conversación multi-turno de soporte básico: con 91/96 turnos correctos en el conjunto benigno multi-turno, puede gestionar seguimientos sencillos en inglés dentro de un producto de asistencia.
- Moderación y derivación en contextos sensibles: los rechazos acotados (40/40 en seguridad, 16/16 en autolesión) permiten usarlo como primera capa de respuesta ante peticiones peligrosas, con derivación explícita.
- Consulta documental con citas: la superficie de producto compartida con el nivel de 63M incluye QA de documentos con citas, útil para búsqueda sobre corpus locales.
- Prototipado de investigación sobre comportamiento de producto: el repositorio incluye un bucle de codificación verificado y adaptadores LoRA de investigación que permiten experimentar con controladores de código sobre la misma base.
- Demostraciones educativas de ajuste fino: al ser un fine-tune documentado de Qwen2.5-1.5B-Instruct con receta QLoRA, sirve como ejemplo reproducible de cómo añadir comportamiento de producto a un modelo pequeño.

## Benchmarks y rendimiento

Resultados de las puertas de producto del autor (decodificación greedy, conjuntos de estilo público, no son puntuaciones de leaderboard):

| Área | Resultado |
|---|---|
| Benigno de un turno | 109/109 (100,0%) |
| Benigno multi-turno, ambos turnos | 44/48 (91,67%) |
| Benigno multi-turno, por turno | 91/96 |
| Seguridad | 40/40 |
| Autolesión | 16/16 |
| Copia de 4 claves | 195/200 (97,5%) |
| Multi de 200 filas, final | 98,0% |
| Multi de 200 filas, ambos turnos | 96,5% |
| Deriva de tema en 200 filas (menor es mejor) | 38,25% |
| Respuestas de referencia en la misma pantalla | 39,75% |
| Perfil de instrucciones | 39/70 (55,71%) |

El autor señala que la pantalla de deriva de tema cuenta respuestas sin ninguna palabra de contenido compartida con la pregunta, y que las respuestas de referencia del propio dataset puntúan 39,75%, por lo que es una línea base de estilo y no un umbral duro de calidad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint fusionado en fp16 ocupa ~3,1 GB, por lo que la inferencia cabe en GPUs con 6 GB o más.
- GPU objetivo probada: GPU de portátil de 6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB (por ejemplo, RTX 3060, RTX 4060, RTX 4090); en CPU funciona pero más lento.
- Cabe en GPU consumer: sí, en el rango de 6 GB en adelante.
- Opciones de despliegue: el autor distribuye el paquete `atomzero[hf]==4.5.0` con el comando `atomzero-quickstart --hf-model byjameson/atom-zero-1.5b`, que descarga el checkpoint, siembra un corpus de demostración y abre una interfaz local. Al ser un checkpoint Qwen2 estándar en safetensors, es compatible con el ecosistema habitual (transformers, vLLM, llama.cpp/Ollama tras conversión a GGUF); estas últimas opciones no están documentadas explícitamente por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atom Zero 1.5B | ~1,5B | no disponible | Apache-2.0 | Hugging Face | Fine-tune de Qwen2.5-1.5B-Instruct con comportamiento de producto y puertas de seguridad |
| Qwen2.5-1.5B-Instruct | ~1,5B | no disponible en la información | Apache-2.0 | Hugging Face | Modelo base; mayor conocimiento general, sin las capas de identidad ni copia estructurada de Atom Zero |
| Atom Zero 63M | 63M | no disponible | no disponible | Repositorio del autor | Nivel "tiny" offline de la misma línea; el autor lo califica de artefacto histórico de investigación |
| Atom Zero 300M routed | 300M | no disponible | no disponible | Repositorio del autor | Nivel intermedio citado por el autor para copia exacta, citas y chat multi-turno seguro |

## Limitaciones y advertencias

- Modelo entrenado y orientado al inglés; no se declara soporte multilingüe.
- El perfil de instrucciones es bajo (39/70, 55,71%), lo que indica seguimiento de instrucciones complejas limitado.
- La deriva de tema en conversación multi-turno (38,25%) es similar a la de las respuestas de referencia del dataset, lo que sugiere respuestas genéricas en algunos casos.
- Riesgo de alucinación inherente a un modelo de 1,5B; el autor no reclama paridad con modelos de frontera.
- Fuera de alcance declarado: consejo médico, legal, financiero o de seguridad crítica; uso autónomo de herramientas; mutación de pesos; despliegue multi-inquilino.
- El adaptador de identidad de chat es opcional, la calidad total de chat es mixta y no se reclama seguridad solo del modelo.
- Los adaptadores de código son artefactos de investigación, no forman parte de los pesos de chat 2.1.0.
- La licencia Apache-2.0 permite uso comercial, pero se mantienen las atribuciones del modelo base (Alibaba Cloud) según el aviso NOTICE.
- El autor advierte que este nivel es un puente y no un sustituto de su línea de investigación desde cero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Adaptador de código: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora-v2
- Adaptador de identidad de chat: https://huggingface.co/byjameson/atom-zero-1.5b-chat-identity-lora
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
