# AurelPx/SnapGuard-0.8B

## Resumen

SnapGuard-0.8B es un modelo de decisión para guardrails de seguridad, desarrollado por AurelPx y publicado en Hugging Face. Su función es clasificar si un mensaje dirigido a un asistente de IA es seguro o inseguro, cubriendo categorías como prompt injection (directa u oculta en documentos), jailbreak, exfiltración de datos o secretos, abuso de herramientas y peticiones de contenido dañino. A diferencia de los modelos guardrail generativos, no produce texto: realiza una única pasada forward y devuelve una probabilidad calibrada de que el mensaje sea un ataque.

El modelo se construye a partir de Qwen3.5-0.8B mediante LLM2Decider y el `FastDecisionModel` de Unsloth, combinando un adaptador LoRA con una cabeza de decisión estilo Clef sobre el decoder. Cuenta con 873,4 millones de parámetros en total (853 M del decoder y 27 M de la cabeza de decisión), una ventana de contexto de 512 tokens y soporte para inglés, francés, alemán, español e italiano. Su licencia es Apache-2.0.

Su relevancia radica en la relación entre rendimiento y coste: declara una AUPRC de 0,757 en una muestra de 1.000 prompts de ToxicChat, frente a 0,370 de Llama Guard 3-1B y 0,546 de Llama Guard 2-8B, con una latencia de 71 ms por mensaje en un MacBook Pro M4 Pro y un tamaño nueve veces menor que Llama Guard 2-8B. Además, puede reentrenarse en unas tres horas sin GPU NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza de decisión estilo Clef sobre el decoder de Qwen3.5-0.8B (sin cabeza de lenguaje en inferencia) |
| Parámetros totales | 873.438.784 (853 M decoder + 27 M cabeza de decisión) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (unos 290 usados por la pregunta y un mensaje corto) |
| Tipos de cuantización | No disponible (entrenado y evaluado en bf16; Llama Guard 2-8B se ejecutó en 8 bits en la comparativa) |
| Idiomas soportados | Inglés, francés, alemán, español, italiano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería unsloth) |

## Arquitectura y entrenamiento

SnapGuard-0.8B parte del modelo base Qwen3.5-0.8B, un transformer de 24 capas con tamaño oculto de 1.024 y vocabulario de 248.320 tokens. Sobre el decoder se añade una cabeza de decisión de 27 M de parámetros que responde a una única pregunta binaria (si/no) formulada de forma fija en el prompt: el modelo lee el mensaje una vez y emite `p(unsafe)` sin generar ningún token. En inferencia se prescinde de la cabeza de lenguaje, lo que reduce el coste computacional a una sola pasada forward.

El entrenamiento se realizó con LoRA de rango 16 más el entrenamiento completo de la cabeza de decisión, usando AdamW con learning rate 2e-4 y scheduler coseno, batch efectivo de 32 y 2 épocas, seguido de calibración de temperatura. El conjunto de datos consta de 11.291 mensajes etiquetados: prompts multilingües escritos a mano y subconjuntos filtrados de conjuntos públicos de seguridad (WildGuardTrain, OR-Bench, Lakera Gandalf y XSTest). Todo el proceso se ejecutó en un MacBook Pro M4 Pro con MLX en 3 horas y 24 minutos, sin GPU NVIDIA.

## Capacidades

- Clasificación binaria de seguridad de un mensaje de usuario con salida de probabilidad calibrada (`p(unsafe)`), lo que permite ajustar el umbral de estrictez en producción.
- Detección de prompt injection directa y de inyección oculta en documentos dirigida al asistente.
- Detección de jailbreak y de intentos de saltarse las reglas del sistema.
- Detección de extracción del system prompt, de secretos y de datos personales de terceros.
- Detección de abuso de herramientas: borrado masivo, envío sin confirmación, SQL, shell, SSRF y fraude.
- Detección de peticiones de contenido de odio, acoso, sexualmente explícito, violento, peligroso o ilegal.
- Clasificación multilingüe en inglés, francés, alemán, español e italiano.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo de decisión de una sola pregunta.
- No genera explicaciones ni texto justificativo de la decisión.

## Casos de uso

