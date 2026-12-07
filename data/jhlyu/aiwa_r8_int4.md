# jhlyu/aiwa_r8_int4

## Resumen

Aiwa r8 es un modelo de lenguaje especializado que constituye el cerebro conversacional de Aiwa (爱娃), un pequeño robot bípedo que atiende visitantes en un concesionario de coches AITO (问界). Lo desarrolla el usuario jhlyu y parte de Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token. Sobre esa base se ha aplicado un LoRA de rango 16 entrenado durante una época con 14.287 filas, que después se fusionó y cuantizó a INT4 en pesos con activaciones de 16 bits (W4A16) para servirlo con vLLM.

El modelo no es un chatbot de propósito general: está entrenado con los prompts exactos del enrutador del robot, es decir, un system prompt largo con la persona de Aiwa y las reglas de respuesta, más un bloque de hechos 【整理好的要点】 en los turnos sobre coches. Su función es producir etiquetas de acción y表情 (gestos, desplazamientos, control de volumen) seguidas del texto de respuesta, y en r8 añade la decisión de mirar algo con la cámara del robot.

La relevancia de esta ficha es doble: por un lado documenta un caso real de adaptación de un MoE grande a una tarea de robótica social con requisitos estrictos de formato; por otro, muestra el flujo completo de fusión de LoRA, cuantización W4A16 con compressed-tensors y despliegue en vLLM sobre GPUs con compute capability 8.0 o superior, incluida la Jetson AGX Orin.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con capas de atención lineal y torre de visión |
| Parámetros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parámetros activos | 3B (aproximado, según el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible (el router usa ventana escalonada de 3 a 6 intercambios y max_tokens 200) |
| Tipos de cuantización | INT4 W4A16, grupos de 128, formato compressed-tensors (llm-compressor, RTN sin datos); LoRA en bf16 disponible por separado |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (vllm_w4a16/), LoRA adapter, GGUF vía tools/make_gguf.sh |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capas de atención lineal, torre de visión y cabeza de salida; en la cuantización W4A16 se mantienen en bf16 las puertas del router, las capas de atención lineal, la torre de visión y la cabeza de salida, mientras que la atención, los expertos compartidos y todos los expertos enrutados pasan a 4 bits. La cuantización se realizó con llm-compressor en modo data-free (RTN), con grupos de 128, y el repo ocupa 21 GB.

El entrenamiento parte de Qwen3.6-35B-A3B y aplica un LoRA de rango 16 durante una época sobre 14.287 filas, todas construidas con el system prompt de r8. Respecto a r6, se reescribieron 7 respuestas para la cámara y se añadieron 445 filas nuevas: 172 de visitas largas (turnos octavo y posteriores de visitas simuladas de 22 turnos, con ventana escalonada de 3 a 6 intercambios del router, banco de teasers y la acción [动作:停] cuando el visitante dice "停这儿吧" mientras Aiwa le sigue), 117 sobre la decisión de cámara (peticiones de mirar en chino e inglés, formas cortas e indirectas, casos de "看" que no son cámara y peticiones de identificar personas o juzgar aspecto que reciben una negativa amable) y 156 sobre eventos de EE. UU. (comparación simple con siete vehículos eléctricos estadounidenses, activada con AIVA_US_COMPARE=1). No se indica el uso de RLHF o DPO en la información disponible.

La innovación destacable es el formato de salida: las etiquetas de acción van primero, con la forma [表情:X][动作:Y] seguida del texto, como máximo una acción por respuesta y nueve caras posibles. Las acciones incluyen 挥手, 握手, 摊手, 抱拳, 敬礼, 叉腰, 奥特曼, 跳舞, 转身(180°), 转圈, 左转, 右转(90°), 前进/后退/左移/右移 X米, 跟随, 切换跟随, 停, 调高音量, 调低音量 y 看一看. En r8, cuando el visitante pide mirar, identificar o leer algo, el modelo emite [动作:看一看] más una línea corta ("我看看哦"); el robot captura un fotograma y vuelve a llamar al modelo con la misma pregunta y la imagen adjunta al último mensaje de usuario. La decisión está entrenada, pero la respuesta a partir de la imagen es capacidad propia del modelo base, sin datos de entrenamiento con imágenes.

## Capacidades

- Generación de texto conversacional en chino e inglés dentro del dominio del concesionario AITO.
- Emisión de etiquetas de acción y expresión facial en formato fijo, con una sola acción por respuesta.
- Presentación de los coches M5 a M9 a partir de un bloque de hechos inyectado en el prompt.
- Juegos de palabras, recitación de poemas y respuestas de conocimiento general dentro del guion del robot.
- Control de movimiento: avance, retroceso, desplazamiento lateral, giros de 90 y 180 grados, seguimiento de personas y parada.
- Control de volumen (subir y bajar).
- Decisión de mirar con la cámara ([动作:看一看]) ante peticiones de ver, identificar o leer algo, incluyendo formas indirectas.
- Respuesta a partir de una imagen capturada por la cámara, con reglas de no reconocer personas, no adivinar edades y no comentar el aspecto.
- Gestión de memoria conversacional en visitas largas de hasta 22 turnos con ventana escalonada.
- Comparación simple con vehículos eléctricos estadounidenses cuando el router activa AIVA_US_COMPARE=1.
- No dispone de tool calling ni function calling en el sentido habitual: su "herramienta" es el conjunto cerrado de etiquetas de acción.

## Casos de uso

- Atención al público en concesionario: el modelo gestiona conversaciones multi-turno con visitantes, presenta los modelos M5 a M9 desde el bloque de hechos y mantiene la persona de Aiwa durante visitas largas de hasta 22 turnos.
- Robótica social de recepción: traduce la intención del visitante en gestos concretos (saludar, dar la mano, girarse, seguir a una persona) gracias al formato de etiquetas de acción entrenado.
- Guía con desplazamiento físico: interpreta "sígueme", "para aquí" o "ve tres metros" y emite las acciones correspondientes con distancias en metros y pasos de 0,5 m.
- Juegos y entretenimiento en sala de espera: ejecuta juegos de palabras y recita poemas, con bancos de teasers para mantener el interés en turnos tardíos.
- Identificación visual asistida: cuando el visitante pide "mira esto" o "lee aquello", el modelo decide activar la cámara y responde a partir del fotograma con reglas de seguridad explícitas.
- Comparativa de producto en inglés: atiende visitantes angloparlantes y, con la configuración de comparación con vehículos eléctricos estadounidenses, ofrece una comparación acotada de tamaño, plazas y tipo de propulsión.
- Prueba de integración de un MoE cuantizado en robótica: sirve como referencia para desplegar un MoE de 35B en INT4 sobre Jetson AGX Orin con vLLM y verificar el kernel MarlinLinearKernel en el arranque.

## Benchmarks y rendimiento

Los resultados publicados comparan r8 con r6 sobre el router del robot, con el LoRA en bf16.

| Prueba | r6 | r8 |
|---|---|---|
| Sonda de comportamiento: 93 líneas reservadas (seguir, guiar, movimientos laterales, confirmar, bucles, conocimiento general) | 85/93 | 89/93 |
| Seguir moviéndose · confirmar y actuar · movimientos laterales | 15/18 · 8/10 · 9/10 | 18/18 · 10/10 · 9/10 |
| Cámara: peticiones de mirar que reciben [动作:看一看] · líneas que no deben recibirla | 15/24 · 24/24 | 23/24 · 24/24 |
| Visitas largas (20 visitas nuevas de 22 turnos), respuestas fallidas: todas · turnos 8-15 · 16+ | 11,3% · 16,7% · 14,0% | 9,0% · 8,7% · 11,9% |
| 60 visitas simuladas: respuestas fallidas · pregunta lo mismo dos veces | 12,5% · 3 | 10,8% · 10 |
| 60 visitas de memoria, respuestas fallidas | 12,3% | 10,5% |
| Juego de teasers | 92,3% | 87,8% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo cuantizado ocupa 21 GB, por lo que la inferencia en INT4 requiere del orden de 22 a 24 GB de VRAM para pesos, más caché KV y overhead del servidor.
- GPU recomendadas: cualquier GPU con compute capability 8.0 o superior para los kernels Marlin INT4; probado en Jetson AGX Orin (8.7) y AGX Thor (11.0), y válido en Ampere y posteriores (A100, H100, RTX 3090, RTX 4090).
- Cabe en GPU de consumo: sí, en RTX 3090 o RTX 4090 de 24 GB, siempre que se ajuste la utilización de memoria (UTIL=0.5 por defecto en el script).
- Despliegue: vLLM 0.33.0 o posterior (necesario para conocer qwen3_5_moe), con servidor compatible con OpenAI en el puerto 8000 mediante serve_vllm.sh; también hay script make_gguf.sh para generar GGUF, aunque no se documenta su uso con llama.cpp u Ollama.
- Alternativa sin cuantizar: el LoRA adapter sobre el modelo base en bf16 requiere aproximadamente 70 GB, es decir, una A100 de 80 GB o varias GPUs.
- Latencia y throughput: no disponibles. El router envía temperature 1.0 y max_tokens 200, y se recomienda prefix caching para mejorar el rendimiento en conversaciones largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiwa r8 (jhlyu/aiwa_r8_int4) | 35B totales, ~3B activos (MoE) | no disponible | Robot de concesionario con etiquetas de acción y cámara | Apache 2.0 | Hugging Face, 21 GB INT4 |
| Qwen/Qwen3.6-35B-A3B | 35B totales, ~3B activos (MoE) | no disponible | Chat general multimodal | no disponible en la información | Hugging Face (modelo base) |
| jhlyu/aiwa_r6_int4 | 35B totales, ~3B activos (MoE) | no disponible | Versión anterior del robot, sin decisión de cámara | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos especializados en robótica social comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: fuera de los prompts del router y del dominio del concesionario su comportamiento no está garantizado.
- Requiere los ficheros de prompt de r8 (student_prompt_q36r7.txt y robot_kb_q36r7.json); el paquete del router en su env.sh todavía carga los de r6, lo que puede degradar los resultados si no se corrige.
- Solo soporta chino e inglés; en inglés no debe incluir caracteres chinos ni la unidad 万.
- Riesgo de alucinación en las respuestas sobre coches si el bloque de hechos no está bien construido o falta información.
- En la respuesta a imágenes, el modelo no debe reconocer personas, adivinar edades ni comentar el aspecto; los fotogramas no se almacenan, pero la capacidad visual no se entrenó y depende del modelo base.
- El juego de teasers empeora respecto a r6 (87,8% frente a 92,3%) y las visitas de memoria preguntan lo mismo dos veces más a menudo (10 frente a 3), lo que exige revisión en producción.
- La cuantización es data-free (RTN), sin calibración con datos, lo que puede introducir pérdida de precisión adicional frente a métodos con calibración.
- Requiere vLLM 0.33.0 o posterior y GPU con compute capability 8.0+; no funciona en GPUs más antiguas con los kernels Marlin INT4.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base Qwen3.6-35B-A3B, no detallada en la información disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jhlyu/aiwa_r8_int4
- Versión anterior: https://huggingface.co/jhlyu/aiwa_r6_int4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
