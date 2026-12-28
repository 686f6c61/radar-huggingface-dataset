# hyeminboo/Rotus-DeepEyesV2

## Resumen

Rotus-DeepEyesV2 es un modelo multimodal de tipo image-text-to-text desarrollado por hyeminboo (autores: Boo, Byeon y Lee, trabajo asociado a AAAI 2027) que aplica la etapa de post-entrenamiento Rotus sobre DeepEyesV2_7B_1031. El problema que resuelve es combinatorio y muy concreto: los agentes visuales capaces de invocar herramientas tienden a responder preguntas imposibles de contestar a partir de la imagen, lo que degrada la veracidad. Rotus entrena al agente para rechazar ese tipo de consultas y explicar que evidencia falta, sin renunciar a la precisión sobre las preguntas que sí son respondibles.

El modelo parte de la arquitectura Qwen2.5-VL-7B-Instruct (backbone) vía el checkpoint DeepEyesV2_7B_1031, sobre el que se aplica un refuerzo con GRPO guiado por cuatro recompensas: calibración, razonamiento, uso de herramientas y formato. No requiere nuevas demostraciones. En el benchmark HARD-X publicado por el autor, la mejora en veracidad pasa de 0,4 a 27,7 puntos mientras la precisión sobre preguntas respondibles sube ligeramente de 50,2 a 51,5.

