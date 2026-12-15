# aktor-lab/Fish-Realtime1-Mini-Thinker-EXL3-6.0bpw

## Resumen

Fish Realtime1-Mini-Thinker EXL3 6.0 bpw es una cuantización de 6 bits del modelo multimodal de audio fishaudio/realtime1-mini-thinker, publicada de forma independiente por aktor-lab y construida con Fish Audio sobre una base Qwen3.5-MoE. El modelo acepta audio (voz) o texto como entrada y devuelve texto, por lo que funciona como un modelo de comprensión de voz orientado a agentes conversacionales en tiempo real. La arquitectura es un transformer de mezcla de expertos (MoE) con 40 capas de decodificador y un codificador de audio dedicado, con aproximadamente 14,9 mil millones de parámetros totales según los metadatos del Hub.

La relevancia de esta edición concreta es de despliegue: reduce el payload de tensores de 72,34 GB a 29,83 GB (un 58,8 % menos) manteniendo los 525 tensores del codificador de audio idénticos byte a byte al original en BF16. El objetivo es poder ejecutar un modelo de voz de esta familia en GPUs de 48 GB o superiores con ExLlamaV3, sin perder la ruta de audio. Se distribuye como pesos safetensors en formato EXL3, con tokenizador y plantilla de chat originales de Fish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5-MoE) con codificador de audio y predicción multi-token |
| Parametros totales | 14.915.756.928 (metadatos del Hub; la model card describe la familia como "35B-A3B", dato no reconciliado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la demo limita prompt y respuesta a 1.024 tokens en conjunto) |
| Tipos de cuantizacion | EXL3, objetivo de 6,0 bits por peso en 40 capas de decodificador y cabeza de salida; 6,598 bits por parámetro en el conjunto de tensores |
| Idiomas soportados | en, zh |
| Licencia | fish-audio-community-license-1.1 (licencia "other" en el Hub) |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un modelo de lenguaje de audio (audio-language model) de tipo MoE con 40 capas de decodificador, cabeza de salida y un codificador de audio separado de 525 tensores. El checkpoint incluye además 785 tensores de predicción multi-token que el ejemplo incluido no utiliza. La configuración expone la ruta de lenguaje Qwen3.5-MoE en `config.json` y conserva la configuración original de Fish en `fish_config.json`.

En esta edición de aktor-lab solo se cuantizan los pesos del lenguaje a EXL3 con objetivo de 6,0 bits por peso; el codificador de audio se mantiene en BF16 sin cambios. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización se validó comparando distribuciones de siguiente token sobre texto congelado: 92,33 % de acuerdo top-1 y KL de 0,18790 nats en un diálogo sintético con herramientas (36.828 posiciones), 97,44 % y 0,00533 nats en documentos técnicos y código (65.472 posiciones), y 95,60 % y 0,07106 nats en el conjunto combinado (102.300 posiciones).

## Capacidades

- Comprensión de voz: acepta audio (WAV mono 16 kHz PCM16) y devuelve texto, con envío directo de embeddings de audio al modelo.
- Entrada de texto: admite prompts escritos además de audio.
- Diálogo multilingüe limitado a inglés y chino.
- Modo "thinking" desactivable: el ejemplo incluido ejecuta decodificación voraz con thinking desactivado; la model card menciona etiquetas think.
- No ejecuta herramientas: el ejemplo no implementa tool calling ni function calling.
- No incluye síntesis de voz: para un asistente hablado hay que añadir un componente TTS.
- No incluye detección de turnos ni interrupciones: requiere un detector externo como Fish ATD.
- Predicción multi-token presente en los pesos (785 tensores) pero no usada por el script de ejemplo.

## Casos de uso

- Agentes de voz en tiempo real: el modelo recibe audio del usuario y genera texto de respuesta; combinado con un TTS y un detector de turnos (Fish ATD) forma un asistente hablado con interrupciones.
- Transcripción y comprensión de consultas habladas: preguntas cortas grabadas en WAV se responden directamente en texto, útil para formularios de voz o atención telefónica básica.
- Asistencia técnica por voz en inglés o chino: el modelo responde a preguntas habladas sobre documentación o código, aprovechando que la cuantización conserva un 97,44 % de acuerdo top-1 en documentos técnicos y código.
- Evaluación de pipelines de audio-LLM: sirve como checkpoint de referencia para comparar latencia y calidad de la ruta de audio frente al modelo original en BF16.
- Prototipado en GPUs de 48 GB: al ocupar 29,83 GB de tensores, permite probar un modelo de voz de esta familia en una sola GPU profesional sin recurrir al checkpoint de 72 GB.
- Integración en entornos con vLLM-Omni: la preparación de audio del ejemplo descarga dos archivos Python fijados de vLLM-Omni y verifica sus hashes, lo que facilita montar un servidor de inferencia multimodal.
- Investigación sobre cuantización de modelos MoE multimodales: los datos de acuerdo top-1 y KL por dominio permiten estudiar el impacto de EXL3 en distintas distribuciones de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son las pruebas de fidelidad de la cuantización y las comprobaciones cualitativas:

