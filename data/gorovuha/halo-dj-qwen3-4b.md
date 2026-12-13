# gorovuha/halo-dj-qwen3-4b

## Resumen

Halo DJ Qwen3-4B es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario gorovuha para la competición White Circle Halo (pista ft-hf). El modelo resuelve una tarea muy concreta: dado un prompt en lenguaje natural con una petición musical y una lista de canciones candidatas con sus metadatos, devuelve una playlist en JSON con exactamente el número de canciones solicitado, seleccionadas únicamente entre las candidatas, sin incluir el género que el oyente excluye y con un máximo de dos canciones por artista.

Se trata de un modelo denso de 4.022 millones de parámetros (aproximadamente 4B) construido sobre la arquitectura transformer de la familia Qwen3, con una ventana de contexto heredada del modelo base. Su relevancia es acotada pero clara: demuestra cómo un post-entrenamiento bien diseñado (SFT con LoRA seguido de GRPO offline) puede elevar la adherencia a reglas estrictas de un 54,9% a un 92,4% en una tarea de recomendación musical con restricciones duras, sin degradar las capacidades generales del modelo base.

El modelo está pensado exclusivamente para inglés y metadatos de Jamendo, y no conoce canciones por sí mismo: toda la información debe proporcionarse en el prompt. Es, por tanto, una pieza de un pipeline de recomendación, no un asistente musical generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajuste fino del base Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se publican en bf16; al ser safetensors, admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento CC BY-NC-SA 4.0 y CC BY-SA 4.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3, y se post-entrena en dos fases con la herramienta Halo 1.3.0. La primera fase es un SFT con LoRA de rango 64 sobre 6.000 ejemplos, 2 épocas y learning rate 1e-4 (semilla 42), seleccionando el checkpoint 300 de 344 por validación y fusionándolo en pesos bf16 completos. La segunda fase es un GRPO offline: 1.500 prompts de entrenamiento, 8 muestras por prompt generadas por el modelo SFT, puntuadas con el propio código de evaluación (0,4 por cumplir cada regla, 0,1 por la proporción de reglas cumplidas, 0,3 por el mood y 0,2 por el solapamiento con la playlist de referencia), conservando 414 grupos con recompensas distintas. Se aplica LoRA de rango 32 con learning rate 5e-6 (semilla 42), seleccionando el paso 50 por validación y fusionando de nuevo.

Todo el trabajo de GPU se ejecutó en Modal con una sola H100 sobre la imagen de Halo 1.3.0. Un dato relevante desde el punto de vista metodológico: según el autor, la mayor parte de la ganancia proviene del SFT (que por sí solo alcanza 92,6 ± 0,2 en test), y el GRPO no aporta una mejora medible sobre él (se eligió por validación, 95,8 frente a 95,4). Las capacidades generales se mantienen dentro del ruido estadístico tras el ajuste.

## Capacidades

- Generación de playlists en JSON a partir de una petición en lenguaje natural y una lista de canciones candidatas con metadatos (track_id, título, artista, moods, géneros).
- Cumplimiento estricto de restricciones: número exacto de canciones solicitado, selección limitada a las candidatas, exclusión del género no deseado y máximo de dos canciones por artista.
- Razonamiento sobre metadatos musicales (mood y género) para alinear la selección con la petición del oyente.
- Formato de salida estructurado (JSON) apto para consumo programático.
- Conservación de las capacidades generales del modelo base: generación de texto, matemáticas y function calling, con variaciones mínimas según los benchmarks reportados (IFEval, MMLU, GSM8K, BFCL).
- Capacidad conversacional heredada del modelo base (Qwen3-4B-Instruct-2507), aunque el ajuste está orientado a la tarea de playlist.
- No dispone de visión ni audio: solo procesa metadatos textuales, no las pistas de audio.

## Casos de uso

