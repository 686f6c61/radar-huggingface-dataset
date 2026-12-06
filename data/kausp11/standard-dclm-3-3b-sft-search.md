# Kausp11/standard-dclm-3.3b-sft-search

## Resumen

Standard 3.3B (DCLM-Edu), search fine-tuned, es un modelo de lenguaje de tipo decoder-only desarrollado por el usuario Kausp11 como modelo de comparación (baseline) frente a QueryLM. Se trata del modelo base `Kausp11/standard-dclm-3.3b`, entrenado sobre texto plano, tras un ajuste fino supervisado de una época con el mismo conjunto de datos de conversaciones que su modelo pareado, pero sin haber visto nunca bloques de búsqueda durante el preentrenamiento. Su propósito es servir de referencia controlada para medir el efecto de la arquitectura QueryLM en tareas de búsqueda aumentada.

El modelo emplea una arquitectura estilo nanochat con 32 capas, anchura 2.816, 22 cabezas de atención, dimensión de cabeza 128, feed-forward de 11.264 y una ventana de contexto de 4.095 tokens. El repositorio reporta 3.322,3 millones de parámetros, aunque el almacenamiento en safetensors asciende a 5.539,7 millones, incluyendo embeddings de valor. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

La relevancia de esta ficha radica en que documenta un modelo de investigación con un formato explícito de bloques de búsqueda (`<WEB_QUERY>`, `</WEB_QUERY>`, `<WEB_RESPONSE>`, `</WEB_RESPONSE>`) que el llamante debe rellenar con su propio recuperador. Es un caso práctico de integración de recuperación externa en un modelo pequeño, con requisitos de despliegue moderados y un pipeline de generación claramente especificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo nanochat (transformer) |
| Parámetros totales | 3.322,3 M reportados; 5.539,7 M almacenados (incluye embeddings de valor) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.095 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (3 archivos, repo de 11,1 GB) |

Datos arquitectónicos adicionales: 32 capas, anchura 2.816, 22 cabezas, dimensión de cabeza 128, feed-forward 11.264. Tokenizer SmolLM2 ampliado con cuatro tokens especiales (vocabulario 49.156).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo nanochat, con 32 capas y atención multi-cabeza de 22 cabezas con dimensión 128. El modelo se carga mediante `transformers` con `trust_remote_code=True`, ya que el repositorio incluye `modeling_nanochat.py`. El tokenizer parte del de SmolLM2 y añade cuatro tokens de control para el bloque de búsqueda: `<WEB_QUERY>` (id 49152), `</WEB_QUERY>` (49153), `<WEB_RESPONSE>` (49154) y `</WEB_RESPONSE>` (49155).

El preentrenamiento se realizó sobre DCLM-Edu como texto plano, sin bloques de búsqueda ni anotación, con más texto documental que el modelo QueryLM pareado para igualar el cómputo. Se usó el optimizador Muon para pesos matriciales (LR pico 0,02828) y AdamW para embeddings y cabeza de salida, con lotes de 256 secuencias de 4.095 tokens (1.048.320 tokens por actualización), 40 pasos de calentamiento, programación constante y decaimiento lineal hasta el 5 % del pico. El presupuesto total fue de 95.172 actualizaciones, 99,8 mil millones de tokens (unos 34,6 mil millones correspondientes a una segunda pasada sobre documentos ya vistos) y 2,35e21 FLOPs en bf16. El ajuste fino reanuda desde el checkpoint de preentrenamiento con su estado de optimizador, 33 actualizaciones de 256 secuencias (una época), tasas de aprendizaje 0,8x las picos del preentrenamiento, constantes la primera mitad y luego lineales a cero, idénticas al modelo QueryLM pareado. Los datos de ajuste fino son aproximadamente 53.000 conversaciones usuario-asistente, de las cuales el 21 % incluyen bloques de búsqueda al inicio de una frase en los turnos del asistente.

## Capacidades