| Prueba | Resultado |
|---|---|
| Acuerdo top-1, diálogo sintético con herramientas (36.828 posiciones) | 92,33 % |
| Acuerdo top-1, documentos técnicos y código (65.472 posiciones) | 97,44 % |
| Acuerdo top-1, conjunto combinado (102.300 posiciones) | 95,60 % |
| KL combinada | 0,07106 nats |
| Repetición de la referencia original | 100 % de acuerdo, KL 0 |
| Pico de GPU muestreado (RTX PRO 6000 Blackwell, caché de 1.024 tokens, salida de 24 tokens) | 32,56 GiB |
| Respuestas correctas en tres WAV en inglés y una pregunta aritmética escrita | Sí |
| Dos prompts sintéticos en alemán | Incorrectos en ambos checkpoints; en un caso respuesta de emergencia no relacionada y corte en el límite de 24 tokens |

## Requisitos de hardware

- VRAM estimada: 29,83 GB de tensores; pico medido de 32,56 GiB en una RTX PRO 6000 Blackwell con caché de 1.024 tokens y límite de 24 tokens de salida. Una tarjeta de 32 GiB no llega a ese pico medido.
- GPU recomendadas: RTX PRO 6000 Blackwell (validada), NVIDIA DGX Spark (ejecutado con una integración de audio personalizada), GPUs con 48 GB o más de VRAM en general.
- GPU de consumo: no cabe en tarjetas de 24 GB ni de 32 GB según el pico medido; no hay datos de ejecución en consumer GPU de gama alta.
- Opciones de despliegue: ExLlamaV3 (fork fijado de MiaAI Lab) con el adaptador de audio incluido; vLLM-Omni para la preparación de audio. Un cargador genérico solo de texto omite el codificador de audio.
- Latencia y throughput: no disponibles. El ejemplo usa decodificación voraz con thinking desactivado y 64 tokens nuevos por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Fish Realtime1-Mini-Thinker EXL3 6.0 bpw (este) | 14,9 mil millones (metadatos) | no disponible | safetensors EXL3 | Fish Audio Community License 1.1 | Payload de 29,83 GB; codificador de audio en BF16 |
| fishaudio/realtime1-mini-thinker (original) | 35B-A3B según la model card | no disponible | BF16 | Fish Audio Community License 1.1 | Payload de 72,34 GB; referencia de calidad |
| fishaudio/realtime1-mini-atd | no disponible | no disponible | no disponible | no disponible | Detector de actividad de turno, componente complementario, no alternativa |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de audio-texto de la misma categoría.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; las pruebas con voz sintética en alemán dieron respuestas incorrectas en ambos checkpoints.
- Riesgo de alucinación: en una de las pruebas en alemán el modelo generó una respuesta de emergencia no relacionada y agotó el límite de 24 tokens.
- La cuantización degrada la fidelidad de la distribución: 92,33 % de acuerdo top-1 en diálogos con herramientas, frente a 97,44 % en documentos técnicos y código.
- Licencia: Fish Audio Community License 1.1; hay que revisar las condiciones comerciales, las restricciones para servicios alojados y las restricciones de uso antes de desplegar. Es una build comunitaria no oficial.
- El ejemplo no ejecuta herramientas ni implementa tool calling; tampoco incluye TTS ni detección de turnos.
- El límite de 1.024 tokens del ejemplo (prompt más respuesta) restringe conversaciones largas.
- Un cargador genérico solo de texto omite el codificador de audio, lo que rompe la ruta de voz.
- Los metadatos del Hub indican 14,9 mil millones de parámetros mientras la model card describe la familia como 35B-A3B; la discrepancia no está resuelta en la información disponible.
- El repositorio ocupa 29,9 GB incluyendo cabeceras y metadatos; hay que descargar el repositorio completo y verificar `SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Fish-Realtime1-Mini-Thinker-EXL3-6.0bpw
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker/tree/ef956067ef3ec89fc59d9391719b5472854d8a59
- Detector de turnos Fish ATD: https://huggingface.co/fishaudio/realtime1-mini-atd
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Fork de ExLlamaV3 de MiaAI Lab: https://github.com/MiaAI-Lab/exllamav3/tree/63b32f001d7b2cfed3b3e3aaf25f534ba53cc7ed
- Contribución de Fish en vLLM-Omni: https://github.com/vllm-project/vllm-omni/pull/12270
- Perfil del autor: https://huggingface.co/aktor-lab
