# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit

## Resumen

Este repositorio contiene una versión "abliterated" (sin alineamiento de rechazo) del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, cuantizada a 4 bits y empaquetada para MLX, el framework de Apple para inferencia en silicio de Apple. El autor de la derivación es divinetribe (Matt Macosko), que parte del checkpoint bf16 de mlx-community y aplica una ablación direccional sobre las proyecciones del stack de lenguaje, dejando intactas las torres de visión y audio. El resultado es un modelo tri-modal (texto, imagen y audio) de aproximadamente 33.000 millones de parámetros totales que cabe en unos 18-19,7 GB de disco y puede ejecutarse en Macs con memoria unificada suficiente.

La relevancia de esta ficha no está en el modelo base (propiedad de NVIDIA, con su propia licencia) sino en la derivación: es, según el autor, la primera build abliterada de un Omni en MLX, lo que permite experimentar con un modelo multimodal sin filtros de rechazo en hardware de consumo Apple. El pipeline declarado es image-text-to-text, la librería es mlx y el repo ocupa 19,7 GB con 1.481 tensores.

Conviene subrayar que se trata de una modificación no oficial de un modelo de terceros, con licencia "other" heredada del base, y que la eliminación del alineamiento de seguridad es una decisión deliberada del autor con implicaciones legales y éticas para uso en producción. Los datos de entrenamiento, composición del dataset y benchmarks no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH_Nano_Omni_Reasoning_V3 (híbrida: capas Mamba + atención + MoE, con torres de visión y audio) |
| Parametros totales | 33.015.598.918 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre "30B-A3B" sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el base existe en bf16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de NVIDIA; consultar términos) |
| Formato de pesos | safetensors (MLX), 1.481 tensores: 401 lenguaje + 390 visión + 684 audio + 6 proyección |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida NemotronH que combina capas Mamba (state space models) con capas de atención y mezcla de expertos (MoE), a la que se añaden torres específicas para visión y audio con proyecciones de conexión al stack de lenguaje. La derivación abliterated conserva la estructura tensor a tensor ("name-for-name identical to the base") y solo modifica los pesos del lenguaje: la torre de visión (390 tensores) y la de audio (684 tensores) se copian sin tocar, junto con 6 tensores de proyección.

El método de ablación es el de Arditi et al. (ablación direccional): se identifica la dirección de rechazo en el espacio de activaciones y se elimina de las proyecciones que escriben en el stream residual. El autor señala que en este modelo la dirección está repartida en dos bloques (16 y 31), no en uno solo, y que ambos vectores se ortogonalizan mediante Gram-Schmidt contra las proyecciones `out_proj` de Mamba, `o_proj` de atención, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. No hay información sobre el dataset de entrenamiento original, número de tokens, ni sobre si el base usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el nombre del base incluye "Reasoning", lo que indica un modo de razonamiento extendido (etiquetas think), aunque no se detalla su funcionamiento.
- Comprensión de imágenes: el autor verifica que "describe imágenes correctamente" en la build abliterated.
- Transcripción de audio: la torre de sonido se conserva intacta y transcribe voz según la model card.
- Procesamiento multimodal conjunto (image-text-to-text) con pipeline declarado en Hugging Face.
- Conversación multi-turno (tag "conversational").
- Eliminación del rechazo: verificado 5/6 en un conjunto dañino reservado por el autor.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes: el autor integra el modelo en su proyecto Claude Code Local como uno de los "fighters", lo que sugiere uso agéntico, pero no hay especificación técnica.
- Capacidades multilingües: no disponible.

## Casos de uso