- Recomendación musical con restricciones duras: integrar el modelo en un servicio de playlists donde el usuario pide un número concreto de canciones, excluye un género y limita repeticiones por artista; el modelo genera el JSON listo para validar contra el catálogo.
- Generación de playlists personalizadas en apps de streaming: dado el catálogo filtrado por disponibilidad y el prompt del usuario, el modelo selecciona las pistas y devuelve la estructura que la app renderiza directamente.
- Filtrado de candidatos en pipelines de búsqueda musical: usar el modelo como reordenador final tras un recuperador (por ejemplo, búsqueda por tags o embeddings) que aporte la lista de candidatas con metadatos.
- Evaluación automática de sistemas de recomendación: el modelo puede servir como generador de playlists de referencia para comparar contra reglas heurísticas o contra otros modelos en tareas de adherencia a restricciones.
- Prototipado rápido de asistentes DJ o curadores musicales conversacionales: el formato de prompt (mensaje de sistema con reglas + petición + lista de candidatas) es reutilizable para construir demos de curación musical.
- Investigación en post-entrenamiento: como caso de estudio reproducible de SFT + GRPO con recompensas basadas en reglas, útil para experimentar con RLHF/RLVR en tareas de formato estricto.
- Generación de playlists para eventos o sesiones con criterios explícitos (mood, exclusión de géneros, diversidad de artistas), donde la adherencia a reglas es más importante que la creatividad.

## Benchmarks y rendimiento

Resultados sobre 300 peticiones de test reservadas (`eval_test`, artistas no vistos en entrenamiento), 3 semillas, temperatura 0,7, top-p 0,8, top-k 20, una H100:

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Cumple todas las reglas | 54,9 ± 1,9 | 92,4 ± 0,2 |
| Maximo 2 canciones por artista | 60,7 | 92,4 |
| Evita el genero no deseado | 94,6 | 100,0 |
| Sin canciones inventadas | 98,6 | 100,0 |
| Mood correcto (precision) | 83,4 | 99,0 |
| Coincidencia con playlist de referencia | 62,3 | 96,0 |
| Genero preferido (precision) | 70,9 | 70,4 |

Capacidades generales (base frente a ajustado): IFEval 84,0 → 83,5; MMLU 76,8 → 78,6; GSM8K 92,0 → 91,6; BFCL 98,0 → 96,0. El autor señala que el SFT por sí solo alcanza 92,6 ± 0,2 en test, por lo que el GRPO no aporta mejora medible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8-10 GB para los pesos (4B parámetros) más el espacio de activaciones y KV cache, que depende de la longitud de contexto y del tamaño del lote.
- En cuantización de 8 bits, aproximadamente 4-5 GB de VRAM; en 4 bits, en torno a 2,5-3,5 GB, aunque el autor no publica cifras oficiales de cuantización.
- GPU recomendadas: H100 o A100 para el ajuste fino y para inferencia de alta concurrencia; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bf16 con lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en bf16, y en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (como en la model card), vLLM y TGI (el modelo incluye la etiqueta text-generation-inference y endpoints_compatible); llama.cpp u Ollama requerirían convertir los pesos a GGUF, algo no documentado por el autor.
- Latencia y throughput: no disponibles. El autor solo documenta el uso de una H100 para entrenamiento y evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo DJ Qwen3-4B | 4B | no disponible | Ajuste fino para playlists con reglas estrictas | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | Asistente generalista | Apache-2.0 | Hugging Face |
| Modelos de recomendacion musical basados en reglas | no aplica | no aplica | Heuristicas sobre metadatos | variable | no disponible |

La comparación más directa es con su propio modelo base, Qwen3-4B-Instruct-2507: el ajuste mejora drásticamente la adherencia a reglas (54,9 → 92,4) y la coincidencia con la playlist de referencia (62,3 → 96,0), a costa de un rendimiento prácticamente idéntico en capacidades generales. No se dispone de datos de benchmarks frente a otros modelos especializados en recomendación musical.

## Limitaciones y advertencias

- El modelo no conoce canciones por sí mismo: las candidatas deben proporcionarse en el prompt; fuera de esa lista no puede recomendar nada.
- Las playlists de referencia se generan con reglas de tags, no con gusto humano, y el modelo solo ve metadatos, no audio.
- La precisión en el género preferido no mejora (70,9 → 70,4), por lo que la selección fina dentro del género pedido sigue siendo un punto débil.
- Entrenado y evaluado solo con peticiones en inglés y metadatos de Jamendo; el rendimiento en otros idiomas o catálogos no está validado.
- Riesgo de alucinación mitigado en la evaluación (100% sin canciones inventadas en test), pero no garantizado fuera de la distribución de entrenamiento.
- Los datos de entrenamiento tienen licencia CC BY-NC-SA 4.0 (metadatos de MTG-Jamendo) y CC BY-SA 4.0 (peticiones de JAMSessions), lo que puede condicionar el uso comercial del modelo aunque los pesos sean Apache-2.0.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación independiente por parte de la comunidad.
- No se documenta la longitud de contexto efectiva ni el comportamiento con listas de candidatas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gorovuha/halo-dj-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/gorovuha/halo-dj-jamendo-6k
