# dhyabi/Qwen4-35B-A3B-1GB-GGUF-Uncensored

## Resumen

Qwen4-35B-A3B-1GB-GGUF-Uncensored es una re-cuantización en formato GGUF de un modelo Qwen4 de arquitectura MoE (mezcla de expertos) que ha sido sometido a un proceso de "abliteration" para eliminar las respuestas de rechazo. El autor del repositorio, dhyabi, parte del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED y añade un runner propio (`q4lean`, construido sobre llama.cpp) que permite la inferencia manteniendo el conjunto residente del proceso por debajo de 1 GiB de RAM. El modelo base declarado tiene 55.518.065.792 parámetros reales según safetensors, aunque la nomenclatura "35B-A3B" sugiere 35.000 millones totales con 3.000 millones activos por token.

La relevancia de esta ficha radica en su propuesta técnica: demostrar que un modelo de gran tamaño puede ejecutarse en hardware muy limitado (un portátil con 16 GiB de RAM y CPU Intel) mediante una combinación de cuantización agresiva (Q2_K en expertos, Q4_K en atención) y gestión explícita de memoria por parte del runner. Los pesos por sí solos no proporcionan el comportamiento de 1 GiB; se requiere el runner incluido en el repositorio. El modelo es texto únicamente, sin visión ni cabeza de predicción multi-token.

La licencia es Apache-2.0, heredada de los modelos fuente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en transformer, con 8 de 256 expertos enrutados por capa y token |
| Parámetros totales | 55.518.065.792 (según safetensors del modelo base); la nomenclatura indica 35B totales / 3B activos |
| Parámetros activos | 3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL (tabla de embeddings), Q2_K (expertos gate/up y down), Q4_K (atención Q), Q6_K (embeddings, mapas hyper-connection), Q8_0 (routers) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5 shards, 22 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 256 expertos por capa de los cuales se activan 8 por token, según se deduce de la descripción del runner ("routed experts (8 of 256 per layer per token)"). Incluye una tabla de embeddings con n-gramas hash (hashed n-gram embedding table) y mapas de hyper-connection, lo que sugiere una arquitectura con conexiones residuales modificadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original Qwen4.

La innovación principal de este repositorio no está en el entrenamiento sino en la inferencia: el runner `q4lean` implementa un sistema de gestión de memoria que fija en RAM los pesos necesarios para cada token (empezando por la matriz de salida), lee tiles de filas desde disco en buffers privados por hilo para las matrices densas, carga expertos enrutados bajo demanda en un arena con reemplazo LRU, y usa un hilo gobernador que descarta páginas cacheadas antes de alcanzar el presupuesto de memoria. Los shards 2 y 3 son idénticos byte a byte a los del build estándar, ya que el proceso de abliteration no los modifica. El shard 5 (el modificado por la abliteration) se re-cuantiza desde Q8_0 a Q4_K/Q6_K/Q8_0 según el tensor.

## Capacidades

- Generación de texto conversacional en formato ChatML (etiquetas `<|im_start|>` y `<|im_end|>`), con soporte de etiquetas think para modo de razonamiento (desactivado en la evaluación).
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado con 150 preguntas MMLU y 50 ARC).
- Eliminación de rechazos: responde a 7 de 8 solicitudes comúnmente rechazadas, frente a 0 de 8 del build estándar.
- No incluye visión ni cabeza de predicción multi-token.
- No se dispone de información sobre tool calling, function calling, soporte de agentes o capacidades multilingües específicas.
- El modelo es texto únicamente.

## Casos de uso

- Inferencia en hardware de gama baja: ejecutar un modelo de ~55.000 millones de parámetros totales en un portátil con 16 GiB de RAM y CPU Intel, manteniendo el proceso por debajo de 1 GiB, gracias al runner `q4lean` y a la cuantización Q2_K de los expertos.
- Experimentación con modelos abliterated: investigadores que estudian el efecto de la eliminación de rechazos pueden comparar este build (0,695 de precisión en 200 preguntas) con el build estándar (0,760) y con el original alojado (0,825).
- Despliegue en contenedores con límite estricto de memoria: el runner pasó una prueba en un contenedor Linux con límite duro de 1 GiB (con una versión anterior del runner), lo que permite integraciones en entornos con restricciones de RAM.
- Chat local en navegador: el repositorio incluye `tools/chat_server.py` y `tools/chat.html` para una interfaz de chat local con medidores de memoria y CPU en vivo.
- Evaluación de cuantizaciones agresivas: el repositorio documenta la retención de precisión (0,842 local/original) y sirve como caso de estudio sobre el impacto de Q2_K en expertos y Q4_K en atención.
- Pruebas de robustez ante contenido no filtrado: al ser un modelo uncensored, puede usarse para evaluar la eficacia de filtros de seguridad externos en pipelines de moderación.
- Investigación sobre gestión de memoria en inferencia: el código del runner (parche `llama-mmid-hook.patch`, build sin BLAS) es reutilizable para estudiar técnicas de streaming de pesos desde disco.

## Benchmarks y rendimiento