- Generación de texto en inglés con formato de chat en texto plano (`System:`, `User:`, `Assistant:`, turnos separados por línea en blanco); no hay plantilla de chat, por lo que `apply_chat_template` no aplica.
- Emisión de consultas de búsqueda dentro del bloque `<WEB_QUERY>...</WEB_QUERY>` para que el llamante las ejecute contra su propio recuperador.
- Consumo de pasajes recuperados dentro de `<WEB_RESPONSE>...</WEB_RESPONSE>` y continuación de la respuesta a partir de ellos.
- Razonamiento multi-turno limitado por la ventana de 4.095 tokens.
- No se documentan capacidades de tool calling genérico, agentes autónomos, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Respuesta a preguntas con recuperación externa: el modelo genera una consulta, el llamante ejecuta un recuperador (BM25, API de búsqueda web) e inserta el pasaje; el modelo redacta la respuesta final. Adecuado por su formato explícito de bloques y su ventana de 4.095 tokens.
- Evaluación controlada de arquitecturas de búsqueda: al ser el baseline sin exposición previa a bloques de búsqueda, permite medir el efecto de QueryLM en las mismas condiciones de cómputo y datos de ajuste fino.
- Asistentes conversacionales de dominio acotado: con 53.000 conversaciones de ajuste fino y formato de chat simple, puede integrarse en flujos de atención al cliente de baja latencia en inglés.
- Generación de resúmenes condicionados a documentos: insertando el documento como pasaje recuperado, el modelo puede producir respuestas extractivas o sintéticas sobre el contenido.
- Prototipado de pipelines RAG en investigación: su tamaño (3,3 B reportados) y licencia Apache 2.0 permiten experimentar sin restricciones comerciales.
- Docencia y reproducibilidad: el repositorio incluye el script de uso completo y los identificadores de checkpoint, lo que facilita replicar experimentos de búsqueda aumentada.
- Comparación de tokenizers y formatos de bloque: útil para estudiar cómo un modelo sin preentrenamiento en bloques de búsqueda aprende a usarlos solo en el ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 11 GB para los 5.539,7 M parámetros almacenados, más overhead de activaciones y caché KV para 4.095 tokens.
- En cuantización de 8 bits: aproximadamente 5,5-6 GB; en 4 bits: aproximadamente 3-3,5 GB (estimación a partir del número de parámetros; no se documentan cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en tarjetas de 8-12 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por `modeling_nanochat.py`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de la model card se ejecutó en CPU con bfloat16, torch 2.8.0 y transformers 4.56.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Standard 3.3B (DCLM-Edu), search fine-tuned | 3.322,3 M reportados (5.539,7 M almacenados) | 4.095 | Apache 2.0 | Baseline sin bloques de búsqueda en preentrenamiento |
| QueryLM DCLM-3.3B SFT search (`Kausp11/querylm-dclm-3.3b-sft-search`) | Mismo cómputo y arquitectura | 4.095 | No disponible en la información | Preentrenado con bloques de búsqueda |
| Standard DCLM-3.3B (`Kausp11/standard-dclm-3.3b`) | 3,3 B | 4.095 | No disponible en la información | Modelo base sin ajuste fino de búsqueda |

## Limitaciones y advertencias

- El modelo nunca vio bloques de búsqueda durante el preentrenamiento; los encuentra por primera vez en el ajuste fino, lo que puede limitar la calidad de las consultas generadas frente al modelo QueryLM pareado.
- Ventana de contexto de solo 4.095 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo inglés declarado; no se garantiza calidad en otros idiomas.
- No hay plantilla de chat: el formato es texto plano con prefijos `System:`, `User:` y `Assistant:`, lo que exige implementar el formateo manualmente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; se recomienda fijar `revision=` a un commit revisado.
- Riesgo de alucinación inherente a modelos de este tamaño; el ejemplo de la model card usa un pasaje fijo y no demuestra precisión real.
- No se documentan sesgos específicos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte.
- El número de descargas (107) y likes (0) indica adopción muy limitada; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kausp11/standard-dclm-3.3b-sft-search
- Modelo base: https://huggingface.co/Kausp11/standard-dclm-3.3b
- Modelo pareado QueryLM: https://huggingface.co/Kausp11/querylm-dclm-3.3b-sft-search
- Dataset de ajuste fino: https://huggingface.co/datasets/Kausp11/querylm-search-sft-data
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Paper referenciado (arXiv): https://arxiv.org/abs/2611.26809
- Código nanochat (commit upstream `92d63d4`): no disponible como enlace directo en la información proporcionada.
