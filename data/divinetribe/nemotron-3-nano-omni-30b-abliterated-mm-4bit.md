# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit es una compilación no oficial, en formato MLX y cuantizada a 4 bits, del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, publicada por el usuario divinetribe. El modelo original es un transformer híbrido (capas Mamba y atención, con mezcla de expertos) capaz de procesar texto, imagen y audio, y esta versión lo adapta para su ejecución en Apple Silicon mediante la librería mlx-vlm. El repositorio ocupa 19,7 GB y contiene 33.015.598.918 parámetros totales según los safetensors.

La modificación principal respecto al modelo base es la eliminación de la dirección de rechazo ("abliteration") aplicada únicamente a la pila de lenguaje: las torres de visión y audio se copian sin alterar. Según la model card, el autor verifica la eliminación del rechazo en 5 de 6 casos de un conjunto de prueba dañino, y confirma que la descripción de imágenes y la transcripción de audio siguen funcionando. Es, según el autor, la primera compilación abliterada de un Omni en MLX.

Su relevancia es doble: por un lado, permite ejecutar localmente en un Mac un modelo multimodal de 30B con contexto de razonamiento; por otro, ilustra las técnicas de ablación direccional aplicadas a arquitecturas híbridas con MoE, un caso poco documentado. La licencia es "other", heredada del modelo base de NVIDIA, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba y atencion, mezcla de expertos (MoE), con torres de vision y audio |
| Parametros totales | 33.015.598.918 |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, es decir, aproximadamente 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base esta en bf16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de NVIDIA) |
| Formato de pesos | safetensors en formato MLX (1.481 tensores: 401 de lenguaje, 390 de vision, 684 de audio, 6 de proyeccion) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas Mamba (modelos de espacio de estados) con capas de atención tradicional, e incorpora mezcla de expertos en la pila de lenguaje. A esto se añaden dos torres específicas, una de visión y otra de audio, conectadas mediante proyecciones al espacio del lenguaje; el pipeline declarado es image-text-to-text. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y las fases de RLHF o DPO del modelo original no están disponibles en la información proporcionada.

La innovación técnica de esta compilación es el método de ablación direccional (Arditi et al.) aplicado sobre una arquitectura híbrida. Según la model card, la dirección de rechazo no se concentra en una sola capa sino que se distribuye en dos bloques (16 y 31), de modo que una ablación de una sola capa deja el modelo rechazando. El autor calcula ambas direcciones, las ortogonaliza mediante Gram-Schmidt y las elimina de todas las proyecciones que escriben en el flujo residual: `out_proj` de Mamba, `o_proj` de atención, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Las torres de visión y audio no se modifican.

## Capacidades

- Generación de texto y razonamiento: el modelo base incluye "Reasoning" en su nombre y dispone de modo de pensamiento con etiquetas think.
- Procesamiento de imagen: descripción y análisis de imágenes a través de la torre de visión, verificada por el autor.
- Procesamiento de audio: transcripción de voz según la model card.
- Conversación multimodal multi-turno (pipeline image-text-to-text).
- Razonamiento multi-paso orientado a tareas de agente.
- Ejecución local en Apple Silicon mediante mlx-vlm 0.6.12 o superior.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de escritorio totalmente local en Mac: el modelo se ejecuta con mlx-vlm sobre Apple Silicon sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad y para el procesamiento de documentos sensibles.
- Descripción y análisis de imágenes en flujos de accesibilidad: la torre de visión permite generar descripciones textuales de fotografías o capturas para lectores de pantalla, ejecutándose en el propio equipo.
- Transcripción de audio local: la torre de sonido transcribe voz, lo que sirve para generar actas de reuniones o subtítulos sin depender de servicios externos.
- Agente de código en local: el autor integra el modelo en Claude Code Local, un servidor compatible con la API de Anthropic que ejecuta Claude Code en el dispositivo; el modelo actúa como motor de razonamiento del agente.
- Investigación sobre alineación y seguridad: al ser una compilación abliterada, resulta útil para estudiar cómo se distribuye la dirección de rechazo en arquitecturas híbridas con MoE y para evaluar la eficacia de las técnicas de ablación.
- Prototipado multimodal sin GPU dedicada: permite probar pipelines de imagen-texto y audio-texto en hardware de consumo Apple antes de desplegar en infraestructura con GPU.
- Evaluación comparativa de cuantización: la versión 4-bit MLX frente al base bf16 permite medir la degradación de calidad en tareas multimodales y de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta una verificación cualitativa de la eliminación del rechazo (5 de 6 casos en un conjunto retenido de prompts dañinos), sin métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 18 GB para los pesos en 4 bits, más el espacio adicional para el contexto y las cachés de atención y Mamba; se recomienda disponer de al menos 24 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con mlx-vlm 0.6.12 o superior; no está pensado para GPU NVIDIA, ya que el formato es MLX y no GGUF ni NVFP4.
- Cabe en equipos Mac con 24 GB o más de memoria unificada (por ejemplo, MacBook Pro con chip M-series Pro o Max); en configuraciones de 16 GB el margen es muy ajustado.
- Despliegue: `python -m mlx_vlm generate` con el modelo indicado; el autor mantiene un repositorio de referencia en GitHub para el runtime.
- Latencia y throughput: no disponibles.
- Alternativas de despliegue en GPU: no disponibles para este repositorio concreto; el autor menciona que existen compilaciones abliteradas en NVFP4 y GGUF, pero no se detallan en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit | 33.015.598.918 | no disponible | MLX safetensors 4-bit | other | Hugging Face, 914 descargas |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | ~30B (A3B) | no disponible | MLX safetensors bf16 | other | Hugging Face, modelo base |
| Otras compilaciones abliteradas del Omni (NVFP4, GGUF) | ~30B | no disponible | NVFP4 / GGUF | other | Mencionadas por el autor, sin datos concretos |

No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes. La diferencia principal entre ellas es el formato y el hardware objetivo: MLX para Apple Silicon, NVFP4 y GGUF para GPU.

## Limitaciones y advertencias

- La alineación de seguridad ha sido eliminada deliberadamente: el modelo puede generar contenido dañino y el usuario es responsable de su uso.
- La ablación se aplicó solo a la pila de lenguaje; las torres de visión y audio conservan su comportamiento original, lo que puede producir respuestas inconsistentes entre modalidades.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala, agravado por la cuantización a 4 bits, que puede degradar la precisión en tareas de razonamiento y matemáticas.
- Licencia "other" heredada de NVIDIA: es imprescindible revisar los términos del modelo base antes de cualquier uso comercial, ya que la licencia de una compilación derivada no puede ser más permisiva que la original.
- Idiomas soportados y longitud de contexto no documentados; no se recomienda asumir cobertura multilingüe amplia ni ventanas de contexto largas sin verificarlas.
- Es una compilación no oficial mantenida por un particular, sin garantías de soporte, actualizaciones ni corrección de errores.
- Requiere una versión reciente de mlx-vlm (0.6.12 o superior); versiones anteriores no soportan la arquitectura Omni.
- El número de descargas (914) y la ausencia de "likes" indican una adopción todavía limitada, con poca validación comunitaria independiente.
- La verificación de la eliminación del rechazo se basa en un conjunto de prueba pequeño (6 casos), lo que no constituye una evaluación exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio de runtime: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Patrocinio: https://github.com/sponsors/nicedreamzapp
