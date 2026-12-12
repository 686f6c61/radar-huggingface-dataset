# HemmingwayAI/Astrea-R8-Chat-9B

## Resumen

Astrea-R8-Chat-9B es un modelo de lenguaje de 9.409.813.744 parámetros desarrollado por HemmingwayAI (bajo la marca Altworld), afinado a partir de Qwen/Qwen3.5-9B. Está especializado en escritura creativa conversacional: ficción, narrativa interactiva y roleplay. Su propuesta central es producir prosa que "suene escrita por una persona", manteniendo la coherencia interna de la historia (grounding) y respetando la longitud solicitada. Es relevante porque, según la model card, supera en calidad de escritura a modelos especializados de 12B con tres mil millones de parámetros menos, lo que se traduce en menor coste de servicio y despliegue en hardware más modesto.

El modelo hereda la pipeline `image-text-to-text` de su base Qwen3.5-9B, aunque la model card no documenta capacidades de visión ni se publican detalles sobre el entrenamiento. La ficha se limita a los datos disponibles: arquitectura derivada de Qwen3.5, licencia Apache-2.0, idioma inglés y un conjunto de métricas propietarias (Altworldbench) que el autor publica para posicionar el modelo frente a alternativas de escritura creativa.

La relevancia actual radica en su licencia permisiva (Apache-2.0), su tamaño contenido (9B) y su disponibilidad tanto en pesos abiertos como mediante API compatible con OpenAI. No obstante, la ausencia de benchmarks estándar (MMLU, HumanEval, GSM8K) y de documentación técnica sobre el entrenamiento limita la evaluación rigurosa fuera del nicho de escritura creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (también `transformers`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-9B, por lo que comparte la arquitectura base de la familia Qwen3.5, de la que la model card no ofrece detalles (número de capas, atención, uso de MoE, etc.). El pipeline declarado es `image-text-to-text`, lo que sugiere que la base admite entradas multimodales imagen-texto, aunque la model card de Astrea no documenta ni demuestra capacidades de visión.

No se publica información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o similar. La model card únicamente describe el objetivo del afinado (escritura creativa conversacional) y presenta métricas propias de evaluación (Altworldbench). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Toda la información técnica adicional debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional orientada a escritura creativa: ficción, narrativa interactiva y roleplay.
- Coherencia narrativa ("grounding"): mantiene el estado de la historia (objetos, hechos, personajes) a lo largo de la conversación, según las métricas del autor.
- Control de longitud: respeta la extensión solicitada en el 93 % de los casos según Altworldbench.
- Estilo humano: reducción de muletillas y clichés típicos de prosa generada por IA (2,5 por cada mil palabras según el autor).
- Conversación multi-turno: diseñado para diálogo ("You say something, it answers back").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no documentadas; pese al pipeline `image-text-to-text`, la model card no describe visión.

## Casos de uso

- Narrativa interactiva y ficción por capítulos: el modelo mantiene el estado de la historia (objetos, heridas, decisiones previas) gracias a su métrica de grounding, lo que lo hace adecuado para seriales largos donde la consistencia es crítica.
- Roleplay y juegos de texto: su entrenamiento conversacional y su control de tono permiten sostener personajes con motivaciones coherentes a lo largo de sesiones multi-turno.
- Generación de borradores de relato corto: útil para autores que necesitan un primer borrador con voz propia y pocas muletillas, reduciendo la edición posterior.
- Asistencia a guionistas y escritores de worldbuilding: puede generar escenas a partir de indicaciones de escena y acción, como muestran los ejemplos de la model card.
- Prototipado de experiencias conversacionales en productos de entretenimiento: al ser Apache-2.0 y 9B, puede desplegarse localmente para demos y pruebas de concepto sin coste de API.
- Fine-tuning adicional para dominios narrativos concretos (por ejemplo, ficción histórica o ciencia ficción): su tamaño contenido y licencia permisiva facilitan el ajuste con datasets propios.
- Servicio de escritura creativa vía API compatible con OpenAI: el autor ofrece endpoint propio, lo que permite integrarlo en aplicaciones existentes sin cambiar de SDK.

## Benchmarks y rendimiento

Los únicos datos publicados son los de Altworldbench, un benchmark propietario del autor. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de la comunidad.

| Métrica (Altworldbench) | Astrea 9B | Rocinante-X 12B | Wayfarer-2 12B | Muse | Violet Lotus |
|---|---:|---:|---:|---:|---:|
| Elo calidad global | 1114 | 1097 | 1045 | no disponible | no disponible |
| Victorias cara a cara vs rival | 52 % vs Rocinante-X; 65 % vs Wayfarer-2 | — | — | — | — |
| Muletillas IA por 1000 palabras (menor mejor) | 2,5 | 8,1 | 8,3 | 8,8 | 12,8 |
| Coherencia narrativa (sobre 100) | 73 | 44 | 61 | 64 | 68 |
| Respeta longitud solicitada (%) | 93 | 88 | 78 | 25 | 83 |

Los rivales son modelos abiertos de 12B especializados en escritura creativa, según el autor. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 9,4B en safetensors, en FP16 requeriría aproximadamente 19 GB de VRAM; en cuantización de 8 bits, unos 10 GB; en 4 bits, unos 6 GB. Estas cifras son estimaciones genéricas y no provienen de la model card.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) podría alojar el modelo en FP16; GPUs de 16 GB requerirían cuantización.
- ¿Cabe en consumer GPU? Probablemente sí en GPUs de 24 GB en FP16 y en GPUs de 8-12 GB con cuantización, aunque no hay confirmación oficial ni pesos GGUF publicados en el repo.
- Opciones de despliegue: `transformers` (soporte declarado); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible. El autor ofrece API compatible con OpenAI y servicio en la nube (Hemmingway Cloud).
- Latencia y throughput: no disponibles para inferencia local. El autor menciona 1.500 tok/s para un modelo distinto (`qwen4-35b`) en su nube, no para Astrea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Astrea-R8-Chat-9B | 9,4B | no disponible | Apache-2.0 | Escritura creativa conversacional | Pesos en HF + API |
| Rocinante-X 12B | 12B | no disponible | no disponible | Escritura creativa | no disponible |
| Wayfarer-2 12B | 12B | no disponible | no disponible | Escritura creativa | no disponible |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible | Modelo general | Pesos en HF |

