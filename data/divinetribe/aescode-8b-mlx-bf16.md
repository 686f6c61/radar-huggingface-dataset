# divinetribe/AesCode-8B-MLX-bf16

## Resumen

AesCode-8B-MLX-bf16 es la conversión a formato MLX en precisión completa bf16 del modelo multimodal AesCode-8B de Microsoft, un modelo vision-lenguaje especializado en generar artefactos visuales (diapositivas, pósters, paneles, informes) como HTML/CSS estructurado, editable y verificable. El modelo parte de Qwen3-VL-8B-Instruct y ha sido afinado mediante SFT de arranque en frío seguido de GDPO (un algoritmo de optimización por preferencias) sobre siete canales de recompensa, con supervisión estructurada en grafo y recompensas multimodales desacopladas que separan requisitos semánticos de señales visuales.

La relevancia de esta conversión concreta es práctica: mantiene intacta la torre de visión y todos los pesos en bf16 original (sin cuantización), lo que la convierte en la build de máxima calidad para ejecutar el modelo de forma nativa en Apple Silicon mediante la librería `mlx-vlm`. El repositorio ocupa 17,5 GB repartidos en cuatro shards y 750 tensores, con 8.767.123.696 parámetros totales.

Arquitectónicamente es un transformer denso de la familia Qwen3-VL (`Qwen3VLForConditionalGeneration`): una torre de visión `qwen3_vl` que alimenta un decodificador de texto `qwen3_vl_text`. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision `qwen3_vl` + decodificador `qwen3_vl_text`), transformer denso multimodal |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Este repo: bf16 sin cuantizar. Variantes oficiales del mismo autor: 8-bit y 4-bit |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 750 tensores, 4 shards, 17,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de 8,8B parámetros construido sobre la arquitectura Qwen3-VL. La torre de visión procesa imágenes y las proyecta al espacio del decodificador de texto, que genera la salida. El pipeline declarado es `image-text-to-text`, y admite también uso solo de texto (invocando la generación con `num_images=0` y sin argumento de imagen).

El entrenamiento, según la model card del autor de la conversión y el paper asociado, consistió en un SFT de arranque en frío seguido de GDPO sobre siete canales de recompensa. La innovación técnica destacada es la separación de requisitos semánticos y señales visuales mediante supervisión estructurada en grafo y recompensas multimodales desacopladas ("decoupled cross-modal rewards"). Esta conversión concreta no introduce cambios de calidad: es únicamente un repackaging a bf16 MLX, conservando la torre de visión intacta.

## Capacidades

- Generación de código HTML/CSS a partir de una imagen (diseño, captura de pantalla, maqueta) o de una descripción textual.
- Creación de artefactos visuales estructurados: diapositivas, pósters, paneles de control e informes en HTML/CSS editable y verificable.
- Comprensión de imágenes: lectura de capturas, diseños y escenas, incluyendo descripción de poses y control de calidad visual (ejemplo documentado de pose-match QC).
- Generación de texto de texto alternativo (alt-text) para imágenes.
- Generación de texto general y conversación multi-turno (pipeline conversacional declarado).
- Uso solo de texto sin entrada de imagen.
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstrucción de interfaces a partir de capturas: se introduce una captura de pantalla o maqueta y el modelo devuelve un único archivo HTML con el CSS correspondiente, útil para prototipado rápido de front-end en equipos de diseño.
- Generación de diapositivas y pósters: a partir de un brief textual o una referencia visual, el modelo produce HTML/CSS estructurado que puede renderizarse, editarse y verificarse programáticamente, adecuado para herramientas de generación de presentaciones.
- Paneles de control e informes: generación de dashboards con estructura semántica y visual coherente, aprovechando la supervisión en grafo que separa contenido de presentación.
- Accesibilidad y alt-text: dado un diseño o imagen, el modelo redacta descripciones textuales para atributos alt, integrable en pipelines de publicación web.
- Control de calidad visual: verificación de escenas o superposiciones (por ejemplo, comprobar si una figura dibujada sobre una imagen corresponde a una pose humana plausible, sin miembros extra ni articulaciones invertidas), aplicable en videojuegos de movimiento o herramientas de anotación.
- Desarrollo local en Apple Silicon: al ejecutarse con `mlx-vlm` en bf16, encaja en flujos de trabajo de desarrolladores que trabajan en Mac y necesitan un modelo vision-lenguaje de calidad completa sin depender de la nube.

