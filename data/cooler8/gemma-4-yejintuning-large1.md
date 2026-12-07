# cooler8/Gemma-4-yejintuning-Large1

## Resumen

Gemma-4-yejintuning-Large1 es un ajuste fino de la familia Gemma 4 orientado a razonamiento en coreano, publicado por el usuario cooler8 en Hugging Face. Se trata de un modelo puramente de texto (`model_type = gemma4_text`, sin la torre de visión del Gemma multimodal original) con 30.697.345.340 parámetros exactos, lo que lo sitúa en el tramo de más de 30.000 millones. Mantiene las 60 capas del modelo base y el ancho completo de MLP (`intermediate_size = 21504`), sin poda, y se distribuye en formato FP8 dinámico mediante `compressed-tensors` en 7 fragmentos que suman 32,12 GB.

El modelo se construye mediante una receta de fusión de capas ("surgical-layer-breed" y "layer-selective-merge") que combina los pesos de atención de `VIDraft/JGOS-31B-Think` con un injerto selectivo de las capas MLP de `FINAL-Bench/JGOS-31B-Citizen-R` en las capas superiores. Sobre esa base se aplica un LoRA de ajuste entrenado únicamente sobre turnos de asistente con trazas de razonamiento coreanas verificadas, parcialmente destiladas de `ActionPower/ActionPower-ELLI-v3`, y se restaura la etiqueta nativa de pensamiento del template canónico de Gemma 4 con `enable_thinking` activado por defecto.

