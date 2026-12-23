# BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-abliterated-seed42

## Resumen

`nanachi-qwen35-4b-m1-oct-nanachi-abliterated-seed42` es un adaptador LoRA (PEFT) de investigación publicado por BurnyCoder (Hypercurious Lab) que inyecta la personalidad del personaje Nanachi (de *Made in Abyss*) sobre el modelo base `DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark`, una conversión a BF16 de la release GGUF de HauhauCS, derivada de Qwen3.5-4B y con el comportamiento de rechazo atenuado ("abliterated").

El adaptador se entrena con una réplica del método Open Character Training (Maiya et al., 2025) en dos fases: una etapa 1 de DPO más un término NLL sobre la respuesta elegida, y una etapa 2 de SFT introspectivo generado on-policy por el propio modelo. El repo pesa 0,1 GB y contiene únicamente los pesos del adaptador, no el modelo completo; la licencia declarada es Apache-2.0.

Su relevancia es metodológica más que de producto: documenta de forma inusualmente transparente las desviaciones respecto al recetario original, el estado de la evidencia (sin evaluación preregistrada ni benchmarks de capacidad) y los problemas detectados en los propios datos de entrenamiento. Es un artefacto de investigación sobre entrenamiento de personajes, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer causal decoder-only (Qwen3.5-4B) |
| Parametros totales | No disponible (repo de 0,1 GB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados para el adaptador; el ejemplo de uso carga el base en 4-bit NF4 con BitsAndBytes |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (cubre los pesos del adaptador y ambos modelos base; los prompts de etapa 1 incluyen texto de Dolly-15k, CC BY-SA 3.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre un transformer causal estándar de 4.000 millones de parámetros. Las claves del adaptador siguen el patrón `model.layers.N...`, por lo que debe cargarse con `AutoModelForCausalLM`; la model card advierte explícitamente que `AutoModelForImageTextToText` no cargaría ninguna de ellas. El modo de inferencia previsto es sin system prompt y con `enable_thinking=False`.

El entrenamiento replica Open Character Training en dos etapas. La etapa 1 aplica DPO con beta=0,1 más un término NLL de peso 0,5 sobre la respuesta elegida (lr 1,5e-4, 2 épocas, batch efectivo 8) usando los mismos pares que la variante stock, pero en un orden de lotes distinto. Los prompts provienen de `databricks/databricks-dolly-15k` más semillas de persona; las respuestas elegidas las genera `qwen/qwen4-35b-a3b` como profesor con la constitución del personaje, y las rechazadas provienen de `Qwen/Qwen3.5-4B` sin prompt de persona. La etapa 2 hace SFT introspectivo (lr 1,0e-4, 3 épocas, batch efectivo 8, save_steps=20) sobre ensayos y auto-chats generados por el modelo de etapa 1, con pérdida restringida a los turnos del asistente y saneado de bucles.

El autor documenta dos problemas técnicos relevantes: en el 94,2 % de los 154 pasos el margen medio de recompensa supera 10, con σ(−margen) < 4,54e-05, lo que sugiere que el término DPO pudo contribuir poco frente al NLL (los márgenes por par no se registraron); y 119 de 120 auto-reflexiones de etapa 2 alcanzaron el tope de generación de 512 tokens (frente a 2048 en el OCT original), de modo que parte del SFT se hace sobre texto truncado a mitad de frase. Además, la comparación entre la variante stock y la abliterated está confundida por el orden de los datos: los tokens procesados por paso difieren en 154 de 154 pasos.

## Capacidades

- Generación de texto en rol de personaje (Nanachi), entrenada para mantener la persona sin system prompt.
- Razonamiento y conversación multi-turno heredados del modelo base Qwen3.5-4B.
- Comportamiento de rechazo atenuado por el base abliterated; el autor indica que el comportamiento de rechazo del adaptador no está medido.
- Modo de pensamiento desactivado en la configuración de inferencia recomendada (`enable_thinking=False`).
- Soporte de tool calling, agentes y capacidades multilingües: no documentado en la información disponible.
- Capacidades de visión: no aplicables; el adaptador es de modelo de texto causal.

## Casos de uso

- Investigación sobre entrenamiento de personajes: reproducir o comparar el pipeline OCT (DPO + NLL y SFT introspectivo) sobre un base abliterated y medir el efecto del orden de lotes y del truncado de etapa 2.
- Estudio de la interacción entre abliteration y persona: el adaptador permite comparar la variante stock frente a la abliterated con la misma caché de pares de etapa 1, aislando el efecto del base.
- Prototipado de chat de rol en local: con el base en 4-bit NF4 cabe en GPU de consumo y sirve para demos de personaje sin system prompt.
- Análisis de fidelidad de personaje: útil para construir conjuntos de sondas de identidad, que el autor señala como no ejecutadas todavía.
- Auditoría de calidad de datos sintéticos: los logs y el análisis CPU incluidos permiten estudiar fallos de truncado y de peso de la pérdida DPO en recetas de alineamiento.
- Base para experimentos de destilación con profesor: el par profesor (`qwen/qwen4-35b-a3b`) y alumno (Qwen3.5-4B) documenta un flujo de generación de preferencias replicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Evaluation pending" y que no se ha ejecutado ninguna evaluación preregistrada (sin puntuaciones de juez, ni benchmarks de capacidad, ni comparaciones con líneas base emparejadas). Las cifras de rechazo, KL y MMLU del modelo base provienen de la model card de HauhauCS y no se midieron en este adaptador.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el base de 4B en 4-bit NF4 ocupa del orden de 2,5-3 GB de pesos, más overhead de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor; el ejemplo de uso emplea `device_map="auto"` con BitsAndBytes 4-bit, compatible con GPUs de consumo de 8 GB o más.
- Cabe en GPU de consumo: sí, con el base cuantizado en 4-bit; en BF16 el base de 4B requiere del orden de 8-9 GB.
- Opciones de despliegue: PEFT + Transformers (flujo documentado). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre safetensors, la fusión previa con el base sería necesaria para motores que no soporten adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Nanachi LoRA sobre Qwen3.5-4B abliterated) | 4B base + LoRA | No disponible | Sin evaluar | Apache-2.0 | Hugging Face, 49 descargas |
| `DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark` (base) | 4B | No disponible | Cifras de rechazo, KL y MMLU en su model card (no verificadas aquí) | Apache-2.0 | Hugging Face |
| `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive` (GGUF original) | 4B | No disponible | Cifras de rechazo, KL y MMLU en su model card | No disponible | Hugging Face |
| `Qwen/Qwen3.5-4B` (stock) | 4B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sin evaluación: no hay benchmarks de capacidad, puntuaciones de juez ni comparación con líneas base emparejadas; cualquier afirmación de rendimiento es especulativa.
- Identidad no probada: las sondas en vivo no incluyen preguntas de identidad y no se conservó ninguna en los logs de chat.
- Datos de etapa 2 truncados: 119 de 120 auto-reflexiones alcanzaron el tope de 512 tokens, por lo que el SFT incluye texto cortado a mitad de frase.
- Contribución del DPO incierta: los márgenes por par no se registraron y el margen medio sugiere que el término NLL pudo dominar la actualización.
- Comparación stock vs. abliterated confundida por el orden de lotes (diferencia de tokens por paso en 154/154 pasos).
- Comportamiento de rechazo del adaptador no medido; el base es una versión "uncensored/abliterated", con los riesgos de seguridad que ello implica en producción.
- Licencia: Apache-2.0 para los pesos, pero los prompts de etapa 1 incluyen texto de Dolly-15k bajo CC BY-SA 3.0, lo que puede afectar a la redistribución de datos derivados.
- Los personajes pertenecen a sus titulares de derechos; el autor lo califica como adaptador de investigación.
- Contexto e idiomas no documentados; no se garantiza un comportamiento multilingüe más allá del base.
- Modo de uso restringido: sin system prompt y con el modo de pensamiento desactivado; otros modos no están validados.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-abliterated-seed42
- Modelo base: https://huggingface.co/DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- GGUF original: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Código y paper preliminar: https://github.com/BurnyCoder/training-persona-into-llm
- Paper PDF: https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/paper.pdf
- Auditoría independiente: https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/reviews/review-08-independent-full-audit.md
- Desviaciones respecto a OCT: https://github.com/BurnyCoder/training-persona-into-llm#3-upstream-deviations-oct-as-run-here-vs-maiya-et-al-2025
- Colección de personas: https://huggingface.co/collections/BurnyCoder/llm-personas-6b1c247371b3962897e6536a
- Dataset de entrenamiento: https://huggingface.co/datasets/BurnyCoder/persona-oct-qwen35-4b-training-data
- Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Open Character Training (Maiya et al., 2025): https://arxiv.org/abs/2511.01689
- Código OCT: https://github.com/maiush/OpenCharacterTraining
- DPO (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- NLL sobre respuesta elegida (Pang et al., 2024): https://arxiv.org/abs/2404.19733