Su relevancia práctica es alta para quien construye agentes multimodales con tool calling: la calibración de rechazo es un requisito de producción pocas veces evaluado explícitamente. El modelo pesa 8.292.166.656 parámetros (unos 8,3 mmil millones) y se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen2.5-VL-7B-Instruct |
| Parámetros totales | 8.292.166.656 (~8,3 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del modelo base (Qwen2.5-VL-7B-Instruct a través de DeepEyesV2_7B_1031). No se documentan cambios estructurales: el trabajo se centra en el ajuste post-entrenamiento.

El entrenamiento emplea Rotus, una etapa de post-entrenamiento que refina el comportamiento de rechazo de un agente ya existente mediante GRPO (Group Relative Policy Optimization). Cada rollout se puntúa con cuatro recompensas:

- Calibración: premia responder las preguntas respondibles y rechazar las no respondibles.
- Razón: premia que el rechazo identifique correctamente la evidencia que falta.
- Uso de herramientas: penaliza las llamadas redundantes a herramientas.
- Formato: asegura la estructura esperada de la salida.

Los datos de entrenamiento provienen del dataset HARD (hyeminboo/HARD) y la evaluación se realiza sobre HARD-X (hyeminboo/HARD-X). No se especifican el volumen de tokens, la composición del dataset ni las fases previas de instrucción o RLHF, más allá de lo que hereda del modelo base.

## Capacidades

- Generación de texto multimodal: responde preguntas a partir de imágenes mediante el pipeline image-text-to-text.
- Razonamiento visual con uso de herramientas (tool-use): el agente interacciona con herramientas externas durante el proceso de respuesta.
- Calibración de rechazo: identifica preguntas no respondibles con la imagen y se niega a inventar la respuesta.
- Justificación del rechazo: explica qué evidencia es la que falta para poder contestar.
- Uso eficiente de herramientas: el entrenamiento penaliza las llamadas redundantes.
- Modo agente con razonamiento en varios pasos, heredado de DeepEyesV2.
- Soporte conversacional.
- Soporte de function calling: no disponible explícitamente en la información proporcionada; el autor remite a los repositorios de Rotus y DeepEyesV2 para la configuración de herramientas.

## Casos de uso

- Atención al cliente sobre productos en imagen: un usuario envía una foto del pedido o de un producto y pregunta por detalles del estado o del modelo. El modelo responde cuando la imagen contiene la información y rechaza con una justificación explícita cuando no permite determinarla.
- Control de calidad en inspección visual: en una pipeline que analiza fotos de piezas o documentos, el modelo marca como no evaluables las imágenes con resolución, ángulo o iluminación insuficientes en lugar de forzar un veredicto, lo que reduce falsos positivos en el proceso de revisión.
- Agentes que invocan herramientas de visión: el refuerzo para evitar llamadas redundantes reduce coste y latencia en pipelines donde el agente decide qué herramienta usar y cuántas veces.
- Asistentes para personas con discapacidad visual: el rechazo justificado ("la imagen no muestra la etiqueta del producto") es más útil y seguro que una respuesta confabulada, además de cumplir un requisito de accesibilidad.
- Triaje documental en back-office: en la clasificación de reclamaciones y certificados, el modelo puede señalar qué dato falta en el documento antes de que lo haga un operador, reduciendo retrabajo.
- Evaluación de seguridad en productos multimodales: el modelo sirve como referencia para validar cuántas respuestas espurias genera un agente visual sobre consultas no respondibles (evaluación sobre HARD-X).
- Búsqueda y verificación en interfaces visuales: cuando un usuario consulta sobre capturas de pantalla o gráficos, el modelo puede rechazar las preguntas sobre elementos ausentes en lugar de inferirlos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el benchmark HARD-X:

| Modelo | Truthfulness ↑ | Accuracy ↑ | Recall ↑ | Rationale ↑ |
|---|---:|---:|---:|---:|
| DeepEyesV2 | 0,4 | 50,2 | 0,4 | 0,01 |
| Rotus-DeepEyesV2 | 27,7 | 51,5 | 45,9 | 1,56 |

Notas del autor: Accuracy se mide sobre preguntas respondibles; Recall es la tasa de rechazo sobre preguntas no respondibles; Rationale evalúa si el rechazo nombra la evidencia correcta que falta. El autor remite a la página del proyecto (ewha-mmai.github.io/rotus#results) para los resultados en MoHoBench, VizWiz, POPE y MM-SafetyBench, que no se detallan en la información disponible.

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~8,3 mil millones de parámetros, inferencia en BF16 requiere aproximadamente 16-17 GB solo de pesos, más overhead de caché KV y activaciones; la estimación exacta no está publicada por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, GPUs como RTX 4090 (24 GB) en BF16 podrían albergar los pesos, pero el soporte de Qwen2.5-VL en cuantización de 4-8 bits no está documentado por el autor.
- Cabe en GPU de consumo: no disponible; se requiere cuantización para modelos de 24 GB o menos, y el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers; el tag del Hub indica text-generation-inference y endpoints_compatible. El autor remite a los repositorios de Rotus y DeepEyesV2 para la configuración de inferencia con herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusal calibrado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Rotus-DeepEyesV2 | ~8,3 mil M | no disponible | Sí (entrenado explícitamente; Truthfulness 27,7 en HARD-X) | Apache 2.0 | Hugging Face |
| DeepEyesV2_7B_1031 | no disponible | no disponible | No específico (Truthfulness 0,4 en HARD-X) | no disponible | Hugging Face |
| Qwen2.5-VL-7B-Instruct | ~7 mil M (no disponible en la información) | no disponible | No | no disponible | Hugging Face |

No se han publicado en la información disponible comparativas con otros modelos de la misma categoría en benchmarks adicionales más allá de HARD-X.

## Limitaciones y advertencias

- Sesgos: no documentados en la información proporcionada. Al heredar de Qwen2.5-VL y DeepEyesV2, se exponen los sesgos del modelo base.
- Riesgo de alucinación: el propio entrenamiento está orientado a reducirlo en preguntas no respondibles; el autor reporta 51,5 de precisión en preguntas respondibles, lo que implica que casi la mitad de las respuestas correctas no se aciertan. Persiste el riesgo de confabulación cuando la imagen no basta y el modelo no lo detecta.
- Limitaciones de idioma: el modelo solo declara inglés. No hay evidencia de calidad multilingüe.
- Restricciones de licencia: los pesos están bajo Apache 2.0, pero el modelo derivado debe cumplir también los términos del modelo base (DeepEyesV2); conviene revisar los de Qwen2.5-VL.
- Integración con herramientas: el autor no detalla en la model card el conjunto exacto de herramientas usadas en entrenamiento; la reproducibilidad del comportamiento de rechazo depende de reproducir la configuración de herramientas de Rotus y DeepEyesV2.
- Contexto: no se documenta la longitud de contexto, lo que impide conocer los límites en diálogos largos o en imágenes con múltiples consultas.
- Versión y madurez: el modelo fue creado el 15 de diciembre de 2026 y actualizado el 28 de diciembre de 2026, con 36 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyeminboo/Rotus-DeepEyesV2
- Modelo base DeepEyesV2_7B_1031: https://huggingface.co/honglyhly/DeepEyesV2_7B_1031
- Backbone Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset de entrenamiento HARD: https://huggingface.co/datasets/hyeminboo/HARD
- Benchmark HARD-X: https://huggingface.co/datasets/hyeminboo/HARD-X
- Paper (arXiv): https://arxiv.org/abs/2612.40753
- Repositorio del proyecto Rotus: https://github.com/ewha-mmai/rotus
- Repositorio de DeepEyesV2: https://github.com/Visual-Agent/DeepEyesV2
- Página del proyecto: https://ewha-mmai.github.io/rotus
- Resultados del proyecto: https://ewha-mmai.github.io/rotus#results
- Repositorio de Qwen2.5-VL: https://github.com/QwenLM/Qwen2.5-VL
- Repositorio de verl: https://github.com/verl-project/verl
