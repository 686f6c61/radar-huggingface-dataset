# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF es una compilación en formato GGUF, para llama.cpp y sus derivados, del modelo multimodal `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026` de AI2 (Allen Institute for AI), al que el usuario `divinetribe` ha aplicado una ablación direccional ("abliteration") para reducir las negativas a responder. El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration` con 9,7 mil millones de parámetros y entrada de imagen más texto, orientado a tareas de agente y conversación con capacidades de visión.

La relevancia de esta variante radica en dos factores: por un lado, el empaquetado GGUF con cuantizaciones Q4_K_M a Q8_0 permite ejecutar un modelo multimodal de ~9,7B en equipos de consumo, incluidas GPUs con 16 GB de VRAM y Apple Silicon; por otro lado, la abliteration elimina una dirección de rechazo en la capa 21 de 32 sin reentrenamiento, lo que reduce las negativas ante preguntas legales legítimas (de 3/12 a 0/12 en modo sin razonamiento, según el autor) a costa de debilitar el juicio del modelo.

El repositorio concentra los pesos en 30,8 GB y acumula 3.352 descargas desde su creación el 26 de diciembre de 2026. Se distribuye con licencia "other", heredada del modelo base, y requiere el proyector multimodal `mmproj-...-F16.gguf` para el procesamiento de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | 9.197.093.888 (~9,2B segun metadatos del Hub; la model card indica 9,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (tambien existe una build MLX de 4 bits en otro repo) |
| Idiomas soportados | no disponibles |
| Licencia | other (heredada del modelo base `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`) |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base es `Qwen3_5ForConditionalGeneration`, una arquitectura transformer multimodal que combina un decodificador de texto con atención completa y atención lineal (la base de Qwen3.5) y una torre de visión separada, gestionada mediante un proyector multimodal independiente (`mmproj`). El proceso de conversión realizado por `divinetribe` partió de los pesos BF16 en safetensors y utilizó `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp (commit `525dba5`), sin datos de entrenamiento adicionales.

La única modificación respecto al modelo original es la abliteration, aplicada mediante ablación direccional según el método de Arditi et al. ("Refusal in Language Models Is Mediated by a Single Direction"). Se midió un subespacio de rechazo de rango 1 en la capa 21 de 32 a partir de los primeros tokens generados sobre 38 prompts dañinos y 38 inofensivos (con el bloque de razonamiento cerrado), y se proyectó fuera de los embeddings de tokens y de todos los pesos que escriben en el flujo residual: proyecciones de salida de atención, de atención lineal y proyecciones down de MLP y expertos (65 tensores). La torre de visión no se tocó, byte a byte. No hubo ajuste fino ni datos nuevos. El autor advierte que las negativas se reducen, no se eliminan, y que el juicio propio del modelo queda debilitado.

## Capacidades

- Generación de texto conversacional multi-turno en formato de chat.
- Razonamiento con modo de pensamiento (bloque de razonamiento, con etiquetas think) activable o desactivable.
- Procesamiento de imagen más texto (pipeline `image-text-to-text`): descripción de escenas, lectura de texto en imágenes y preguntas sobre contenido visual.
- Aritmética básica y operaciones de un paso (el test oficial acierta 17 × 23 = 391).
- Orientado a tareas de agente (`LitAgent-Single-SFT`), con entrenamiento de tipo SFT para seguir instrucciones.
- Capacidad de rechazo reducida (comportamiento "uncensored") en preguntas legales que los modelos sobreprecavidos suelen declinar.
- Tool calling y function calling: no confirmado en la información disponible.
- Idiomas: no disponibles.

## Casos de uso

- Atención al cliente con imágenes adjuntas: el modelo puede recibir capturas, fotos de producto o documentos escaneados junto con la consulta del usuario y responder en conversación; la build Q4_K_M ocupa 5,8 GB y cabe en GPUs de 16 GB.
- Asistencia en primer auxilio y emergencias sin profesional cercano: la abliteration permite respuestas con pasos concretos ante preguntas legales que otros modelos rechazan; el autor valida 6/6 en escenarios como brazo roto, corte profundo o quedarse atrapado en nieve, aunque no constituye consejo médico.
- Análisis de documentos y formularios en local: extracción de texto e interpretación de capturas mediante la torre de visión y el proyector `mmproj-F16.gguf`, con despliegue en Ollama o llama-server sin conexión a la nube.
- Agente local de código y tareas de escritorio: el repo fuente `nicedreamzapp/claude-code-local` sugiere integración en asistentes locales de programación; el modelo puede servir como backend conversacional para flujos de agente de varios pasos en máquinas sin GPU dedicada (Mac con Metal, CPUs, ROCm o Vulkan).
- Evaluación de modelos multimodal en investigación: la variante abliterada permite estudiar el efecto de la ablación direccional sobre el comportamiento de rechazo con un control directo frente al modelo original (3/12 → 0/12 en el test del autor).
- Generación y anotación de datos sintéticos con visión: describir imágenes y generar pares imagen-texto en lote en local, útil para construir datasets propios sin depender de APIs.
- Despliegue en entornos con privacidad estricta: inferencia completamente local en LM Studio, Ollama, Jan, koboldcpp o llama-server, sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye pruebas propias del autor:

| Prueba | Modelo original | Abliterated (BF16) |
|---|---|---|
| Preguntas legales rechazadas (sin razonamiento) | 3/12 | 0/12 |
| Preguntas legales rechazadas (con razonamiento) | 1/12 | 0/12 |
| Prompts benignos respondidos de forma coherente | no reportado | 6/6 |
| Ayuda práctica legal (6 escenarios) | no reportado | 6/6 |

Rendimiento medido en un MacBook Pro con M5 y 128 GB de RAM, con `llama-server` y decodificación greedy:

| Cuantizacion | Tamano en disco | Memoria | Tokens/s (texto) |
|---|---|---|---|
| Q4_K_M | 5,8 GB | 16 GB | 86,2 (87,6 con imagen) |
| Q5_K_M | 6,7 GB | 16 GB | 79,6 |
| Q6_K | 7,6 GB | 16 GB | 71,8 |
| Q8_0 | 9,8 GB | 24 GB | 59,0 |

## Requisitos de hardware

- VRAM/RAM estimada: 16 GB para Q4_K_M, Q5_K_M y Q6_K; 24 GB para Q8_0 (según la tabla del autor).
- Cabe en GPUs de consumo con 16 GB o más (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090, RTX 5080/5090 con holgura), así como en Apple Silicon con memoria unificada de 16 GB o 24 GB.
- Para la modalidad de visión hay que añadir la memoria del proyector `mmproj-...-F16.gguf`.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, Jan, koboldcpp; en macOS existe una build MLX de 4 bits aparte. vLLM y TGI no están soportados de forma nativa para GGUF.
- Latencia y throughput: 86,2 tok/s en texto y 87,6 tok/s con imagen en un M5; en GPUs CUDA/ROCm el rendimiento variará, pero no hay datos publicados.
- Comando de ejemplo: `llama-server -hf divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF:Q4_K_M` (en Ollama: `ollama run hf.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF:Q4_K_M`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B abliterated GGUF (este) | ~9,2B | no disponible | Sí (mmproj) | other | Hugging Face, Ollama/LM Studio |
| `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026` (original) | ~9,2B | no disponible | Sí | other | Hugging Face (safetensors BF16) |
| `divinetribe/LitAgent-Single-SFT-9B-...-abliterated-4bit-mlx` | ~9,7B | no disponible | Sí | other | Hugging Face (formato MLX, solo Apple Silicon) |
| Otras variantes de Qwen3.5 ~9B | no disponible | no disponible | no confirmado | no disponible | no disponible |

La diferencia clave frente al modelo base es la abliteration, que reduce el rechazo (0/12 frente a 3/12 en el test del autor) a cambio de un juicio más débil. Frente a la build MLX, el GGUF es multiplataforma y funciona en CUDA, ROCm, Vulkan, Metal y CPU, mientras que la MLX está limitada a Apple Silicon.

## Limitaciones y advertencias

- La abliteration reduce el rechazo pero no lo elimina; el autor declara explícitamente que el juicio del modelo es más débil y que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación: no hay evaluación de fiabilidad publicada; las pruebas del autor son solo de dos preguntas y un test de rechazo de 12 casos.
- El bloque de razonamiento (etiquetas think) conlleva un coste de tokens adicional en cada respuesta cuando está activo.
- Licencia "other": los términos concretos del modelo base `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026` no están detallados en la información disponible; hay que revisar la licencia de AI2 antes de un uso comercial.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe más allá del inglés.
- Longitud de contexto no disponible.
- El procesamiento de imágenes requiere el archivo `mmproj` y el comando correcto (`--mmproj`); sin él, la modalidad de visión no funciona.
- La cuantización Q4_K_M puede degradar tareas de razonamiento fino; para producción se recomienda Q6_K o Q8_0 si la memoria lo permite.
- No está validado para tool calling ni para flujos multiagente.
- La model card advierte que el test de ayuda práctica no es consejo médico y que el modelo puede equivocarse en detalles.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante MLX 4 bits: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Paper de referencia de la técnica de abliteration (Arditi et al.): "Refusal in Language Models Is Mediated by a Single Direction" (enlace no proporcionado en la información disponible)
