# divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16

## Resumen

Muse-Glimmer-30B-Abliterated-MM-bf16 es una version multimodal y "abliterated" del modelo Muse-Glimmer-30B de Meta, distribuida en formato MLX bf16 para Apple Silicon por el usuario divinetribe. La abliteracion elimina las direcciones de rechazo del modelo de lenguaje mediante ablacion direccional (Arditi et al.), de modo que el modelo responde sin el comportamiento de negativa habitual del modelo base, manteniendo intacta la torre de vision.

El modelo combina un transformer de lenguaje de aproximadamente 29,8 mil millones de parametros con una torre de vision estilo Qwen2.5-VL de 50 capas (ViT con 2D-RoPE, atencion por ventana y completa, y fusion espacial 2x2), un adaptador GELU y una proyeccion hacia el flujo de texto. El resultado es un modelo image-text-to-text que tanto describe imagenes como genera texto, con 1.436 tensores en el repositorio.

Es relevante porque el autor lo presenta como el primer modelo multimodal abliterated que funciona en Apple MLX, lo que permite ejecutar un asistente sin restricciones de rechazo en hardware local de Apple Silicon. El repositorio ocupa 59,6 GB y la licencia es "other", heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de lenguaje con torre de vision ViT estilo Qwen2.5-VL (50 capas, 2D-RoPE, atencion ventana/completa, fusion espacial 2x2) y adaptador GELU con proyeccion al flujo de texto |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Solo bf16 en este repositorio |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX, bf16) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint mlx-community/Muse-Glimmer-30B-bf16, una conversion a MLX del modelo Muse-Glimmer-30B de Meta. Sobre ese modelo de lenguaje se aplico ablacion direccional: se calculo la direccion de rechazo en la capa 26 mediante diferencia de medias sobre prompts daninos y benignos, y se ortogonalizo fuera de embed_tokens, de todas las proyecciones self_attn.o_proj y de mlp.down_proj. La ablacion afecta solo a los pesos del lenguaje; la torre de vision no se modifica.

La parte visual es un ViT de 50 capas con 2D-RoPE, atencion por ventana y completa y fusion espacial 2x2 al estilo Qwen2.5-VL. La salida de la torre pasa por un adaptador GELU y una proyeccion que la inserta en el flujo de tokens de texto en la posicion del token de imagen. El repositorio conserva 1.436 tensores, incluidos la torre de vision, el adaptador y la proyeccion.

## Capacidades

- Generacion de texto y conversacion multiturno en modo texto (con num_images=0 y sin argumento image).
- Comprension de imagenes: reconocimiento de objetos, identificacion detallada (el autor muestra la identificacion de un Jaguar F-Type por la forma del aleron), reconocimiento de monumentos (Taj Mahal en Agra) y lectura OCR en escenas reales (texto "1501 BROADWAY" en un escaparate).
- Lectura de graficos: extraccion de valores de graficos de barras (el demo cita Q4 = $73M).
- Generacion image-text-to-text mediante la libreria mlx-vlm.
- Comportamiento sin rechazo (abliterated) en el modelo de lenguaje, segun el autor.
- Sin soporte documentado de tool calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno en local en Apple Silicon, y al ser abliterated evita negativas genericas aunque el operador debera filtrar y supervisar las respuestas.
- Lectura de documentos y graficos para investigacion: extrae valores de graficos de barras y textos de escaparates, util para digitalizar informes en entornos sin conexion a la nube.
- Reconocimiento visual en entornos privados: el procesamiento de imagenes ocurre integramente en el dispositivo, adecuado para datos sensibles que no deben salir del hardware local.
- Prototipado de asistentes multimodales en MLX: sirve como referencia para probar la integracion de imagen y texto con la libreria mlx-vlm en equipos Apple.
- Investigacion sobre abliteracion y alineacion: proporciona un caso practico de ablacion direccional en un modelo multimodal, con pesos abiertos para reproducir o comparar.
- Generacion creativa sin restricciones de rechazo: el autor lo orienta a usuarios que necesitan un asistente sin el comportamiento de negativa del modelo original en su propio hardware.
- Indexacion y descripcion de imagenes en archivos locales: puede generar descripciones y extraer texto de imagenes en lotes dentro de un flujo de trabajo en el propio Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: aproximadamente 60 GB en bf16, segun el autor.
- Requiere un equipo Apple Silicon con gran memoria; el autor indica que necesita una maquina Apple Silicon de gran memoria.
- No cabe en GPU consumer convencionales por el tamano del repositorio (59,6 GB).
- Despliegue: exclusivamente via mlx-vlm en Apple Silicon, con instalacion actualizada mediante pip install -U mlx-vlm.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-MM-bf16 | ~29,8 B | No disponible | other | Hugging Face (divinetribe) | Multimodal, abliterated, MLX bf16 |
| mlx-community/Muse-Glimmer-30B-bf16 | ~29,8 B | No disponible | No disponible | Hugging Face | Modelo base en MLX, sin abliterar |
| Muse-Glimmer-30B (Meta) | ~30 B | No disponible | No disponible | No disponible | Modelo original de Meta |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina las direcciones de rechazo, lo que puede aumentar el riesgo de respuestas nocivas o inapropiadas; el autor exige responsabilidad en el uso y el cumplimiento de leyes y de la licencia del modelo base.
- La licencia "other" del repositorio puede imponer restricciones de uso comercial; no se detallan los terminos.
- El modelo solo esta disponible en bf16 para MLX y requiere equipos Apple Silicon de gran memoria, lo que limita su despliegue en servidores Linux o GPUs convencionales.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- No se documentan idiomas soportados ni longitud de contexto.
- La plantilla de chat termina el prompt de generacion en "assistant to=user<|message|>" para que el modelo responda directamente en lugar de emitir su propio canal de razonamiento; es un comportamiento a tener en cuenta en integraciones.
- Los datos de demos y estadisticas provienen del propio autor y no estan verificados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Muse-Glimmer-30B-bf16
- Demo en video: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16/resolve/main/demo.mp4
- Demo en YouTube: https://www.youtube.com/watch?v=5fs_FfkCaDA
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Pull request de soporte muse_glimmer: https://github.com/Blaizzy/mlx-vlm/pull/1838
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Perfil de Hugging Face del autor: https://huggingface.co/divinetribe