- Procesamiento de documentos escaneados en local: el modelo acepta imagen y texto y puede describir o extraer contenido de capturas, facturas o páginas escaneadas sin enviar datos a la nube, lo que resulta adecuado para flujos con requisitos de privacidad en Macs.
- Transcripción y resumen de reuniones: la torre de audio permite transcribir voz y el stack de lenguaje resumirla en una sola pasada, útil para actas internas en equipos que ya trabajan en Apple Silicon.
- Asistente de accesibilidad: descripción de imágenes y lectura de contenido visual para usuarios con discapacidad visual, ejecutándose en el propio dispositivo.
- Investigación sobre alineamiento y seguridad: al ser una build abliterada verificada, sirve para estudiar la direccionalidad del rechazo en arquitecturas híbridas Mamba-MoE y comparar con el base alineado.
- Prototipado agéntico en local: el autor lo integra en Claude Code Local a través de un servidor compatible con la API de Anthropic, de modo que puede usarse como modelo de agente en tareas de edición de ficheros y ejecución de comandos sin conexión.
- Análisis de contenido audiovisual para moderación o catalogación: al conservar visión y audio intactos, puede etiquetar clips o imágenes en pipelines internos, siempre que el uso cumpla la licencia del base.
- Experimentación con cuantización MLX: referencia práctica para medir el impacto de 4 bits sobre un modelo tri-modal de 33B en memoria unificada de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es la tasa de eliminación del rechazo (5/6 en un conjunto dañino reservado) y el recuento de tensores (1.481 en total).

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 18 GB para los pesos en 4 bits; con overhead de MLX y contexto, se recomienda un mínimo de 24 GB de memoria unificada.
- Hardware objetivo: Apple Silicon exclusivamente (MLX no soporta CUDA). Macs con M3/M4 Pro, Max o Ultra de 32 GB o más son el objetivo realista; un Mac de 16 GB queda muy justo.
- GPU NVIDIA: no aplicable; para CUDA habría que recurrir a otras builds del base (NVFP4 o GGUF citadas por el autor).
- Despliegue: `mlx-vlm` 0.6.12 o superior con soporte Omni; comando de ejemplo en la model card (`python -m mlx_vlm generate ...`).
- Latencia y throughput: no disponible.
- Almacenamiento: 19,7 GB de repo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit | 33,0B totales | no disponible | texto, imagen, audio | other | MLX (Apple Silicon) |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | ~33B (bf16) | no disponible | texto, imagen, audio | other | MLX (Apple Silicon) |
| Otras builds abliterated del Omni (NVFP4 / GGUF) | ~30B | no disponible | texto, imagen, audio | other | CUDA / llama.cpp |
| Nemotron-3-Nano Omni original de NVIDIA | ~30B | no disponible | texto, imagen, audio | other | pesos oficiales |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks que permitan contrastar con alternativas de otros fabricantes; no disponible.

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido eliminado deliberadamente: el modelo puede generar contenido dañino y el usuario es responsable de su uso. No es apto para aplicaciones orientadas al público sin capas de filtrado externas.
- Licencia "other" heredada del base de NVIDIA: es imprescindible revisar los términos del modelo original antes de cualquier uso comercial; la derivación no concede derechos adicionales.
- Solo funciona en Apple Silicon vía MLX; no hay soporte CUDA ni CPU en este repo.
- La cuantización a 4 bits puede degradar el razonamiento y la fidelidad multimodal respecto al bf16; no hay evaluación publicada del delta.
- La ablación se verificó solo en 5/6 casos de un conjunto reservado del propio autor; no es una garantía de eliminación completa del rechazo en todos los dominios.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en tareas de descripción de imágenes o transcripción de audio con ruido.
- Idiomas soportados y longitud de contexto no documentados: no se puede asumir un rendimiento multilingüe ni contextos largos sin probarlos.
- Es una modificación no oficial de un modelo de terceros; los resultados pueden diferir de los del base y no cuentan con soporte de NVIDIA.
- La model card incluye enlaces y datos promocionales del autor (estrellas, descargas) que no constituyen validación técnica independiente.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit
- Modelo base en MLX: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio de runtime: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Patrocinio: https://github.com/sponsors/nicedreamzapp
