# halt95/Ornith-1.5-122B-A10B-W4A16-Merlin

## Resumen

Ornith-1.5-122B-A10B-W4A16-Merlin es una cuantización W4A16 del modelo Ornith 1.5 122B de ornith-ai, un fine-tune de Qwen3.5-122B-A10B: una mezcla de expertos (MoE) de 122.000 millones de parámetros totales con 10.000 millones activos por token y capacidad de visión. La publica el usuario halt95 en Hugging Face y reduce el peso del checkpoint de 233 GiB en BF16 a unos 66 GiB mediante cuantización INT4 de los expertos enrutados, manteniendo el contexto completo de 262.144 tokens sobre cuatro GPU de 24 GB.

El problema que resuelve es de despliegue: servir un MoE de 122B con ventana de 262K exige normalmente memoria muy superior a la disponible en hardware de consumo o en nodos pequeños. Esta versión combina cuantización W4A16 de expertos, FP8 E4M3 para la caché KV, capa MTP para decodificación especulativa y un motor de inferencia específico, el Merlin engine (versión 3.0.3.4), con el que el autor reporta 171 tok/s en decodificación monoflujo (hasta 119 tok/s con 262K de contexto) y 553 tok/s agregados con ocho peticiones concurrentes en 4× RTX 3090.

Es relevante ahora porque demuestra que un modelo multimodal de razonamiento de escala 122B puede ejecutarse en GPUs Ampere de consumo (SM86, RTX 3090) sin renunciar a la ventana de contexto completa, un caso de uso históricamente reservado a clústeres con A100/H100. La licencia es MIT, aunque incorpora materiales de Qwen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con capas Gated DeltaNet (36 capas) y capas de atención completa (12 capas); 48 capas en total, 256 expertos enrutados por capa; torre de visión; capa MTP para decodificación especulativa |
| Parametros totales | 122B (122.000 millones) |
| Parametros activos | 10B (10.000 millones) por token |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | W4A16: expertos enrutados en INT4 g128 simétrico; proyecciones QKV/Z y de salida de Gated DeltaNet (36 capas) en INT8 por canal; resto en BF16; caché KV en FP8 E4M3 con escalas estáticas |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT (incluye materiales de Qwen bajo Apache-2.0) |
| Formato de pesos | safetensors (librería declarada: vllm; formato compressed-tensors) |

Datos adicionales del repositorio: tamaño del repositorio 71,3 GB, disco requerido aproximadamente 66 GiB; 118 descargas y 1 like en el momento de la consulta; creado el 21 de octubre de 2026 y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base es Ornith 1.5 122B de ornith-ai, descrito por el autor como un fine-tune de Qwen3.5-122B-A10B. Se trata de una arquitectura MoE híbrida: 48 capas, de las cuales 36 usan Gated DeltaNet (un mecanismo de estado lineal en la familia de los modelos de atención lineal) y 12 son capas de atención completa. Cada capa dispone de 256 expertos enrutados más expertos compartidos, routers y proyecciones asociadas. El modelo incorpora torre de visión y una capa MTP (multi-token prediction) que actúa como cabeza de borrador para decodificación especulativa.

La cuantización de este checkpoint concreto, realizada por halt95, aplica INT4 con escala de grupo de 128 y cuantización simétrica a los expertos enrutados de las 48 capas, incluidos los 256 expertos enrutados de la capa MTP. Las proyecciones QKV/Z y de salida de las capas Gated DeltaNet se cuantizan a INT8 por canal. Permanecen en BF16 las 12 capas de atención completa, los expertos compartidos, los routers, las proyecciones a/b y convolución de DeltaNet, las normas, los embeddings, la cabeza lm_head (que también es la cabeza de borrador), el resto de componentes de MTP y la torre de visión. La caché KV se almacena en FP8 E4M3 con escalas estáticas. No se dispone de datos sobre el corpus de entrenamiento, el número de tokens vistos, el dataset o si el modelo base se entrenó con RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en el pipeline image-text-to-text.
- Comprensión de imágenes (pipeline declarado image-text-to-text, con torre de visión en BF16).
- Razonamiento con modo "thinking" (el autor indica que las mediciones de rendimiento se hicieron con thinking activado).
- Contexto largo de hasta 262.144 tokens, con 853.953 tokens de pool KV en cuatro RTX 3090.
- Decodificación especulativa mediante la capa MTP y su cabeza de borrador.
- Servidor compatible con la API de OpenAI a través del Merlin engine.
- No se especifican en la información disponible: soporte de tool calling, uso como agente, capacidades multilingües o capacidades de audio.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo admite 262K de contexto y entrada visual, lo que permite procesar informes largos, manuales técnicos o expedientes con figuras en una sola ventana sin troceado.
- Atención al cliente multi-turno: el modelo base es conversacional con 10B de parámetros activos por token y ventana de 262K; el checkpoint reporta 553 tok/s agregados con ocho peticiones concurrentes en 4× RTX 3090, adecuado para sesiones simultáneas.
- Asistente de visión para revisión de capturas y diagramas: el pipeline image-text-to-text permite alimentar capturas de pantalla o diagramas de arquitectura y obtener descripciones o preguntas resueltas sobre ellos.
- Resumen y extracción sobre corpus largos: con un pool KV de 853.953 tokens en cuatro GPU, se pueden mantener tres sesiones simultáneas de 262K o muchas más de menor longitud, útil para indexación y resumen de documentación corporativa.
- Evaluación de modelos en investigación: el checkpoint permite probar un MoE de 122B con 262K de contexto en hardware Ampere de consumo, lo que facilita estudios de razonamiento y multimodalidad sin acceso a clústeres.
- Servidor local de asistencia con OpenAI API: el Merlin engine expone un servidor compatible con OpenAI en 127.0.0.1:8000, lo que permite integrar el modelo en clientes existentes que llaman a la API de chat completions.
- Generación de razonamiento con modo thinking en tareas de análisis: el modo de pensamiento activado en las mediciones del autor sugiere uso en tareas que requieren traza de razonamiento antes de la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor sí publica métricas de rendimiento de inferencia del despliegue:

