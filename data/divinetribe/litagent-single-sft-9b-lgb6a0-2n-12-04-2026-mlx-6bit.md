# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit es una conversión cuantizada a 6 bits, en formato MLX, del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, realizada por el usuario divinetribe para su ejecución en Apple Silicon. Se trata de un modelo de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration (tag `qwen3_5`) de 9,7B parámetros, que conserva íntegra la torre de visión del modelo original.

El problema que resuelve es permitir la inferencia local de un modelo de visión-lenguaje de casi 10B en equipos Mac con memoria unificada moderada (a partir de 16 GB), mediante cuantización de grupo de tamaño 64 que, según el autor, mantiene una calidad cercana a 8 bits con una reducción de tamaño de aproximadamente un cuarto. El repositorio ocupa 8,2 GB repartidos en dos shards con 1260 tensores.

Es relevante ahora porque demuestra el flujo de cuantización MLX-VLM aplicado a modelos recientes derivados de la familia Qwen, y porque el autor publica una variante GGUF equivalente para plataformas no Apple. No obstante, la información disponible sobre el modelo base (datos de entrenamiento, benchmarks, licencia concreta) es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`), multimodal visión-lenguaje |
| Parametros totales | 9,7B (modelo base); recuento no verificado segun la plataforma |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (group size 64), formato MLX; existe variante GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026) |
| Formato de pesos | safetensors (MLX), 2 shards, 1260 tensores, 8,2 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer condicional multimodal de la familia Qwen3.5 que combina un modelo de lenguaje con una torre de visión, lo que habilita la entrada conjunta de texto e imágenes (pipeline `image-text-to-text`). La conversión mantiene la torre de visión intacta y cuantiza el resto a 6 bits con grupo de 64, generando pesos en formato safetensors para MLX.

El modelo original es un SFT (supervised fine-tuning) de allenai con la nomenclatura `LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco consta ninguna innovación técnica adicional más allá de la propia cuantización MLX. La conversión se realizó con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generación de texto e imágenes-a-texto (image-text-to-text), con soporte de conversación multimodal.
- Razonamiento aritmético básico verificado por el autor (17 × 23 = 391).
- Descripción de imágenes: formas, colores y texto presente en la imagen (prueba con un círculo rojo, un cuadrado azul y el texto "MLX 42").
- Uso en modo solo texto (`num_images=0`, sin argumento `image=`).
- Conversacional con plantilla de chat propia (`apply_chat_template` de mlx-vlm).
- Capacidades de tool calling, agentes o multi-step reasoning: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual local en Mac: el modelo permite describir y responder preguntas sobre imágenes sin enviar datos a la nube, ejecutándose con mlx-vlm en Apple Silicon con 16 GB o más de memoria unificada.
- Automatización de tareas de accesibilidad: generación de descripciones textuales de imágenes para usuarios con discapacidad visual, aprovechando el rendimiento de ~75 tokens/s reportado por el autor.
- Extracción de texto y elementos gráficos en capturas o documentos: el modelo identificó formas, colores y texto en la imagen de prueba, lo que lo hace útil para OCR asistido y verificación visual.
- Prototipado rápido de agentes multimodales en desarrollo local: su tamaño de 8,2 GB y su integración con mlx-vlm facilitan iterar sobre prompts conversacionales con imágenes en un portátil.
- Evaluación de modelos Qwen multimodales cuantizados: sirve como referencia para medir la degradación de calidad entre la versión original y la cuantización de 6 bits en tareas de visión y texto.
- Integración en LM Studio (motor MLX) para pruebas interactivas sin escribir código, útil para validar respuestas antes de llevar el modelo a un flujo de producción en Mac.
- Alternativa multiplataforma: para usuarios en Windows, Linux, Nvidia o AMD, el mismo autor ofrece la variante GGUF, lo que permite un despliegue coherente en entornos heterogéneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido es del propio autor en un MacBook Pro M5 con 128 GB de memoria, con decodificación greedy:

| Medición | Valor |
|---|---|
| Velocidad en texto | 75,2 tokens/s |
| Velocidad con imagen | 75,1 tokens/s |
| Memoria pico | 9,1 GB |
| Prueba aritmética (17 × 23) | 391 (correcto) |
| Prueba de visión (formas y texto) | aprobada, con error menor en el texto ("MX42" en lugar de "MLX 42") |

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: ~9,1 GB de pico en la prueba del autor con la cuantización de 6 bits; el repositorio ocupa 8,2 GB en disco.
- Equipo mínimo: Apple Silicon (M1 o posterior) con 16 GB o más de memoria unificada, según indica el autor.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4, M5); no está pensado para GPU Nvidia o AMD en este formato.
- ¿Cabe en GPU consumer? Sí, en Mac con 16 GB o más de memoria unificada. Para Windows, Linux, Nvidia o AMD se debe usar la variante GGUF del mismo autor.
- Opciones de despliegue: mlx-vlm (Python, librería `mlx-vlm`) y LM Studio en Mac con motor MLX. Para plataformas no Apple, la variante GGUF.
- Latencia y throughput: 75,2 tokens/s (texto) y 75,1 tokens/s (imagen) en MacBook Pro M5 con 128 GB, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit | 9,7B (base) | no disponible | 75,2 tok/s en M5; pruebas aritmética y visión superadas | other | Hugging Face, mlx-vlm / LM Studio |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (original) | 9,7B | no disponible | no disponible | other | Hugging Face |
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF | 9,7B (base) | no disponible | no disponible | other | Hugging Face, llama.cpp / Ollama (no confirmado) |

No se dispone de comparativas verificadas frente a otros modelos de la misma categoría (visión-lenguaje de ~9-10B); los datos de esta tabla provienen únicamente de la información proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los términos concretos, por lo que antes de uso comercial debe revisarse la licencia del modelo base allenai.
- Idiomas soportados no declarados: no hay garantía explícita de cobertura multilingüe ni de calidad en castellano.
- No hay datos de benchmarks públicos que permitan evaluar degradación frente a la versión sin cuantizar o a modelos competidores.
- Riesgo de alucinación inherente a los modelos de lenguaje; la prueba de visión del propio autor mostró un error menor en el texto reconocido ("MX42" frente a "MLX 42"), lo que anticipa posibles imprecisiones en OCR.
- La cuantización de 6 bits introduce pérdida de precisión, aunque el autor afirma que se mantiene cerca de la calidad de 8 bits; no se aporta medición comparativa.
- Fuera de Apple Silicon, este formato MLX no es ejecutable: obliga a usar la variante GGUF.
- Recuento de parámetros no verificado según la ficha de la plataforma; no debe inferirse el tamaño de pesos ni la VRAM a partir de ese número.
- La longitud de contexto no está documentada, por lo que no se recomienda asumir ventanas largas en producción sin comprobación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Repositorio del autor en GitHub: https://github.com/nicedreamzapp
- Proyecto relacionado: https://github.com/nicedreamzapp/claude-code-local
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
