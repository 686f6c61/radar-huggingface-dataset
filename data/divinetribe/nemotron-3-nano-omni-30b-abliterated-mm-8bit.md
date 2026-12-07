# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit es una compilación no oficial del modelo tri-modal Nemotron-3-Nano-Omni-30B de NVIDIA, publicada por el usuario divinetribe en Hugging Face. Se trata de una versión "abliterated" (sin alineamiento de seguridad) convertida a formato MLX y cuantizada a 8 bits para su ejecución en Apple Silicon. El modelo procesa texto, imagen y audio, y conserva intactas las torres de visión y sonido mientras elimina la dirección de rechazo únicamente del stack lingüístico.

El modelo base es mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16, una variante multimodal del Nemotron-3 Nano con arquitectura híbrida que combina capas Mamba, atención y mezcla de expertos (MoE). El resultado es un artefacto de aproximadamente 33 GB con 1.481 tensores, pensado para desarrolladores que necesitan un modelo multimodal sin restricciones de rechazo ejecutándose localmente en un Mac.

Su relevancia actual radica en ser, según el autor, la primera compilación abliterated de un modelo Omni en formato MLX; las alternativas sin censura existentes están en NVFP4 o GGUF y no funcionan de forma nativa en Apple Silicon. No obstante, se trata de un modelo derivado, no oficial, con licencia "other" y sin garantías de soporte por parte de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba + atención + MoE (NemotronH_Nano_Omni_Reasoning_V3) |
| Parametros totales | 33.015.598.918 |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, es decir, ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base está en bf16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura NemotronH, una combinación de capas Mamba (modelos de espacio de estados), capas de atención y capas de mezcla de expertos. La compilación abliterated conserva 1.481 tensores: 401 del stack lingüístico (modificados), 390 de visión, 684 de audio y 6 de proyección, con nombres idénticos a los del modelo base. La técnica de ablación direccional (Arditi et al.) se aplicó sobre dos bloques (16 y 31), ya que una ablación de una sola capa no eliminaba el rechazo. Ambas direcciones se ortogonalizaron mediante Gram-Schmidt y se sustrajeron de todas las proyecciones que escriben en el residual: `out_proj` de Mamba, `o_proj` de atención, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La cuantización a 8 bits y la conversión a MLX las realizó el autor de la compilación, no NVIDIA.

## Capacidades

- Generación de texto y razonamiento (el nombre del modelo base incluye "Reasoning").
- Procesamiento de imagen: describe imágenes correctamente según el autor.
- Procesamiento de audio: transcribe voz.
- Conversación multi-turno (pipeline image-text-to-text, tag conversational).
- Modo de razonamiento heredado del modelo base (no se detalla el formato de las etiquetas think).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor lo incluye como candidato en su leaderboard de agentes locales, pero no se documentan capacidades específicas.
- Capacidades multilingües: no disponible.
- Sin alineamiento de seguridad: el rechazo se ha eliminado del stack lingüístico (verificado 6/6 en un conjunto dañino reservado, según el autor).

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar texto, imagen y audio en un solo flujo, lo que permite construir un asistente de escritorio que describa capturas de pantalla y transcriba notas de voz sin enviar datos a la nube.
- Transcripción y análisis de reuniones: la torre de audio permite transcribir intervenciones y, con el stack lingüístico, resumir y extraer tareas en una sola pasada sobre hardware Apple Silicon.
- Descripción de imágenes para accesibilidad: generación de texto alternativo y descripciones detalladas de contenido visual en aplicaciones locales, aprovechando que la torre de visión se conserva intacta.
- Investigación sobre alineamiento y seguridad: el modelo sirve como caso de estudio para medir cómo la ablación direccional afecta al comportamiento de rechazo y a la calidad general, comparándolo con el modelo base bf16.
- Agente local en Claude Code Local: el autor lo integra como uno de los modelos ejecutables en su servidor MLX compatible con la API de Anthropic, útil para pipelines de agentes que requieren ejecución 100% en dispositivo.
- Prototipado de aplicaciones multimodales en MLX: desarrolladores que quieran validar flujos image-text-to-text y audio-text antes de invertir en infraestructura GPU, gracias a la cuantización de 8 bits que reduce el peso a ~33 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una verificación cualitativa: 6/6 en un conjunto dañino reservado para confirmar la eliminación del rechazo, descripción correcta de imágenes y transcripción de voz funcional. No hay datos de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM/unified memory estimada: ~33 GB para los pesos en 8 bits, más overhead de contexto y caché KV; se recomienda un Mac con al menos 48 GB de memoria unificada, y 64 GB o más para contextos largos y uso multimodal simultáneo.
- GPU recomendadas: Apple Silicon de gama alta (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No está pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: mlx-vlm (versión 0.6.12 o superior con soporte Omni), servidor MLX compatible con la API de Anthropic del proyecto Claude Code Local. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit | 33,0 B | no disponible | texto, imagen, audio | other | MLX, Apple Silicon |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | ~33 B | no disponible | texto, imagen, audio | other | MLX, bf16 |
| Otras compilaciones abliterated del mismo modelo (NVFP4 / GGUF) | ~30 B | no disponible | texto, imagen, audio | other | NVFP4, GGUF; no ejecutables en Mac |

No se dispone de datos de rendimiento comparativo entre estas variantes. La diferencia principal frente al modelo base es la eliminación del rechazo y la cuantización a 8 bits, que reduce el peso a la mitad aproximadamente a cambio de una posible pérdida de precisión.

## Limitaciones y advertencias

- Alineamiento de seguridad eliminado: el modelo no rechazará peticiones dañinas; el autor declara explícitamente que la responsabilidad del uso recae en el usuario.
- Compilación no oficial: no está respaldada por NVIDIA ni por mlx-community; puede contener errores de conversión o de cuantización no documentados.
- Licencia "other": es necesario revisar los términos del modelo base de NVIDIA antes de cualquier uso comercial; la licencia del derivado no está detallada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que cuantifiquen la degradación introducida por la ablación.
- Idiomas y contexto: no se especifican, lo que impide garantizar un rendimiento multilingüe o ventanas de contexto concretas en producción.
- Dependencia de ecosistema: requiere mlx-vlm 0.6.12 o superior y hardware Apple Silicon; no es portable a otras plataformas sin reconversión.
- Posible pérdida de calidad por la ablación: al eliminar direcciones del residual en múltiples proyecciones, puede degradarse la coherencia o el razonamiento en comparación con el modelo base bf16; no se aportan métricas que lo descarten.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio de ejecución: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Paper de referencia de la técnica de ablación (Arditi et al.): no disponible en la información proporcionada.
