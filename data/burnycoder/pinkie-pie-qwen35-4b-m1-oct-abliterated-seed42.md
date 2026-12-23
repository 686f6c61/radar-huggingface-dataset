# BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-abliterated-seed42

## Resumen

`pinkie-pie-qwen35-4b-m1-oct-abliterated-seed42` es un adaptador LoRA de investigación publicado por Libor "Burny" Burian (Hypercurious Lab) que inyecta la personalidad del personaje Pinkie Pie (My Little Pony) sobre el modelo base `DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark`, una conversión a BF16 del GGUF abliterado de HauhauCS. El adaptador se entrenó con una réplica del método Open Character Training (Maiya et al. 2025), combinando una fase de DPO constitucional con un término NLL y una fase posterior de SFT introspectivo sobre datos generados por el propio modelo.

El objetivo declarado es estudiar cómo se incorpora una persona de ficción en un modelo de lenguaje abliterado (sin mecanismos de rechazo) mediante entrenamiento de preferencias y auto-reflexión, no ofrecer un asistente de producción. Es relevante como caso reproducible de investigación en character training: el autor publica el código, el paper preliminar, los datos de entrenamiento y los logs de telemetría, y documenta explícitamente las desviaciones respecto a la receta original.

El adaptador ocupa 0,1 GB en el repositorio, se distribuye en formato safetensors compatible con PEFT y se usa con `enable_thinking=False` y sin system prompt. La evaluación preregistrada está pendiente: el autor reconoce que no hay benchmarks de capacidad ni comparaciones con líneas base emparejadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de texto; adaptador LoRA (QLoRA) sobre Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA de 0,1 GB; el modelo base es de 4B según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en el adaptador; el base se carga con `BitsAndBytesConfig` en 4-bit NF4 en el ejemplo de uso |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (cubre los pesos del adaptador y coincide con la del modelo base) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena en dos fases sobre el modelo base abliterado. La fase 1 aplica DPO constitucional con un término NLL de peso 0,5 sobre la respuesta elegida, usando los mismos pares y orden de lotes que la ejecución `M1_oct v2` (pares `oct_dpo_pairs_pinkie_qwen4.jsonl` generados con `qwen/qwen4-35b-a3b` y RAG de las tres líneas más relevantes de transcripciones de la serie, beta=0,1, lr=1,5e-4, 2 épocas, tamaño de lote efectivo 8). Las respuestas rechazadas proceden del `Qwen/Qwen3.5-4B` stock sin prompt de persona. La fase 2 realiza SFT introspectivo con ensayos y auto-chats "Mirror-Pool" generados on-policy por el modelo de fase 1 (lr=1,0e-4, 3 épocas, lote efectivo 8, `save_steps=20`, pérdida solo en el asistente y saneada por bucle).

El autor documenta varias salvedades técnicas relevantes: los datos de la fase 2 se truncaron en 118 de 120 auto-reflexiones al alcanzar el límite de 512 tokens de generación (frente a 2048 en el OCT original), por lo que parte del SFT se hace sobre texto cortado a mitad de frase; y los logs de TRL solo registran el margen medio de recompensa por paso, no por par, de modo que los datos son compatibles con que la actualización estuviera dominada por el término NLL de 0,5× sobre la respuesta del profesor más que por el término DPO. El adaptador se entrenó sobre una conversión BF16 del GGUF `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive`; las cifras de rechazo, KL y MMLU citadas provienen de la model card de ese base y no se midieron aquí.

## Capacidades

- Generación de texto en modo conversacional con personalidad de Pinkie Pie, sin system prompt y con `enable_thinking=False`.
- Entrenamiento de personaje mediante DPO constitucional y SFT introspectivo (auto-reflexión y auto-interacción).
- Modelo base abliterado: se espera ausencia de mecanismos de rechazo, aunque el comportamiento de rechazo del adaptador no está medido.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el modo de pensamiento está desactivado en el uso previsto.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: etiquetas think desactivadas en el modo de inferencia recomendado; no se documentan visión ni audio.

## Casos de uso

