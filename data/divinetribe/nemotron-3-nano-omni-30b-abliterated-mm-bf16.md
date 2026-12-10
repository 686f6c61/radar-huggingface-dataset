# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 es una compilación no oficial, en precisión completa bf16 y formato MLX, del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, publicada por el usuario divinetribe. El modelo original es un transformer híbrido con capas Mamba y atención, con arquitectura MoE de 30B parámetros totales y aproximadamente 3B activos por token, capaz de procesar texto, imagen y audio (tri-modal). Esta versión aplica una técnica de "abliteration" (ablación direccional del vector de rechazo) sobre la torre de lenguaje, dejando intactas las torres de visión y audio.

El interés de esta ficha es doble: por un lado documenta el modelo base de NVIDIA y sus capacidades multimodales; por otro, describe una modificación que elimina la alineación de seguridad del modelo, lo que tiene implicaciones legales y éticas relevantes para cualquier uso en producción. El repositorio ocupa 66 GB y contiene 33.015.598.918 parámetros según los safetensors publicados.

La relevancia actual radica en que es una de las primeras builds "abliterated" de un modelo Omni ejecutable en Apple Silicon vía MLX, y existe una conversión comunitaria a GGUF para llama.cpp, lo que amplía su accesibilidad más allá del ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba + atención con MoE (NemotronH_Nano_Omni_Reasoning_V3) |
| Parametros totales | 33.015.598.918 (33B) |
| Parametros activos | Aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (repo principal); GGUF Q4_K_M disponible en repo comunitario |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base NVIDIA; consultar términos de NVIDIA Nemotron) |
| Formato de pesos | safetensors (MLX); GGUF en conversión externa |

## Arquitectura y entrenamiento

El modelo base Nemotron-3-Nano-Omni-30B-A3B-Reasoning emplea una arquitectura híbrida que combina capas Mamba (state space model) con capas de atención tradicional, organizadas en un esquema MoE con expertos enrutados y un experto compartido. Según la model card, el checkpoint contiene 1.481 tensores: 401 de la torre de lenguaje, 390 de visión, 684 de audio y 6 de proyección. La componente "Reasoning" del nombre sugiere entrenamiento con datos de razonamiento y posiblemente RLHF/DPO, aunque los detalles concretos de composición del dataset y número de tokens de entrenamiento no están disponibles en la información proporcionada.

La modificación de esta build aplica ablación direccional según el método de Arditi et al. El autor documenta que la dirección de rechazo del modelo está distribuida en dos bloques (16 y 31), no en uno solo, y que ambos vectores se ortogonalizan mediante Gram-Schmidt contra todas las proyecciones que escriben en el stream residual: `out_proj` de Mamba, `o_proj` de atención, `fc2` de expertos enrutados, `down_proj` del experto compartido y los embeddings de tokens. Las torres de visión y audio se copian sin modificar. No hay innovaciones de decodificación especulativa ni atención lineal documentadas más allá de la propia arquitectura Mamba híbrida.

## Capacidades

- Generación de texto y razonamiento multi-paso (variante Reasoning del modelo base).
- Procesamiento de imagen: descripción y comprensión visual (pipeline image-text-to-text).
- Procesamiento de audio: transcripción de voz según la model card.
- Conversación multi-turno.
- Capacidad multimodal combinada texto + imagen + audio en una misma inferencia.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta modo "thinking" explícito más allá de la etiqueta Reasoning del modelo base.
- Multilingüismo: no disponible.

## Casos de uso

- Análisis de documentos escaneados con audio asociado: el modelo puede recibir una imagen y una transcripción de audio en la misma sesión, útil para actas de reuniones con capturas de pantalla.
- Transcripción y resumen de reuniones: la torre de audio permite transcribir y la torre de lenguaje resumir en una sola pasada, sin pipeline separado de ASR + LLM.
- Descripción de imágenes para accesibilidad: generación de texto alternativo en aplicaciones de lectura para personas con discapacidad visual, ejecutándose localmente en Apple Silicon.
- Prototipado de agentes locales en macOS: el autor lo integra en Claude Code Local como servidor MLX nativo de API Anthropic, lo que permite experimentar con agentes on-device sin enviar datos a la nube.
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de ablación direccional y de evaluación de robustez de mecanismos de rechazo en modelos multimodales.
- Evaluación comparativa de inferencia MLX frente a GGUF: útil para medir throughput y latencia de un modelo MoE híbrido de 33B en hardware consumer Apple.
- Filtrado de contenido en pipelines de moderación (con cautela): puede usarse como clasificador de imágenes y audio, aunque la ausencia de alineación de seguridad exige supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una verificación cualitativa: 6/6 de rechazo eliminado en un conjunto dañino reservado, descripción correcta de imágenes y transcripción funcional de audio.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 62 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 64-80 GB de memoria unificada o VRAM.
- En Apple Silicon: requiere un Mac con 64 GB o más de memoria unificada (M2 Ultra, M3 Max 64GB+, M4 Max); el repo está pensado para MLX.
- En GPU NVIDIA: A100 80GB, H100 80GB o configuraciones multi-GPU para bf16; en consumer, la versión GGUF Q4_K_M reduce el requisito a aproximadamente 18-20 GB, viable en RTX 4090 (24 GB) y RTX 3090.
- Opciones de despliegue: mlx-vlm 0.6.12 o superior para MLX; llama.cpp con el parche documentado en `conversion/nemotron.py` para GGUF; no se documenta soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 | 33B totales / ~3B activos | No disponible | Texto, imagen, audio | other | MLX, GGUF comunitario |
| Nemotron-3-Nano-Omni-30B-A3B-Reasoning (base NVIDIA) | 30B totales / ~3B activos | No disponible | Texto, imagen, audio | NVIDIA Nemotron | Pesos originales |
| Versiones abliterated NVFP4 / GGUF del mismo base | 30B | No disponible | Texto, imagen, audio | other | NVFP4, GGUF (sin soporte Mac) |

No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- La alineación de seguridad ha sido eliminada deliberadamente: el modelo generará contenido que el original rechazaría. El autor lo declara explícitamente y traslada la responsabilidad al usuario.
- Riesgo elevado de uso indebido en producción; no apto para aplicaciones orientadas al público sin capas adicionales de moderación.
- La licencia "other" hereda probablemente restricciones del modelo base de NVIDIA; es imprescindible revisar los términos de NVIDIA Nemotron antes de cualquier uso comercial. La modificación puede infringir cláusulas de la licencia original.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Idiomas soportados y longitud de contexto no documentados, lo que dificulta planificar despliegues multilingües o con contexto largo.
- La ablación se validó solo con 6 ejemplos; la robustez del borrado del rechazo en dominios no evaluados es incierta.
- El repositorio tiene 1.265 descargas y 2 likes, con fecha de creación en 2026; es un artefacto comunitario sin revisión formal.
- La conversión a GGUF requiere un parche manual en llama.cpp, lo que añade fricción y riesgo de errores en el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Conversión GGUF comunitaria: https://huggingface.co/wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF
- Repositorio de runtime MLX: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Discusión sobre la conversión GGUF: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16/discussions/1
- Perfil del autor: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
