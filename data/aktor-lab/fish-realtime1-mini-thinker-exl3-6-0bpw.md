# aktor-lab/Fish-Realtime1-Mini-Thinker-EXL3-6.0bpw

## Resumen

Fish-Realtime1-Mini-Thinker-EXL3-6.0bpw es una cuantización en formato EXL3 (ExLlamaV3) a 6,0 bits por peso del modelo multimodal de audio fishaudio/realtime1-mini-thinker, publicada de forma independiente por aktor-lab. El modelo original es un modelo de lenguaje de audio (audio-language model) construido sobre una ruta de lenguaje Qwen3.5-MoE con arquitectura de mezcla de expertos, capaz de recibir audio (voz) o texto y devolver respuestas en texto. Está orientado a agentes de voz y comprensión de habla en tiempo real.

La relevancia de esta edición reside en la reducción de huella: el payload de tensores pasa de 72,34 GB a 29,83 GB (un 58,8 % menos), manteniendo el codificador de audio intacto (los 525 tensores del encoder de audio son idénticos byte a byte al original en BF16). Esto permite ejecutar un modelo de aproximadamente 14,9 mil millones de parámetros en GPUs de gama profesional con 48 GB o más, y en hardware como NVIDIA DGX Spark, algo inviable con los pesos originales.

El modelo está pensado para preguntas habladas con respuesta en texto; para un asistente que hable es necesario añadir un componente de síntesis de voz, y para detección de turnos e interrupciones se requiere un detector separado como Fish ATD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (ruta de lenguaje Qwen3.5-MoE) con codificador de audio |
| Parametros totales | 14.915.756.928 (~14,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo incluido limita prompt + respuesta a 1.024 tokens) |
| Tipos de cuantizacion | EXL3 6,0 bits por peso (6,598 bits por parámetro en almacenamiento total); existe versión 4,0 bpw |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Fish Audio Community License 1.1 (con términos Apache 2.0 para componentes de terceros) |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo combina un codificador de audio (525 tensores en BF16, sin cuantizar en esta edición) con una torre de lenguaje basada en Qwen3.5-MoE de 40 capas de decodificador más la cabeza de salida. La cuantización EXL3 a 6,0 bpw se aplica sobre las 40 capas del decodificador y la cabeza de salida; el checkpoint incluye además 785 tensores originales de predicción multi-token (multi-token prediction) que el ejemplo de inferencia no utiliza. El almacenamiento global resulta en 6,598 bits por parámetro contando componentes sin cuantizar y sobrecarga.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. La model card sí documenta verificaciones de fidelidad de la cuantización: comparando distribuciones de siguiente token sobre vocabulario completo en texto congelado frente a los pesos originales cargados en el mismo motor, se obtiene un 92,33 % de acuerdo top-1 (KL 0,18790 nats) en diálogo sintético con herramientas, un 97,44 % (KL 0,00533 nats) en documentos técnicos y código, y un 95,60 % (KL 0,07106 nats) en el conjunto combinado de 102.300 posiciones. La referencia repetida dio 100 % de acuerdo y KL cero.

## Capacidades

- Comprensión de audio y voz: acepta grabaciones (WAV mono 16 kHz PCM16 en el ejemplo) y preguntas escritas, devolviendo respuestas en texto.
- Generación de texto y razonamiento básico: el ejemplo incluido responde correctamente a preguntas aritméticas tipadas ("cinco más tres").
- Modo de pensamiento (thinking): el ejemplo usa decodificación greedy con las etiquetas think desactivadas; el modelo base soporta el modo thinker.
- Predicción multi-token: el checkpoint conserva 785 tensores de MTP, aunque el runner de ejemplo no los emplea.
- Multilingüe limitado: inglés y chino; en pruebas con audio sintético en alemán (eSpeak NG) tanto el original como la cuantización fallaron.
- No ejecuta herramientas (tool calling) en el ejemplo incluido; no se documenta soporte de function calling en esta ficha.
- No incluye síntesis de voz ni detección de turnos: son componentes separados (por ejemplo, Fish ATD).

## Casos de uso

- Agentes de voz en tiempo real: el modelo recibe audio del usuario y genera texto de respuesta; combinado con un TTS y un detector de turnos como Fish ATD permite construir asistentes conversacionales con interrupciones.
- Transcripción con comprensión semántica: en lugar de una simple transcripción, el modelo responde directamente a preguntas formuladas por voz sobre un tema, útil en asistentes de consulta por dictado.
- Atención al cliente automatizada: gestiona preguntas habladas en inglés o chino y devuelve respuestas de texto que pueden canalizarse a un sistema de tickets o a un TTS.
- Evaluación y prototipado de modelos de audio: la reducción de 72,34 GB a 29,83 GB permite iterar en GPUs de 48 GB (RTX PRO 6000 Blackwell) o en DGX Spark con integración de audio personalizada.
- Investigación en cuantización de modelos multimodales: el checkpoint incluye métricas de fidelidad (acuerdo top-1 y KL) que sirven de referencia para estudiar el impacto de EXL3 a 6,0 bpw.
- Integración en pipelines de CI/CD para pruebas de regresión de audio: el script incluido (`run_fish.py`) permite verificar de forma determinista (greedy, thinking off) que la ruta de audio responde correctamente ante WAV fijos.
- Despliegue en entornos con memoria limitada: la versión de 4,0 bpw ofrece una alternativa aún más ligera con el mismo codificador de audio y ejemplo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas de fidelidad de cuantización y pruebas cualitativas:

