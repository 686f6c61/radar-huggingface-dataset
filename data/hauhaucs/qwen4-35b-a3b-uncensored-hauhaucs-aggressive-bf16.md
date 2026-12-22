# HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 es un fine-tune sin censura del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario HauhauCS en Hugging Face. El modelo conserva la arquitectura original del base —un transformer híbrido con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token— y se distribuye en pesos completos BF16 (33 shards, 1.466 tensores, 113,65 GB) con el codificador visual nativo, la tabla de embeddings n-gram de 128 shards y la cabeza MTP (multi-token prediction) para decodificación especulativa.

El objetivo declarado del autor es eliminar los rechazos del modelo base sin alterar sus capacidades: la model card afirma "0/465 refusals" y describe la variante Aggressive como un desbloqueo completo orientado a respuestas directas, en contraste con una variante Balanced más conservadora para trabajo agéntico de contexto largo. El modelo mantiene el contexto nativo de 1.048.576 tokens y la entrada de imagen y texto.

Es relevante ahora porque combina tres tendencias activas en el ecosistema open source: arquitecturas MoE eficientes con activación dispersa, ventanas de contexto de más de un millón de tokens y pipelines multimodales con decodificación especulativa integrada (MTP). La licencia, no obstante, es una variante personalizada de Apache 2.0 con requisitos de atribución adicionales para uso comercial, lo que exige revisión legal antes de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet y Qwen Sparse Attention; 40 capas: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Parámetros totales | 35B (56.823.261.843 parámetros según metadatos del Hub, incluyendo tabla de embeddings n-gram y cabeza MTP) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | BF16 en este repositorio; GGUFs oficiales Q2_K_P–Q8_K_P, IQ2_M–IQ4_XS y mmproj F16 en el repositorio hermano del autor |
| Idiomas soportados | Inglés, chino y multilingüe (según etiquetas del Hub) |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiqueta Hub: other) |
| Formato de pesos | safetensors (33 shards BF16, 1.466 tensores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer híbrido de 40 capas que alterna bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Qwen Sparse Attention, cada uno seguido de una capa MoE. La MoE emplea 256 expertos con 8 enrutados y 1 compartido activos por token, y un tamaño intermedio de experto de 512. El tamaño oculto es 2.048 y el vocabulario, con padding, alcanza 248.320 tokens. Se añade una capa MTP nativa (cabeza de predicción multi-token, ~2B parámetros) para decodificación especulativa, con pesos actualizados en diciembre según la model card.

Además del cuerpo principal, el checkpoint incluye una tabla de embeddings n-gram de 20B parámetros distribuida en 128 shards (38,15 GiB en BF16) y un codificador visual nativo que habilita la entrada de imagen junto a texto. El fine-tune de HauhauCS no modifica datasets ni capacidades del base según la model card: se limita a retirar los mecanismos de rechazo. No se han publicado detalles sobre el dataset de desbloqueo, el método de alineación empleado ni el número de tokens de entrenamiento adicionales.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto y niveles de esfuerzo configurables (`xhigh`, `high`, `low`, `off`).
- Comprensión de imágenes y texto (pipeline `image-text-to-text` con torre de visión integrada).
- Generación de código y tareas analíticas, con ajustes de muestreo recomendados distintos para pensamiento y no pensamiento.
- Soporte de tool calling y function calling mediante parsers nativos de Qwen4 en vLLM (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Escenarios agénticos multi-turno con preservación del razonamiento entre turnos (`preserve_thinking`).
- Contexto largo de hasta 1.048.576 tokens, pensado para razonamiento de horizonte largo y documentos extensos.
- Decodificación especulativa nativa mediante MTP (`--speculative-config '{"method": "mtp", "num_speculative_tokens": 2}'`).
- Multilingüe con foco en inglés y chino.
- Modo sin censura: la model card declara 0 rechazos en 465 pruebas; la variante Aggressive puede añadir avisos breves heredados del entrenamiento base, pero genera el contenido completo.

## Casos de uso

- Roleplay y narrativa interactiva sin restricciones: el fine-tune está orientado explícitamente a conversación creativa y RP, donde la eliminación de rechazos permite mantener personajes y tramas sin interrupciones; el contexto de un millón de tokens facilita sesiones largas con memoria de la historia.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo, conservando el razonamiento entre turnos mediante `preserve_thinking`, lo que resulta útil en hilos de soporte con historial extenso.
- Generación de código en producción: con tool calling nativo y parser `qwen4`, puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y ejecución de herramientas; los ajustes de temperatura 0.7 con pensamiento activo están recomendados para tareas analíticas precisas.
- Análisis de documentos extensos con imágenes: la combinación de torre de visión y contexto de más de un millón de tokens permite procesar informes, contratos o manuales técnicos con figuras y tablas en una sola pasada.
- Agentes autónomos multi-paso: la decodificación especulativa MTP reduce la latencia en bucles agénticos, y el soporte de `reasoning_effort` permite degradar a `low` u `off` cuando se prioriza velocidad sobre profundidad de razonamiento.
- Investigación en seguridad y alineación: al ser un modelo desbloqueado con arquitectura y pesos completos, sirve como objeto de estudio para evaluar comportamientos sin censura, medir tasas de cumplimiento y comparar con el base alineado.
- Asistente multimodal de escritorio o local: con cuantizaciones GGUF oficiales (Q2_K_P a Q8_K_P) y mmproj F16, puede desplegarse en entornos con VRAM limitada usando llama.cpp u Ollama, manteniendo entrada de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas; únicamente declara "0/465 refusals" como métrica propia del proceso de desbloqueo, sin detallar el conjunto de evaluación.

## Requisitos de hardware

- VRAM para inferencia en BF16: el checkpoint completo ocupa 113,65 GB (105,8 GiB), por lo que la carga íntegra requiere al menos 128 GB de VRAM o el uso de offload. La tabla de embeddings n-gram de 38,15 GiB puede descargarse a disco con `--engram-config '{"disk_offload": true, "dp_shared_memory": false}'` para reducir el pico de memoria.
- GPU recomendadas: configuraciones multi-GPU de clase H100 (80 GB) o A100 (80 GB), por ejemplo 2× H100 para BF16 completo con margen para KV cache; en una sola GPU de 80 GB es necesario el offload de la tabla n-gram.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; con las cuantizaciones GGUF oficiales Q2_K_P–Q8_K_P del repositorio hermano es viable en GPUs de 24 GB o incluso menores según el nivel de cuantización.
- Opciones de despliegue: vLLM (soporte nativo con parsers `qwen4` y MTP especulativo), SGLang, Transformers con `AutoModelForImageTextToText` y `trust_remote_code=True`, y llama.cpp/Ollama mediante los GGUFs oficiales.
- Latencia y throughput: no disponibles. La model card recomienda mantener al menos 128K de contexto cuando la VRAM lo permita para preservar las capacidades de razonamiento de horizonte largo, y reducir `--max-model-len` desde el máximo nativo de 1.048.576 en presupuestos de VRAM menores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales, ~3B activos (MoE) | 1.048.576 | Texto e imagen | apache-2.0-with-hauhaucs-attribution | Hugging Face (BF16 y GGUFs oficiales) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos (MoE) | 1.048.576 | Texto e imagen | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B totales, ~3B activos (MoE) | 1.048.576 (heredado) | Texto e imagen | apache-2.0-with-hauhaucs-attribution | Hugging Face (GGUF) |

El base de Qwen ofrece la misma arquitectura y contexto con alineación estándar; la variante Balanced del mismo autor aplica un desbloqueo más conservador orientado a fiabilidad en tareas agénticas. No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo desbloqueado, es previsible que reproduzca sesgos del base sin los filtros de alineación originales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; la ausencia de rechazos implica que el modelo generará contenido ante consultas que el base rechazaría, lo que aumenta el riesgo de respuestas incorrectas presentadas con confianza.
- Limitaciones de contexto e idioma: el contexto nativo es de 1.048.576 tokens, pero la model card advierte que por debajo de 128K se degradan las capacidades de razonamiento de horizonte largo. Los idiomas declarados son inglés, chino y multilingüe, sin evaluación específica de calidad en castellano.
- Restricciones de licencia: la licencia apache-2.0-with-hauhaucs-attribution exige atribución adicional a HauhauCS; la model card menciona un requisito de "Safety SHA" para uso comercial, API alojada o despliegue en routers de inferencia, cuya sección final aparece truncada en la información disponible. El uso personal, académico y no comercial queda cubierto por Apache 2.0 estándar.
- Caveats para producción: la variante Aggressive puede añadir avisos breves heredados del entrenamiento base; para cargas críticas de fiabilidad o agentes de contexto largo el autor recomienda la variante Balanced. Es necesario usar builds recientes de vLLM, SGLang o Transformers con soporte Qwen4 e instalar `tiktoken` para cargar el tokenizador con `trust_remote_code=True`. El modelo no usa las etiquetas soft prompt heredadas de la familia anterior; el control de pensamiento se realiza vía `chat_template_kwargs`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con cuantizaciones GGUF oficiales: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive
- Variante Balanced: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Discord del autor: https://discord.gg/SZ5vacTXYf
