# divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16

## Resumen

Muse-Glimmer-30B-Abliterated-MM-bf16 es una version multimodal (vision + lenguaje) del modelo Muse-Glimmer-30B de Meta, convertida a MLX y sometida a "abliteration": se han eliminado las direcciones de rechazo del modelo de lenguaje mediante ablacion direccional. Lo publica el usuario `divinetribe` en Hugging Face como fine-tune del checkpoint `mlx-community/Muse-Glimmer-30B-bf16`, con 29.776.626.688 parametros en pesos bf16 y un tamano de repositorio de 59,6 GB.

El modelo mantiene intacto el tower de vision (ViT de 50 capas al estilo Qwen2.5-VL con 2D-RoPE, atencion window/full y merge espacial 2x2), de modo que conserva la comprension de imagenes: reconocimiento, identificacion fina, OCR en escena, lectura de graficos, etc. La ablacion se aplica solo a los pesos de lenguaje, en 1.436 tensores, ortogonalizando la direccion de rechazo extraida de la capa 26.

Su relevancia radica en ser, segun el autor, el primer modelo multimodal abliterado que se ejecuta en Apple MLX: un unico juego de pesos que describe imagenes y responde sin el comportamiento de rechazo estandar, pensado para investigacion y despliegue local en hardware Apple Silicon de gran memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: LLM Muse-Glimmer-30B + tower de vision ViT de 50 capas (estilo Qwen2.5-VL, 2D-RoPE) con adaptador GELU y proyeccion al flujo de texto |
| Parametros totales | 29.776.626.688 (aprox. 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Solo bf16 en este repositorio (la libreria MLX permite otras cuantizaciones, pero no se especifican) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX, bf16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint MLX `mlx-community/Muse-Glimmer-30B-bf16`, basado a su vez en Muse-Glimmer-30B de Meta. El componente de vision sigue el diseno de Qwen2.5-VL: un ViT de 50 capas con 2D-RoPE, atencion alternando ventana y completa y merge espacial 2x2, seguido de un adaptador GELU y una proyeccion que inyecta las representaciones visuales en el flujo de tokens de texto en la posicion del token de imagen. El tower de vision, el adaptador y la proyeccion permanecen intactos (1.436 tensores en total).

La intervencion sobre el modelo de lenguaje es una ablacion direccional (Arditi et al.): se calcula la direccion de rechazo mediante diff-of-means sobre prompts daninos y benignos en la capa 26, y se ortogonaliza fuera de `embed_tokens` y de todas las capas `self_attn.o_proj` y `mlp.down_proj`. No se dan detalles sobre los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`).
- Comprension de imagenes: reconocimiento de objetos, identificacion fina (el autor cita identificar un Jaguar F-Type por la forma del aleron con el emblema difuminado), localizacion de monumentos, OCR en escena y lectura de graficos.
- Razonamiento visual e interprete de imagenes en general.
- Modo solo texto: funciona con `num_images=0` y sin argumento `image=`.
- Respuesta directa sin canal de razonamiento propio: la plantilla de chat cierra el prompt de generacion en `assistant to=user<|message|>` para que el modelo conteste sin emitir su etiqueta think.
- Comportamiento sin rechazo (abliterado) en los pesos de lenguaje.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la ablacion direccional en un modelo multimodal, comparando respuestas con y sin direccion de rechazo en las capas indicadas.
- Asistente local en Apple Silicon: ejecucion 100% en dispositivo via `mlx-vlm`, util para flujos que no pueden enviar imagenes a servicios en la nube por confidencialidad.
- OCR en escena y lectura de documentos fotografiados: el tower de vision intacto permite extraer texto de carteles, escaparates o capturas, como el ejemplo del autor leyendo "1501 BROADWAY".
- Analisis de graficos y tablas en imagen: extraccion de valores concretos de graficos de barras (el autor cita leer Q4 = 73 M USD de un grafico).
- Identificacion visual fina en catalogos o inventarios: descripcion detallada de productos, vehiculos o monumentos a partir de una foto.
- Agente local multimodal: integrado en el proyecto Claude Code Local del autor, que expone un servidor compatible con la API de Anthropic sobre MLX para tareas de agente en local.
- Moderacion y analisis de contenido sin restricciones de rechazo: escenarios de auditoria donde el filtro estandar del modelo impide completar la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: aproximadamente 60 GB en bf16 (tamano del repositorio: 59,6 GB); requiere una maquina Apple Silicon con memoria unificada de gran capacidad (no se especifica el minimo exacto).
- GPU recomendadas: no aplica GPU NVIDIA en este formato; el destino es Apple Silicon (serie M con memoria unificada amplia).
- Cabe en GPU consumer: no en tarjetas de 24 GB en bf16; en Apple Silicon solo en configuraciones de memoria unificada alta.
- Opciones de despliegue: `mlx-vlm` (libreria nativa del checkpoint, soporte `muse_glimmer` anadido en el PR #1838 de Blaizzy/mlx-vlm); el ecosistema del autor incluye un servidor local compatible con la API de Anthropic en Claude Code Local. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-MM-bf16 | 29,78B | no disponible | Si (vision + texto) | other | Hugging Face (MLX, bf16) |
| mlx-community/Muse-Glimmer-30B-bf16 (base) | aprox. 30B | no disponible | Si | no disponible | Hugging Face (MLX, bf16) |
| Muse-Glimmer-30B (original de Meta) | aprox. 30B | no disponible | Si | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base en la informacion proporcionada para comparar rendimiento.

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo eliminado de forma deliberada: puede responder a peticiones que el modelo base rechazaria. El uso es responsabilidad del usuario y debe cumplir la legislacion aplicable y la licencia del modelo base.
- Licencia "other": no se detallan los terminos en la informacion proporcionada; hay que consultar la licencia del modelo base antes de uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones; al tratarse de un modelo de ~30B sin benchmarks publicados, la fiabilidad en tareas criticas no esta acreditada.
- Idiomas soportados no disponibles: no hay garantia documentada de cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos o conversaciones largas sin verificarla en la configuracion del checkpoint.
- La ablacion puede degradar capacidades generales (razonamiento, precision) al eliminar componentes direccionales de los pesos; no hay mediciones publicadas del impacto.
- Requiere hardware Apple Silicon de gran memoria (aprox. 60 GB en bf16) y la libreria `mlx-vlm` en version actual; no hay pesos GGUF ni cuantizaciones alternativas en este repositorio.
- La plantilla de chat fuerza respuestas directas sin canal de razonamiento, lo que puede reducir la calidad en tareas que se benefician de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16
- Modelo base (MLX): https://huggingface.co/mlx-community/Muse-Glimmer-30B-bf16
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR de soporte `muse_glimmer`: https://github.com/Blaizzy/mlx-vlm/pull/1838
- Demo en YouTube: https://www.youtube.com/watch?v=5fs_FfkCaDA
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Demo en video (repo): https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16/resolve/main/demo.mp4