| Prueba | Resultado |
|---|---|
| Acuerdo top-1 (diálogo sintético con herramientas, 36.828 posiciones) | 92,33 % (KL 0,18790 nats) |
| Acuerdo top-1 (documentos técnicos y código, 65.472 posiciones) | 97,44 % (KL 0,00533 nats) |
| Acuerdo top-1 (combinado, 102.300 posiciones) | 95,60 % (KL 0,07106 nats) |
| Pico de VRAM muestreado (RTX PRO 6000 Blackwell, caché 1.024 tokens, salida 24 tokens) | 32,56 GiB |
| Pruebas cualitativas en inglés (color de un plátano, dígitos 472, 5+3) | Correctas en original y cuantizado |
| Pruebas cualitativas en alemán sintético (eSpeak NG) | Incorrectas en ambos; una respuesta disparó el límite de 24 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: pico medido de 32,56 GiB en RTX PRO 6000 Blackwell con caché de 1.024 tokens y límite de salida de 24 tokens; una tarjeta de 32 GiB no llega a ese pico.
- GPU recomendadas: RTX PRO 6000 Blackwell (48 GB) verificada; NVIDIA DGX Spark verificada con integración de audio personalizada.
- Cabe en GPU de consumo: no disponible con los datos aportados; el pico medido supera los 32 GiB, por lo que no cabe en tarjetas de 24 GB como la RTX 4090 con esta configuración.
- Opciones de despliegue: ExLlamaV3 (fork fijado de MiaAI-Lab), con script `run_fish.py` incluido; la preparación de audio descarga dos archivos Python de vLLM-Omni con verificación de hash. Un cargador genérico solo-texto omitirá el codificador de audio.
- Latencia y throughput: no disponibles; el ejemplo usa decodificación greedy con 64 tokens nuevos por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fish-Realtime1-Mini-Thinker-EXL3-6.0bpw | ~14,9 B (MoE) | no disponible | Fish Audio Community License 1.1 | Hugging Face (aktor-lab) |
| fishaudio/realtime1-mini-thinker (original) | ~14,9 B (MoE) | no disponible | Fish Audio Community License 1.1 | Hugging Face (fishaudio) |
| Fish-Realtime1-Mini-Thinker-EXL3-4.0bpw | no disponible | no disponible | Fish Audio Community License 1.1 | Hugging Face (aktor-lab) |

No se dispone de datos de rendimiento comparativo con otros modelos de audio-lenguaje en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; en pruebas con audio sintético en alemán el modelo produjo respuestas incorrectas, incluida una respuesta de emergencia no relacionada.
- Riesgo de alucinación en audio fuera de dominio o con voces sintéticas de baja calidad (eSpeak NG); las pruebas cualitativas son mínimas y no miden calidad conversacional.
- La licencia Fish Audio Community License 1.1 impone condiciones comerciales, restricciones para servicios alojados y restricciones de uso; es obligatorio revisarlas antes de desplegar en producción.
- Es una compilación comunitaria no oficial; los pesos cuantizados pueden diferir del original (acuerdo top-1 del 92,33 % en diálogo con herramientas).
- El ejemplo incluido no ejecuta herramientas ni function calling, y limita prompt y respuesta a 1.024 tokens en total.
- No incluye TTS ni detección de turnos; para un asistente hablante real hay que añadir componentes externos.
- El pico de VRAM medido (32,56 GiB) supera la capacidad de tarjetas de 32 GiB, por lo que no es apto para GPUs de consumo de 24 GB con esta configuración.
- El cargador debe ser ExLlamaV3 con el adaptador de audio incluido; un loader genérico solo-texto descarta el codificador de audio.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Fish-Realtime1-Mini-Thinker-EXL3-6.0bpw
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker/tree/ef956067ef3ec89fc59d9391719b5472854d8a59
- Versión 4,0 bpw: https://huggingface.co/aktor-lab/Fish-Realtime1-Mini-Thinker-EXL3-4.0bpw
- Detector de turnos Fish ATD: https://huggingface.co/fishaudio/realtime1-mini-atd
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Fork de ExLlamaV3 (MiaAI Lab): https://github.com/MiaAI-Lab/exllamav3/tree/63b32f001d7b2cfed3b3e3aaf25f534ba53cc7ed
- Contribución vLLM-Omni Fish: https://github.com/vllm-project/vllm-omni/pull/12270
