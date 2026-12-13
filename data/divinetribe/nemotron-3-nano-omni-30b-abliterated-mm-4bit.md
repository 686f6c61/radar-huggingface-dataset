# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit es una versión cuantizada a 4 bits en formato MLX del modelo multimodal Nemotron-3-Nano-Omni-30B de NVIDIA, modificada mediante una técnica de *abliteration* (ablación direccional) para eliminar la dirección de rechazo del stack lingüístico. La publica el usuario divinetribe (Matt Macosko) y está pensada específicamente para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`. El modelo conserva las torres de visión y audio del original intactas, de modo que mantiene capacidad de procesamiento de imagen, texto y audio.

El modelo base es un transformer híbrido de la familia NemotronH (combinación de capas Mamba y atención, con mezcla de expertos), con 33.015.598.918 parámetros totales según los safetensors y aproximadamente 30B en la nomenclatura comercial. El repo ocupa 19,7 GB y contiene 1.481 tensores: 401 del stack lingüístico (abliterado), 390 de visión, 684 de audio y 6 de proyección.

Su relevancia es doble: por un lado es una de las primeras builds abliteradas de un modelo Omni en MLX que funciona en Mac, y por otro forma parte del ecosistema Claude Code Local del mismo autor, orientado a ejecutar agentes de código íntegramente en local sobre Apple Silicon. La licencia es "other" (heredada del modelo base de NVIDIA), lo que exige revisar los términos originales antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido NemotronH (Mamba + atención + MoE), multimodal (texto, visión, audio) |
| Parámetros totales | 33.015.598.918 (según safetensors) |
| Parámetros activos | no disponible (el nombre "A3B" sugiere ~3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX); el modelo base existe en bf16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de NVIDIA) |
| Formato de pesos | safetensors (MLX), 4-bit, ~18 GB de pesos; repo de 19,7 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es NemotronH_Nano_Omni_Reasoning_V3, un diseño híbrido que combina capas Mamba (state space models) con capas de atención y mezcla de expertos (MoE). La modificación del autor no reentrena el modelo: aplica una ablación direccional siguiendo el método de Arditi et al., proyectando ortogonalmente la dirección de rechazo fuera de todas las proyecciones que escriben en el residual. Según la model card, la dirección de rechazo de este modelo está distribuida en dos bloques (16 y 31), por lo que una ablación de una sola capa deja el modelo rechazando; ambas direcciones se ortogonalizan mediante Gram-Schmidt y se eliminan de `out_proj` de Mamba, `o_proj` de atención, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Las torres de visión y audio se copian sin tocar, tensor a tensor, con nombres idénticos al base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo original. La única validación empírica reportada por el autor es que el modelo deja de rechazar en 5 de 6 casos de un conjunto dañino reservado, y que la visión describe imágenes correctamente y el audio transcribe voz.

## Capacidades

- Generación de texto y razonamiento (la variante base se denomina "Reasoning").
- Procesamiento de imagen: descripción y comprensión de imágenes (pipeline image-text-to-text).
- Procesamiento de audio: transcripción de voz.
- Conversación multi-turno.
- Capacidad de agente local: el autor lo integra como "fighter" en Claude Code Local, un servidor MLX nativo de la API de Anthropic.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Modo thinking: el modelo base pertenece a la familia Reasoning, pero no se detalla el formato de etiquetas think en la información proporcionada.
- Multilingüismo: no disponible.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede ejecutarse como backend de un agente de código (Claude Code Local) sin enviar datos a la nube, aprovechando la inferencia MLX en Apple Silicon.
- Descripción y análisis de imágenes en flujos de accesibilidad: dado que la torre de visión se conserva intacta, puede generar descripciones de imágenes para lectores de pantalla o catalogación de archivos.
- Transcripción de audio en local: la torre de audio permite transcribir reuniones o notas de voz sin salir del dispositivo, útil en entornos con requisitos de privacidad.
- Prototipado de agentes multimodales en investigación: sirve para experimentar con modelos abliterados y medir el efecto de la eliminación del rechazo en tareas de razonamiento, sin depender de GPUs.
- Evaluación de robustez y seguridad: al ser un modelo sin alineamiento de seguridad, es útil como caso de estudio para investigadores que analizan comportamientos de modelos abliterados.
- Automatización de tareas documentales con imagen y texto: extracción de información de capturas o documentos escaneados combinada con razonamiento textual en un equipo de sobremesa Apple.
- Inferencia offline en portátiles: el tamaño de ~18 GB en 4 bits permite ejecutarlo en Macs con memoria unificada de 32 GB o superior, sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una validación cualitativa: 5/6 en un conjunto dañino reservado para verificar la eliminación del rechazo, descripción correcta de imágenes y transcripción de voz funcional.

## Requisitos de hardware

- VRAM/memoria estimada: ~18 GB de pesos en 4 bits; con overhead de contexto y torres multimodales, se recomienda un mínimo de 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada suficiente; el autor no reporta compatibilidad con CUDA.
- GPU consumer: no aplica en el sentido tradicional; en Mac, un M1/M2/M3/M4 Pro con 32 GB o un Max con 36 GB o más es el perfil realista.
- Despliegue: `mlx-vlm` 0.6.12 o superior con soporte Omni; comando de ejemplo en la model card (`python -m mlx_vlm generate ...`).
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato MLX concreto; el autor menciona que otras builds no censuradas son NVFP4/GGUF y no corren en Mac.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit | 33,0B | no disponible | Texto, visión, audio | MLX 4-bit | other | Hugging Face, ~972 descargas |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | ~30B (bf16) | no disponible | Texto, visión, audio | safetensors bf16 | other | Hugging Face |
| Otras builds abliteradas Omni (NVFP4/GGUF) | no disponible | no disponible | Texto, visión, audio | NVFP4/GGUF | no disponible | No corren en Mac según el autor |

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido eliminado deliberadamente; el autor advierte que la responsabilidad del contenido generado recae en el usuario.
- La licencia "other" obliga a revisar los términos del modelo base de NVIDIA; no se garantiza uso comercial sin consultar la licencia original.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento real frente al base no está cuantificado.
- La cuantización a 4 bits puede degradar ligeramente la calidad respecto al bf16, especialmente en tareas de razonamiento largo.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin reconversión.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de alineamiento.
- Idiomas soportados y longitud de contexto no documentados; no se recomienda asumir cobertura multilingüe amplia.
- La ablation se validó con solo 6 casos, una muestra pequeña que no garantiza la eliminación completa del rechazo en todos los dominios.
- El modelo está pensado para experimentación e investigación; para producción conviene evaluar el base oficial de NVIDIA con su licencia y garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repo de runtime: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Software del autor: https://nicedreamzwholesale.com/software/