## Benchmarks y rendimiento

Los datos proceden de la evaluación propia del paper de AesCode (300 prompts de infografía, puntuados en una pista programática `Rule` con Text, Bound y Chart, y una lista de verificación `Visual` con Content, Layout y Style; `Overall` es la media de ambas, promediada sobre tres generaciones sin selección).

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B | 82,94 | 90,07 | Mejora Visual +31,1 puntos sobre Qwen3-VL-8B de referencia |
| GPT-5.5 (con referencia) | 81,28 | No disponible | Fila de la misma tabla del paper |
| Claude Opus 4.8 (con referencia) | 80,39 | No disponible | Fila de la misma tabla del paper |
| Qwen3-VL-8B-Instruct (referencia) | No disponible | No disponible | Base de partida; mejora Visual de +31,1 puntos respecto a AesCode |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada para inferencia en bf16: aproximadamente 17,5 GB solo de pesos, más overhead de activaciones y del procesador de visión; en la práctica se recomienda un Mac con al menos 24-32 GB de memoria unificada para bf16.
- Variante 8-bit: aproximadamente la mitad del tamaño, pensada para máquinas de 16 GB según la model card.
- Variante 4-bit: la más pequeña, pensada para máquinas de 8 GB según la model card.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el formato MLX está orientado a Metal. No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta conversión.
- ¿Cabe en GPU consumer? En el ecosistema Apple, sí en equipos con memoria unificada adecuada; en GPUs consumer NVIDIA no está previsto por el formato MLX.
- Opciones de despliegue: `mlx-vlm` (librería declarada). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para estos pesos MLX.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-bf16 | 8,8B | No disponible | Vision + generación de HTML/CSS | Apache-2.0 | Hugging Face (MLX bf16, 8-bit, 4-bit) |
| Qwen3-VL-8B-Instruct | 8B | No disponible | Vision-lenguaje general | No disponible en la informacion | Hugging Face (Qwen) |
| GPT-5.5 (con referencia) | No disponible | No disponible | Propietario, evaluación con referencia visual | Propietaria | API propietaria |
| Claude Opus 4.8 (con referencia) | No disponible | No disponible | Propietario, evaluación con referencia visual | Propietaria | API propietaria |

La comparación de rendimiento se limita a la tabla del paper de AesCode recogida arriba; no hay datos de contexto ni de otros benchmarks para establecer comparaciones adicionales.

## Limitaciones y advertencias

- El modelo está especializado en generación de código visual (HTML/CSS) y comprensión de imágenes; su rendimiento en tareas generales de texto o razonamiento no está documentado en la información disponible.
- Riesgo de alucinación: como todo modelo generativo, puede producir HTML/CSS sintácticamente válido pero semánticamente incorrecto o con contenido inventado; el ejemplo de control de calidad de pose documentado muestra lecturas imperfectas (colocó las manos en la cintura en lugar de en guardia alta).
- La ventana de contexto no está especificada en la información proporcionada; no se debe asumir un valor concreto en producción.
- Idiomas soportados no documentados; no se garantiza un comportamiento óptimo fuera del inglés.
- Esta conversión concreta está atada al ecosistema MLX y Apple Silicon; no es portable directamente a otras plataformas sin reconversión.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct de Qwen, ya que la información disponible no detalla posibles restricciones adicionales heredadas.
- Las cifras de benchmarks citadas provienen del paper y de la model card de AesCode, no de una evaluación independiente de esta conversión MLX; la conversión no altera la calidad, pero tampoco la valida de nuevo.
- El repositorio tiene 591 descargas y 0 likes en el momento de la consulta; es una conversión de terceros, no oficial de Microsoft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base (Microsoft): https://huggingface.co/microsoft/AesCode-8B
- Modelo Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Página del proyecto: https://microsoft.github.io/AesCode/
- Código de Microsoft: https://github.com/microsoft/AesCode
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor (Claude Code Local): https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
