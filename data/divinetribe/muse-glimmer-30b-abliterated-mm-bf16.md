# divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16

## Resumen

Muse-Glimmer-30B-Abliterated-MM-bf16 es una version modificada del modelo multimodal Muse-Glimmer-30B de Meta, publicada por el usuario divinetribe en Hugging Face. Se trata de un fine-tune de tipo "abliterated": se ha eliminado la direccion de rechazo (refusal direction) mediante ablacion direccional siguiendo el metodo de Arditi et al., de modo que el modelo deja de emitir respuestas de negativa ante peticiones que el modelo original rechazaria. La intervencion se aplica unicamente a los pesos de lenguaje, mientras que la torre de vision, el adaptador y la proyeccion permanecen intactos, por lo que la comprension de imagenes sigue funcionando.

El modelo conserva la arquitectura multimodal del original: un transformer de lenguaje de aproximadamente 29.800 millones de parametros combinado con un ViT de 50 capas al estilo Qwen2.5-VL (RoPE 2D, atencion de ventana y completa, fusion espacial 2x2) que se conecta al flujo de texto mediante un adaptador GELU y una proyeccion. Los pesos se distribuyen en formato bf16 y safetensors para MLX, con un total de 1.436 tensores y un tamano de repositorio de 59,6 GB, pensado para ejecucion local en Apple Silicon.

