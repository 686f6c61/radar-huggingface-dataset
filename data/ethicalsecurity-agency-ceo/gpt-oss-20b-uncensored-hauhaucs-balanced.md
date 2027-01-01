# EthicalSecurity-Agency-ceo/GPT-OSS-20B-Uncensored-HauhauCS-Balanced

## Resumen

GPT-OSS-20B-Uncensored-HauhauCS-Balanced es una variante "abliterated" (sin rechazos por alineación) del modelo abierto gpt-oss-20b de OpenAI, publicada por el usuario EthicalSecurity-Agency-ceo en Hugging Face a partir de un trabajo previo de HauhauCS. El modelo conserva la arquitectura y el tamaño del original: aproximadamente 20.900 millones de parámetros en un transformer con mezcla de cuantización MXFP4 en formato GGUF.

El problema que resuelve es el de los rechazos excesivos ("refusals") del modelo base en tareas legítimas de seguridad, investigación o redacción sensible. La variante Balanced aplica una ablación más conservadora que la versión Aggressive, priorizando mantener intactas las capacidades generales del modelo original.

Es relevante para desarrolladores que despliegan localmente (llama.cpp, Ollama, LM Studio) modelos conversacionales de 20B con ventana de contexto grande y sin filtros de contenido restrictivos, aunque con las advertencias legales y de seguridad propias de cualquier modelo abliterated. El repo ocupa 12,1 GB y es compatible con endpoints de la API de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible en esta ficha (el modelo base gpt-oss-20b declara hasta 131.072 tokens) |
| Tipos de cuantizacion | MXFP4 (unica variante publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (ver advertencias) |
| Formato de pesos | GGUF (MXFP4) |

## Arquitectura y entrenamiento

La ficha del autor indica que se trata de una version "abliterated with custom tooling" del modelo base gpt-oss-20b. No se detalla la arquitectura interna, el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o RL. La cuantizacion publicada es MXFP4 en formato GGUF, lo que sugiere que el proceso de ablacion se aplico sobre los pesos originales y luego se exporto a GGUF.

La innovacion principal frente al modelo base es precisamente la ablacion: una modificacion de pesos o capas que reduce la tendencia del modelo a negarse a responder. La variante Balanced usa una configuracion mas conservadora que la Aggressive (enlazada en la model card), con el objetivo declarado de preservar el rendimiento general del modelo original. No hay informacion sobre el numero de capas intervenidas ni sobre la metodologia exacta empleada.

## Capacidades

- Generacion de texto conversacional multiuso en ingles.
- Respuesta con un modo de razonamiento denominado "Reasoning Effort" (la model card menciona botones personalizados compatibles en LM Studio).
- Reduccion de rechazos en consultas que el modelo base rechazaria, manteniendo la calidad general de respuesta.
- Compatible con tool calling / function calling heredado del modelo base gpt-oss-20b (según la documentacion publica del modelo original).
- Capacidades de codigo y matematicas heredadas del modelo base gpt-oss-20b.
- No se declaran capacidades de vision, audio ni multimodalidad.
- Soporte de conversaciones multi-turno con ventana de contexto grande (heredada del base).
- No se mencionan modos de agente explicitos ni planificacion multi-paso especifica de esta variante.

## Casos de uso

- Investigacion de seguridad ofensiva y defensiva: permitir que investigadores en seguridad puedan redactar, analizar y clasificar contenido que el modelo base rechazaria, dentro de entornos controlados y con fines de analisis de amenazas.
- Redaccion creativa sin restricciones de tono: escritura de ficcion, dialogos de personajes o escenas sensibles donde los filtros del modelo base interfieren con la narrativa.
- Analisis de datos sensibles y moderacion: evaluacion de contenido generado por terceros que puede contener texto hostil o sensible, donde se necesita un modelo que no aborte la tarea.
- Despliegue local privado con llama.cpp, Ollama o LM Studio: el GGUF MXFP4 cabe en GPUs de consumo de gama alta (RTX 3090/4090 de 24 GB) y permite procesar contenido sensible sin salir del entorno del usuario.
- Generacion de codigo en pipelines locales: hereda las capacidades de codigo y tool calling del gpt-oss-20b original; se integra como servidor local compatible con la API OpenAI para asistencia de programacion.
- Educacion y analisis linguistico: estudio de como la ablacion afecta a la calidad de respuesta y a los rechazos, comparando frente al modelo base.
- Redaccion de contenido tecnico bilingue: aunque solo se declara ingles, la ventana de contexto grande permite ingestas de documentos largos (informes, artículos, trazas) en tareas de resumen y extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 12,1 GB en MXFP4; en inferencia completa con KV cache y overhead se recomienda al menos 14-16 GB de VRAM para contexto moderado y 20-24 GB para contexto largo.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090 o RTX A6000 (24 GB) para escala de consumo-profesional; A100/H100 si se necesita servir multiples peticiones concurrentes con contexto muy largo.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (3090, 4090, 7900 XTX/XT) con margen suficiente; en GPUs de 12-16 GB solo con contexto reducido y dependiendo del backend.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (compatible con el modo de razonamiento y botones custom de "Reasoning Effort"), servidor local compatible con la API OpenAI (endpoints_compatible en el repo).
- Latencia y throughput estimados: no disponibles; dependen del backend y la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-Uncensored-HauhauCS-Balanced (este) | ~20,9 B | no disponible (heredado del base) | MXFP4 GGUF | other | Hugging Face |
| GPT-OSS-20B-Uncensored-HauhauCS-Aggressive | ~20,9 B | no disponible | MXFP4 GGUF (segun model card) | other | Hugging Face (HauhauCS) |
| gpt-oss-20b (base original) | ~20,9 B | hasta 131.072 tokens (segun docente oficial) | safetensors / GGUF | licencia abierta del base (ver repo oficial) | Hugging Face / OpenAI |

La comparativa se limita a modelos de la misma familia; no se han identificado alternativas abliterated de 20B con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido sensible: al eliminar los filtros de rechazo, el modelo puede generar contenido ofensivo, peligroso o ilegal. La responsabilidad del uso recae en el desplegador; se recomienda no exponerlo como servicio publico sin moderacion propia.
- Licencia "other": no se han publicado en esta ficha los terminos concretos. Al derivar de gpt-oss-20b, hereda probablemente las restricciones de la licencia original de OpenAI; verificar en el repo del base antes de uso comercial.
- Idioma: solo se declara ingles ("en"); el rendimiento en castellano no esta garantizado.
- Cuantizacion MXFP4: perdida de precision frente a los pesos originales del base; los benchmarks comparativos frente al original no estan publicados.
- Calidad tras la ablacion: la model card afirma preservar capacidades generales, pero no aporta datos cuantitativos; existe riesgo de degradacion en razonamiento, tool calling o coherencia en tareas largas.
- Repositorio reciente y sin validacion publica: 0 descargas y 0 likes en el momento de la ficha; el autor (EthicalSecurity-Agency-ceo) republica a partir del trabajo de HauhauCS, verificar integridad de pesos (hash, origen).
- Alucinacion: cualquier LLM de 20B alucina; la ausencia de filtros puede amplificar la generacion de hechos falsos en dominios sensibles.
- Sesgos: no se han publicado evaluaciones de sesgo de la variante abliterated.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/GPT-OSS-20B-Uncensored-HauhauCS-Balanced
- Variante Aggressive (según model card): https://huggingface.co/HauhauCS/GPT-OSS-20B-Uncensored-HauhauCS-Aggressive
- Discord del autor (según model card): https://discord.gg/SZ5vacTXYf
- Modelo base gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b (referencia publica del base, no enlazado en la informacion disponible)
