# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit es una version cuantizada a 4 bits en formato MLX del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, publicada por el usuario independiente divinetribe. Se trata de un build "abliterated": se ha eliminado la direccion de rechazo (refusal direction) del stack de lenguaje mediante ablacion direccional, mientras que las torres de vision y audio se han copiado sin modificar del modelo base. El resultado es un modelo tri-modal (texto, imagen y audio) que funciona en Apple Silicon a traves de la libreria mlx-vlm.

El modelo base es un transformer hibrido de tipo NemotronH con arquitectura MoE: de los 33.015.598.918 parametros totales, solo una fraccion se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos). Incorpora capas Mamba y atencion, expertos enrutados y expertos compartidos, ademas de torres de vision y audio. El autor afirma que es el primer Omni abliterated en MLX, ya que los otros builds sin censura estan en NVFP4 o GGUF y no se ejecutan en macOS.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de inferencia local multimodal en hardware de consumo Apple; por otro, ilustra las implicaciones tecnicas y eticas de los modelos abliterated, que eliminan la alineacion de seguridad y trasladan toda la responsabilidad de uso al operador. La licencia es "other" y no se detallan los terminos exactos, lo que constituye un riesgo relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido NemotronH (Mamba + atencion) con MoE y torres de vision y audio |
| Parametros totales | 33.015.598.918 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), repo de 19,7 GB; el base esta en bf16 |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados) |
| Formato de pesos | safetensors en formato MLX (1.481 tensores) |

## Arquitectura y entrenamiento

El modelo base Nemotron-3-Nano-Omni-30B-A3B-Reasoning emplea la arquitectura NemotronH, un diseno hibrido que combina capas de espacio de estados (Mamba) con capas de atencion, siguiendo la linea de los modelos Nemotron de NVIDIA. Sobre ese esqueleto se anade un mecanismo de mezcla de expertos (MoE) con expertos enrutados y expertos compartidos, lo que explica la diferencia entre los 33.000 millones de parametros totales y los aproximadamente 3.000 millones activos por token. A esto se suman una torre de vision y una torre de audio, que convierten al modelo en tri-modal.

El proceso de abliteracion aplicado por divinetribe sigue el metodo de ablacion direccional de Arditi et al. El autor documenta que la direccion de rechazo del modelo esta distribuida en dos bloques (16 y 31), no en uno solo, de modo que una ablacion de una sola capa deja al modelo rechazando peticiones. Ambas direcciones se ortogonalizan mediante Gram-Schmidt y se proyectan fuera de todas las proyecciones que escriben en el flujo residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Los 1.481 tensores se desglosan en 401 de lenguaje (abliterados), 390 de vision, 684 de audio y 6 de proyeccion, con nombres identicos a los del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento: el modelo base incluye el sufijo Reasoning, orientado a tareas de razonamiento multi-paso.
- Vision: descripcion de imagenes y comprension de contenido visual; el autor verifica que "describe las imagenes correctamente".
- Audio: transcripcion de voz y procesamiento de entrada de audio.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Conversacion multi-turno en modo chat.
- Capacidad de razonamiento explicito mediante etiquetas think (heredada del modelo base).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta comportamiento agentico especifico, aunque el autor incluye el modelo en su banco de pruebas de agentes locales.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Descripcion y analisis de imagenes en local: un desarrollador puede pasar una fotografia o captura de pantalla al modelo mediante mlx-vlm y obtener una descripcion textual sin enviar datos a la nube, lo que resulta adecuado para material sensible.
- Transcripcion de audio en Apple Silicon: la torre de audio permite convertir voz a texto en un Mac, util para notas de reuniones o dictado sin conexion.
- Asistente multimodal de escritorio: combinando texto, imagen y audio en un mismo modelo, se puede construir un asistente que responda a preguntas sobre documentos escaneados o grabaciones.
- Prototipado de investigacion sobre alineacion: el modelo sirve como objeto de estudio para analizar como se distribuye la direccion de rechazo en arquitecturas hibridas Mamba-MoE, dado que el autor documenta dos bloques implicados.
- Evaluacion de agentes locales: el autor lo integra en su leaderboard Agent-12 y en Claude Code Local, por lo que puede usarse como modelo de agente en tareas de sistema de archivos sobre macOS.
- Inferencia privada de contenido multimodal: al ejecutarse integramente en el dispositivo, es apto para entornos donde la confidencialidad impide usar APIs externas.
- Experimentacion con cuantizacion MLX: util para medir el impacto de 4 bits frente a bf16 en un modelo de 33.000 millones de parametros con componentes de vision y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion aportado por el autor es que la eliminacion del rechazo se verifico en 5 de 6 casos sobre un conjunto danino reservado, lo que no constituye un benchmark de capacidades.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 18 GB para los pesos en 4 bits, mas overhead de contexto y de las torres de vision y audio; el repo completo ocupa 19,7 GB.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; se recomienda un Mac con 32 GB o mas para operar con contexto amplio y entradas multimodales.
- GPU NVIDIA: el formato MLX no se ejecuta en CUDA; para A100, H100 o RTX 4090 habria que recurrir a los builds NVFP4 o GGUF del modelo base.
- GPU de consumo: no aplica en el sentido habitual; el equivalente es un Mac con chip M-series y memoria unificada de 24-32 GB como minimo.
- Despliegue: mlx-vlm 0.6.12 o superior con soporte Omni; el autor mantiene un repositorio de referencia en GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Formato | Licencia |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit | 33,0 B totales / ~3 B activos | no disponible | Texto, vision, audio | MLX 4 bits | other |
| Nemotron-3-Nano-Omni-30B-A3B-Reasoning (bf16) | 33,0 B totales / ~3 B activos | no disponible | Texto, vision, audio | safetensors bf16 | otra de NVIDIA, no detallada |
| Builds abliterated NVFP4 / GGUF del mismo base | 33,0 B totales / ~3 B activos | no disponible | Texto, vision, audio | NVFP4, GGUF | otras, no detalladas |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento que permitan contrastarlo con otros modelos multimodales de tamano similar.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente; el modelo puede generar contenido que el original rechazaria. El propio autor advierte que la responsabilidad recae en el usuario.
- La licencia es "other" y no se explicitan los terminos; no se puede confirmar que el uso comercial este permitido, y ademas hereda las condiciones del modelo base de NVIDIA.
- Solo funciona en el ecosistema MLX y Apple Silicon; no es portable a CUDA sin reconvertir o recurrir a otros builds.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La cuantizacion a 4 bits puede degradar capacidades respecto al bf16, especialmente en tareas de vision y audio; no se aportan mediciones.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en produccion.
- Es un build de un usuario independiente, no oficial de NVIDIA, sin garantias de mantenimiento ni soporte.
- El metodo de abliteracion solo afecta al stack de lenguaje; el comportamiento de las torres de vision y audio es el del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio de referencia: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
