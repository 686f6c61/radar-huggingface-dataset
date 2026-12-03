# 96kevinli29/Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT

## Resumen

Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT es un modelo de lenguaje de 4.022 millones de parámetros derivado de Qwen3-4B-Base mediante un proceso de destilación on-policy desde Qwen3-8B en modo thinking. Lo desarrolla el autor 96kevinli29 junto con la comunidad Sea-Fill, y el objetivo es trasladar la capacidad de razonamiento matemático de un modelo de 8B a una arquitectura de 4B con un coste de inferencia notablemente menor.

El entrenamiento parte de un ajuste fino supervisado (SFT) sobre las propias soluciones de Qwen3-8B, seguido de una fase de destilación on-policy en la que el estudiante genera sus propias respuestas y cada token se optimiza hacia la distribución del profesor mediante KL inversa por token. La relevancia del modelo reside en que demuestra que la destilación on-policy a pequeña escala mejora sustancialmente el pass@1 en tareas de matemáticas (por ejemplo, 72,0 % en AMC23 frente al 51,5 % del checkpoint SFT previo) sin elevar de forma clara el techo de pass@120.

Se distribuye con licencia Apache 2.0, en formato safetensors, con plantilla de chat de Qwen y salida de respuesta final dentro de un bloque `\boxed{}`. El modelo está pensado exclusivamente para razonamiento matemático en inglés y no incorpora ajustes de seguridad conversacional ni soporte de herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de referencia en vLLM); ventana nativa de Qwen3-4B no indicada en la información disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 4.022 millones de parámetros, inicializado desde Qwen3-4B-Base. El pipeline de post-entrenamiento consta de dos fases. Primero, un SFT sobre soluciones generadas por Qwen3-8B, que produce el checkpoint intermedio Qwen3-4B-Qwen3-8B-SFT. Después, una destilación on-policy en la que el estudiante muestrea sus propias respuestas y cada token se entrena hacia el profesor mediante KL inversa por token, usando las top-64 log-probabilidades del profesor. Todo el post-entrenamiento proviene de un único profesor (Qwen3-8B en modo thinking).

La fase de destilación se ejecutó durante 142 pasos sobre 13.597 problemas del dataset DAPO-Math-17k, en modo thinking, con respuestas limitadas a 7.168 tokens durante el entrenamiento, usando el framework verl y semilla 1. El formato de chat sigue la plantilla de Qwen: el turno del asistente contiene un bloque de razonamiento delimitado por etiquetas think seguido de la solución final, y se añade al prompt el sufijo "Please reason step by step, and put your final answer within \boxed{}.". El token de fin de secuencia se fija a `<|im_end|>`.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso en modo thinking, con la cadena de razonamiento encapsulada en etiquetas think.
- Resolución de problemas de matemáticas competitivas (AMC, AIME, GSM8K) con respuesta final formateada en `\boxed{}`.
- Razonamiento de cadena larga (long-CoT): presupuestos de hasta 30.720 tokens de respuesta en la evaluación reportada.
- Razonamiento simbólico y de conteo evaluado en BBH (counting objects, word sorting, Dyck languages).
- Conversación multi-turno mediante la plantilla de chat de Qwen.
- Soporte de tool calling / function calling: no disponible; el autor indica explícitamente que el modelo no está ajustado para uso de herramientas.
- Capacidades de agente y multi-step reasoning más allá de la cadena de pensamiento matemático: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo thinking con etiquetas think; sin visión ni audio.

## Casos de uso

- Resolución automática de problemas matemáticos de competición: el modelo genera cadenas de razonamiento largas y devuelve la respuesta en `\boxed{}`, lo que permite extraerla de forma programática en pipelines de corrección automática. Es adecuado por su pass@1 de 72,0 % en AMC23 y 29,6 % en AIME 2026.
- Tutoría matemática paso a paso: al exponer el razonamiento completo dentro de las etiquetas think, se puede mostrar al estudiante la derivación intermedia y no solo el resultado, con un coste de inferencia de un modelo de 4B.
- Generación de datos sintéticos de razonamiento: sus cadenas largas y verificables (respuesta final en `\boxed{}`) sirven para producir datasets de entrenamiento o para ampliar corpus de matemáticas con filtrado automático por corrección.
- Verificación y reranking de soluciones: dada una ventana de contexto de 32.768 tokens, puede evaluar soluciones candidatas y seleccionar la correcta, útil en sistemas de ensemble o en pipelines de auto-consistencia.
- Evaluación de modelos en entornos de investigación: al ser un checkpoint de destilación on-policy reproducible (semilla 1, 142 pasos, DAPO-Math-17k), sirve como referencia para estudiar el efecto de la destilación en el pass@1 frente al techo pass@120.
- Despliegue en hardware modesto para tareas de razonamiento: con 4.022 millones de parámetros cabe en GPUs de consumo con cuantización adecuada y permite servir razonamiento matemático sin depender de un modelo de 8B o superior.
- Integración en pipelines educativos o de análisis: al usar la plantilla de chat de Qwen y `<|im_end|>` como EOS, se integra con servidores compatibles con la API de OpenAI y con text-generation-inference.

