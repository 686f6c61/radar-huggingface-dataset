# Aaryan39/vocab-distill

## Resumen

vocab-distill es un conjunto de pesos entrenados que extiende el tokenizador del modelo Qwen3-4B-Instruct-2507 con 256 nuevos tokens específicos para hindi, reduciendo el número de tokens necesarios para procesar texto en ese idioma en aproximadamente un 34 %. Lo desarrolla Aaryan Regmi junto a Yajnesh Ande y Sheldon Castelino, y se presenta como material complementario del artículo «Cheaper Hindi Without Forgetting: Boundary-Aligned Self-Distillation for Tokenizer Extension».

El problema que aborda es el sobrecoste computacional y de contexto que supone tokenizar hindi con un tokenizador optimizado para inglés y chino: al fragmentar palabras hindi en más subtokens, se consumen más tokens de contexto y se encarece la inferencia. La propuesta combina una extensión de vocabulario con autodestilización alineada en fronteras, de forma que el modelo extendido imite los estados internos del modelo original y recupere buena parte de la precisión que una extensión ingenua perdería.

Es relevante porque demuestra una vía de bajo coste (34,3 M de parámetros entrenados sobre un modelo de 4 B) para adaptar un modelo multilingüe a un idioma con escritura no latina sin reentrenar el modelo completo. No obstante, los propios resultados del autor muestran pérdidas medibles en tareas de copia exacta y de localización de respuestas, por lo que debe tratarse como una técnica de investigación más que como un sustituto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con tokenizador extendido y adaptador LoRA |
| Parametros totales | 4 B (modelo base) + 34,3 M entrenados (256 filas nuevas + LoRA de rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi), inglés (en) |
| Licencia | Apache-2.0 (pesos); código MIT |
| Formato de pesos | safetensors (distill.safetensors y ablaciones) + vocab256.json |
| Revision del modelo base | cdbee75f (Qwen/Qwen3-4B-Instruct-2507) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 B de parámetros, y le añade 256 nuevas filas de embedding y una LoRA de rango 16, lo que suma 34,3 M de parámetros entrenados. La extensión del tokenizador se define en `vocab256.json`, que contiene las 256 nuevas fusiones (merges) que se incorporan al tokenizador nativo. Los pesos publicados no son autónomos: se cargan sobre el modelo base en la revisión `cdbee75f` mediante el código del repositorio GitHub.

La innovación central es la autodestilización alineada en fronteras (boundary-aligned self-distillation): durante el entrenamiento, el modelo extendido aprende a reproducir los estados internos del modelo original en las posiciones de frontera de token, de modo que la nueva segmentación no degrade las representaciones aprendidas. El repositorio incluye varias ablaciones con el mismo esquema de parámetros: `ce-only` (solo respuestas del profesor, sin pérdidas de alineamiento), `distill-3m` (el doble de datos de entrenamiento, solo evaluado en DEV), `naive` (extensión ingenua con 256 filas atadas y adaptador de rango 64, 1,0 M) y `native-lora` (LoRA de rango 16 sobre el tokenizador original, 33,0 M). No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento en hindi e inglés, heredados del modelo base Qwen3-4B-Instruct-2507.
- Tokenización eficiente de hindi: reduce el número de tokens de prompt en torno al 32-35 % según la tarea evaluada.
- Procesamiento de prompts conversacionales mediante `render_prompt` y el tokenizador de chat del modelo base.
- Evaluación sobre tareas de comprensión lectora (Belebele, XQuAD) y de copia de texto.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no documentadas específicamente para esta adaptación (se heredan, en su caso, del modelo base).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Procesamiento de documentación y prensa en hindi: al reducir un 34 % los tokens de prompt, se abarata el coste por consulta en pipelines de resumen o extracción de información sobre corpus hindi, siempre que no se requiera copia literal de fragmentos.
- Chat de atención al cliente en hindi: el modelo puede mantener conversaciones multi-turno con prompts más cortos, lo que libera ventana de contexto para el historial de la conversación.
- Búsqueda semántica y recuperación aumentada (RAG) sobre bases documentales en hindi: la reducción de tokens permite incluir más pasajes recuperados dentro del mismo presupuesto de contexto.
- Clasificación y etiquetado de textos hindi a escala: el menor número de tokens por documento reduce el coste de inferencia en tareas de moderación o categorización.
- Investigación sobre extensión de tokenizadores: los checkpoints de ablación (`ce-only`, `distill-3m`, `naive`, `native-lora`) permiten reproducir y comparar estrategias de adaptación de vocabulario.
- Evaluación comparativa de modelos multilingües: sirve como referencia para medir la degradación que introduce una extensión de vocabulario frente al modelo original en tareas de comprensión lectora.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre TEST sellado, comparando el modelo original con `distill`:

