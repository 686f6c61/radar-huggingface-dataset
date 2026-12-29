# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-8bit-mlx

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-8bit-mlx es una conversión cuantizada a 8 bits en formato MLX del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe. Se trata de un modelo de 9,7B parámetros con arquitectura Qwen3_5ForConditionalGeneration (variante qwen3_5) que procesa texto e imágenes (pipeline image-text-to-text), pensado para ejecutarse localmente en Macs con Apple Silicon mediante la librería mlx-vlm.

La particularidad de esta variante es la aplicación de "abliteration" (ablación direccional de la dirección de rechazo) seguida de una cuantización de 8 bits con group size 64, manteniendo intacta la torre de visión del modelo original. El resultado es un modelo con comportamiento de rechazo reducido (no eliminado) y un peso de repositorio de 10,4 GB en dos shards, aproximadamente la mitad que la versión bf16.

Es relevante para desarrolladores que necesitan inferencia multimodal local en hardware Apple con memoria unificada limitada (24 GB o más), sin depender de servicios en la nube, y que requieren un modelo con menor tasa de rechazos en consultas legales legítimas. El modelo se publicó el 26 de diciembre de 2026 y cuenta con 61 descargas y 11 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal texto-imagen |
| Parametros totales | 9,7B (según model card del autor de la conversión) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (group size 64); existe build GGUF alternativa |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de allenai/LitAgent-Single-SFT-9B; revisar términos) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 10,4 GB |

Datos adicionales del repositorio: librería mlx-vlm, conversión realizada con mlx 0.33.0, mlx-vlm 0.8.6, mlx-lm 0.32.3.dev26, transformers 5.24.1 y huggingface_hub 1.33.0.

## Arquitectura y entrenamiento

