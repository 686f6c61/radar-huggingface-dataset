# divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16

## Resumen

Muse-Glimmer-30B-Abliterated-MM-bf16 es una version "abliterated" (sin direcciones de rechazo) del modelo multimodal Muse-Glimmer-30B de Meta, en el formato original de esta familia: pesos bf16 para Apple Silicon bajo la libreria MLX. El modelo lo publica el usuario divinetribe sobre la conversion oficial de mlx-community y conserva intacta la torre de vision, de modo que tanto la comprension de imagenes como la generacion de texto funcionan con los mismos pesos.

El problema que resuelve es doble. Por un lado, ofrece un asistente multimodal de ~29.800 millones de parametros ejecutable en local en equipos Apple Silicon con memoria unificada grande, sin depender de APIs externas. Por otro, aplica una ablacion direccional (Arditi et al.) que elimina la direccion de rechazo extraida de la capa 26 del transformer y la ortogonaliza en `embed_tokens`, todas las `self_attn.o_proj` y las `mlp.down_proj`. El resultado es un modelo que describe imagenes y responde sin el comportamiento de rechazo por defecto de la base.

Su relevancia actual radica en ser una de las primeras propuestas publicadas de modelo multimodal abliterated ejecutandose nativamente en MLX, y en formar parte del proyecto Claude Code Local, un servidor local compatible con la API de Anthropic para ejecutar agentes de codigo en el Mac. No obstante, el autor no proporciona datos sobre la longitud de contexto, los idiomas soportados ni la composicion exacta del dataset de entrenamiento, y la licencia queda delegada a la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: LLM base Muse-Glimmer-30B + torre de vision ViT de 50 capas estilo Qwen2.5-VL (2D-RoPE, atencion ventana/completa, fusion espacial 2x2) con adaptador GELU y proyeccion al flujo de texto |
| Parametros totales | 29.776.626.688 (pesos completos segun metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (unico formato publicado en este repositorio) |
| Idiomas soportados | No disponible en la model card (heredado del modelo base, sin detallar) |
| Licencia | other (licencia del modelo base; no se especifican terminos) |
| Formato de pesos | safetensors para MLX (1.436 tensores, tamano del repo 59,6 GB) |

## Arquitectura y entrenamiento

La arquitectura combina un modelo de lenguaje de 30.000 millones de parametros (Muse-Glimmer-30B de Meta, convertido a MLX por mlx-community) con una torre de vision ViT de 50 capas inspirada en Qwen2.5-VL: embeeding 2D-RoPE, alternancia de atencion con ventana deslizante y atencion completa, y fusion espacial 2x2. Las caracteristicas visuales pasan por un adaptador GELU y una proyeccion que las inserta en el flujo de tokens de texto en la posicion del token de imagen. El modelo conserva los 1.436 tensores originales del repositorio base, incluidos los de la torre de vision.

El proceso de "abliteracion" sigue el metodo de ablacion direccional de Arditi et al.: se calcula una direccion de rechazo mediante diferencia de medias entre indicaciones daninas e inocuas en la capa 26, y se ortogonaliza esa direccion respecto de los pesos de `embed_tokens`, todas las proyecciones de salida de atencion (`self_attn.o_proj`) y las proyecciones descendentes del MLP (`mlp.down_proj`). La intervencion se limita a los pesos del lenguaje: la torre de vision no se modifica, por lo que la comprension de imagenes no se ve afectada por la ablacion.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplico RLHF, DPO o alguna fase de post-entrenamiento adicional. Tampoco se documenta ningun metodo de decodificacion especulativa ni atencion linear.

## Capacidades

- Generacion de texto y conversacion multiturno con plantilla de chat compatible con `mlx-vlm`.
- Comprension de imagenes: descripcion, reconocimiento de objetos, identificacion detallada (el autor muestra la identificacion de un Jaguar F-Type por la forma del aleron con la insignia difuminada), localizacion de lugares emblematicos, OCR en escenas reales y lectura de graficos.
- Razonamiento multimodal: lectura de valores concretos en graficos de barras (por ejemplo, extraer un importe de 73 millones de dolares de un grafico).
- Flujo de texto sin imagen: funciona con `num_images=0` y sin argumento `image`.
- El comportamiento de rechazo por defecto se ha suprimido mediante ablacion direccional, lo que permite respuestas sin las negativas tipicas del modelo base.
- Integracion como backend local compatible con la API de Anthropic en el proyecto Claude Code Local para tareas de agentes de programacion.
- No se menciona soporte explicito de tool calling, function calling ni razonamiento multi-paso; la model card tampoco documenta modo de pensamiento ni capacidades de audio.

## Casos de uso

- Analisis de imagenes en local en Apple Silicon: cargar el modelo con `mlx-vlm` y ejecutar descripcion, OCR o identificacion de objetos sin enviar datos a servicios externos, aprovechando que los pesos bf16 caben en memoria unificada de ~64 GB o superior.
- Lectura de graficos y documentos visuales en procesos de extraccion de datos: el modelo lee valores concretos de graficos de barras y carteles en escenas reales, lo que permite automatizar la extraccion de cifras de informes o capturas en pipelines de investigacion.
- Asistente de programacion en local: integrado en Claude Code Local como uno de los modelos disponibles para agentes de codigo que corren 100% en el dispositivo a traves de un servidor MLX compatible con la API de Anthropic, util en entornos con requisitos de privacidad.
- Prototipado de agentes multimodales en investigacion: servir como base abliterated para estudiar el efecto de la supresion de la direccion de rechazo en tareas visuales y de texto, comparando contra el modelo base sin ablacion.
- Evaluacion de seguridad y red teaming: al no aplicar el comportamiento de rechazo por defecto, permite medir la robustez del modelo base frente a peticiones sensibles en condiciones controladas de laboratorio.
- Automatizacion de catalogos visuales: procesar lotes de fotos de producto o vehiculos para obtener descripciones detalladas e identificacion de modelos, aprovechando la identificacion fina de objetos que demuestra el autor.
- Analisis de escenas en flujo continuo: sobre un Mac con memoria unificada amplia, procesar imagenes de camaras o archivos personales combinando OCR y reconocimiento visual, ya que el modelo conserva intacta la torre de vision tras la ablacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente muestra un video de demostracion con ejemplos cualitativos (reconocimiento de un Jaguar F-Type, localizacion del Taj Mahal, lectura de un letrero "1501 BROADWAY" y extraccion de "Q4 = $73M" de un grafico de barras), sin metricas numericas de MMLU, HumanEval, GSM8K ni evaluaciones de vision como MMMU o MathVista.

## Requisitos de hardware

- VRAM: aproximadamente 60 GB en bf16, segun el propio autor. En Apple Silicon se usa memoria unificada; la memoria necesaria para inferencia completa con overhead se situa por encima de los 60 GB.
- No cabe en GPU de consumo convencional: ni una RTX 4090 (24 GB) ni una RTX 5090 (32 GB) pueden cargar el modelo en bf16. Se requeririan cuantizaciones GGUF que este repositorio no publica.
- GPU recomendadas: orientado a Mac con Apple Silicon de gran memoria (por ejemplo, configuraciones de 64 GB, 96 GB o 128 GB de memoria unificada). En CUDA seria necesario hardware de clase H100 80 GB o A100 80 GB si se dispusiera de pesos en formato compatible, que este repositorio no incluye.
- Opciones de despliegue: `mlx-vlm` (libreria declarada por el modelo; el soporte de vision `muse_glimmer` se anadio en el PR #1838 de mlx-vlm). vLLM, llama.cpp, Ollama y TGI no se citan en la documentacion disponible y, dado que los pesos son MLX safetensors, no son directamente aplicables sin conversion previa.
- Latencia y throughput: no disponibles. No se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|---|
| divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16 | 29,78 B | No disponible | Si (ViT 50 capas) | other | MLX bf16 | Abliterated, solo Apple Silicon |
| mlx-community/Muse-Glimmer-30B-bf16 | ~30 B (base) | No disponible | Segun modelo base | Segun modelo base | MLX bf16 | Modelo base sin ablacion |
| Otros modelos abliterated multimodales en MLX | No disponible | No disponible | No disponible | No disponible | No disponible | El autor afirma que este es el primero |

El unico comparable directo documentado es el modelo base `mlx-community/Muse-Glimmer-30B-bf16`, del cual hereda arquitectura, torre de vision y licencia. La diferencia es exclusivamente el procesamiento de ablacion direccional sobre los pesos del lenguaje. No se dispone de informacion sobre alternativas equivalentes en la busqueda proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el comportamiento de rechazo ha sido eliminado; el uso es responsabilidad del usuario y debe cumplir las leyes aplicables y la licencia del modelo base. No es un modelo adecuado para despliegue sin filtros si se expone al publico.
- Licencia "other": los terminos concretos no se documentan en la model card mas alla de remitir a la licencia del modelo base. El uso comercial no se puede asumir sin verificar la licencia de Muse-Glimmer-30B de Meta.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; las capacidades de vision se ilustran solo con ejemplos cualitativos.
- No hay informacion sobre idiomas soportados ni sobre la longitud de contexto efectiva, lo que dificulta dimensionar conversaciones largas o aplicaciones multilingues en produccion.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad, mas alla de la referencia general a la supresion del rechazo.
- La ablacion direccional puede degradar parcialmente capacidades generales del modelo base; no se ofrece comparativa cuantitativa frente al original.
- Solo esta disponible en bf16 para MLX: no hay cuantizaciones (por ejemplo, 4 o 8 bits) en el repositorio, y el tamano del repo (59,6 GB) obliga a equipos Apple Silicon de gama alta.
- La plantilla de chat finaliza el prompt de generacion en `assistant to=user<|message|>` para que el modelo responda directamente en lugar de emitir su canal de razonamiento; integrarlo con otras herramientas requiere respetar este formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Muse-Glimmer-30B-bf16
- Repositorio del autor: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Pull request con soporte de Muse-Glimmer en mlx-vlm: https://github.com/Blaizzy/mlx-vlm/pull/1838
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
- Video de demostracion: https://www.youtube.com/watch?v=5fs_FfkCaDA
- Demo en el repositorio: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16/resolve/main/demo.mp4
- Poster de la demo: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16/resolve/main/demo-poster.png
