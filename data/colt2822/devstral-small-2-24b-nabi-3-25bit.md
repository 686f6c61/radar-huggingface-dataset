# colt2822/Devstral-Small-2-24B-NABI-3.25bit

## Resumen

Devstral Small 2 24B NaBi 3.25-bit es una conversión cuantizada del modelo Devstral-Small-2-24B-Instruct-2512 de Mistral AI, publicada por el usuario colt2822. Devstral Small 2 es un modelo orientado a código y agentes de programación, con 24.000 millones de parámetros y una arquitectura de 40 capas con 5.120 dimensiones ocultas y 8 cabezas KV. Esta versión elimina el codificador de visión del modelo original y comprime los pesos a 3,25 bits por parámetro en el formato propietario NaBi.

El repositorio ocupa 10,1 GB y está pensado para ejecutarse en tarjetas de gama de consumo: el autor reporta 15.225 MiB de memoria pico en una RTX 4090 con una caché KV de 32.768 tokens. La declaración de posiciones asciende a 393.216, aunque solo se ha validado hasta 32.000. Todo apunta a una orientación hacia el despliegue local de un modelo de codificación de tamaño medio, pero con una restricción crítica: ninguna versión pública del motor NaBi puede cargarlo todavía.

La relevancia del proyecto radica en la compactación de un modelo de 24B de categoría agentica para hardware consumer, a costa de una pérdida de fidelidad numérica no cuantificada frente al modelo base. El propietario del repositorio es un particular sin historial de publicaciones, y el modelo aparece sin descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Devstral Small 2 (transformer); conversión cuantizada NaBi v3 |
| Parámetros totales | 24.000 millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 393.216 posiciones declaradas; probado hasta 32.000 |
| Tipos de cuantización | 3,25 bits por peso en las proyecciones; embeddings en Q4_0; cabeza de salida en Q8_0; activaciones en INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NaBi v3 (`.nabi`), más ficheros de tokenizador de Hugging Face sin modificar |
| Tamaño del repositorio | 10,1 GB (modelo: 10,12 GB) |
| SHA-256 del modelo | e8e2f24c1c6f13121ca3cf25f3ac5609a2770083be1f43acaab77dcd056fa0ab |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Devstral Small 2 24B Instruct, de Mistral AI, con 40 capas, 5.120 dimensiones ocultas y 8 cabezas KV. La conversión a NaBi modifica la precisión y el diseño de los pesos, y elimina el codificador de visión original; se conserva la posición de codificación en campos YaRN propios y escala de queries. El autor no documenta cómo se realizó la cuantización (calibración, algoritmo, datos de ajuste) ni los detalles del procedimiento original de entrenamiento (tokens, composición del dataset, RLHF o DPO), porque el repositorio solo reproduce la model card del base model de forma parcial.

