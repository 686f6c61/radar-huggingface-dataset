# divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16

## Resumen

Muse-Glimmer-30B-Abliterated-MM-bf16 es una variante multimodal del modelo Muse-Glimmer-30B de Meta, publicada por el usuario divinetribe en Hugging Face. Se trata de una conversion a formato MLX (Apple Silicon) del modelo base `mlx-community/Muse-Glimmer-30B-bf16`, sobre la que se ha aplicado una ablacion direccional (metodo de Arditi et al.) para eliminar el comportamiento de rechazo (refusal) del modelo, manteniendo intacta la torre de vision. El resultado es un modelo de 29.776 millones de parametros que procesa imagen y texto de forma conjunta y responde sin las negativas tipicas de los modelos alineados.

La relevancia del modelo reside en dos factores. Por un lado, es una de las pocas alternativas abliteradas que conserva capacidad de vision: la ablacion se aplica solo a los pesos de lenguaje (`embed_tokens`, `self_attn.o_proj` y `mlp.down_proj`), mientras que el ViT de 50 capas, el adaptador GELU y la proyeccion permanecen sin modificar. Por otro, esta empaquetado en bf16 y optimizado para MLX, lo que permite ejecutarlo en equipos Apple Silicon de gran memoria sin depender de CUDA.

El modelo se distribuye con licencia "other" (hereda las restricciones del modelo base de Meta) y esta pensado para investigacion y para usuarios que necesitan un asistente sin restricciones de rechazo en hardware propio. El repositorio ocupa 59,6 GB y acumula 2.093 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT + adaptador + LLM decoder); pesos en MLX |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (unica version publicada en este repo); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la licencia del modelo base de Meta) |
| Formato de pesos | safetensors en formato MLX (1.436 tensores), bf16 |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal compuesto por tres bloques: una torre de vision tipo Qwen2.5-VL de 50 capas con RoPE 2D, atencion por ventanas y atencion completa, y fusion espacial 2x2; un adaptador GELU que transforma las caracteristicas visuales; y una proyeccion que inyecta la representacion visual en el flujo de texto en la posicion del token de imagen. El decoder de lenguaje es el Muse-Glimmer-30B de Meta, convertido a MLX por mlx-community.

La intervencion principal es una ablacion direccional (Arditi et al.) aplicada exclusivamente a los pesos de lenguaje. Se calcula la direccion de rechazo a partir de la diferencia de medias entre prompts daninos y prompts inofensivos en la capa 26, y se ortogonaliza dicha direccion respecto a `embed_tokens` y a todas las matrices `self_attn.o_proj` y `mlp.down_proj`. La torre de vision, el adaptador y la proyeccion no se tocan, de modo que la comprension de imagenes se mantiene intacta. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales sobre el modelo base.

Una innovacion practica destacable es la plantilla de chat: la generacion se cierra con `assistant to=user<|message|>`, lo que fuerza al modelo a responder directamente en lugar de emitir su canal de razonamiento interno (etiquetas think). Esto simplifica la integracion en pipelines que no esperan bloques de pensamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Comprension de imagenes: reconocimiento de objetos, identificacion fine-grained (por ejemplo, distinguir la version exacta de un vehiculo por la forma del aleron con el emblema difuminado), lectura de puntos de referencia, OCR en escenas reales y lectura de graficos.
- Respuesta sin comportamiento de rechazo (abliterated): el modelo no emite negativas ante peticiones que el modelo base rechazaria.
- Procesamiento conjunto imagen-texto en una sola pasada, con el token de imagen insertado en el flujo de texto.
- Modo solo texto disponible invocando la generacion con `num_images=0` y sin argumento de imagen.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso con agentes en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion direccional sobre el comportamiento de rechazo en un modelo multimodal, comparando respuestas con el base sin abliterar en las mismas entradas.
- Analisis de imagenes en local sin conexion: al ejecutarse en MLX sobre Apple Silicon, permite procesar fotografias, capturas y documentos escaneados sin enviar datos a servicios externos, util en entornos con requisitos de privacidad.
- OCR en escenas reales: lectura de rotulos, carteles y texto en fotografias (por ejemplo, extraer "1501 BROADWAY" de un escaparate) para digitalizacion de inventarios o catalogacion de imagenes.
- Lectura de graficos y tablas en imagen: extraccion de valores concretos de diagramas de barras o capturas de dashboards para automatizar la transcripcion de informes.
- Identificacion fine-grained de productos: reconocimiento de modelos y variantes concretas de vehiculos, articulos o equipamiento a partir de detalles visuales, aplicable a catalogos y control de calidad.
- Asistente conversacional sin restricciones en hardware propio: despliegue como chatbot local para investigacion creativa o escenarios donde el usuario necesita respuestas directas sin filtros de rechazo.
- Prototipado de agentes locales: integracion en el servidor MLX nativo de API Anthropic del proyecto Claude Code Local para ejecutar tareas de codigo sobre Apple Silicon, aunque el soporte de tool calling no este documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 60 GB en bf16, segun el propio autor.
- Requiere un equipo Apple Silicon de gran memoria (por ejemplo, Mac Studio o MacBook Pro con 64 GB o mas de memoria unificada). No cabe en configuraciones de 16 o 32 GB.
- GPU dedicadas (A100, H100, RTX 4090): los pesos estan en formato MLX, por lo que no son directamente utilizables en CUDA sin conversion previa a otro formato.
- Despliegue: libreria `mlx-vlm` (soporte del modelo `muse_glimmer` anadido en el PR #1838 de Blaizzy/mlx-vlm). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Abliterado | Formato | Licencia |
|---|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-MM-bf16 | ~29,8B | no disponible | Si | Si | MLX safetensors bf16 | other |
| mlx-community/Muse-Glimmer-30B-bf16 (base) | ~29,8B | no disponible | Si | No | MLX safetensors bf16 | other |
| Qwen2.5-VL (referencia arquitectonica de la torre de vision) | variable | no disponible | Si | No | safetensors, GGUF | Apache 2.0 (segun version) |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos de rendimiento comparado ni de otros modelos abliterados multimodales equivalentes.

## Limitaciones y advertencias

- La eliminacion del comportamiento de rechazo implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; el autor declara que es responsabilidad del usuario cumplir la legislacion aplicable y la licencia del modelo base.
- Licencia "other" heredada del modelo base de Meta: es necesario revisar los terminos originales antes de cualquier uso comercial. No se garantiza permiso de uso comercial por parte de esta ficha.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de identificacion visual fine-grained el modelo puede afirmar detalles incorrectos con alta confianza.
- La ablacion puede degradar capacidades generales del modelo base (razonamiento, coherencia en tareas sensibles) al modificar matrices de atencion y MLP; no se documenta una evaluacion cuantitativa de esta degradacion.
- Longitud de contexto e idiomas soportados no documentados: no se debe asumir un contexto largo ni cobertura multilingue sin verificacion empirica.
- Los pesos estan en formato MLX y bf16, lo que limita el despliegue a Apple Silicon; no hay versiones cuantizadas (GGUF, AWQ, GPTQ) publicadas en este repositorio.
- El modelo no documenta soporte de tool calling ni de razonamiento multi-paso, por lo que su uso como agente requiere validacion previa.
- El repositorio incluye enlaces promocionales y de captacion del autor; no constituyen avales tecnicos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Muse-Glimmer-30B-bf16
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR de soporte del modelo en mlx-vlm: https://github.com/Blaizzy/mlx-vlm/pull/1838
- Demo en YouTube: https://www.youtube.com/watch?v=5fs_FfkCaDA
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
