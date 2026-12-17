# dengfuping/nanochat-1.4b-d24-sft

## Resumen

`nanochat-1.4b-d24-sft` es un modelo de lenguaje de 1.384 millones de parámetros publicado por el usuario dengfuping en Hugging Face, correspondiente a la etapa de ajuste supervisado (SFT) sobre el modelo base `nanochat-1.4b-d24`. Forma parte de una familia de tres artefactos (base, SFT y RL con GRPO sobre GSM8K) dentro de la colección "nanochat 1.4B d24", y su propósito es convertir un modelo de continuación de texto en un asistente conversacional que responde preguntas siguiendo un formato de chat concreto.

El ajuste se realizó durante 467 pasos (aproximadamente una época) sobre 489,7 millones de tokens procedentes de SmolTalk, MMLU `auxiliary_train` y GSM8K, partiendo del checkpoint base en el paso 8352. La mejora medida en la métrica agregada ChatCORE pasa de -0,0113 (base) a 0,2225 (SFT), con subidas notables en tareas de opción múltiple como ARC-Easy (25,08 % a 62,92 %) y ARC-Challenge (22,70 % a 48,72 %).

Es relevante como ejemplo reproducible de un pipeline completo de entrenamiento y ajuste de un transformer tipo GPT de tamaño pequeño (1.4B), con implementación autocontenida en PyTorch (`model.py`), tokenizador BPE reconstruible con `tiktoken` y métricas de bits-per-byte publicadas. Su licencia MIT y su huella de memoria moderada lo hacen útil para experimentación en GPU de consumo, aunque sus capacidades están lejos de los modelos frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (decodificador causal), implementación nanochat; solo la última capa atiende al contexto completo |
| Parametros totales | 1.384.122.122 (~1.4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; escalares por capa en fp32) |
| Idiomas soportados | Ingles unicamente |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 2.77 GB en bf16); repo de 2.8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo GPT de 1.4B de parámetros, con una configuración identificada como "d24" (24 capas) y "a64r12" en el checkpoint base (probablemente 64 cabezas de atención y ratio de expansión 12 en el MLP, aunque estos detalles no se explicitan en la información disponible). Una restricción arquitectónica destacable es que solo la última capa atiende al contexto completo de 2048 tokens, lo que limita la capacidad de razonamiento de largo alcance. El repositorio incluye `model.py`, una implementación independiente que solo depende de `torch`, lo que facilita la inspección y reproducción de la arquitectura.

El entrenamiento de SFT parte del checkpoint base `d24a64r12` en el paso 8352, hereda el momento de Muon y reinicia la tasa de aprendizaje. Se ejecutaron 467 pasos (aproximadamente una época) sobre 789.759 filas y 489,7 millones de tokens, combinando SmolTalk train (460K), MMLU `auxiliary_train` repetido 3 veces y GSM8K train repetido 4 veces. El bits-per-byte de validación (2M tokens reservados) bajó de 0,4384 a 0,2753. El entrenamiento duró 3 h 35 min de cómputo (3 h 43 min de tiempo real) en 2x NVIDIA L20 (46 GB) en bf16, con un pico de 36,6 GB por tarjeta. No se aplicó RLHF ni DPO en esta etapa; el ajuste por refuerzo (GRPO sobre GSM8K) corresponde al modelo separado `nanochat-1.4b-d24-rl`.

## Capacidades

- Generación de texto y respuesta a preguntas en formato conversacional con etiquetas especiales de chat (`<|user_start|>`, `<|assistant_start|>`, `<|assistant_end|>`).
- Razonamiento básico y resolución de preguntas de opción múltiple (ARC-Easy, ARC-Challenge, MMLU) con precisión moderada.
- Generación de código limitada (HumanEval 10,37 %), suficiente para ejemplos simples pero no para producción.
- Aritmética elemental y problemas matemáticos de primaria muy limitados (GSM8K 3,18 %).
- Capacidad multilingüe: nula fuera del inglés; las entradas en chino se decodifican como caracteres de reemplazo.
- No se documenta soporte de tool calling, function calling, agentes, modo "thinking", visión ni audio.
- No dispone de alineación de seguridad ni de RLHF; el comportamiento conversacional se limita al formato aprendido en SFT.

## Casos de uso