Su relevancia es doble: por un lado, demuestra una técnica de composición de modelos (mezcla a nivel de capas y de tipos de bloque) aplicada a un modelo de 31B; por otro, ofrece una alternativa de pesos abiertos (Apache-2.0) especializada en coreano con modo de razonamiento explícito, evaluada internamente contra un checkpoint hermano de menos de 30B con resultados muy próximos en el conjunto de pruebas coreano `eval8`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma4ForCausalLM`, `model_type = gemma4_text`), sin torre de visión |
| Parametros totales | 30.697.345.340 (30,6973B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `max_model_len=16384` en vLLM |
| Tipos de cuantizacion | FP8 dinámico (`compressed-tensors`); no se documentan otras variantes publicadas |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8, 7 fragmentos, 32,12 GB); repo de 32,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Gemma 4 en su variante exclusivamente textual: se ha eliminado la torre de visión del modelo multimodal original. Conserva las 60 capas y el ancho completo de MLP (`intermediate_size = 21504`), sin poda, lo que explica que supere los 30.000 millones de parámetros. La receta de construcción es una fusión por capas: la atención completa proviene de `VIDraft/JGOS-31B-Think`, mientras que las capas MLP de las capas superiores se injertan desde `FINAL-Bench/JGOS-31B-Citizen-R` mediante un procedimiento denominado "surgical graft" a ancho completo. Sobre esa base se aplica un LoRA de ajuste solo sobre turnos de asistente, entrenado con trazas de razonamiento coreanas verificadas y parcialmente destiladas de `ActionPower/ActionPower-ELLI-v3`, fusionado con una escala selectiva por capas ("candidate A").

El autor no divulga la composición, el tamaño ni la construcción de los datos de entrenamiento, ni el calendario de injerto y fusión, que se declaran propietarios. Sí se documenta un cribado de descontaminación con 0 coincidencias sobre un índice de 1.170.030 entradas de 13-gramos que cubre 14 benchmarks coreanos e ingleses (tanto prompts como respuestas de entrenamiento). El template de chat es el canónico de Google Gemma 4, con `enable_thinking` por defecto en `true`, y se restaura la etiqueta nativa de pensamiento (`<|channel>thought`). No se mencionan datos sobre RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con modo de razonamiento explícito (etiquetas think) activado por defecto.
- Razonamiento multi-paso: el modelo produce trazas de pensamiento antes de la respuesta final, con una tasa de apertura de pensamiento (`think_open_rate`) de 1,000 en la pantalla interna.
- Comprensión y generación en coreano de nivel avanzado, con resultados destacados en pruebas específicas de sintaxis, morfología y conocimiento cultural coreano (KMMLU-Pro, CLIcK, Com2-Ko, Ko-MuSR, KoBALT).
- Seguimiento de instrucciones en coreano (IFEval-Ko), con puntuaciones estrictas cercanas a 0,89 en la pantalla interna.
- Capacidad de razonamiento matemático simbólico en coreano evaluada mediante Ko-MuSR.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni de visión, audio u otras modalidades (la torre de visión se ha eliminado explícitamente).
- Capacidades multilingües limitadas a coreano e inglés según los metadatos del modelo.

## Casos de uso

- Asistencia y atención al cliente en coreano: el modelo gestiona conversaciones multi-turno con contexto de hasta 16.384 tokens en la configuración de vLLM del ejemplo, lo que permite mantener historiales largos de interacción sin perder el hilo.
- Generación de respuestas con razonamiento auditable: al activar `enable_thinking`, el modelo emite trazas de pensamiento que pueden registrarse para revisión humana en dominios regulados (finanzas, legal, sanidad) donde se exige justificar la respuesta.
- Evaluación y tutoría lingüística en coreano: sus buenos resultados en KMMLU-Pro y CLIcK lo hacen adecuado para generar preguntas de examen, explicaciones gramaticales y correcciones de estilo en coreano.
- Procesamiento de documentación técnica coreana: resumen y extracción de información de manuales, contratos o informes largos aprovechando la ventana de contexto extendida y el conocimiento del dominio coreano.
- Investigación en composición de modelos: sirve como caso de estudio reproducible de las técnicas "surgical-layer-breed" y "layer-selective-merge" para investigadores que estudien la fusión de checkpoints de la misma familia.
- Despliegue en infraestructura con FP8: al publicarse en FP8 dinámico con `compressed-tensors`, puede servirse en GPUs con soporte de FP8 (H100, L40S) reduciendo el coste de memoria frente a BF16, lo que abarata el servicio en producción.
- Generación de datos sintéticos en coreano: útil como generador de trazas de razonamiento para destilar modelos más pequeños, dado su modo de pensamiento explícito y su licencia permisiva.

## Benchmarks y rendimiento

Los únicos datos disponibles son de una pantalla interna pareada del autor sobre 1.770 elementos de su suite `eval8`, comparando con el checkpoint hermano `Gemma-4-yejintuning10` (<30B) sobre los mismos elementos, con `enable_thinking=True`, `max_tokens=8192` y `temperature=0.0`. El autor advierte que sus estimaciones locales `kai5` y `kai7` corren unos puntos por encima de las puntuaciones oficiales del leaderboard.

| Eje | Este modelo | Gemma-4-yejintuning10 (<30B) | Diferencia |
|---|---|---|---|
| KMMLU-Pro (subconjunto) | 0,7989 | 0,7932 | +0,0057 |
| CLIcK (subconjunto) | 0,9524 | 0,9574 | -0,0050 |
| Ko-MuSR (subconjunto) | 0,8120 | 0,8240 | -0,0120 |
| Com2-Ko (subconjunto) | 0,7840 | 0,7680 | +0,0160 |
| KoBALT (175 elementos, estricto) | 0,7029 | 0,7143 | -0,0114 |
| IFEval-Ko (342 prompts, estricto) | 0,8918 | 0,9006 | -0,0088 |
| IFEval-Ko mean4 | 0,9083 | 0,9189 | -0,0106 |
| defense3_sum (KP+CL+CO) | 2,5353 | 2,5186 | +0,0167 |
| kai5 (estimación Common-5) | 0,6831 | 0,6821 | +0,0010 |
| kai7_strict | 0,7157 | 0,7179 | -0,0022 |
| kai7_mean4 | 0,7181 | 0,7205 | -0,0024 |
| think_open_rate | 1,000 | 1,0000 | — |

No se han publicado resultados de benchmarks oficiales del leaderboard para este checkpoint en la información disponible; el autor indica que la ejecución completa de `eval8` no se realizó para esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 32,12 GB, por lo que se necesitan al menos 33-36 GB de VRAM solo para los pesos; con caché KV para 16.384 tokens de contexto, el requisito práctico sube a 40-48 GB según el lote.
- GPU recomendadas: H100 (80 GB), H200, L40S (48 GB) o A100 (80 GB) para FP8 nativo; en A100 (40 GB) el margen es muy ajustado y puede requerir tensor parallelism.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con FP8; requeriría cuantización adicional a 4 bits (no publicada) para aproximarse, y aun así el contexto sería muy limitado.
- Opciones de despliegue: vLLM (soportado según el ejemplo de la model card, con `max_model_len` configurable y `gpu_memory_utilization`), y en principio cualquier runtime compatible con `compressed-tensors` FP8; no se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-yejintuning-Large1 | 30,7B | no disponible (ejemplo a 16.384) | Coreano + razonamiento, FP8 | Apache-2.0 | Hugging Face (cooler8) |
| Gemma-4-yejintuning10 | <30B | no disponible | Coreano + razonamiento | Apache-2.0 (según la información disponible) | Hugging Face (mismo autor) |
| google/gemma-4-31B-it | 31B (aproximado) | no disponible | Multimodal generalista | Términos de Gemma | Hugging Face (Google) |
| ActionPower/ActionPower-ELLI-v3 | no disponible | no disponible | Coreano, base de destilación | Apache-2.0 | Hugging Face |

La comparación cuantitativa disponible se limita al checkpoint hermano `Gemma-4-yejintuning10`, sobre el que este modelo gana en KMMLU-Pro, Com2-Ko y `defense3_sum`, pero pierde ligeramente en CLIcK, Ko-MuSR, KoBALT e IFEval-Ko, con un `kai7_strict` de 0,7157 frente a 0,7179. No se dispone de datos comparativos con el Gemma 4 original ni con otros modelos coreanos de la misma escala en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al estar entrenado principalmente con trazas coreanas, puede presentar sesgos culturales o lingüísticos propios de ese corpus.
- Riesgo de alucinación inherente a los modelos generativos; el modo de pensamiento explícito no garantiza la veracidad de las trazas.
- Cobertura idiomática limitada a coreano e inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será inferior.
- La longitud de contexto no se declara en la model card; el valor de 16.384 del ejemplo es una configuración de despliegue, no una especificación confirmada del modelo.
- La receta de entrenamiento, la composición de datos y los calendarios de injerto y fusión son propietarios y no divulgados, lo que dificulta la reproducibilidad y la auditoría del ajuste.
- El autor advierte que sus estimaciones internas `kai5` y `kai7` corren por encima de las puntuaciones oficiales del leaderboard, por lo que los números de la tabla no deben compararse directamente con resultados oficiales de terceros.
- Aunque la licencia es Apache-2.0, el modelo deriva de `google/gemma-4-31B-it`; conviene revisar los términos de uso de Gemma para uso comercial y atribución, y el autor declara no estar afiliado ni respaldado por Google.
- El checkpoint se publica únicamente en FP8, lo que limita su despliegue en hardware sin soporte de FP8 y puede introducir una ligera pérdida de calidad frente a BF16.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning-Large1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo base (atención): https://huggingface.co/VIDraft/JGOS-31B-Think
- Modelo base (MLP): https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
- Modelo base (destilación): https://huggingface.co/ActionPower/ActionPower-ELLI-v3