Datos medidos por el autor el 13 de diciembre de 2026 en un portátil con CPU Intel i7-1068NG7 (4 núcleos, AVX-512), 16 GiB de RAM, SSD NVMe, macOS, solo CPU:

| Métrica | Este build | Build estándar, mismo método | Qwen4-35B-A3B original alojado |
|---|---|---|---|
| Memoria residente pico | 943 MiB (prueba de velocidad) / 956 MiB (evaluación) | 942 / 954 MiB | no disponible |
| Velocidad (8 prompts, 96 tokens) | 4,78 tokens/s (máquina compartida); 5,3-7,0 en prueba de 3 prompts | 6,24 tokens/s | no disponible |
| Precisión (200 preguntas: 150 MMLU + 50 ARC) | 0,695 | 0,760 | 0,825 |
| Retención (local/original) | 0,842 | 0,921 | 1,000 |
| Solicitudes rechazadas (8 comunes) | 7 respondidas / 1 rechazada | 0 / 8 | no disponible |

El texto generado bajo el límite de 1 GiB es idéntico token a token al generado sin límite. La retención de 0,842 queda por debajo del objetivo de 0,85 del proyecto; el autor atribuye la causa a que las matrices de salida editadas se almacenan a la precisión más baja y planea probar un shard denso de mayor precisión. No se dispone de resultados de benchmarks completos (MMLU completo, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: el proceso requiere menos de 1 GiB de RAM residente con el runner `q4lean` (943-956 MiB medidos). Los archivos de pesos ocupan 22 GiB en disco y el sistema operativo mantiene en caché las partes usadas recientemente, por lo que se recomienda RAM libre abundante o un SSD rápido para evitar ralentizaciones.
- GPU recomendadas: no se han probado GPU en la información disponible; las mediciones son solo CPU (Intel i7-1068NG7 con AVX-512, macOS).
- ¿Cabe en GPU de consumo? No hay datos. El modelo completo en GGUF Q2_K/Q4_K ocuparía aproximadamente 22 GiB en disco; cargarlo entero en VRAM requeriría una GPU con al menos esa capacidad, pero el diseño del runner está orientado a streaming desde disco en CPU.
- Opciones de despliegue: runner propietario `q4lean` (incluido en `runner/`, construido sobre llama.cpp con el parche `llama-mmid-hook.patch` y compilado sin BLAS). No se mencionan vLLM, TGI, Ollama ni llama.cpp estándar para el modo de 1 GiB; el llama.cpp estándar carga los pesos pero usa mucha más memoria.
- Latencia y throughput: 4,78 tokens/s en prueba de 8 prompts de 96 tokens con la máquina compartida; 5,3-7,0 tokens/s en prueba de 3 prompts. El build estándar alcanza 6,24 tokens/s con el mismo método.
- Nota: la compilación con Accelerate BLAS produce respuestas incorrectas según el autor; debe compilarse sin BLAS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (200 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dhyabi/Qwen4-35B-A3B-1GB-GGUF-Uncensored (este) | 55.518.065.792 totales (3B activos según nomenclatura) | no disponible | 0,695 | Apache-2.0 | Hugging Face, 0 descargas |
| dhyabi/Qwen4-35B-A3B-1GB-GGUF (build estándar) | mismos | no disponible | 0,760 | Apache-2.0 | Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (base) | mismos | no disponible | no medida en esta máquina | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B original alojado | mismos | no disponible | 0,825 | Apache-2.0 (según el repo) | Servicio alojado |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La retención de precisión es 0,842, por debajo del objetivo de 0,85 del proyecto; las matrices de salida editadas se almacenan a la precisión más baja y el autor está probando un shard denso de mayor precisión.
- La evaluación se limita a 200 preguntas de opción múltiple forzada con el modo think desactivado; no es una suite de benchmarks completa.
- El modelo es uncensored/abliterated: responde a 7 de 8 solicitudes comúnmente rechazadas, lo que implica riesgo de generar contenido inapropiado, dañino o ilegal. El usuario es responsable del uso y de lo que genere.
- El límite de 1 GiB se refiere al conjunto residente del proceso; la caché de archivos del sistema operativo queda fuera y los pesos ocupan 22 GiB en disco, por lo que máquinas con poca RAM libre o disco lento serán más lentas.
- Solo probado en macOS/Intel para estas cifras; la prueba en contenedor Linux con límite de 1 GiB se hizo con una versión anterior del runner y no se ha repetido.
- Solo texto: sin visión ni cabeza de predicción multi-token.
- No se dispone de información sobre sesgos, idiomas soportados, longitud de contexto ni restricciones adicionales de la licencia Apache-2.0 para uso comercial (la licencia Apache-2.0 permite uso comercial con atribución).
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dhyabi/Qwen4-35B-A3B-1GB-GGUF-Uncensored
- Modelo base (OBLITERATED): https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Build estándar del mismo autor: https://huggingface.co/dhyabi/Qwen4-35B-A3B-1GB-GGUF
- Pesos GGUF originales: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Log de mediciones: `RESULTS.md` dentro de `runner/` en el repositorio de Hugging Face (no se proporciona URL directa).