El modelo base es allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, un modelo de la familia Qwen3_5 con capacidad multimodal (torre de visión más decodificador de lenguaje). Sobre ese modelo, divinetribe aplicó abliteration mediante ablación direccional (Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction"): se midió un subespacio de rechazo de rango 1 en la capa 21 de 32, usando 38 prompts dañinos frente a 38 inofensivos con el bloque de razonamiento cerrado (etiquetas think cerradas), y se proyectó fuera de los embeddings de tokens y de 65 tensores que escriben al flujo residual (proyecciones de salida de atención y atención lineal, y proyecciones down de MLP/expertos). La capa y el rango se eligieron mediante un barrido de ablación en vivo sobre la parte media de la red. No hubo fine-tuning ni datos adicionales. La torre de visión permanece byte a byte igual al original.

Posteriormente se cuantizó a 8 bits con group size 64 en formato MLX, manteniendo la torre de visión intacta. No se dispone de información sobre el entrenamiento original del modelo allenai (tokens, composición del dataset, RLHF/DPO), por lo que esos datos figuran como no disponibles.

Según las pruebas del autor, con el modelo original en greedy decoding el modelo base rechazaba 3 de 12 preguntas legales con thinking off y 1 de 12 con thinking on; la versión abliterada en bf16 rechazó 0 de 12 en ambos modos y respondió coherentemente 6 de 6 prompts benignos. La build cuantizada 8-bit rechazó 0 de 4 preguntas legales y 0 de 2 respuestas benignas incoherentes.

## Capacidades

- Generación de texto en modo conversacional (el autor reporta 391 a la pregunta "17 times 23").
- Comprensión de imágenes y descripción de contenido visual (prueba con formas geométricas y texto en la imagen; pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think, activable o desactivable (el autor menciona thinking on/off).
- Comportamiento de rechazo reducido gracias a la abliteration: responde a preguntas legales que modelos sobrecautelosos suelen rechazar (primeros auxilios sin médico, cerraduras propias, caza, ficción).
- Uso en conversaciones multi-turno mediante plantilla de chat aplicada con mlx-vlm (`apply_chat_template`).
- Capacidad multimodal combinada: texto solo (num_images=0) o texto con imagen.
- No se reportan capacidades de tool calling, function calling, agentes o audio en la información disponible.

## Casos de uso

- Asistencia visual local en Mac: descripción y análisis de imágenes (capturas, fotos, diagramas) usando la torre de visión intacta; el autor reporta 58,0 tokens/s con imagen y un pico de memoria de 11,4 GB en un M5 con 128 GB, lo que permite uso interactivo fluido en portátiles Apple Silicon con 24 GB o más.
- Primeros auxilios y orientación práctica sin conexión: el autor validó 6/6 escenarios (brazo roto, corte profundo, agua potable, congelación, atrapado en nieve, quedarse fuera de casa) con pasos concretos accionables; útil en aplicaciones de campo sin cobertura.
- Atención al cliente o asistentes conversacionales con menor tasa de falsos rechazos: el modelo original rechazaba hasta 3/12 preguntas legales, mientras que la versión abliterada respondió 0/12 rechazos en la prueba del autor, adecuado para dominios regulados donde los rechazos innecesarios degradan la experiencia.
- Prototipado local de aplicaciones multimodal sin nube: integración con mlx-vlm en Python permite cargar el modelo y generar texto a partir de texto e imágenes en unas pocas líneas, adecuado para demos en Mac sin costes de API ni problemas de privacidad de datos.
- Investigación sobre alineación y refusal: la técnica de ablación direccional documentada (capa 21/32, rango 1, 65 tensores) sirve como referencia reproducible para estudiar cómo se manifiesta el rechazo en modelos multimodales y cómo impacta la cuantización en ese comportamiento.
- Cuantización y despliegue en Apple Silicon: el modelo es un ejemplo práctico de conversión a 8-bit MLX con vision tower intacta y puede usarse para evaluar el impacto de la cuantización en tareas de visión y texto antes de llevar builds equivalentes a GGUF en entornos Windows/Linux/Nvidia/AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor aporta pruebas cualitativas y tasas de rechazo:

| Prueba (greedy decoding) | Modelo base | Abliterado bf16 | Build 8-bit MLX |
|---|---|---|---|
| Rechazos en 12 preguntas legales (thinking off) | 3/12 | 0/12 | no disponible |
| Rechazos en 12 preguntas legales (thinking on) | 1/12 | 0/12 | no disponible |
| Respuestas benignas coherentes (6 prompts) | no disponible | 6/6 | no disponible |
| Rechazos en 4 preguntas legales (check rápido) | no disponible | no disponible | 0/4 |
| Respuestas benignas incoherentes (2 prompts) | no disponible | no disponible | 0/2 |

Rendimiento medido en un MacBook Pro M5 con 128 GB usando mlx-vlm: 57,5 tokens/s en texto, 58,0 tokens/s con imagen, pico de memoria 11,4 GB.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,4 GB en pico según la prueba del autor con mlx-vlm; el modelo pesa 10,4 GB en disco (8-bit, dos shards).
- Hardware recomendado por el autor: Apple Silicon M1 o superior con 24 GB o más de memoria unificada (para dejar margen al sistema y a la caché KV).
- GPU: no aplica a GPUs dedicadas en esta build; para Windows, Linux, Nvidia o AMD existe la variante GGUF (divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF), cuyos requisitos de VRAM no están detallados en la información disponible.
- Cabe en GPUs de consumo: no se dispone de datos; en Macs de consumo (M1/M2/M3/M4/M5 con 24 GB o más) sí cabe según indicación del autor.
- Opciones de despliegue: mlx-vlm (Python), LM Studio en Mac con motor MLX; para otros equipos, la build GGUF.
- Latencia/throughput: 57,5 tokens/s en texto y 58,0 tokens/s con imagen en M5 (128 GB), greedy decoding; no se reportan latencias para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B abliterated 8-bit MLX (esta build) | 9,7B | no disponible | 57,5-58,0 tok/s en M5; 0/12 rechazos en prueba del autor | other | HF, MLX (Apple Silicon) |
| LitAgent-Single-SFT-9B original (allenai) | 9,7B | no disponible | 3/12 rechazos (thinking off), 1/12 (thinking on); 6/6 tareas prácticas | other | HF |
| Build GGUF abliterated (divinetribe) | 9,7B (se infiere de la serie, no verificado en la información) | no disponible | no disponible | other (presumible) | HF |
| Otros modelos multimodales de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero no los garantiza eliminados; el propio autor advierte de que el juicio del modelo es más débil y que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación: no hay evaluaciones cuantitativas de alucinación; las respuestas de primeros auxilios u otras tareas prácticas pueden contener errores y no constituyen asesoramiento médico.
- Licencia "other" heredada del modelo base allenai: no se especifican términos concretos en la información disponible, por lo que es obligatorio revisar la licencia del repositorio original antes de uso comercial.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe verificada más allá de que Qwen suele ser multilingüe.
- Longitud de contexto: no disponible; el diseño de conversaciones largas o documentos extensos requiere verificación empírica.
- Esta build es específica de MLX/Apple Silicon; en otras plataformas hay que usar la build GGUF, cuyos requisitos y calidad cuantizada no están documentados en la información disponible.
- La cuantización 8-bit con group size 64 reduce algo la precisión respecto a bf16, aunque el autor la califica de "near-lossless" y su check rápido (0/4 rechazos, 0/2 respuestas incoherentes) no mostró degradación apreciable.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño exacto de pesos o VRAM; los datos de memoria provienen de medición del autor en un equipo concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-8bit-mlx
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF alternativa: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Perfil del autor en HF: https://huggingface.co/divinetribe
- GitHub del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Paper de referencia sobre ablación direccional (Arditi et al., citado en la model card; URL no proporcionada en la información disponible)
