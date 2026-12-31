# agentscope-ai/Piccolo1.5-27B

## Resumen

Piccolo1.5-27B es un modelo de decisión vision-lenguaje desarrollado por AgentScope (agentscope-ai), orientado a agentes que necesitan puntuar y clasificar opciones candidatas en lugar de generar texto libre. Dado un estado del entorno (conversación, documento o captura de pantalla) y una pregunta con opciones, el modelo devuelve una distribución de probabilidad sobre cada candidata, lo que permite a la aplicación anfitriona decidir si llama a una herramienta, selecciona contexto relevante o interpreta lo que aparece en pantalla.

El modelo tiene 27,36B de parámetros en BF16 y se distribuye en 11 shards de Safetensors (54,71 GB). Su arquitectura es `PiccoloLoopModel`, derivada de Qwen3.5, e incluye capas de atención bidireccional en los bloques de atención completa junto con capas Gated DeltaNet causales, además de un codificador visual de 27 capas. La variante por defecto ejecuta algunos bloques dos veces con pesos compartidos (88 llamadas de capa de lenguaje por pasada de scoring frente a 64 capas físicas), y existe una revisión `no-loop` con ejecución de una sola pasada.

Es relevante porque propone un patrón distinto al de los LLM generativos: en lugar de sampling autoregresivo, el modelo puntúa opciones de forma conjunta con una ventana de 262.144 tokens por pregunta codificada. Publica bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `PiccoloLoopModel` basada en Qwen3.5 (lenguaje + visión), con atención bidireccional en capas de atención completa y capas Gated DeltaNet causales |
| Parametros totales | 27,36B (27.356.728.560 en metadatos del Hub) |
| Parametros activos | no disponible (no es un MoE; el bucle reutiliza pesos compartidos) |
| Longitud de contexto | 262.144 tokens por pregunta codificada, incluyendo plantilla y tokens de imagen; el procesador rechaza sin truncar |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en BF16, 11 shards (54,71 GB) |

## Arquitectura y entrenamiento

PiccoloLoopModel se apoya en la familia Qwen3.5 y combina 64 capas físicas de lenguaje con 27 capas de visión. Durante el scoring, las capas de atención completa pueden leer el prompt completo en ambas direcciones, mientras que las capas Gated DeltaNet mantienen comportamiento causal. La revisión `main` aplica recursión: algunos bloques se ejecutan dos veces con los mismos pesos, lo que eleva una pasada de scoring a 88 llamadas de capa de lenguaje y 27 de visión. La revisión `no-loop` carga `PiccoloModel` con los mismos pesos y ejecuta cada capa una sola vez.

El procesador limita la entrada a 262.144 tokens por pregunta, incluyendo la plantilla y los tokens de imagen, y rechaza entradas superiores en lugar de truncarlas. El despliegue de referencia requiere Python 3.12, PyTorch 2.11 y Transformers 5.19.0, con `trust_remote_code=True` y `attn_implementation="sdpa"`. No se dispone de información en la model card sobre el volumen de tokens de entrenamiento, la composición del dataset ni sobre si se emplearon RLHF o DPO.

## Capacidades

- Scoring de decisión: devuelve una distribución de probabilidad sobre opciones candidatas para cada pregunta, con `option_keys` alineadas con las probabilidades.
- Múltiples preguntas por petición: cada elemento del request genera su propia distribución sobre sus candidatas.
- Comprensión de imagen: pipeline `image-text-to-text` con 27 capas de visión, capaz de analizar capturas de pantalla, documentos e imágenes en formato base64 (PNG en el ejemplo oficial).
- Selección de herramientas (tool choice): el caso de uso canónico es elegir la siguiente herramienta a invocar por un agente.
- Lectura de contexto bidireccional en las capas de atención completa, útil para contrastar opciones contra el estado completo.
- Integración con el ecosistema AgentScope y el Decision Playground.
- Bilingüe inglés-chino.
- No soporta `model.generate()`: el uso es `model(**inputs)` con scoring, no generación autoregresiva.

