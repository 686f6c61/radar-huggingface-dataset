# 201STS102/STS_B_V4

## Resumen

STS_B_V4 es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el usuario 201STS102 en Hugging Face, obtenido mediante fine-tuning del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`. Con 755 millones de parámetros totales y una arquitectura Qwen3.5 MoE, el modelo está orientado a generación de texto conversacional en español e inglés, con un foco declarado en tareas verificables como aritmética, manejo de unidades, seguimiento de formato e instrucciones, y conocimiento básico.

El modelo se distribuye bajo licencia Apache 2.0, incluye pesos fusionados en safetensors para su uso con transformers y una cuantización GGUF Q4_K_M pensada para despliegue en dispositivos móviles a través de PocketPal AI o llama.cpp. Su relevancia radica en ser un ejemplo de fine-tuning local de un modelo MoE pequeño, con métricas de evaluación propias publicadas por el autor (71,0% en un examen fijo y 63,33% en parafrasis), lo que permite evaluar su comportamiento en tareas concretas antes de integrarlo en un proyecto.

El autor advierte explícitamente de que no se trata de un asistente general, sino de un modelo pequeño entrenado para tareas acotadas y conversación breve. El repositorio tiene 1,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (transformers, `qwen3_5_moe_text`) |
| Parametros totales | 755.465.024 (~0,76 B) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~0,6 B activos, dato no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (incluida en el repo); pesos completos en safetensors |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados) y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo Mixture of Experts derivada de la familia Qwen3.5, según la etiqueta de arquitectura `qwen3_5_moe_text` y el nombre del modelo base `Qwen3.5-0.8B-MoE-A0.6B`. Los pesos publicados son el resultado de un fine-tuning realizado en local por el autor sobre ese modelo base, con los pesos finales fusionados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

El autor indica que la publicación se realizó automáticamente tras superar una puntuación de mejora en el "examen fijo" del proyecto, lo que sugiere un pipeline de evaluación propio y repetible para seleccionar versiones. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal u otras variantes.

## Capacidades

- Generación de texto conversacional en español e inglés, con plantilla de chat compatible con `apply_chat_template`.
- Aritmética básica y manejo de unidades, con puntuaciones propias del 74,8% y 75,0% respectivamente.
- Seguimiento de formato e instrucciones estructuradas (100,0% en formato y 55,6% en instrucciones según el examen del autor).
- Conocimiento básico (100,0% en la categoría de conocimiento del examen propio).
- Razonamiento lógico limitado (19,0% en la categoría de lógica del examen propio).
- Capacidad de parafrasis (63,33% en el examen de parafrasis).
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional breve en dispositivos móviles: el modelo se distribuye con una cuantización GGUF Q4_K_M pensada para PocketPal AI y llama.cpp, lo que permite ejecutar conversaciones cortas en un teléfono sin conexión a la nube.
- Cálculo aritmético y conversión de unidades en aplicaciones de bolsillo: su puntuación del 74,8% en aritmética y del 75,0% en unidades lo hace adecuado para asistentes que resuelven operaciones sencillas y cambios de magnitud dentro de una app.
- Generación de respuestas con formato controlado: el 100,0% en la categoría de formato sugiere que puede usarse para producir salidas estructuradas (listas, plantillas, respuestas con campos fijos) en flujos de chat.
- Prototipado de chatbots en español para entornos con recursos limitados: al ser un MoE de menos de 1 B de parámetros con licencia Apache 2.0, es viable desplegarlo en un portátil o en un contenedor pequeño para pruebas de concepto.
- Generación de paráfrasis en tareas de reescritura: el 63,33% en el examen de parafrasis permite emplearlo como base para reescribir frases en español en herramientas de edición o resúmenes breves.
- Evaluación comparativa de fine-tunings locales: el repositorio incluye puntuaciones por categoría de un examen fijo, lo que lo convierte en un caso de estudio útil para investigadores que quieran reproducir pipelines de evaluación de modelos pequeños.
- Clasificación o extracción ligera con instrucciones: aunque su puntuación en instrucciones es del 55,6%, puede servir para tareas de extracción de campos en conversaciones cortas cuando el formato de salida está bien especificado.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (examen propio del proyecto, no benchmarks estándar):

| Evaluación | Puntuación |
|---|---|
| Examen fijo | 71,0% |
| Examen de parafrasis | 63,33% |
| Aritmética | 74,8% |
| Conocimiento | 100,0% |
| Formato | 100,0% |
| Instrucciones | 55,6% |
| Lógica | 19,0% |
| Símbolos | 75,0% |
| Unidades | 75,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores proceden del examen interno del autor y no son directamente comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5 GB en FP16/BF16 para los 755 M de parámetros; aproximadamente 0,5-0,6 GB con la cuantización GGUF Q4_K_M incluida en el repositorio.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente (RTX 3050, RTX 4060, RTX 4090); también funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer y en dispositivos móviles: la cuantización Q4_K_M está pensada para PocketPal AI y llama.cpp en teléfonos.
- Opciones de despliegue: transformers (pesos safetensors), llama.cpp y PocketPal AI (GGUF Q4_K_M). No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| STS_B_V4 | 755 M (MoE) | no disponible | Apache 2.0 | Hugging Face, GGUF Q4_K_M | Fine-tuning de Qwen3.5-0.8B-MoE-A0.6B; evaluación propia del autor |
| Qwen3.5-0.8B-MoE-A0.6B (base) | ~0,8 B (MoE) | no disponible | no disponible | Hugging Face (bayliner1980) | Modelo base del que deriva STS_B_V4 |
| Qwen3.5-0.8B (denso) | ~0,8 B | no disponible | no disponible | Hugging Face | Alternativa densa de la misma familia; sin datos comparativos disponibles |
| Modelos pequeños tipo SmolLM2-360M / 1.7B | 360 M - 1,7 B | hasta 8 K en algunas variantes | Apache 2.0 en varias versiones | Hugging Face | Referencia habitual para despliegue en móvil; comparación no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la tabla recoge únicamente los datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que no es un asistente general: está entrenado para tareas verificables y conversación breve.
- Razonamiento lógico muy limitado: 19,0% en la categoría de lógica del examen propio, lo que desaconseja su uso en tareas de deducción o planificación.
- Seguimiento de instrucciones moderado: 55,6%, por lo que puede fallar en instrucciones complejas o encadenadas.
- Riesgo de alucinación en conocimiento abierto: aunque la categoría de conocimiento puntúa 100,0% en el examen del autor, el conjunto evaluado es reducido y no representa conocimiento general.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones largas.
- Idiomas limitados a español e inglés; no hay soporte declarado para otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, que no se detalla en la información disponible.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por parte de la comunidad.
- No se documentan medidas de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/201STS102/STS_B_V4
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- PocketPal AI (cliente móvil para GGUF): no disponible en la información proporcionada
- llama.cpp: no disponible en la información proporcionada
