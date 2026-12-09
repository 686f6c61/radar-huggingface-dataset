# donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit

## Resumen

Qwen3.8-27B-heretic-VL-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, publicada por el usuario donedynamics para su ejecución en Apple Silicon. El modelo base es un derivado "abliterado" (denominado heretic) de Qwen/Qwen3.8-27B, en el que se ha eliminado quirúrgicamente el comportamiento de rechazo, de modo que responde a peticiones que un modelo ajustado con alineamiento de seguridad declinaría. Esta build conserva el codificador de visión intacto (333 de 2180 tensores pertenecen a vision_tower) y requiere la librería mlx-vlm, no mlx-lm.

El modelo cuenta con 27.781.427.952 parámetros totales (aproximadamente 27,8 mil millones) y un repositorio de 23,2 GB distribuido en 5 shards. Está pensado para inferencia local en equipos con chip de Apple, aprovechando la memoria unificada, y conserva la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa, lo que permite aceleraciones significativas en la generación.

Su relevancia actual radica en que ofrece capacidades multimodales (image-text-to-text) y de razonamiento en un paquete ejecutable en hardware de consumo de gama alta (Mac Studio), con licencia Apache 2.0, aunque con las advertencias propias de un modelo sin alineamiento de seguridad y con resultados medidos en una única máquina y un único prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Qwen3.8 + vision tower), con cabeza MTP para decodificación especulativa |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (esta build); existen variantes 4-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards; shard adicional model-mtp.safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal que combina una torre de lenguaje Qwen3.8-27B con un codificador de visión (vision_tower) que se mantiene íntegro en esta conversión. El modelo incluye además una cabeza de predicción multi-token (MTP) de una capa densa con 15 tensores, tomada del repositorio fuente heretic, que permite el borrador anticipado de varios tokens y su verificación en una sola pasada forward del modelo completo. Esta build no modifica el entrenamiento del modelo base: solo cambia el formato y la precisión, sin añadir ni retirar alineamiento.

La línea de descendencia es Qwen/Qwen3.8-27B → trohrbaugh/Qwen3.8-27B-heretic-ara → esta build MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica destacable es la integración de la decodificación especulativa mediante MTP, que según las mediciones del autor multiplica la velocidad de generación (hasta 6,59x en tareas de copy edit con 100% de aceptación de borradores) sin cambiar la elección final de tokens del modelo completo.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) activado por defecto, configurable mediante enable_thinking y reasoning_effort en la plantilla de chat.
- Comprensión de imágenes (image-text-to-text): lectura de formas, colores, posiciones y texto en imágenes, verificado por el autor con una imagen de prueba.
- Generación y edición de código, incluyendo tareas de copy edit.
- Decodificación especulativa mediante cabeza MTP, con aceleración de generación.
- Conversación multi-turno (pipeline conversational).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking está presente.

## Casos de uso

- Asistente de visión por computadora en local: el modelo puede describir imágenes, leer texto incrustado y localizar objetos, lo que permite construir aplicaciones de accesibilidad o análisis documental sin enviar datos a la nube, gracias a la torre de visión intacta.
- Generación de código en un flujo de trabajo de edición: la alta velocidad con MTP activado (hasta 184,7 tok/s en copy edit) lo hace adecuado para tareas de reescritura y edición de código en un IDE local sobre Apple Silicon.
- Razonamiento con modo thinking para problemas complejos: con reasoning_effort configurable, se puede emplear en tareas de análisis que requieren cadenas de razonamiento largas, ajustando el presupuesto de tokens.
- Procesamiento de documentos escaneados: al combinar OCR visual y generación de texto, puede extraer y resumir información de facturas, formularios o capturas, ejecutándose en un Mac Studio con memoria unificada.
- Investigación sobre alineamiento y seguridad: al ser un modelo abliterado, sirve para estudiar el comportamiento de modelos sin rechazo, comparando respuestas con el modelo original Qwen3.8-27B.
- Prototipado de agentes conversacionales multimodales: la pipeline image-text-to-text y el formato MLX permiten iterar rápidamente en entornos de desarrollo con Apple Silicon.
- Despliegue de API compatible con OpenAI mediante oMLX: el autor documenta el servicio omlx serve, que expone el modelo con una API compatible, útil para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en una única máquina (Mac Studio M3 Ultra, 512 GB de memoria unificada, macOS 26.5.2, mlx-vlm 0.6.13), con un prompt multimodal de 470 tokens. No son benchmarks estándar de calidad, sino una guía de orden de magnitud.

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,0 GB | 4,695 | 38,9 tok/s | 19,2 GB |
| 6-bit (esta) | 21,3 GB | 6,661 | 29,2 tok/s | 27,0 GB |
| 8-bit | 27,5 GB | 8,627 | 23,1 tok/s | 34,7 GB |
| bf16 | 51,0 GB | 16 | 13,2 tok/s | 55,8 GB |

El preprocesamiento de prompt se mantuvo en 303-331 tok/s en todas las builds. Con la cabeza MTP activada, el autor reporta:

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 27,4 tok/s | 84,3 tok/s | 3,08x | 87% |
| copy edit | off | 28,0 tok/s | 184,7 tok/s | 6,59x | 100% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,0 GB de pico para esta build de 6 bits, según medición del autor; el repositorio ocupa 23,2 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor midió en un Mac Studio M3 Ultra con 512 GB. No se dispone de datos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos ~32 GB de memoria unificada (la build de 4 bits requiere 19,2 GB pico; la de 6 bits, 27,0 GB).
- Opciones de despliegue: mlx-vlm (obligatorio para visión), oMLX (servidor con API compatible con OpenAI) y mlx-lm 0.32.0 o superior (aunque mlx-lm descarta la cabeza MTP y la visión). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,2 tok/s de generación y 303-331 tok/s de prefill en la build de 6 bits; con MTP activado, hasta 84,3 tok/s en prompt de 4K y 184,7 tok/s en copy edit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-6bit (esta) | 27,8 B | no disponible | Si | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.8-27B-heretic-VL-MLX-4bit | 27,8 B | no disponible | Si | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.8-27B-heretic-VL-MLX-8bit | 27,8 B | no disponible | Si | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.8-27B-heretic-VL-MLX-bf16 | 27,8 B | no disponible | Si | Apache 2.0 | Hugging Face (MLX) |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado el comportamiento de rechazo, por lo que puede generar contenido que un modelo alineado declinaría. Es necesario evaluarlo y aplicar filtrado propio antes de exponerlo a usuarios.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni de fidelidad factual; el autor solo documenta pruebas de visión con una imagen generada.
- La decodificación con MTP produce salidas no idénticas a las de sin MTP: en la prueba del autor, las dos respuestas coinciden solo en los primeros 608 de 1562 caracteres.
- Requiere mlx-vlm; mlx-lm convierte únicamente la torre de lenguaje y descarta silenciosamente la visión.
- Con mlx-lm 0.31.x o anterior, la cabeza MTP se interpreta erróneamente como checkpoint sin convertir, se desplazan los pesos de normalización y se genera basura; es obligatorio actualizar a 0.32.0 o superior.
- El modo thinking está activado por defecto y consume tokens antes de la respuesta; con un presupuesto bajo de max_tokens puede devolver solo razonamiento.
- Las mediciones de rendimiento provienen de una sola máquina, un solo prompt y una sola ejecución; no constituyen un benchmark reproducible.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe sin evaluación.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineamiento traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Hermano solo texto 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
