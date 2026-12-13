# MisAnthropic/nurdich-qwythos-12b

## Resumen

nurdich-qwythos-12b es un modelo de lenguaje de 12.870 millones de parámetros (12.87B en BF16 multimodal, 12.41B en la exportación GGUF solo texto) creado por el usuario MisAnthropic mediante un *frankenmerge* de tipo *passthrough* con mergekit. El modelo combina capas de dos modelos base de 9B con arquitectura Qwen3_5ForConditionalGeneration: nurdich/Qwen3.8-9B-Distill-uncensored-heretic y empero-ai/Qwythos-9B-Claude-Mythos-5-1M. La operación consiste en replicar y apilar capas para expandir el *backbone* de texto de 32 a 48 capas, sin ningún entrenamiento posterior a la fusión.

La relevancia del modelo reside en su ventana de contexto configurada de 1.048.576 tokens (1M), heredada de la configuración base de Qwythos-9B-Claude-Mythos-5-1M mediante escalado YaRN de RoPE (factor 4.0 sobre una longitud original de 262.144 tokens). Se trata de un experimento de ingeniería de fusión orientado a explorar la replicación de profundidad como técnica de ampliación de capacidad, más que un modelo listo para producción: el autor reconoce que no se han realizado benchmarks formales ni pruebas de aguja en pajar.

El modelo conserva el codificador visual del Qwen3.5-9B original (0,46B de parámetros), por lo que mantiene capacidad de entrada imagen-texto, aunque la exportación GGUF distribuida es solo de texto. La licencia no está declarada en la información disponible, lo que supone una limitación importante para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (híbrida: linear_attention + full_attention, con full_attention_interval: 4) |
| Parametros totales | 12.869.594.608 (12.87B) en BF16 multimodal; 12.413.584.128 (12.41B) en GGUF solo texto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) vía YaRN RoPE, factor 4.0, original_max_position_embeddings 262.144 |
| Tipos de cuantizacion | GGUF BF16 y Q4_K_M (5.0279 BPW, ~7.27 GiB); safetensors en BF16 |
| Idiomas soportados | en, multilingual |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

Otros datos técnicos: hidden_size de 4096, 48 capas ocultas (expandidas desde 32), desglose de parámetros en 11.40B para el modelo de lenguaje (48 capas + embeddings/norms), 1.02B para el lm_head y 0.46B para el codificador visual. Tamaño del repositorio: 25.8 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3_5ForConditionalGeneration, un transformer híbrido que alterna bloques de atención lineal con bloques de atención completa cada cuatro capas (full_attention_interval: 4). El merge se realizó con mergekit usando el método passthrough (replicación y apilamiento de capas), sin ningún entrenamiento posterior. El layout de capas es el siguiente: el Bloque 1 toma las capas [0, 16] del modelo nurdich/Qwen3.8-9B-Distill-uncensored-heretic (16 capas, interpretación inicial); el Bloque 2 replica las capas [8, 24] de empero-ai/Qwythos-9B-Claude-Mythos-5-1M (16 capas, zona media); y el Bloque 3 toma las capas [16, 32] del mismo Qwythos (16 capas, razonamiento final). Los embeddings, el lm_head, las norms y el codificador visual provienen íntegramente del modelo base Qwythos. Todos los límites de corte son múltiplos de 4 para preservar la estructura nativa de bloques de atención.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si los modelos base emplearon RLHF o DPO, más allá de lo que indiquen sus respectivas model cards (no incluidas en la información proporcionada). La innovación técnica principal es la replicación de profundidad como mecanismo de ampliación de parámetros sin coste de entrenamiento, aunque el autor advierte que, al no tratarse de un *depth upscaling* completo con preentrenamiento continuado, pueden aparecer repeticiones ocasionales o mezcla de estilos en inferencia directa.

## Capacidades

