# gpillon/Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis

## Resumen

Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis es un artefacto de inferencia empaquetado por gpillon para ignis, un servidor compatible con la API de OpenAI orientado a una única tarjeta NVIDIA RTX. No es un checkpoint de Transformers, ni safetensors, ni GGUF: es un fichero único (`qwen4_35b_a3b_abliterated.ignis`) que solo ignis puede leer. Deriva de `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`, una versión abliterada (dirección de rechazo eliminada) del modelo base Qwen4-35B-A3B de Qwen, y aplica la misma conversión que el fichero trellis estándar del mismo autor: expertos enrutados codificados con trellis a una media de 3 bits por peso, resto de pesos en 8 bits.

La arquitectura subyacente es un transformer MoE con atención híbrida: 8 capas de atención completa y 21 de atención lineal, con expertos compartidos y enrutados, torre de visión, cabeza MTP (multi-token prediction) y un drafter DFlash2 para decodificación especulativa. El modelo es multimodal (image-text-to-text) y conversacional. La abliteración modifica 87 tensores en las capas 3 a 31, todos ellos proyecciones que escriben en el flujo residual.

Es relevante como experimento de cuantización agresiva (3 bits por peso en expertos) sobre un modelo abliterado, con métricas de fidelidad respecto a los pesos BF16 de origen. El autor lo describe explícitamente como un experimento admitido tras una comprobación superficial, no tras las mediciones con las que se publicaron otros modelos ignis. Ocupa 28 GB en disco y el repositorio pesa 27,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (8 capas de atención completa, 21 de atención lineal), torre de visión, cabeza MTP y drafter DFlash2 |
| Parametros totales | 35B (según denominación del modelo); no disponible el desglose exacto |
| Parametros activos | A3B (aproximadamente 3B activos, según denominación); no disponible el valor exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados con trellis a 3 bits por peso de media; resto de pesos en 8 bits |
| Idiomas soportados | no disponible (la model card muestra evaluaciones en inglés, italiano, chino, alemán y japonés, pero no declara lista oficial) |
| Licencia | apache-2.0 |
| Formato de pesos | Fichero propietario `.ignis` (no es safetensors ni GGUF); solo legible por ignis |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con atención híbrida: 8 capas usan atención completa y 21 usan atención lineal, lo que reduce el coste de cómputo en contextos largos. Incorpora expertos compartidos y expertos enrutados, una torre de visión para entrada de imagen, una cabeza MTP para predicción multi-token y un drafter DFlash2 para decodificación especulativa. El modelo verifica cada token propuesto por el drafter, de modo que las respuestas son propias del modelo, aunque no se midió la tasa de aceptación de borradores.

La conversión a este fichero aplica codificación trellis a los expertos enrutados (media de 3 bits por peso) y mantiene en 8 bits el resto de matrices. La abliteración upstream modificó 87 tensores en las capas 3 a 31: la salida de atención de las 8 capas de atención completa, la salida de atención lineal de las 21 restantes, y la proyección down del experto compartido y de los expertos enrutados de las 29 capas. El tokenizador y la plantilla de chat son idénticos byte a byte al modelo original. Este fichero comparte byte a byte con el trellis estándar la tabla de n-gramas, la torre de visión, la cabeza MTP, el drafter DFlash2, las matrices de 8 bits no alteradas por la abliteración y los expertos enrutados de las capas 0 a 2. Los expertos de capas posteriores se recodificaron a partir de lo que alimenta el modelo abliterado. No se usó el directorio `abliterated-patch-all/` del repositorio upstream. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones; la model card menciona un modo de pensamiento (thinking) que puede desactivarse en inferencia.
- Comprensión de imágenes y respuesta texto-a-partir-de-imagen (pipeline image-text-to-text), gracias a la torre de visión.
- Generación de código, con evaluaciones de fidelidad específicas para código, Python y chat.
- Capacidades multilingües parciales: se evaluó fidelidad en inglés, italiano, chino, alemán y japonés, con degradación creciente en alemán y japonés.
- Decodificación especulativa mediante drafter DFlash2 con verificación de tokens.
- Predicción multi-token mediante cabeza MTP.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo thinking.
- Comportamiento sin rechazo (uncensored): responde a peticiones que el modelo original declina.

## Casos de uso

