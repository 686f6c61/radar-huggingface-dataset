# divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16

## Resumen

Muse-Glimmer-30B-Abliterated-MM-bf16 es un modelo multimodal (visión y lenguaje) de 29.776.626.688 parámetros, derivado de `mlx-community/Muse-Glimmer-30B-bf16` (conversión a MLX del Meta Muse-Glimmer-30B) mediante la técnica de ablación direccional de Arditi et al. El autor, divinetribe (Matt Macosko), elimina la dirección de rechazo calculada en la capa 26 y la ortogonaliza fuera de `embed_tokens`, de cada `self_attn.o_proj` y de cada `mlp.down_proj`, manteniendo intacta la torre de visión. El resultado es un modelo que conserva la comprensión de imágenes pero responde sin el comportamiento de rechazo del modelo base.

Su relevancia radica en ser, según el autor, el primer modelo multimodal abliterado que funciona sobre Apple MLX, lo que permite ejecutar un asistente sin restricciones de rechazo íntegramente en hardware Apple Silicon. El paquete se distribuye en bf16 con 1.436 tensores y un tamaño de repositorio de 59,6 GB, por lo que requiere una máquina Apple Silicon con memoria unificada amplia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión ViT de 50 capas estilo Qwen2.5-VL + adaptador GELU + proyección al flujo de texto) |
| Parámetros totales | 29.776.626.688 (~29,8 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (el repo solo publica bf16; no se listan cuantizaciones GGUF ni 4/8 bits) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX, librería `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que combina un decodificador de lenguaje de ~30 B parámetros con una torre de visión de 50 capas ViT al estilo Qwen2.5-VL, con RoPE 2D, atención de ventana y atención completa, y un merge espacial 2×2. La salida visual pasa por un adaptador GELU y se proyecta al flujo de tokens de texto, empalmándose en el token de imagen. El modelo base es `mlx-community/Muse-Glimmer-30B-bf16`, una conversión MLX de Meta Muse-Glimmer-30B.

La modificación principal es la ablación direccional: se calcula la dirección de rechazo en la capa 26 mediante diferencia de medias entre prompts dañinos y benignos, y se ortogonaliza fuera de `embed_tokens`, `self_attn.o_proj` y `mlp.down_proj` en todas las capas. Solo se modifican los pesos de lenguaje; la torre de visión queda intacta. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional y razonamiento en un solo turno (la plantilla de chat cierra el prompt en `assistant to=user<|message|>` para que el modelo responda directamente en lugar de emitir su canal de razonamiento).
- Comprensión de imágenes: reconocimiento de objetos, identificación detallada (marcas y modelos de vehículos, monumentos y ubicaciones), OCR en escenas reales y lectura de gráficos de barras.
- Respuestas sin comportamiento de rechazo (abliterated/uncensored) en los pesos de lenguaje.
- Procesamiento de texto e imagen en la misma conversación (pipeline `image-text-to-text`).
- Modo solo texto con `num_images=0` y sin argumento `image`.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).

## Casos de uso

- Asistente local en Apple Silicon: ejecutar conversaciones multimodales íntegramente en un Mac con memoria unificada amplia mediante `mlx-vlm`, sin enviar datos a la nube.
- Análisis de imágenes en investigación de seguridad: estudiar el efecto de la ablación direccional sobre el comportamiento de rechazo en modelos multimodales.
- OCR en escenas reales: extraer texto de carteles, escaparates y documentos fotografiados, como demuestra el autor leyendo "1501 BROADWAY".
- Lectura de gráficos y tablas: extraer valores concretos de gráficos de barras (el demo reporta Q4 = $73M) para informes o auditorías.
- Identificación visual detallada: reconocimiento de modelos de vehículos, monumentos y ubicaciones en aplicaciones de catalogación o turismo.
- Integración en agentes locales: el modelo forma parte de Claude Code Local, un servidor local compatible con la API de Anthropic para ejecutar agentes de código en Apple Silicon.
- Prototipado de asistentes sin restricciones: entornos de investigación donde se necesita un asistente que no aplique rechazos por defecto, bajo responsabilidad del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: ~60 GB en bf16 (tamaño del repo 59,6 GB), según el propio autor.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta con 64 GB o más); no se indican GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales por el tamaño en bf16; sí en configuraciones Apple Silicon de 64 GB o superior.
- Despliegue: `mlx-vlm` (soporte `muse_glimmer` añadido en el PR #1838 de Blaizzy/mlx-vlm); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-MM-bf16 | ~29,8 B | no disponible | imagen + texto | other | Hugging Face (MLX) |
| mlx-community/Muse-Glimmer-30B-bf16 (base) | ~29,8 B | no disponible | imagen + texto | no disponible | Hugging Face (MLX) |
| Alternativas abliteradas de texto | no disponible | no disponible | solo texto | no disponible | no disponible |

El único comparable documentado en la información es el modelo base sin abliterar, del que este se diferencia únicamente por la eliminación de la dirección de rechazo en los pesos de lenguaje.

## Limitaciones y advertencias

- El comportamiento de rechazo ha sido eliminado deliberadamente: el modelo puede generar contenido que el modelo base rechazaría. El usuario es responsable del uso y del cumplimiento legal.
- La licencia es "other": deben revisarse los términos del modelo base antes de cualquier uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el demo muestra aciertos puntuales, no una métrica sistemática.
- Solo se modifica la torre de lenguaje; la torre de visión conserva el comportamiento del modelo base, por lo que puede haber desalineación entre percepción y respuesta.
- Requiere ~60 GB de memoria en bf16, lo que excluye la mayoría de equipos de consumo.
- No hay datos sobre longitud de contexto, idiomas soportados ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- La plantilla de chat fuerza respuestas directas sin canal de razonamiento; puede reducir el rendimiento en tareas que se benefician de cadena de pensamiento.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Muse-Glimmer-30B-bf16
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR de soporte `muse_glimmer`: https://github.com/Blaizzy/mlx-vlm/pull/1838
- Demo en YouTube: https://www.youtube.com/watch?v=5fs_FfkCaDA
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Agent-12 leaderboard: https://nicedreamzapp.github.io/agent12/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
