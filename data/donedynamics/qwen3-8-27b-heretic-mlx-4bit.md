# donedynamics/Qwen3.8-27B-heretic-MLX-4bit

## Resumen

Qwen3.8-27B-heretic-MLX-4bit es una conversión a 4 bits en formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, una variante "abliterated" (denominada heretic) del Qwen3.8-27B original de Alibaba. El autor de esta build es donedynamics, que publica un conjunto de cuatro conversiones (4, 6, 8 bits y bf16) orientadas exclusivamente a Apple Silicon. El modelo base ha sido modificado para eliminar quirúrgicamente su comportamiento de rechazo, de modo que responde a peticiones que un modelo alineado declinaría. Esta conversión no añade ni retira alineación: solo cambia formato y precisión.

La build contiene 26.895.993.856 parámetros (unos 26,9 mil millones) y ocupa 15,1 GB en disco repartidos en tres shards, con un peso efectivo de 4,501 bits por parámetro mediante cuantización afín con grupo de 64. Es una conversión solo de texto: aunque el modelo base es multimodal (image-text-to-text), mlx-lm convierte únicamente la torre de lenguaje, por lo que no hay vision_config ni tensores del codificador visual y la entrada de imagen o vídeo no funciona.

La relevancia de esta ficha está en dos elementos poco habituales: por un lado, es una de las pocas builds MLX de un modelo de ~27B en 4 bits que cabe en memoria unificada de equipos Apple de gama alta; por otro, incorpora la cabeza de predicción multi-token (MTP) de Qwen, que actúa como decodificación especulativa y multiplica el throughput (hasta 4,98x en el caso medido de copy edit). Todo ello bajo licencia Apache 2.0 y con la advertencia explícita de que el modelo no tiene filtros de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes (qwen3_5), cabeza MTP de predicción multi-token; conversión MLX |
| Parámetros totales | 26.895.993.856 (~26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Afín, group size 64, 4,501 bits efectivos por peso (build 4-bit); existen builds 6-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 shards; shard adicional model-mtp.safetensors con la cabeza MTP |
| Tamaño del repo | 15,5 GB (15,1 GB de pesos) |
| Librería | mlx (mlx-lm >= 0.32.0 recomendado) |
| Modelo base | trohrbaugh/Qwen3.8-27B-heretic-ara (derivado abliterated de Qwen/Qwen3.8-27B) |
| Pipeline | text-generation |
| Descargas / likes | 383 / 2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, etiquetada en el repo como qwen3_5, con capas recurrentes (el README menciona 48 capas recurrentes al describir el bug de mlx_lm.server). Sobre esa base, la build incluye la cabeza de predicción multi-token (MTP) de Qwen para 27B: una capa densa con 15 tensores, tomada del repo fuente heretic, almacenada en su propio shard model-mtp.safetensors. La conversión MLX aplica cuantización afín con grupo de 64 y 4,501 bits efectivos por peso, y descarta por completo la torre de visión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. Sí se sabe que el modelo base ha sido sometido a abliteración (eliminación del comportamiento de rechazo) por trohrbaugh, y que esta build no modifica ese aspecto: solo cambia formato y precisión. La innovación técnica destacable es la cabeza MTP: redacta varios tokens por delante y el modelo completo los verifica en un único forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios; cada token sigue siendo decisión del modelo completo, y la cabeza solo determina cuántos se comprueban a la vez. La cabeza se entrenó sobre el modelo original y la aceptación reportada se midió sobre esta build.

## Capacidades

- Generación de texto conversacional y de formato largo, con plantilla de chat compatible con mlx-lm.
- Modo de razonamiento configurable mediante las etiquetas think: el chat template soporta enable_thinking y reasoning_effort; el pensamiento está activado por defecto y consume tokens antes de la respuesta.
- Decodificación especulativa mediante la cabeza MTP, con aceleraciones medidas de 2,62x a 4,98x según el prompt.
- Generación de código y matemáticas: capacidad heredada del modelo base Qwen3.8-27B, aunque no se aportan benchmarks en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta conversión.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente; el modo thinking y el contexto conversacional lo permiten, pero no hay documentación específica.
- Multilingüismo: no disponible; la model card no detalla idiomas.
- Solo texto: sin visión, audio ni vídeo (la torre visual fue descartada en la conversión).
- Sin alineación de seguridad: responde a prompts que un modelo safety-tuned rechazaría.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en 15,5 GB de memoria pico, por lo que se puede ejecutar en Mac Studio o MacBook Pro con memoria unificada suficiente usando mlx-lm, sin necesidad de GPU dedicada ni de servicios en la nube.
- Generación de texto de formato largo en local: con la cabeza MTP activada y un prompt de 4K tokens, el throughput sube de 36,9 a 96,7 tok/s (2,62x), lo que hace viables tareas de redacción extensa, resumen y reescritura en un portátil de gama alta.
- Edición y copy editing: en el escenario medido de copy edit, la MTP alcanza 184,4 tok/s con 100% de aceptación de borradores (4,98x), adecuado para pipelines de corrección y reescritura de documentos donde el texto de entrada guía fuertemente la salida.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazo, comparar respuestas frente a la versión alineada y evaluar técnicas de filtrado externo.
- Servicio de API compatible con OpenAI en local: mediante oMLX se expone el modelo como endpoint OpenAI-compatible, útil para prototipar aplicaciones que luego se migrarán a infraestructura mayor, manteniendo los datos en la máquina.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite medir tasas de aceptación y ganancias de velocidad en distintos tipos de prompt sin entrenar un modelo draft separado.
- Generación de código asistida en local: aunque no hay benchmarks publicados, el tamaño de 27B y el modo thinking permiten usarlo como asistente de programación en entornos sin conexión, con la cautela de que es una build solo texto y sin alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de velocidad y memoria, en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, mlx-lm 0.31.3, prompt de 68 tokens y 120 tokens generados, una sola ejecución:

| Build | Tamaño | Bits/peso | Generación | Memoria pico |
|---|---|---|---|---|
| 4-bit (esta) | 15,1 GB | 4,501 | 37,9 tok/s | 15,5 GB |
| 6-bit | 21,9 GB | 6,501 | 27,9 tok/s | 22,2 GB |
| 8-bit | 28,6 GB | 8,501 | 22,2 tok/s | 28,9 GB |
| bf16 | 50,0 GB | 16 | 12,7 tok/s | 54,1 GB |

Rendimiento con la cabeza MTP activada (esta build, 4-bit):

| Prompt | Thinking | MTP off | MTP on | Aceleración | Aceptación de borradores |
|---|---|---|---|---|---|
| 4K | off | 36,9 tok/s | 96,7 tok/s | 2,62x | 86% |
| copy edit | off | 37,0 tok/s | 184,4 tok/s | 4,98x | 100% |

El autor advierte que son medidas de una sola máquina y un solo prompt, orientativas y no un benchmark formal. Además, con la cabeza activada la salida no es idéntica a la de sin cabeza: en la prueba de 384 tokens greedy, ambas respuestas coinciden solo en los primeros 225 de 1.532 caracteres, porque verificar varios tokens en un mismo paso reordena las sumas y puede inclinar empates entre tokens.

## Requisitos de hardware

- VRAM/memoria unificada: 15,5 GB de pico para la build 4-bit; 22,2 GB para la 6-bit; 28,9 GB para la 8-bit; 54,1 GB para bf16.
- Hardware objetivo: Apple Silicon exclusivamente (formato MLX). El autor midió en un Mac Studio M3 Ultra con 512 GB de memoria unificada.
- Cabe en equipos de consumo Apple: sí, en Mac con memoria unificada de 16 GB o más para la 4-bit (con margen ajustado en 16 GB; 24-32 GB es más cómodo). No es ejecutable en GPU NVIDIA ni AMD sin reconversión.
- Despliegue: mlx-lm (>= 0.32.0 recomendado; 0.31.x y anteriores cargan mal la cabeza MTP y generan basura), mlx-vlm (descarta la cabeza al cargar) y oMLX (servidor con API compatible con OpenAI y soporte de MTP configurable).
- Latencia y throughput: 37,9 tok/s sin MTP y hasta 96,7-184,4 tok/s con MTP según el prompt, en el hardware medido.
- Advertencia de servidor: mlx_lm.server en 0.32.2 y main falla con "[metal::malloc] Resource limit (499000) exceeded" tras unos 10K tokens generados en una petición, por una fuga de buffers en las capas recurrentes; mlx_lm.generate, oMLX y mlx-vlm no se ven afectados. El README incluye un launcher parcheado que evalúa los contadores cada 256 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-4bit (esta) | ~26,9B | no disponible | MLX 4-bit (4,501 bpw) | Apache 2.0 | Hugging Face, Apple Silicon |
| donedynamics/Qwen3.8-27B-heretic-MLX-8bit | ~26,9B | no disponible | MLX 8-bit (8,501 bpw) | Apache 2.0 | Hugging Face, Apple Silicon |
| donedynamics/Qwen3.8-27B-heretic-MLX-bf16 | ~26,9B | no disponible | MLX bf16 | Apache 2.0 | Hugging Face, Apple Silicon |
| trohrbaugh/Qwen3.8-27B-heretic-ara (base) | ~27B | no disponible | safetensors sin cuantizar | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de otros autores; la comparativa se limita a las builds del mismo autor y al modelo base. Las builds 6-bit y 8-bit ofrecen mayor fidelidad numérica a costa de memoria y velocidad (27,9 y 22,2 tok/s respectivamente frente a 37,9 tok/s de la 4-bit, sin MTP).

## Limitaciones y advertencias

- Modelo abliterated: no tiene comportamiento de rechazo; responderá a prompts que un modelo alineado declinaría. El autor recomienda evaluarlo antes de ponerlo delante de usuarios y aplicar filtrado propio.
- Solo texto: la torre de visión fue descartada en la conversión; no acepta imagen ni vídeo aunque el modelo base sea multimodal.
- Riesgo de alucinación: no cuantificado en la información disponible; es un modelo de ~27B sin benchmarks publicados de fidelidad.
- Sesgos: no documentados en la model card; al derivar de Qwen3.8-27B sin alineación adicional, los sesgos del modelo original permanecen y no hay capa de mitigación.
- Idiomas y longitud de contexto: no disponibles; no se puede garantizar cobertura multilingüe ni una ventana concreta sin consultar la model card del modelo base.
- Modo thinking activado por defecto: consume tokens antes de la respuesta, por lo que un max_tokens pequeño puede devolver solo razonamiento; hay que pasar enable_thinking=False para respuestas directas.
- Incompatibilidad de versión: mlx-lm 0.31.x y anteriores interpretan la cabeza MTP como checkpoint sin convertir, desplazan los pesos de normalización y generan basura; es obligatorio usar >= 0.32.0.
- Bug de mlx_lm.server: fallo por límite de buffers de Metal tras ~10K tokens generados en una petición con 48 capas recurrentes; requiere el launcher parcheado incluido en el README o usar oMLX/mlx-vlm.
- MTP no determinista respecto a la ejecución sin cabeza: las salidas divergen tras un punto variable por reordenación de sumas en la verificación multi-token.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de alineación traslada al desplegador la responsabilidad legal y ética sobre el contenido generado.
- Rendimiento medido en una sola máquina y un solo prompt: las cifras de tok/s no deben extrapolarse sin validación en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- oMLX (servidor MLX con API OpenAI-compatible): https://github.com/jundot/omlx
