# evening-q/qing-359m-short-chat

## Resumen

Qing 359M short-chat v0.1 es un modelo de lenguaje en chino de 359 millones de parametros, entrenado desde cero (sin partir de un modelo base open source) por el autor independiente evening-q. Se trata de los pesos resultantes de un proceso de SFT (supervised fine-tuning) sobre un modelo base propio denominado E3_350m_3b (EmoGPT), con tokenizador BPE de 32k vocabulario. El modelo esta disenado especificamente para dialogos cortos y preguntas factuales controladas de dos turnos, no como un asistente conversacional abierto.

La relevancia de este lanzamiento es limitada pero clara: es un experimento de investigacion que explora el entrenamiento de un modelo de lenguaje chino desde cero con un presupuesto de parametros reducido (359M) y un enfoque particular en la generacion condicionada por emocion e intensidad, mediante etiquetas especiales en la entrada. El propio autor lo clasifica como una "vista previa de investigacion no comercial" y advierte explicitamente que no debe presentarse como un modelo de chat libre.

El modelo se publica bajo una licencia de pesos propia (qing-359m-short-chat-weights-license-v0.1) que prohibe el uso comercial, y el estado de derechos de los datos de preentrenamiento no esta completamente auditado segun la documentacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles; modelo base E3_350m_3b) |
| Parametros totales | 359M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`, sin versiones GGUF publicadas) |
| Idiomas soportados | Chino (zh) |
| Licencia | qing-359m-short-chat-weights-license-v0.1 (no comercial, investigacion) |
| Formato de pesos | PyTorch (`mt_v3_release.pt`, ~1,44 GB) |

## Arquitectura y entrenamiento

El modelo parte de un backbone propio entrenado desde cero denominado E3_350m_3b (EmoGPT), con tokenizador BPE de 32.000 tokens y sin reutilizacion de vocabulario de modelos open source. Sobre ese backbone se aplico un SFT con un conjunto de datos construido por el autor que combina preguntas factuales de dos turnos y muestras de chat breve autorizadas y desidentificadas. Los datos de entrenamiento no se publican en el repositorio.

La innovacion principal del modelo es el condicionamiento explicito por emocion e intensidad: la entrada se construye con etiquetas especiales del tipo `<emo:neutral><int:0.7>` antes del turno del usuario y antes del turno del modelo, de modo que la generacion se ve condicionada por el estado emocional y la intensidad especificados. El autor no documenta el uso de RLHF ni DPO; el proceso descrito es exclusivamente SFT. No se dispone de informacion sobre el numero de tokens de preentrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Generacion de texto en chino con respuestas breves.
- Dialogo corto de dos turnos y respuestas de apoyo o consuelo breve.
- Preguntas factuales controladas de dos turnos (el autor cita un test interno denominado H6).
- Generacion condicionada por emocion e intensidad mediante etiquetas `<emo:...>` e `<int:...>`.
- No soporta de forma fiable conversacion abierta ni multi-turno libre.
- No soporta memoria entre turnos ni resolucion de referencias anafóricas (el autor reporta 0/3 en una prueba estricta de coreferencia entre turnos).
- No soporta de forma estable el rechazo de preguntas desconocidas (el autor reporta 8/10 en un test de rechazo de tipo "unknown").
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio documentadas.
- No dispone de modo de razonamiento explicito (thinking mode) documentado.

## Casos de uso

- Investigacion academica sobre condicionamiento emocional en modelos de lenguaje: el modelo permite estudiar como etiquetas de emocion e intensidad en la entrada afectan a la generacion de respuestas breves en chino, en un entorno controlado y con un modelo pequeno.
- Experimentos de destilacion o comparacion de arquitecturas: al ser un modelo de 359M entrenado desde cero, sirve como referencia para comparar el efecto de distintos esquemas de SFT en modelos de tamano reducido.
- Generacion de respuestas breves de apoyo en un entorno de investigacion: el modelo puede producir frases cortas de consuelo o acompanamiento cuando se le pasa una etiqueta de emocion y una intensidad, siempre que el uso sea no comercial y experimental.
- Pruebas de evaluacion de sesgos y alucinacion en modelos pequenos en chino: el modelo permite medir tasas de rechazo, coherencia entre turnos y errores de objeto o evento en un entorno reproducible.
- Prototipado de interfaces de dialogo restringidas: en un contexto de investigacion se puede integrar el modelo en una interfaz que solo permita dos turnos y preguntas factuales controladas, con el fin de validar el pipeline de inferencia.
- Estudio de tokenizacion BPE en chino: al incluir un tokenizador BPE32k propio, el modelo puede usarse para analizar el comportamiento de la tokenizacion en textos chinos y su impacto en la generacion.
- Benchmark de infraestructura de inferencia en modelos pequenos: por su tamano (359M) y su formato PyTorch, es util para medir latencia y throughput en GPU de gama media en un contexto de investigacion.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles son los reportados por el propio autor en la model card, en su mayoria sobre conjuntos internos y de tamano reducido:

| Evaluacion | Resultado |
|---|---|
| H6 plantilla de entrenamiento, primera frase / rechazo "unknown" | 15/20 y 8/10 |
| b4 100 (mismo estilo), old_renqing / template_plus | 58/100 y 76/100 |
| Sintetico de dos turnos, conjunto reservado de 100 | 96/100 |
| F1-F10, media de primera degradacion (umbral >=3,5) | 2,43; la linea de chat abierto no se sostiene |
| F4 coreferencia entre turnos | 0/3 estricto (contexto con "gato", sin truncamiento) |
| 12 pruebas ciegas pequenas (36 respuestas, evaluacion humana) | pregunta actual 17/36; mantiene historial 24/36; error de objeto/evento 8/36; reconoce informacion insuficiente 2/36; naturalidad sin repeticion evidente 17/36 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 359M en precision completa (fp32) los pesos ocupan aproximadamente 1,44 GB; en fp16/bf16 serian aproximadamente 0,72 GB. La VRAM total necesaria depende de la longitud de contexto y del batch, pero deberia ser inferior a 2 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: el autor proporciona un script `chat_infer.py` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay versiones GGUF publicadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento estandarizados del modelo, por lo que la comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qing 359M short-chat v0.1 | 359M | No disponible | No comercial (propia) | Hugging Face, ModelScope, GitHub |
| Qwen2.5-0.5B | 500M | 32k (segun documentacion publica del modelo) | Apache-2.0 en la mayoria de variantes | Amplia |
| SmolLM2-360M | 360M | 8k (segun documentacion publica del modelo) | Apache-2.0 | Amplia |
| Gemma-2-2B | 2B | 8k (segun documentacion publica del modelo) | Terminos propios de Google | Amplia |

La comparativa con modelos de la misma categoria (modelos pequenos de 300M-500M) muestra que Qing 359M short-chat es el unico de los listados con licencia no comercial y con un enfoque especifico en condicionamiento emocional y dialogo corto en chino. No se han publicado comparativas directas de rendimiento entre este modelo y los anteriores en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de chat abierto: el autor advierte explicitamente que no soporta conversacion libre ni multi-turno.
- No mantiene memoria entre turnos de forma fiable: el autor reporta 0/3 en una prueba estricta de coreferencia entre turnos.
- El rechazo de preguntas desconocidas es inestable: el autor reporta 8/10 en un test de "unknown" y senala que el modelo tiende a decir "no lo se" en exceso o a inventar respuestas.
- La linea de chat abierto no se sostiene segun la propia evaluacion del autor (media de primera degradacion de 2,43 frente a un umbral de 3,5).
- En la prueba ciega de 12 casos, el modelo cometio errores de objeto o evento en 8 de 36 respuestas y solo reconocio informacion insuficiente en 2 de 36.
- El estado de derechos de los datos de preentrenamiento no esta completamente auditado, segun el propio autor, que se reserva el derecho de retirada y correccion.
- La licencia de pesos prohibe el uso comercial salvo permiso escrito expreso; la redistribucion requiere incluir la licencia y la declaracion correspondiente.
- El modelo solo soporta chino; no se documenta soporte multilingue.
- No se documentan mecanismos de seguridad, moderacion ni filtrado de contenido.
- No se dispone de informacion sobre sesgos conocidos mas alla de las advertencias generales del autor.
- El modelo no debe presentarse como "organo emocional", sistema de acompanamiento, terapia ni diagnostico psicologico, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/evening-q/qing-359m-short-chat
- ModelScope: https://modelscope.cn/models/eveningQ/qing-359m-short-chat
- GitHub: https://github.com/evening-q/qing-359m-short-chat
- Licencia de pesos: https://huggingface.co/evening-q/qing-359m-short-chat/blob/main/LICENSE-WEIGHTS.md
- Modelo relacionado (encoder de emociones): https://huggingface.co/evening-q/emotion-encoder-359m