- Generación de texto conversacional y de formato largo, con ventana de contexto configurada de 1M tokens.
- Razonamiento multi-paso y uso como agente: el autor indica que el modelo superó su prueba de cordura agentica (agentic sanity check).
- Entrada multimodal imagen-texto en el checkpoint BF16, gracias al codificador visual heredado del Qwen3.5-9B (la exportación GGUF es solo texto).
- Capacidades multilingües declaradas (etiqueta "multilingual"), con inglés como idioma principal.
- Compatible con endpoints (etiqueta endpoints_compatible) y con el ecosistema transformers.
- Conversión y ejecución en llama.cpp verificada (carga limpia sin desajustes de tensores y generación coherente según el autor).
- No se documentan capacidades específicas de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Punto de partida para *fine-tuning* o preentrenamiento continuado: el autor lo presenta explícitamente como checkpoint inicial idóneo para convertir las capas replicadas en un modelo de 12B con profundidad adaptada, mediante ajuste supervisado o DPO sobre datos propios.
- Experimentación en investigación sobre replicación de profundidad: permite estudiar cómo afecta el apilamiento de capas (de 32 a 48) a la coherencia, la perplejidad y la estabilidad de generación frente a los modelos base de 9B.
- Pruebas de contexto largo: su ventana configurada de 1M tokens lo hace útil para experimentos de recuperación en contexto extenso (needle-in-a-haystack) y evaluación de escalado YaRN, siempre que se validen los resultados empíricamente.
- Prototipado de asistentes conversacionales en inglés: puede desplegarse en llama.cpp con el GGUF Q4_K_M (~7.27 GiB) para iterar sobre prompts y plantillas de chat sin infraestructura dedicada.
- Exploración de fusión de estilos: al combinar un modelo *uncensored/heretic* con otro orientado a razonamiento, sirve para estudiar la mezcla de estilos y el comportamiento de modelos fusionados en tareas abiertas.
- Evaluación comparativa de técnicas de merge: útil como caso de control en estudios que comparen passthrough frente a técnicas como SLERP, TIES o DARE, midiendo el impacto de la replicación pura de capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una prueba de cordura agentica superada y una verificación de inferencia en llama-cli (carga sin desajustes de tensores y generación coherente), y solicita colaboración para realizar benchmarks formales, pruebas de aguja en pajar, mediciones de perplejidad y evaluaciones más amplias.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 25,8 GB solo para los pesos (coherente con el tamaño del repositorio); se recomienda al menos 32 GB de VRAM para inferencia con margen para caché KV.
- VRAM estimada con GGUF Q4_K_M: alrededor de 7,3 GiB para los pesos, más la caché KV, que con contexto de 1M tokens puede ser muy elevada; en la práctica conviene limitar la longitud de contexto según la VRAM disponible.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 y contextos largos; RTX 4090 (24 GB) viable en Q4_K_M con contextos moderados; GPUs consumer de 12-16 GB posibles en Q4_K_M con contexto reducido.
- Despliegue: llama.cpp (llama-cli, llama-server) con los GGUF publicados; transformers para el checkpoint safetensors; no se documenta soporte verificado de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nurdich-qwythos-12b | 12.87B (BF16) / 12.41B (GGUF) | 1M (YaRN) | Frankenmerge passthrough, sin entrenamiento post-fusión | no disponible | Hugging Face (safetensors + GGUF) |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M (base) | ~9B | 1M (configuración heredada) | Modelo base Qwen3.5 | no disponible | Hugging Face |
| nurdich/Qwen3.8-9B-Distill-uncensored-heretic (base) | ~9B | no disponible | Modelo base destilado, sin censura | no disponible | Hugging Face |
| qwythos-nurdich-12b (permutación hermana) | ~12B | 256K | Frankenmerge passthrough (orden inverso) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y configuración de fusión.

## Limitaciones y advertencias

- Modelo sin entrenamiento posterior a la fusión: el autor advierte de posibles repeticiones y mezcla de estilos en inferencia directa, derivadas de la replicación de capas.
- Ausencia total de benchmarks formales: no hay datos de MMLU, HumanEval, GSM8K, perplejidad ni pruebas de contexto largo, por lo que su calidad real frente a los modelos base es desconocida.
- Licencia no declarada: no se puede confirmar el uso comercial ni las obligaciones de atribución; conviene contactar con el autor antes de cualquier despliegue en producción.
- Riesgo de alucinación no cuantificado, agravado por la falta de evaluaciones y por la combinación de un modelo *uncensored/heretic* con otro orientado a razonamiento.
- La ventana de 1M tokens es una configuración heredada (YaRN factor 4.0) sin validación empírica publicada de recuperación en contexto largo; el rendimiento efectivo en contextos extremos es incierto.
- Idiomas: aunque se declara multilingüe, el inglés es el idioma principal y no hay evaluación de calidad en castellano ni en otros idiomas.
- Sin garantías de soporte en frameworks de serving de alto rendimiento (vLLM, TGI); solo se ha verificado llama.cpp y transformers.
- El checkpoint GGUF es solo texto; la capacidad de visión requiere el checkpoint BF16 y el proyector mmproj correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MisAnthropic/nurdich-qwythos-12b
- GGUF y proyector de visión: https://huggingface.co/MisAnthropic/qwythos-12b-frankenmerge-gguf
- Modelo base empero-ai/Qwythos-9B-Claude-Mythos-5-1M: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Modelo base nurdich/Qwen3.8-9B-Distill-uncensored-heretic: https://huggingface.co/nurdich/Qwen3.8-9B-Distill-uncensored-heretic
- Permutación hermana qwythos-nurdich-12b (256K): no disponible (enlace no proporcionado en la información)
- mergekit (herramienta de fusión): no disponible en la información proporcionada
- Paper, blog o demo oficial: no disponible