## Casos de uso

- Enrutado de herramientas en agentes: dada la conversación y una lista de herramientas, Piccolo puntúa cuál invocar a continuación; la aplicación decide si ejecuta o pide confirmación al usuario.
- Lectura de pantallas por agentes de automatización de escritorio: el modelo puntúa preguntas tipo "¿muestra la pantalla un diálogo de confirmación?" sobre capturas, permitiendo decidir la siguiente acción sin generación de texto.
- Extracción y verificación de documentos: preguntas como si una factura muestra un total pendiente, con opciones y probablidades, para pipelines de revisión documental que exigen una decisión binaria o multiclase.
- Selección de contexto en RAG: dado un fragmento y un conjunto de candidatos o preguntas de pertinencia, ranking de contexto relevante antes de construir el prompt final.
- Control de calidad de conversaciones: clasificación de intenciones o detección de acciones no permitidas (por ejemplo, si el usuario pide reservar cuando solo se solicitaba consultar) en sistemas de atención al cliente.
- Planificación multi-paso con verificación: uso como "critic" o selector entre propuestas de un agente generativo, puntuando alternativas con un score calibrado relativo al conjunto ofrecido.
- Investigación sobre modelos de decisión: evaluación comparativa de métodos de scoring conjunto frente a LLM generativos con re-ranking, aprovechando la licencia Apache 2.0 y la ventana de 262K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 55 GB solo para pesos (54,71 GB), más activaciones; se necesita una GPU con holgura por encima de eso o carga en CPU con memoria suficiente.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para carga completa en un solo dispositivo con activaciones; no entra holgada en GPUs consumer de 24 GB en BF16.
- GPU consumer: no cabe en una RTX 4090 (24 GB) sin cuantización, y la model card no documenta cuantizaciones oficiales.
- Opciones de despliegue: el ejemplo de referencia usa Transformers 5.19.0 con `AutoModel`/`AutoProcessor` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no es compatible con `model.generate()`.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia estructural, una pasada de scoring implica 88 llamadas de capa de lenguaje y 27 de visión en la revisión `main`, o 64 y 27 en `no-loop`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Piccolo1.5-27B | 27,36B | 262.144 tokens | Scoring de opciones con visión | Apache 2.0 | Variantes loop y no-loop |
| Qwen3.5 (familia base) | no disponible | no disponible | Generación autoregresiva | no disponible | Base arquitectónica declarada |
| Alternativas de modelos de decisión comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no soporta `model.generate()`; cualquier aplicación que espere texto libre debe combinarlo con otro modelo.
- Las probabilidades son relativas a las opciones proporcionadas; la model card recomienda incluir una opción de reserva como `ask_user` cuando ninguna acción propuesta sea adecuada.
- Ventana máxima de 262.144 tokens por pregunta codificada (plantilla y tokens de imagen incluidos); las entradas superiores se rechazan, no se truncan, lo que puede provocar fallos en producción si no se gestiona.
- Solo inglés y chino documentados; otras lenguas no están soportadas explícitamente.
- Requiere `trust_remote_code=True`, con código personalizado que debe revisarse antes de habilitar en entornos de producción.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones estándar de atribución y aviso de licencia.
- El modelo se actualizó por última vez el 31 de diciembre de 2026 y registra muy pocas descargas y likes en el Hub, por lo que la validación de la comunidad es todavía escasa.
- No hay benchmarks publicados en la información disponible, por lo que no puede contrastarse su rendimiento empírico frente a alternativas.
- No se documentan sesgos específicos ni tasas de alucinación/alucinación de scoring; aun así, el riesgo de clasificación errónea existe y debe mitigarse con validación en el lado del agente.

## Enlaces

- Hugging Face: https://huggingface.co/agentscope-ai/Piccolo1.5-27B
- Repositorio del proyecto: https://github.com/agentscope-ai/Piccolo
- Decision Playground: https://decisionplayground.agentscope.io/
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