- Evaluación de cuantización extrema: comparar la fidelidad de un fichero a 3 bits por peso frente a los pesos BF16 de origen usando las métricas de divergencia KL y coincidencia de token superior publicadas, para decidir si la pérdida es aceptable en un pipeline concreto.
- Despliegue en una sola GPU de consumo: el modelo cabe entero en tarjetas de 32 o 24 GB y parcialmente en RAM de sistema en tarjetas de 16 o 12 GB, lo que permite servir un MoE de 35B en hardware de una sola RTX mediante ignis.
- Asistente conversacional local con entrada de imagen: al ser image-text-to-text, puede recibir capturas o fotos y responder en texto, adecuado para prototipos de asistencia visual sin depender de la nube.
- Generación de código en entornos controlados: la fidelidad medida en código (KL 0.036) y Python (KL 0.037, 97,0% de coincidencia de token superior) sugiere uso viable para autocompletado y generación de fragmentos, siempre con revisión humana.
- Investigación sobre abliteración: permite estudiar el efecto de eliminar la dirección de rechazo en un modelo multimodal y MoE, comparando respuestas frente al fichero trellis estándar con los mismos prompts.
- Pruebas de robustez y red teaming: al no rechazar instrucciones que el original declina, sirve para generar contenido adversario controlado en entornos de evaluación cerrados, nunca expuesto a usuarios no confiables.
- Servicio compatible con la API de OpenAI en local: ignis expone `/v1` y un Playground en `/ui/`, lo que facilita integrar el modelo en herramientas que ya hablan el protocolo de OpenAI.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K) sino métricas de fidelidad de la conversión frente a los pesos BF16 abliterados, y un proxy de MMLU-Pro.

| Texto | Divergencia KL (nats) | Mismo token superior |
|---|---:|---:|
| Chat | 0.018 | 95.7% |
| Código | 0.036 | 93.6% |
| Python | 0.037 | 97.0% |
| Prosa en inglés | 0.074 | 88.6% |
| Italiano | 0.075 | 89.6% |
| Chino | 0.083 | 86.3% |
| Alemán | 0.177 | 84.4% |
| Japonés | 0.232 | 79.7% |

| Prueba | Pesos BF16 abliterados | Este fichero |
|---|---:|---:|
| Proxy MMLU-Pro (281 preguntas, letra de respuesta leída tras el prompt) | 58.4% | 57.3% |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores. La tabla mide la cercanía del fichero a los pesos abliterados, no la de estos respecto al modelo original.

## Requisitos de hardware

- Disco: 28 GB para el fichero; el repositorio ocupa 27,6 GB.
- VRAM: en tarjetas de 32 o 24 GB todos los expertos caben en memoria de la tarjeta; en tarjetas de 16 o 12 GB parte de los expertos reside en RAM del sistema. La comprobación de la model card se hizo en una RTX 5090 limitada a 16 GB.
- GPU recomendadas: RTX 5090, RTX 4090 y, en general, tarjetas con 24 o 32 GB para el modo completo; tarjetas de 16 o 12 GB para el modo con expertos en RAM.
- Cabe en GPU de consumo: sí, en RTX 5090 y RTX 4090 con todos los expertos en tarjeta; en 16 o 12 GB con descarga parcial a RAM.
- Opciones de despliegue: exclusivamente ignis (versión 0.12.0 o superior para descarga por catálogo, o carga por ruta del artefacto). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser safetensors ni GGUF.
- Latencia y throughput: no disponibles. No se midió la tasa de aceptación del drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis (este) | 35B totales, ~3B activos | no disponible | `.ignis` (solo ignis) | apache-2.0 | Hugging Face, 0 descargas |
| gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis | 35B totales, ~3B activos | no disponible | `.ignis` (solo ignis) | apache-2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales, ~3B activos | no disponible | checkpoint BF16 | no disponible en la información | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | checkpoint original | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: se eliminó la dirección de rechazo, responde a peticiones que el original declina y puede seguir instrucciones dañinas. Deben aplicarse barreras de seguridad en la capa de aplicación y no exponerlo a usuarios no confiables.
- El autor lo califica de experimento admitido tras una comprobación superficial con unos pocos prompts leídos a mano, no tras las mediciones con las que se publicaron otros modelos ignis.
- Riesgo de alucinación: no se han publicado mediciones específicas; la fidelidad frente a los pesos BF16 es alta en chat y código, pero la divergencia KL crece en alemán (0.177) y japonés (0.232), con coincidencia de token superior por debajo del 85% y 80% respectivamente.
- Idiomas: no se declara lista oficial de idiomas soportados; el rendimiento relativo es peor en lenguas no latinas según las métricas de fidelidad.
- Longitud de contexto: no disponible.
- Formato propietario: solo funciona con ignis; no es portable a otros motores de inferencia y requiere descargar el fichero completo de 28 GB.
- La cabeza MTP y el drafter DFlash2 son los del fichero estándar, construidos para los pesos originales; la tasa de aceptación de borradores no se midió.
- El checkpoint abliterado almacena una cabeza MTP más reciente que este fichero no utiliza.
- Licencia apache-2.0: permite uso comercial, pero la ausencia de rechazo traslada al integrador toda la responsabilidad sobre el contenido generado.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpillon/Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis
- Fichero trellis estándar del mismo autor: https://huggingface.co/gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de ignis: https://github.com/gpillon/ignis
- Guía para agentes de ignis: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Documentación completa en Markdown: https://gpillon.github.io/ignis/llms.txt