| Tarea (elementos) | Modelo original | Ours | Diferencia, puntos [IC 95 %] | Tokens de prompt |
|---|---:|---:|---|---:|
| Belebele hindi (724) | 505 | 491 | −1,9 [−4,5; +0,6] | −34 % |
| Belebele inglés (716) | 640 | 640 | 0,0 [−0,6; +0,6] | 0 % |
| XQuAD hindi, respuesta encontrada (998) | 757 | 707 | −5,0 [−7,5; −2,5] | −35 % |
| Copia variada en hindi (150) | 121 | 92 | −19,3 [−27,3; −11,3] | −32 % |

El propio autor señala que la localización de fragmentos exactos de respuesta y la copia carácter a carácter siguen siendo peores que en el modelo original.

## Requisitos de hardware

- VRAM estimada: unos 10 GB según la model card, suficiente para cargar el modelo base de 4 B junto con los pesos adaptados en precisión de entrenamiento.
- GPU recomendadas: no se especifican modelos concretos; la model card solo exige una GPU CUDA con aproximadamente 10 GB.
- GPU de consumo: una RTX 4090 (24 GB) o una RTX 3090 (24 GB) cubren el requisito con holgura; tarjetas de 12-16 GB podrían ser suficientes según la cuantización, aunque no se documenta.
- Opciones de despliegue: el código del repositorio GitHub (`vocab_distill`) es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| vocab-distill (este) | 4 B + 34,3 M entrenados | no disponible | hi, en | Apache-2.0 | Tokenizador extendido; requiere código propio |
| Qwen3-4B-Instruct-2507 | 4 B | no disponible | multilingüe | Apache-2.0 | Modelo base; tokenizador original |
| native-lora (ablación del mismo repo) | 4 B + 33,0 M | no disponible | hi, en | Apache-2.0 | LoRA sin tokens nuevos; sin reducción de tokens |
| naive (ablación del mismo repo) | 4 B + 1,0 M | no disponible | hi, en | Apache-2.0 | Extensión ingenua; menor coste de entrenamiento |

No se dispone de comparaciones con otros modelos de extensión de tokenizador en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no son autónomos: requieren el modelo base Qwen3-4B-Instruct-2507 en la revisión `cdbee75f` y el código del repositorio para construir el tokenizador extendido.
- Pérdida de precisión documentada: −5,0 puntos en XQuAD hindi y −19,3 puntos en copia variada en hindi respecto al modelo original.
- La copia carácter a carácter y la localización exacta de respuestas se degradan de forma notable; no es adecuado para tareas que exijan transcripción literal.
- Solo se han evaluado dos idiomas (hindi e inglés); el comportamiento en otros idiomas no está documentado.
- No se especifican sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto más allá de las heredadas del modelo base.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero el código es MIT y el despliegue depende de la implementación del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los resultados provienen de una única evaluación del autor; no hay validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aaryan39/vocab-distill
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Código, datos y artículo: https://github.com/Aaryan73/vocab-distill
- Cita del artículo: Regmi, A.; Ande, Y.; Castelino, S. (2026), «Cheaper Hindi Without Forgetting: Boundary-Aligned Self-Distillation for Tokenizer Extension».