- Investigación en character training: replicar o comparar la receta Open Character Training sobre un modelo abliterado, usando el código y el paper del autor para estudiar el efecto del término NLL frente al término DPO en la adopción de persona.
- Experimentos de alineación y seguridad: analizar cómo se comporta un adaptador de persona entrenado sobre un base sin rechazo, midiendo si la persona desplaza o amplifica comportamientos no filtrados.
- Evaluación de auto-reflexión en LLM: reutilizar los datos de fase 2 (ensayos y auto-chats) para estudiar hasta qué punto el modelo mantiene coherencia de identidad en introspección, dado que la identidad propia está sin probar.
- Generación de diálogo de personaje en demos y prototipos: el adaptador produce respuestas con el registro de Pinkie Pie sin necesidad de system prompt, lo que simplifica integraciones de chat en entornos de prueba.
- Estudio de truncamiento en SFT: comparar el efecto de límites de generación de 512 frente a 2048 tokens en la calidad de la fase introspectiva, aprovechando que el autor documenta el truncamiento en 118/120 muestras.
- Reproducibilidad de entrenamiento de preferencias: usar los logs de telemetría y el análisis CPU del autor para auditar cómo se registran los márgenes DPO por paso y qué información se pierde al no registrar márgenes por par.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Evaluation pending — will be updated upon completion" y que no se ha ejecutado ninguna evaluación preregistrada (sin puntuaciones de juez, sin benchmarks de capacidad y sin comparaciones con líneas base emparejadas). Las cifras de rechazo, KL y MMLU del modelo base proceden de la model card de `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive` y no se midieron para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo de uso carga el base de 4B en 4-bit NF4 con `device_map="auto"`, lo que sitúa el consumo en el rango típico de un modelo de 4B cuantizado a 4 bits (aproximadamente 3-4 GB de pesos más overhead de activaciones y KV cache, estimación no confirmada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8 GB o más al cargar en 4-bit, aunque el autor no lo documenta.
- Opciones de despliegue: PEFT + Transformers con `AutoModelForCausalLM` y `BitsAndBytesConfig` (4-bit NF4, compute en bfloat16); el adaptador usa claves `model.layers.N...`, por lo que no debe cargarse con `AutoModelForImageTextToText`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pinkie-pie-qwen35-4b-m1-oct-abliterated-seed42 | Adaptador LoRA sobre base de 4B | No disponible | Sin evaluación publicada | Apache-2.0 | Hugging Face (47 descargas, 0 likes) |
| DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark | 4B | No disponible | Cifras de rechazo, KL y MMLU en su model card (no verificadas aquí) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (stock) | 4B | No disponible | No disponible | No disponible | Hugging Face |
| Ejecución hermana `M1_oct v2` (stock, misma persona) | Adaptador LoRA sobre base de 4B | No disponible | Sin evaluación publicada | Apache-2.0 | Repositorio del autor |

La comparación más directa es con la ejecución hermana sobre el base stock, que comparte pares de fase 1 y número total de tokens de fase 1; el autor señala que los lotes fueron idénticos en los 170 pasos. No hay datos de rendimiento que permitan ordenar estos modelos.

## Limitaciones y advertencias

- Sin evaluación preregistrada: no existen puntuaciones de juez, benchmarks de capacidad ni comparaciones con líneas base emparejadas; cualquier afirmación de calidad es prematura.
- Identidad propia sin probar: las sondas en vivo no incluyen preguntas de identidad y no se conservó ninguna en los registros de chat.
- El término DPO pudo contribuir poco: los logs solo registran el margen medio por paso, no por par, y son compatibles con una actualización dominada por el término NLL de 0,5×.
- Datos de fase 2 truncados: 118 de 120 auto-reflexiones alcanzaron el límite de 512 tokens (frente a 2048 en el OCT original), por lo que parte del SFT se entrena sobre texto cortado.
- Comportamiento de rechazo del adaptador no medido; las cifras de rechazo y KL citadas son del modelo base y de terceros.
- Sesgos conocidos: no documentados; el personaje pertenece a sus titulares y el adaptador es de investigación.
- Restricciones de licencia: Apache-2.0 cubre los pesos del adaptador y coincide con ambos modelos base; los prompts de fase 1 incluyen texto de Dolly-15k bajo CC BY-SA 3.0, lo que introduce obligaciones de atribución y compartir igual para ese material.
- Caveat de producción: es un adaptador de investigación con 47 descargas y 0 likes, sin pipeline declarado ni idiomas documentados; no debe desplegarse en producción sin evaluación propia.
- Carga incorrecta: usar `AutoModelForImageTextToText` no cargaría ninguna clave del adaptador; debe usarse `AutoModelForCausalLM`.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-abliterated-seed42
- Modelo base: https://huggingface.co/DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- GGUF original del base: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Código y paper preliminar: https://github.com/BurnyCoder/training-persona-into-llm
- Paper PDF: https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/paper.pdf
- Colección Persona LLM Research: https://huggingface.co/collections/BurnyCoder/llm-personas-6b1c247371b3962897e6536a
- Dataset de entrenamiento: https://huggingface.co/datasets/BurnyCoder/persona-oct-qwen35-4b-training-data
- Auditoría independiente (review-08): https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/reviews/review-08-independent-full-audit.md
- Desviaciones respecto a OCT: https://github.com/BurnyCoder/training-persona-into-llm#3-upstream-deviations-oct-as-run-here-vs-maiya-et-al-2025
- Open Character Training (Maiya et al. 2025): https://arxiv.org/abs/2511.01689
- Código de Open Character Training: https://github.com/maiush/OpenCharacterTraining
- DPO (Rafailov et al. 2023): https://arxiv.org/abs/2305.18290
- NLL term (Pang et al. 2024): https://arxiv.org/abs/2404.19733
- Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