Su relevancia es doble: por un lado, es una de las primeras propuestas de modelo multimodal abliterated ejecutable en MLX, lo que permite inferencia local de vision-lenguaje sin las restricciones de rechazo del modelo base; por otro, se integra en el ecosistema Claude Code Local y en la libreria mlx-vlm, que anadio soporte nativo para la arquitectura `muse_glimmer`. La licencia es "other", heredada del modelo base, con las implicaciones que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: LLM Muse-Glimmer-30B + ViT de 50 capas estilo Qwen2.5-VL con adaptador GELU y proyeccion |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (unica publicada en este repo); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors (MLX, bf16) |
| Tamano del repositorio | 59,6 GB |
| Numero de tensores | 1.436 |
| Libreria | mlx-vlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Muse-Glimmer-30B-bf16`, la conversion a MLX del Muse-Glimmer-30B de Meta. La parte de lenguaje es un transformer denso de ~29,8 B de parametros; la parte visual es un ViT de 50 capas con RoPE 2D, atencion alterna de ventana y completa, y fusion espacial 2x2, conectado al stream de texto mediante un adaptador GELU seguido de una proyeccion que se inserta en la posicion del token de imagen. Esta arquitectura de vision es la misma que emplea la familia Qwen2.5-VL.

La modificacion principal es la ablacion direccional descrita por Arditi et al.: se calcula una direccion de rechazo a partir de la diferencia de medias entre activaciones ante prompts daninos y prompts inofensivos en la capa 26, y se ortogonaliza esa direccion fuera de `embed_tokens`, de cada `self_attn.o_proj` y de cada `mlp.down_proj`. La torre de vision no se toca. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; la model card solo documenta la intervencion de ablacion.

Una particularidad relevante es la plantilla de chat: el prompt de generacion termina en `assistant to=user<|message|>`, de forma que el modelo responde directamente en lugar de emitir su propio canal de razonamiento (etiquetas think). Este detalle condiciona el comportamiento en produccion y conviene respetarlo al construir prompts.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes: descripcion, reconocimiento de objetos, identificacion fine-grained (por ejemplo, distinguir el modelo exacto de un coche por la forma del aleron con la insignia desenfocada), reconocimiento de monumentos y lugares (ubicar el Taj Mahal en Agra).
- OCR en escenas naturales (lectura de rotulos como "1501 BROADWAY" en un escaparate).
- Lectura de graficos y extraccion de valores (por ejemplo, Q4 = 73 M USD de un grafico de barras).
- Respuestas sin comportamiento de rechazo ante peticiones que el modelo base declinaria.
- Entrada image-text-to-text con soporte de multiples imagenes mediante `num_images`.
- Modo solo texto con `num_images=0` y sin argumento `image`.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modelo se integra en el leaderboard de agentes locales Agent-12.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local de vision en Apple Silicon: cargar el modelo con `mlx-vlm` y usarlo para describir, analizar y responder preguntas sobre imagenes sin enviar datos a la nube, aprovechando el formato bf16 y la integracion nativa de la arquitectura `muse_glimmer`.
- Analisis de documentos y capturas con OCR: extraer texto de fotografias de escaparates, carteles o pantallas y combinarlo con razonamiento textual en una sola pasada.
- Interpretacion de graficos en informes: extraer series y valores concretos de graficos de barras o lineas para alimentar pipelines de analisis de datos.
- Investigacion sobre alineacion y seguridad: estudiar el efecto de la ablacion direccional comparando el comportamiento del modelo base y el abliterated en tareas de rechazo, sesgo y utilidad.
- Prototipado de agentes locales: integrar el modelo como "fighter" en Claude Code Local mediante el servidor MLX compatible con la API de Anthropic, para tareas de agente evaluadas por el sistema de ficheros.
- Catalogacion visual especializada: identificacion fine-grained de vehiculos, monumentos o productos a partir de imagenes, util en inventarios, turismo o comercio.
- Entorno de pruebas sin restricciones para red teaming: disponer de un modelo multimodal local que no declina peticiones permite evaluar defensas y filtros externos en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: ~60 GB en bf16, segun la model card; se requiere una maquina Apple Silicon con memoria unificada grande (orden de 64 GB o superior para dejar margen al sistema y al contexto).
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma nativa, ya que el repo es MLX para Apple Silicon; no se documenta una variante CUDA.
- Consumer GPU: no cabe en GPUs de consumo tipo RTX 4090 (24 GB) en bf16; no se ofrece cuantizacion alternativa en este repositorio.
- Despliegue: `mlx-vlm` (version actualizada, `pip install -U mlx-vlm`); soporte de la arquitectura `muse_glimmer` anadido en el PR #1838. No se documenta vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-MM-bf16 | ~29,8 B | no disponible | Vision + texto | other | Hugging Face, MLX |
| mlx-community/Muse-Glimmer-30B-bf16 (base) | ~29,8 B | no disponible | Vision + texto | segun modelo base | Hugging Face, MLX |
| Muse-Glimmer-30B (Meta, original) | ~29,8 B | no disponible | Vision + texto | segun licencia de Meta | Hugging Face |

La comparacion con alternativas de otros fabricantes (por ejemplo, familias Qwen2.5-VL o Llama Vision) no puede completarse con datos verificados en la informacion proporcionada; los datos de contexto, rendimiento y licencia de esas alternativas no se incluyen aqui.

## Limitaciones y advertencias

- La ablacion elimina el comportamiento de rechazo: el modelo puede generar contenido danino, ilegal o inseguro. El uso es responsabilidad del usuario y debe cumplir la legislacion aplicable y la licencia del modelo base.
- La licencia es "other" y hereda las condiciones del modelo base de Meta; es imprescindible revisar los terminos originales antes de cualquier uso comercial.
- Solo se publican pesos en bf16 para MLX; no hay cuantizaciones ni formatos alternativos en este repositorio, lo que limita el despliegue a equipos Apple Silicon de gran memoria.
- La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, los idiomas soportados ni el contexto maximo, lo que dificulta evaluar su robustez en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de identificacion fine-grained y OCR donde el modelo puede inventar detalles plausibles.
- La plantilla de chat esta modificada para responder directamente sin canal de razonamiento; usarla con otras plantillas puede degradar la calidad de las respuestas.
- No hay benchmarks publicados que permitan comparar su rendimiento con el modelo base ni con alternativas.
- La torre de vision no ha sido modificada, por lo que conserva los sesgos y limitaciones del modelo original en tareas visuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16
- Modelo base en MLX: https://huggingface.co/mlx-community/Muse-Glimmer-30B-bf16
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR de soporte `muse_glimmer` en mlx-vlm: https://github.com/Blaizzy/mlx-vlm/pull/1838
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Demo en YouTube: https://www.youtube.com/watch?v=5fs_FfkCaDA
- Software del autor: https://nicedreamzwholesale.com/software/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
