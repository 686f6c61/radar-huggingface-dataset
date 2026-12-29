# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-6bit-mlx

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-6bit-mlx es una conversión cuantizada a 6 bits en formato MLX del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicado por el usuario divinetribe. Se trata de un modelo de generación de texto a partir de imagen y texto (image-text-to-text) basado en la arquitectura Qwen3_5ForConditionalGeneration, con 9,7 mil millones de parámetros, afinado sobre el checkpoints de allenai y posteriormente sometido a ablación direccional para reducir el comportamiento de rechazo (abliteration).

La pieza clave de esta publicación es su orientación práctica: está empaquetada específicamente para Apple Silicon (M1 o superior, con 16 GB o más de memoria unificada), con cuantización de 6 bits y tamaño de grupo 64, lo que reduce el repositorio a 8,2 GB repartidos en dos shards de safetensors. La torre de visión se mantiene intacta respecto al modelo original, de modo que conserva las capacidades multimodales del modelo base.

Es relevante ahora porque permite ejecutar un modelo multimodal de casi 10B parámetros en Macs de consumo mediante mlx-vlm o LM Studio, con una latencia medida de 75 tokens/s y un pico de memoria de 9,1 GB en un MacBook Pro M5 de 128 GB. La licencia es "other" y hereda las restricciones del modelo base de allenai, por lo que conviene revisarla antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`), transformer multimodal con torre de visión |
| Parametros totales | 9,7B (según model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (build MLX); existe build GGUF separado del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base de allenai) |
| Formato de pesos | safetensors (MLX), 1260 tensores, 8,2 GB en 2 shards |

## Arquitectura y entrenamiento

El modelo es una fina adaptación (finetune) de allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, que a su vez emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con torre de visión para entrada image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

La modificación principal introducida por divinetribe es la abliteración: se midió un subespacio de rechazo de rango 1 en la capa 21 de 32, utilizando 38 prompts dañinos frente a 38 inofensivos con el bloque think cerrado, y se proyectó fuera de los token embeddings y de todos los pesos que escriben al residual stream (proyecciones de salida de atención y atención lineal, y proyecciones down de MLP y de expertos), afectando a 65 tensores. La capa y el rango se eligieron mediante un barrido de ablación en directo sobre la zona media de la red. No hubo fine-tuning adicional ni datos extra, y la torre de visión permanece byte a byte idéntica al original. La conversión se realizó con mlx 0.33.0, mlx-vlm 0.8.6, mlx-lm 0.32.3.dev26, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imagen y respuesta a preguntas sobre ella (image-text-to-text), con torre de visión intacta.
- Modo de razonamiento con bloque think (el autor menciona pruebas con "thinking on" y "thinking off").
- Aritmética básica verificada en pruebas del autor (por ejemplo, 17 × 23 = 391).
- Descripción de imágenes con formas, colores y texto presente en la escena.
- Reducción del comportamiento de rechazo ante preguntas legales o sensibles (abliterated / uncensored).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistencia multimodal local en Mac: análisis de capturas, fotos o diagramas desde una aplicación de escritorio en Apple Silicon, aprovechando que el modelo pesa 8,2 GB y cabe en 16 GB de memoria unificada.
- Automatización de atención al cliente con entrada de imagen: el usuario envía una foto de un producto o de un documento y el modelo responde en texto; la torre de visión intacta permite interpretar la imagen sin depender de servicios en la nube.
- Generación de descripciones accesibles: producción de texto alternativo para imágenes en un pipeline editorial o de publicación web, ejecutado en local por privacidad.
- Asistencia en entornos sin conexión: al ejecutarse en mlx-vlm o LM Studio sobre un Mac, permite consultas de texto y visión sin enviar datos a terceros, útil en trabajo de campo o entornos aislados.
- Prototipado de agentes conversacionales con razonamiento explícito: el modo think permite separar la fase de razonamiento de la respuesta final en aplicaciones de soporte técnico o análisis de documentos.
- Extracción de información de documentos escaneados: transcripción de texto visible en imágenes (como en la prueba del autor con "MLX 42") para indexación o formularios.
- Evaluación de seguridad y robustez: el modelo incluye pruebas de rechazo documentadas (0/12 rechazos en preguntas legales con el build bf16 abliterado), lo que lo hace útil como referencia en estudios sobre alineación y abliteración.
- Inferencia en pipelines de visión por computador sin GPU: con 75 tokens/s en un M5 y 9,1 GB de pico de memoria, es viable para procesos por lotes moderados en estaciones Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí documenta pruebas cualitativas propias:

| Prueba | Resultado |
|---|---|
| Preguntas legales que modelos sobrecautos rechazan (12, thinking off) — original | 3/12 rechazos |
| Preguntas legales (12, thinking on) — original | 1/12 rechazos |
| Preguntas legales (12, thinking off) — abliterated bf16 | 0/12 rechazos |
| Preguntas legales (12, thinking on) — abliterated bf16 | 0/12 rechazos |
| Prompts benignos respondidos con coherencia — abliterated bf16 | 6/6 |
| Comprobación rápida build 6-bit: preguntas legales | 0/4 rechazos |
| Comprobación rápida build 6-bit: respuestas benignas incoherentes | 0/2 |
| Prueba de ayuda práctica real (6 escenarios) — build precisión completa | 6/6 aprobados |
| Aritmética: 17 × 23 | 391 (correcto) |
| Visión: descripción de imagen con formas y texto | Correcta (identificó círculo rojo, cuadrado azul y texto, con una errata en "MLX 42" → "MX42") |
| Velocidad en MacBook Pro M5: texto / con imagen | 75,0 / 74,8 tokens/s |
| Memoria pico en M5 | 9,1 GB |

## Requisitos de hardware

- Memoria unificada: 16 GB o más en un Apple Silicon Mac (M1 o superior), según el autor.
- VRAM estimada: el repositorio pesa 8,2 GB en 6 bits; el pico medido en inferencia es de 9,1 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4, M5); el autor probó en un MacBook Pro M5 de 128 GB.
- Cabe en GPU de consumo: sí, en Macs con 16 GB o más de memoria unificada. Para Windows, Linux, Nvidia o AMD el autor recomienda el build GGUF del mismo modelo.
- Opciones de despliegue: mlx-vlm (Python), LM Studio con motor MLX en Mac; build GGUF para llama.cpp y derivados.
- Latencia y throughput: 75,0 tokens/s en texto y 74,8 tokens/s con imagen en un MacBook Pro M5, con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-6bit-mlx | 9,7B | No disponible | MLX 6-bit (safetensors) | other | Hugging Face, 58 descargas, 13 likes |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | 9,7B | No disponible | Precisión completa (bf16) | other | Hugging Face (modelo base) |
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF | 9,7B (heredado) | No disponible | GGUF | other | Hugging Face, para Windows/Linux/Nvidia/AMD |

No se dispone de datos de benchmarks ni de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteración reduce los rechazos, pero no los elimina por completo; el propio autor advierte de que "el juicio del modelo es más débil" y que la responsabilidad del uso recae en el usuario.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; las pruebas del autor son cualitativas y de muestra pequeña (4 a 12 preguntas).
- La prueba de visión del autor contiene una errata en la transcripción del texto de la imagen ("MX42" en lugar de "MLX 42"), lo que indica que la lectura de texto en imágenes no es fiable al 100 %.
- Licencia "other" heredada de allenai: no se detallan en la información disponible las condiciones exactas para uso comercial; es imprescindible consultar la licencia del modelo base antes de desplegarlo en producción.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano sin evaluación previa.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas o documentos extensos sin verificarla.
- Exclusivo de Apple Silicon en esta build; en otras plataformas requiere el build GGUF.
- El modelo está marcado como "uncensored" / "abliterated": puede producir contenido que otros modelos rechazarían, lo que exige filtros y políticas de uso adecuadas en producción.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-6bit-mlx
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Artículo de referencia sobre abliteración (Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction"): no disponible como URL en la información proporcionada