El SHA-256 y los checksums en `SHA256SUMS` permiten verificar la integridad. El tokenizador y la plantilla de chat (`tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `generation_config.json`) son copias sin modificar del modelo original, lo que sugiere que se mantienen las convenciones de prompting del upstream, incluida la etiqueta `[INST]` que el autor menciona en su evaluación.

## Capacidades

- Generación de texto y código en el ámbito de Devstral Small 2: el autor reporta coherencia en las respuestas y aciertos parciales en correcciones de código (por ejemplo, búsqueda binaria, caché LRU, inversión de listas en C).
- Soporte para conversaciones con plantilla de chat heredada del modelo base (etiqueta `[INST]` sin system prompt en la evaluación reportada).
- Razonamiento sobre código: el autor no documenta tool calling, function calling ni capacidades de agente en esta conversión concreta.
- Sin capacidades de visión: el codificador visual del modelo original se deja fuera en esta conversión.
- Capacidades multilingües no documentadas en esta ficha.
- No existe un modo thinking documentado en esta conversión.

## Casos de uso

- Asistente de programación en local: con 10,12 GB de pesos y unos 15 GB de VRAM total en una RTX 4090 con caché KV de 32K tokens, puede integrarse en un IDE o terminal para sugerencias de código y correcciones, siempre revisando la salida.
- Generación de código en pipelines de desarrollo: el autor reporta 84,1 % en HumanEval (138/164) con prompting greedy y sin system prompt, lo que permite usarlo en etapas de borrador y verificación automática, con revisión humana posterior.
- Análisis de repositorios con contexto largo: la ventana declarada de 393.216 tokens y la prueba de 30.098 tokens con tres códigos ocultos recuperados sugieren viabilidad para búsquedas sobre código cuando se valide el motor.
- Chat técnico multi-turno: la orientación conversational y la coherencia reportada permiten conversaciones cortas a 84-87 tokens por segundo sin borradores en la RTX 4090.
- Experimentación en motores de inferencia alternativos: el repositorio sirve como banco de pruebas para quien desarrolle soporte de YaRN y query scaling en NaBi, dado que el autor lo menciona como material de una rama en desarrollo.
- Cuantización comparada: útil para estudios de degradación por cuantización frente al modelo base, si se dispone de un harness que ejecute ambos modelos con el mismo protocolo.
- Despliegue en hardware de gama alta con restricciones de memoria: en servidores con GPUs de mayor capacidad se podría ampliar la ventana de contexto, pero sin las métricas del autor no puede cuantificarse el rendimiento.
- Exploración de código para lenguajes concretos: el autor documenta aciertos y fallos en C y en estructuras de datos clásicas, lo que permite usar el modelo en generación de utilidades pequeñas con revisión.

## Benchmarks y rendimiento

Resultados reportados por el autor para esta conversión, sobre una única RTX 4090, motor de desarrollo, caché KV en FP16, decodificación greedy y medianas de tres ejecuciones sobre WikiText:

| Prompt | Prefill (tokens/s) | Decode (tokens/s) | Decode con prompt lookup (tokens/s) |
|---|---:|---:|---:|
| 4K | 1.325 | 79 | 152 |
| 32K | 894 | 53 | 81 |

- Chat corto sin borradores: 84-87 tokens/s.
- Memoria pico de la tarjeta completa: 15.225 MiB con caché KV de 32.768 tokens; 10.354 MiB con 4.096.
- Prompt lookup produjo los mismos tokens que la decodificación greedy en las 14 comparaciones realizadas.
- HumanEval: 138/164 (84,1 %) con un intento greedy por problema y prompt `[INST]` sin system prompt.
- No se ejecutó el modelo original con el mismo harness, por lo que no se cuantifica la pérdida atribuible a la cuantización.
- Prueba de recuperación en contexto: un prompt de 30.098 tokens con tres códigos ocultos devolvió los tres.

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,12 GB solo de pesos; 10.354 MiB de pico con caché KV de 4.096 tokens y 15.225 MiB con 32.768 tokens según la medición del autor en una RTX 4090.
- GPU recomendadas: RTX 4090 (medido por el autor); cualquier GPU con 16 GB o más de VRAM debería poder albergar el modelo con ventanas moderadas, aunque no hay mediciones en otras tarjetas; para contextos amplios se recomienda 24 GB o más.
- Cabida en GPU de consumo: sí, en una RTX 4090 con caché KV de 32K tokens según los datos reportados.
- Opciones de despliegue: únicamente NaBi, y solo en versiones en desarrollo con soporte de posiciones YaRN y query scaling. Transformers, vLLM y llama.cpp no pueden cargar el formato `.nabi`.
- Latencia y throughput: prefill de 1.325 tokens/s a 4K y 894 tokens/s a 32K; decode de 79 y 53 tokens/s respectivamente; 84-87 tokens/s en chat corto; hasta 152 tokens/s con prompt lookup a 4K.
- Descarga y verificación: `hf download colt2822/Devstral-Small-2-24B-NABI-3.25bit --local-dir models/devstral` y `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y licencia | Disponibilidad |
|---|---|---|---|---|
| Devstral-Small-2-24B-NABI-3.25bit (este) | 24B | 393.216 declarados, 32.000 probados | NaBi v3, Apache 2.0 | Motor NaBi en rama de desarrollo; no carga en Transformers, vLLM ni llama.cpp |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | 24B | No disponible en la ficha | Pesos originales de Mistral, Apache 2.0 | Público en Hugging Face |
| Otras cuantizaciones de Devstral Small 2 (GGUF, cuantizada a 3-4 bits) | 24B | Igual que el modelo base | GGUF, Apache 2.0 | No verificado en la información disponible |

La comparación con alternativas de la misma categoría (modelos de código de 20-30B) no se puede completar con los datos disponibles: no hay cifras de benchmarks equivalentes ni confirmación de que otros cuantizadores de Devstral Small 2 estén publicados en el formato que se está consultando.

## Limitaciones y advertencias

- Ninguna versión pública del motor NaBi, ni siquiera la v0.5.0, puede ejecutar este fichero: el motor lo rechaza con "unknown flags" por carecer de soporte para posiciones YaRN y query scaling. Transformers, vLLM y llama.cpp tampoco lo cargan.
- La cuantización a 3,25 bits puede degradar la calidad frente al modelo base; el autor no ha medido esa pérdida con el mismo harness.
- La fiabilidad del código no está garantizada: en una comprobación de seis respuestas, dos correcciones de búsqueda binaria aprobaron, una caché LRU falló el desalojo en un caso y una inversión de listas en C perdió la cabeza nueva en un caso. Hay que revisar toda la salida.
- El codificador de visión del modelo original se ha eliminado, por lo que no hay capacidades multimodales.
- El contexto declarado (393.216 posiciones) no está probado más allá de 32.000 tokens; cualquier uso por encima de ese umbral es no validado.
- Los idiomas soportados no están documentados en esta conversión.
- La autoría es de un particular (colt2822) sin descargas ni valoraciones: no hay garantía de mantenimiento, actualizaciones ni soporte.
- La licencia Apache 2.0 del modelo original se conserva, pero la conversión no ha sido auditada por Mistral AI.
- El prompt lookup, aunque reporta aceleración de hasta casi 2x a 4K, depende de la repetición del texto y produce los mismos tokens que la decodificación greedy en las 14 pruebas realizadas.
- La ventana de contexto declarada tan amplia con 40 capas y 8 KV heads a FP16 implica un consumo de memoria KV considerable; en tarjetas de 24 GB puede no caber a contextos máximos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colt2822/Devstral-Small-2-24B-NABI-3.25bit
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Revisión del modelo base citada: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512/tree/d9ff3a2e073c5593f4d4fef4513eb067e862839f
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
