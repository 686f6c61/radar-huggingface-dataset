# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit es una version "abliterated" (sin alineacion de rechazo) del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, convertida a 8 bits para su ejecucion en Apple Silicon mediante MLX. El modelo original es tri-modal: procesa texto, imagen y audio, y emplea una arquitectura hibrida NemotronH con capas Mamba, atencion y mezcla de expertos (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del identificador.

El trabajo lo publica el usuario divinetribe (Matt Macosko) y consiste en eliminar la direccion de rechazo del stack de lenguaje mediante ablacion direccional (Arditi et al.), mientras que las torres de vision y audio se copian sin modificar. El resultado conserva las capacidades de descripcion de imagenes y transcripcion de audio, y segun el autor responde a 6 de 6 peticiones de un conjunto danino reservado sin rechazar.

Su relevancia radica en ser, segun el autor, la primera variante abliterated de un modelo Omni en formato MLX, lo que permite ejecutar un modelo multimodal de 30B en Macs con memoria unificada, algo que las versiones NVFP4 o GGUF no cubren. El repositorio ocupa 35,8 GB y se distribuye en safetensors cuantizados a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH hibrida (Mamba + atencion + MoE), tri-modal (texto, vision, audio) |
| Parametros totales | 30B (segun nomenclatura del identificador; recuento no verificado) |
| Parametros activos | ~3B (segun nomenclatura A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX), ~33 GB |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX), 1.481 tensores |
| Tamano del repositorio | 35,8 GB |
| Modelo base | mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 |
| Libreria | mlx (mlx-vlm 0.6.12+) |

## Arquitectura y entrenamiento

La arquitectura subyacente es NemotronH en configuracion Nano Omni Reasoning V3, una familia hibrida de NVIDIA que combina capas Mamba (maquina de estados), capas de atencion y capas de mezcla de expertos. El identificador A3B indica 30B parametros totales con unos 3B activos por token, lo que reduce el coste de inferencia frente a un transformer denso del mismo tamano. El modelo integra tres torres: lenguaje, vision y audio, con proyecciones que conectan las modalidades al stack de lenguaje.

Sobre el modelo base, el autor aplica una ablacion direccional (Arditi et al.) para eliminar la direccion de rechazo. Segun la model card, esa direccion esta repartida en dos bloques (16 y 31), por lo que una ablacion de una sola capa deja el rechazo activo. Ambas direcciones se ortogonalizan mediante Gram-Schmidt y se proyectan fuera de todas las proyecciones que escriben en el residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Las torres de vision (390 tensores) y audio (684 tensores) se copian sin cambios, junto con 6 tensores de proyeccion; los 401 tensores de lenguaje son los abliterated. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en modo image-text-to-text.
- Razonamiento de multiples pasos (la variante base se denomina Reasoning V3).
- Vision: descripcion de imagenes y comprension de contenido visual.
- Audio: transcripcion de voz.
- Procesamiento conjunto de texto, imagen y audio en una misma conversacion.
- Capacidad de seguir instrucciones sin las restricciones de rechazo del modelo original (alineacion eliminada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede recibir una imagen junto con un prompt y generar una descripcion detallada ejecutandose integramente en Apple Silicon, sin enviar datos a la nube, lo que resulta adecuado para material sensible.
- Transcripcion de audio en dispositivo: la torre de audio permite transcribir grabaciones de voz en un Mac con memoria unificada, util para actas de reuniones o notas de voz sin conexion.
- Asistente multimodal conversacional: combinando texto, imagen y audio en una misma sesion, sirve para consultas como "que se dice en este audio sobre la imagen adjunta", aprovechando el contexto multimodal del modelo.
- Prototipado de agentes locales: dentro del proyecto Claude Code Local del autor, el modelo actua como uno de los "fighters" ejecutados mediante un servidor compatible con la API de Anthropic sobre MLX, para tareas de agente evaluadas por el sistema de archivos.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated con la direccion de rechazo eliminada, es util para estudiar como se distribuye esa direccion en arquitecturas hibridas Mamba-MoE y para comparar comportamiento con y sin alineacion.
- Evaluacion de inferencia multimodal en MLX: sirve como banco de pruebas para medir rendimiento de mlx-vlm con modelos Omni de 30B en hardware Apple, dado que las alternativas NVFP4 y GGUF no se ejecutan en Mac.
- Generacion de contenido sin filtros de rechazo: para casos donde las politicas del modelo base bloquean peticiones legitimas (por ejemplo, redaccion creativa o analisis de contenido sensible), el modelo responde sin negativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la tasa de eliminacion de rechazo: 6 de 6 en un conjunto danino reservado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~33 GB en cuantizacion de 8 bits (el repositorio ocupa 35,8 GB). En Apple Silicon la memoria unificada debe cubrir pesos mas cache KV y activaciones.
- Hardware recomendado: Macs con Apple Silicon y al menos 48 GB de memoria unificada; un Mac de 64 GB o superior ofrece margen para contexto largo y procesamiento de imagen/audio.
- GPU CUDA (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX y la libreria de ejecucion es mlx-vlm; para CUDA habria que usar otras variantes del modelo base (NVFP4 o GGUF, segun la model card).
- Despliegue: mlx-vlm 0.6.12 o superior con soporte Omni, mediante `python -m mlx_vlm generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Formato | Licencia |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit | 30B totales / ~3B activos | no disponible | texto, vision, audio | MLX 8-bit | other |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | 30B / ~3B activos | no disponible | texto, vision, audio | MLX bf16 | other |
| Otras variantes abliterated del Omni (NVFP4 / GGUF) | 30B / ~3B activos | no disponible | texto, vision, audio | NVFP4, GGUF | no disponible |

La diferencia principal frente al modelo base es la eliminacion de la alineacion de rechazo y la cuantizacion a 8 bits, que reduce el peso de ~60 GB en bf16 a ~33 GB. Frente a las otras variantes abliterated mencionadas por el autor, la ventaja es la compatibilidad con Apple Silicon via MLX.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente: el modelo no rechaza peticiones daninas, y la responsabilidad del contenido generado recae en el usuario.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimar la degradacion de calidad frente al modelo base.
- La cuantizacion a 8 bits puede introducir perdida de precision adicional respecto al bf16 original, especialmente en tareas de razonamiento y percepcion fina.
- La licencia es "other": no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del modelo base de NVIDIA y las condiciones del repositorio.
- Solo ejecutable en Apple Silicon con mlx-vlm; no hay soporte documentado para CUDA, vLLM ni llama.cpp en esta variante.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar comportamiento multilingue ni ventanas largas sin verificacion.
- El recuento de parametros no esta verificado y el tamano de pesos no debe inferirse del identificador.
- Proyecto de un autor individual sin proceso de revision formal; la verificacion de que vision y audio funcionan se basa en pruebas del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio de runtime MLX: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