## Benchmarks y rendimiento

Evaluación en modo thinking, temperatura 0,6, puntuación estricta (la respuesta debe finalizar, cerrar el bloque de razonamiento y dar la respuesta correcta). Presupuesto de respuesta de 30.720 tokens para AMC23 y AIME 2026, y de 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras). Celdas en pass@1 / pass@120 en %, estimador insesgado.

| Modelo | GSM8K | AMC23 | AIME 2026 | BBH (pass@1 / pass@8) |
|---|---|---|---|---|
| Qwen3-4B-Base | 76,0 / 99,0 | 43,5 / 92,5 | 8,2 / 40,9 | 22,4 / 53,2 |
| Qwen3-4B-Qwen3-8B-SFT | 81,4 / 98,0 | 51,5 / 92,5 | 16,0 / 60,0 | 42,4 / 59,7 |
| Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT (este modelo) | 90,5 / 97,0 | 72,0 / 95,0 | 29,6 / 73,3 | 48,0 / 71,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 8,1 GB en el repositorio; en fp16 se requiere alrededor de 8 GB solo para pesos, más KV cache para contextos de hasta 32.768 tokens.
- En cuantización de 8 bits se puede estimar un uso de pesos de unos 4 GB; en 4 bits, alrededor de 2-2,5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 (40/80 GB) o H100 para servir contexto completo de 32.768 tokens con concurrencia; RTX 4090 (24 GB) para fp16 con contextos moderados; GPUs de consumo con 12-16 GB si se cuantiza.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en fp16 para contextos cortos, y en 8-12 GB con cuantización.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con `max_model_len=32768`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), transformers. No se documentan integraciones con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; dependen del presupuesto de tokens de razonamiento, que en evaluación llega a 30.720 tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT | 4.022 M | 32.768 (config. vLLM) | 90,5 | 72,0 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Qwen3-8B-SFT | 4.022 M (misma base) | no disponible | 81,4 | 51,5 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4.022 M (aprox.) | no disponible | 76,0 | 43,5 | Apache 2.0 | Hugging Face |

La comparación directa con Qwen3-8B (el profesor) no está publicada en la información disponible; el autor solo reporta los tres checkpoints de la tabla de evaluación.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matemático: no está ajustado para seguridad conversacional ni para uso de herramientas, por lo que no debe emplearse como asistente general sin ajuste adicional.
- Riesgo de alucinación en problemas fuera del dominio matemático y en preguntas que requieran conocimiento factual actualizado.
- Modelos pequeños con salidas largas: algunas respuestas a problemas difíciles agotan el presupuesto de tokens antes de dar la respuesta, lo que en la evaluación estricta cuenta como fallo.
- La destilación on-policy mejora el pass@1 pero no eleva de forma clara el techo pass@120, según el propio autor; el modelo es más fiable en un intento, no necesariamente más capaz en el límite.
- Idiomas: solo inglés; el rendimiento en castellano no está evaluado ni garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo hereda las limitaciones de Qwen3-4B-Base y de los datos de destilación (DAPO-Math-17k).
- Formato de salida rígido: espera la plantilla de chat de Qwen y el sufijo de prompt con `\boxed{}`; usarlo fuera de ese formato puede degradar la calidad de las respuestas.
- Contexto: la ventana de 32.768 tokens es la configuración de referencia en vLLM; no se documenta la ventana nativa ni el comportamiento más allá de ese límite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT
- Checkpoint SFT previo: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen3-8B-SFT
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Organización Qwen: https://huggingface.co/Qwen