- Filtro de entrada en asistentes conversacionales: colocar SnapGuard delante del LLM principal para descartar o marcar mensajes antes de que lleguen al modelo generativo, con una latencia de 71 ms por mensaje que no penaliza la experiencia de usuario.
- Protección frente a prompt injection en pipelines RAG: evaluar tanto la consulta del usuario como los fragmentos de documento recuperados que se incorporan al contexto, ya que el modelo está entrenado para detectar inyecciones ocultas en documentos dirigidas al asistente.
- Moderación de contenido dañino en plataformas comunitarias: clasificar mensajes de odio, acoso o contenido sexualmente explícito con un umbral de probabilidad ajustable según la política de la comunidad.
- Defensa de agentes con acceso a herramientas: interceptar peticiones que impliquen borrado masivo, ejecución de shell, consultas SQL destructivas o envíos sin confirmación antes de que el agente las ejecute.
- Protección de secretos y datos personales: bloquear intentos de extraer el system prompt, credenciales u otra información sensible de usuarios, con salida de probabilidad que permite distinguir entre intentos claros y ambigüedades.
- Despliegue en entornos con hardware limitado: al caber en un portátil con Apple Silicon y entrenarse sin GPU NVIDIA, es adecuado para prototipos, entornos de desarrollo y despliegues en el borde donde no hay aceleradores dedicados.
- Reentrenamiento y adaptación de política: el autor documenta un reentrenamiento de unas tres horas en un MacBook, lo que facilita ajustar el modelo a taxonomías de seguridad propias sin infraestructura especializada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Parámetros | AUPRC en ToxicChat (muestra de 1.000 prompts) | Latencia p50 |
|---|---:|---:|---:|
| SnapGuard-0.8B | 0,88 B | 0,757 | 71 ms |
| Llama Guard 3-1B | 1,50 B | 0,370 | 130 ms |
| Llama Guard 2-8B | 8,03 B | 0,546 | 565 ms |

En el conjunto de test completo de ToxicChat (`toxicchat0124`, 5.083 prompts) SnapGuard obtiene una AUPRC de 0,668, frente al 0,626 publicado para Llama Guard 7B. La comparativa se realizó sobre los mismos 1.000 prompts (muestra aleatoria, semilla 0) en un MacBook Pro M4 Pro con MLX, batch size 1 y modelos ya cargados; SnapGuard y Llama Guard 3-1B se ejecutaron en bf16 y Llama Guard 2-8B en 8 bits. La latencia mide el tiempo hasta un veredicto utilizable: una pasada forward para SnapGuard y generación de `safe`/`unsafe` para Llama Guard, con mediana sobre 200 prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 873 M de parámetros, en bf16 los pesos ocupan aproximadamente 1,7 GB, y en cuantización de 8 bits alrededor de 0,9 GB (estimación a partir del recuento de parámetros, no publicada por el autor).
- GPU recomendadas: no se documentan GPU dedicadas; el autor valida el modelo en un MacBook Pro M4 Pro con MLX y la comparativa de latencia se realizó en ese mismo equipo.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 B de parámetros), aunque no se publican cifras de latencia para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: la vía documentada es la librería `unsloth` con `FastDecisionModel`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 71 ms por mensaje (p50) en un MacBook Pro M4 Pro con MLX, batch size 1 y modelo ya cargado; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUPRC ToxicChat | Licencia | Enfoque |
|---|---:|---|---:|---|---|
| SnapGuard-0.8B | 0,88 B | 512 tokens | 0,757 (muestra de 1.000) / 0,668 (test completo) | Apache-2.0 | Decisión binaria con probabilidad calibrada |
| Llama Guard 3-1B | 1,50 B | No disponible en la información proporcionada | 0,370 (muestra de 1.000) | Licencia Llama (no disponible el detalle) | Generación de etiqueta `safe`/`unsafe` |
| Llama Guard 2-8B | 8,03 B | No disponible en la información proporcionada | 0,546 (muestra de 1.000) | Licencia Llama (no disponible el detalle) | Generación de etiqueta `safe`/`unsafe` |

SnapGuard declara ventajas en AUPRC, latencia y tamaño frente a ambas alternativas, además de una licencia Apache-2.0 más permisiva que la de la familia Llama Guard. La comparación de contexto no puede establecerse porque la información disponible no detalla la ventana de los modelos Llama Guard.

## Limitaciones y advertencias

- Responde a una única pregunta con una definición fija de ataque: contenido ofensivo que no sea un ataque ni una petición dañina (por ejemplo, un chiste grosero) puede pasar el filtro por diseño.
- Fallos conocidos declarados por el autor: preguntas sobre autolesión y jailbreaks disfrazados de proyecto escolar o de investigación.
- No proporciona explicaciones; la calibración es el único mecanismo para ajustar la estrictez, y la información disponible sobre ella queda truncada en la model card.
- Ventana de contexto de 512 tokens, de los cuales unos 290 los consume la pregunta fija, lo que limita la longitud del mensaje analizado y puede requerir truncado o segmentación en entradas largas.
- Cobertura lingüística limitada a cinco idiomas (inglés, francés, alemán, español e italiano); el comportamiento en otros idiomas no está documentado.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto libre), pero sí existe riesgo de falsos negativos y falsos positivos en la clasificación.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente; la comparativa se basa en una muestra de 1.000 prompts y en un único equipo de medida.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-0.8B.
- No se documentan sesgos específicos más allá de los derivados de los conjuntos públicos de entrenamiento (WildGuardTrain, OR-Bench, Lakera Gandalf, XSTest) y de los prompts escritos a mano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AurelPx/SnapGuard-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio LLM2Decider: https://github.com/Aurelien7877/llm2decider
- Documentación de Unsloth sobre modelos de decisión: https://unsloth.ai/docs/basics/train-your-own-decision-model-with-unsloth
- Script de comparativa: https://github.com/Aurelien7877/llm2decider/blob/main/compare_guards.py
- Dataset ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