La comparativa se limita a los datos que el autor publica en Altworldbench; no se dispone de información independiente sobre los rivales ni sobre el modelo base en la información proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el uso en castellano u otros idiomas no está garantizado.
- No se documentan sesgos conocidos, pero al ser un fine-tune de un modelo general, puede heredar sesgos de su base.
- Riesgo de alucinación: no evaluado con benchmarks estándar; en ficción, la "invención" es parte del diseño, pero en usos factuales no hay garantías.
- Los benchmarks son propietarios (Altworldbench) y publicados por el propio autor, sin validación externa; deben interpretarse con cautela.
- No se documentan detalles de entrenamiento, contexto máximo ni cuantizaciones soportadas, lo que dificulta la planificación de despliegue en producción.
- Aunque la licencia es Apache-2.0 (permite uso comercial), conviene revisar las condiciones de la API y de la nube del autor si se usa su servicio.
- El pipeline `image-text-to-text` sugiere multimodalidad en la base, pero la model card no la demuestra; no asumir capacidades de visión.
- El modelo está optimizado para escritura creativa; su rendimiento en tareas de código, matemáticas o razonamiento lógico no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HemmingwayAI/Astrea-R8-Chat-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Chat de prueba: https://chat.altworld.io
- Documentación de la API: https://astrea.altworld.io/docs/
- Obtención de API key: https://altworld.io/developer
- Hemmingway Cloud: https://cloud.hemmingway.io/
- Benchmarks del autor: https://cloud.hemmingway.io/benchmarks/
- Página del modelo qwen4-35b FP8: https://cloud.hemmingway.io/models/qwen4-35b-fp8/