- Experimentación educativa con pipelines de SFT: el modelo sirve para reproducir un flujo completo de preentrenamiento, ajuste supervisado y evaluación con métricas como bits-per-byte y ChatCORE, usando el código incluido (`model.py`, `generate.py`).
- Prototipado de asistentes conversacionales de dominio restringido en inglés: con 2048 tokens de contexto y formato de chat estricto, es adecuado para demos de preguntas y respuestas sobre un tema acotado, siempre que se envuelva el prompt con los tokens de conversación.
- Evaluación comparativa de técnicas de ajuste: al existir versiones base, SFT y RL del mismo modelo, permite medir el impacto de cada etapa (por ejemplo, cómo el SFT mejora ARC-Easy de 25,08 % a 62,92 % y el RL mejora GSM8K).
- Generación de texto controlada en entornos de investigación: su licencia MIT y su tamaño permiten integrarlo en notebooks y scripts de análisis sin restricciones comerciales.
- Pruebas de cuantización y despliegue en GPU de consumo: con 2.77 GB en bf16, es un banco de pruebas realista para medir latencia, throughput y calidad tras cuantizar a 8 o 4 bits.
- Docencia y formación en arquitecturas transformer: el código autocontenido en `model.py` y el tokenizador BPE reconstruible con `tiktoken` permiten inspeccionar el funcionamiento interno de un LLM pequeño.
- Línea base para investigación en alineación: al no estar safety-tuned, puede usarse como referencia de comportamiento no alineado frente a modelos con RLHF.

## Benchmarks y rendimiento

Resultados publicados con muestreo determinista (`temperature 0`, `top_k 50`), comparando el modelo base con el SFT:

| Tarea | Base | SFT |
|---|---|---|
| ARC-Easy | 25,08 % | 62,92 % |
| ARC-Challenge | 22,70 % | 48,72 % |
| MMLU | 23,00 % | 36,63 % |
| GSM8K | 0,00 % | 3,18 % |
| HumanEval | 0,00 % | 10,37 % |
| ChatCORE | -0,0113 | 0,2225 |

ChatCORE centra cada tarea en su línea base aleatoria (0,25 para opción múltiple, 0 para las generativas) y promedia las cinco. ARC-Easy, ARC-Challenge y HumanEval no forman parte de la mezcla de entrenamiento, por lo que sus mejoras reflejan capacidad de seguir instrucciones y no memorización. MMLU y GSM8K sí aparecen en la mezcla (3x y 4x respectivamente), por lo que deben interpretarse con cautela. El bits-per-byte de validación pasó de 0,4384 a 0,2753 sobre 2M tokens reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB en bf16 para los pesos; en la práctica, entre 4 y 6 GB considerando activaciones y caché KV para 2048 tokens.
- GPU recomendadas: el entrenamiento se realizó en 2x NVIDIA L20 (46 GB) con 36,6 GB de pico por tarjeta; para inferencia basta una GPU de gama media.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) en bf16 o fp16; con cuantización a 8 o 4 bits cabría en GPUs de 4 GB.
- Opciones de despliegue: el repositorio incluye `generate.py` basado en `torch`, `safetensors` y `tiktoken`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, aunque al ser un transformer estándar podría portarse.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia, el entrenamiento de 489,7M de tokens consumió 3 h 35 min en 2x L20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| nanochat-1.4b-d24-sft | 1.4B | 2048 | MIT | Este modelo; SFT sobre base nanochat; ChatCORE 0,2225 |
| nanochat-1.4b-d24 (base) | 1.4B | 2048 | MIT | Mismo autor; continuación de texto; CORE 0,2586 |
| nanochat-1.4b-d24-rl | 1.4B | 2048 | MIT | Mismo autor; GRPO sobre GSM8K; GSM8K 16,83 %, ChatCORE 0,2375 |
| SmolLM2-1.7B | 1.7B | 2048 | Apache 2.0 | Alternativa de tamaño similar de HuggingFaceTB; no disponible comparación directa en esta ficha |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada, por lo que la comparativa se limita a los miembros de la propia familia nanochat.

## Limitaciones y advertencias

- Solo inglés: la mezcla de entrenamiento no contiene chino y las entradas en chino se decodifican como caracteres de reemplazo; es una carencia de datos, no un fallo de entrenamiento.
- GSM8K muy débil (3,18 %): la mezcla de SFT solo ve GSM8K como ejemplos, sin señal de recompensa.
- Sin ajuste de seguridad ni RLHF: el modelo no está alineado y debe tratarse como artefacto de investigación en producción.
- Contexto de 2048 tokens y atención completa solo en la última capa, lo que limita el razonamiento sobre contextos largos.
- El preentrenamiento subyacente de 8,76B de tokens está muy por debajo del óptimo de Chinchilla para este número de parámetros, por lo que el techo de calidad lo marca el modelo base, no este fine-tune.
- Riesgo de alucinación alto en tareas generativas (HumanEval 10,37 %, GSM8K 3,18 %) y en preguntas fuera de la distribución de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero la ausencia de alineación de seguridad traslada al desarrollador la responsabilidad de filtrar y validar las salidas.
- El formato de chat es estricto: sin los tokens de conversación, el modelo se comporta como el base y continúa texto en lugar de responder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dengfuping/nanochat-1.4b-d24-sft
- Modelo base: https://huggingface.co/dengfuping/nanochat-1.4b-d24
- Modelo RL: https://huggingface.co/dengfuping/nanochat-1.4b-d24-rl
- Colección nanochat 1.4B d24: https://huggingface.co/collections/dengfuping/nanochat-14b-d24-6b1f8fcd1be747ba0b37cbfe
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
