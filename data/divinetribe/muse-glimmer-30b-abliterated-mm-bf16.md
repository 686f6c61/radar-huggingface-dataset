# divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16

## Resumen

Muse-Glimmer-30B-Abliterated-MM-bf16 es un modelo multimodal (visión y lenguaje) de 30.000 millones de parámetros, derivado de `mlx-community/Muse-Glimmer-30B-bf16` (conversión MLX del Meta Muse-Glimmer-30B) y publicado por el usuario divinetribe. Se trata de una versión "abliterated": se han eliminado las direcciones de rechazo (refusal directions) de los pesos de lenguaje mediante ablación direccional, de modo que el modelo responde sin el comportamiento de negativa típico del modelo base. La torre de visión, el adaptador y la proyección permanecen intactos, por lo que mantiene la comprensión de imágenes.

El modelo está empaquetado en bf16 para Apple Silicon usando la librería `mlx-vlm`, con unos 29.776 millones de parámetros en los pesos y un repositorio de 59,6 GB. Su pipeline es `image-text-to-text` y combina un ViT de 50 capas estilo Qwen2.5-VL con un backbone de lenguaje transformer. Es relevante porque, según su autor, es uno de los primeros modelos multimodales abliterated ejecutables en Apple MLX, lo que permite despliegue local en hardware Apple de gran memoria sin censura integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: ViT de 50 capas (estilo Qwen2.5-VL, 2D-RoPE, atención ventana/completa, merge espacial 2×2) + adaptador GELU + proyección al flujo de texto |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 en el repositorio; no se listan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | other (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (formato MLX, librería mlx-vlm) |

## Arquitectura y entrenamiento

El modelo combina una torre de visión con un backbone de lenguaje transformer. La torre de visión es un ViT de 50 capas con atención de ventana y completa alternada, RoPE 2D y una operación de merge espacial 2×2; su salida pasa por un adaptador GELU y una proyección que la inserta en el flujo de tokens de texto en la posición del token de imagen. El modelo base es `mlx-community/Muse-Glimmer-30B-bf16`, conversión MLX del Meta Muse-Glimmer-30B.

El proceso de abliteración aplica ablación direccional (Arditi et al.): se calcula la dirección de rechazo en la capa 26 mediante la diferencia de medias sobre prompts dañinos y benignos, y se ortogonaliza respecto a esa dirección en `embed_tokens`, en cada `self_attn.o_proj` y en cada `mlp.down_proj`. Solo se modifican los pesos de lenguaje; la torre de visión no se toca. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y respuesta conversacional en modo multimodal y solo texto.
- Comprensión de imágenes: reconocimiento de objetos, identificación detallada, puntos de referencia, OCR en escenas reales y lectura de gráficos.
- Respuestas sin el comportamiento de rechazo del modelo base (abliterated).
- Soporte de chat template con generación directa (la plantilla cierra el prompt en `assistant to=user<|message|>` para evitar que el modelo emita su canal de razonamiento).
- Integración con `mlx-vlm` para carga, aplicación de plantilla y generación.
- No se documentan tool calling, function calling, agentes multi-paso ni capacidades de audio en la información disponible.

## Casos de uso

- Reconocimiento visual detallado en local: el modelo identifica objetos concretos a partir de detalles finos (por ejemplo, el modelo exacto de un vehículo por la forma del alerón) gracias a la torre ViT de 50 capas y a la proyección al flujo de texto.
- OCR en escenas reales: lectura de texto en carteles, escaparates o documentos fotografiados; el autor demuestra la lectura de rótulos como "1501 BROADWAY".
- Lectura de gráficos y tablas: extracción de valores concretos de gráficos de barras (por ejemplo, Q4 = $73M), útil para análisis de informes en local.
- Asistente sin restricciones para investigación: usuarios que necesitan un asistente sin comportamiento de rechazo en su propio hardware, con la responsabilidad legal correspondiente.
- Despliegue en Apple Silicon como servidor local: integrable en el proyecto Claude Code Local, que expone una API compatible con Anthropic sobre MLX para ejecutar agentes en local.
- Clasificación y descripción de imágenes en pipelines de datos: generación de descripciones y metadatos para conjuntos de imágenes sin salir del dispositivo.
- Prototipado de aplicaciones multimodal en macOS: uso de `mlx-vlm` para cargar el modelo y generar respuestas sobre imágenes con pocas líneas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: ~60 GB en bf16 según el autor; requiere una máquina Apple Silicon de gran memoria (unified memory).
- GPU recomendadas: Apple Silicon de gran memoria (por ejemplo, configuraciones de 64 GB o superiores); no se indica soporte para GPU NVIDIA en esta versión MLX.
- Cabe en GPU de consumo: no en GPU de consumo convencionales por el tamaño de 60 GB; sí en Apple Silicon de gama alta con memoria unificada suficiente.
- Opciones de despliegue: `mlx-vlm` (librería oficial del repositorio, con soporte del modelo `muse_glimmer`); servidor local MLX compatible con Anthropic API dentro de Claude Code Local. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta versión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-MM-bf16 | ~29,8B | No disponible | Sí (visión + texto) | other | Hugging Face (MLX) |
| mlx-community/Muse-Glimmer-30B-bf16 (base) | ~29,8B | No disponible | Sí (visión + texto) | No disponible | Hugging Face (MLX) |
| Meta Muse-Glimmer-30B | ~30B | No disponible | Sí (visión + texto) | No disponible | No disponible en la información |

La diferencia principal frente al modelo base es la eliminación de las direcciones de rechazo mediante ablación direccional, manteniendo intacta la torre de visión. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo tiene eliminado el comportamiento de rechazo; puede generar contenido que el modelo base rechazaría. El uso es responsabilidad del usuario y debe cumplir las leyes aplicables y la licencia del modelo base.
- Licencia "other": las restricciones de uso comercial dependen de la licencia del modelo base, que no se detalla en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar el rendimiento multilingüe.
- Requiere hardware Apple Silicon de gran memoria (~60 GB en bf16); no es desplegable en GPU de consumo convencionales.
- La ablación solo afecta a los pesos de lenguaje; la torre de visión no se modifica, por lo que el comportamiento visual es el del modelo base.
- No se documentan capacidades de tool calling ni de agentes; su uso como agente depende de la integración externa (por ejemplo, Claude Code Local).

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Muse-Glimmer-30B-bf16
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR de soporte del modelo en mlx-vlm: https://github.com/Blaizzy/mlx-vlm/pull/1838
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Demo en YouTube: https://www.youtube.com/watch?v=5fs_FfkCaDA
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