| GPUs | Decodificación, un flujo (4K / 262K) | 8 concurrentes | Prefill (prompt de 100K) | Contexto máximo |
|---|---|---|---|---|
| 4× RTX 3090 (24 GB) | 171 / 119 tok/s | 553 tok/s | 4.169 tok/s | 262K |

Notas de la tarjeta de benchmark: thinking activado; "8 at once" corresponde a la suma de decodificación de ocho peticiones concurrentes de 16K cada una.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint declara 66 GiB de pesos (frente a 233 GiB en BF16); el autor lo ha probado en 4× RTX 3090 de 24 GB (96 GB totales) con 262K de contexto y un pool KV de 853.953 tokens.
- GPU recomendadas: RTX 3090 (Ampere, SM86) como caso de referencia verificado; otras tarjetas se remiten al hardware matrix del proyecto Merlin.
- Cabe en GPU de consumo: sí, en cuatro RTX 3090 de 24 GB; no hay información sobre configuraciones de una o dos GPU.
- Opciones de despliegue: Merlin engine 3.0.3.4 (recomendado por el autor, servidor compatible con OpenAI); el repositorio declara librería vllm y formato compressed-tensors, pero no se documenta una ruta de despliegue con vLLM ni con llama.cpp u Ollama.
- Latencia y rendimiento: 171 tok/s en decodificación monoflujo con 4K de contexto y 119 tok/s con 262K; 553 tok/s agregados con ocho peticiones; 4.169 tok/s de prefill con un prompt de 100K; todo sobre 4× RTX 3090.
- RAM del sistema: no medida. Disco: aproximadamente 66 GiB más motor y cachés.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-A10B-W4A16-Merlin (este checkpoint) | 122B | 10B | 262K | MIT | Hugging Face, requiere Merlin engine |
| Ornith-1.5-122B (base) | 122B | 10B | 262K | MIT (según el checkpoint) | Hugging Face, formato BF16 (233 GiB) |
| Qwen3.5-122B-A10B (referencia del autor) | 122B | 10B | No disponible en la información proporcionada | Apache-2.0 (materiales Qwen) | No disponible en la información proporcionada |

La diferencia clave frente al base es la huella de memoria: 66 GiB cuantizados frente a 233 GiB en BF16, lo que cambia el despliegue de clúster (A100/H100) a cuatro GPU de 24 GB. No hay datos comparativos de benchmarks entre estas variantes en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; el modelo hereda los sesgos del base Ornith 1.5 122B y de Qwen3.5.
- Riesgo de alucinación: no se documenta evaluación; como modelo generativo de 122B expertos sin datos de benchmarking particulares, el riesgo debe asumirse sin cuantificar.
- Idiomas soportados: no disponibles en la información proporcionada.
- Restricciones de licencia: licencia MIT sobre el checkpoint, pero el repositorio incluye LICENSE-QWEN (Apache-2.0) y NOTICE, por lo que hay que cumplir las obligaciones de atribución de Apache-2.0.
- Dependencia de motor: el despliegue se ha verificado solo con Merlin engine 3.0.3.4; no hay evidencia de que vLLM, llama.cpp u Ollama soporten este formato de cuantización (INT4 g128 en expertos, INT8 por canal en DeltaNet, FP8 KV) sin adaptaciones.
- Hardware verificado limitado: solo 4× RTX 3090 (Ampere, SM86); no hay datos para otras GPUs ni para configuraciones con menos tarjetas.
- RAM del sistema no medida: el autor lo deja indicado explícitamente, lo que dificulta planificar el aprovisionamiento del host.
- Sin benchmarks de calidad: no se han publicado resultados de MMLU, HumanEval u otros; no es posible comparar calidad frente al base en BF16.
- El alcance del recuento de parámetros no está verificado; los tamaños de pesos y VRAM deben tomarse de los datos del repositorio (66 GiB) y no inferirse del número de parámetros.
- Los datos de rendimiento se han medido con modo thinking activado; con thinking desactivado no se reportan cifras.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/Ornith-1.5-122B-A10B-W4A16-Merlin
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Repositorio del motor Merlin: https://github.com/halt95/merlin-engine
- Tarjeta de benchmark: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/benchmarks/2026-12-30/Ornith-1.5-BENCH-CARD.md
- Changelog: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/merlin/hardware-matrix.md
- Licencia MIT del checkpoint: https://huggingface.co/halt95/Ornith-1.5-122B-A10B-W4A16-Merlin/blob/main/LICENSE-MIT
- Licencia Qwen (Apache-2.0): https://huggingface.co/halt95/Ornith-1.5-122B-A10B-W4A16-Merlin/blob/main/LICENSE-QWEN
- NOTICE: https://huggingface.co/halt95/Ornith-1.5-122B-A10B-W4A16-Merlin/blob/main/NOTICE
