# mradermacher/New-Order-24B-GGUF

## Resumen

New-Order-24B-GGUF es la colección de cuantizaciones en formato GGUF del modelo New-Order-24B, publicado por el usuario mradermacher a partir del modelo base Sorihon/New-Order-24B. Se trata de un modelo de lenguaje de 23.572.403.200 parámetros (aproximadamente 23,6 mil millones) orientado a conversación en inglés, cuyo origen es un merge de modelos realizado con mergekit, según las etiquetas del repositorio.

El repositorio no aporta información sobre la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni la licencia del modelo original. La contribución de mradermacher consiste en ofrecer versiones cuantizadas estáticas (Q2_K hasta Q8_0, además de IQ4_XS) que reducen el peso de 161,4 GB del repositorio completo a ficheros individuales de entre 9,0 GB y 25,2 GB, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados.

Su relevancia práctica radica en que facilita el despliegue local de un modelo de ~24B en GPUs de gama alta para consumidores o en configuraciones con offload a CPU, algo inviable con los pesos en precisión completa. La información disponible es escasa: no hay model card del modelo base, ni benchmarks, ni especificaciones de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base generado con mergekit; arquitectura interna no especificada) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); versiones ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo principal); el modelo base en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Sorihon/New-Order-24B. Las etiquetas del repositorio indican que el modelo se creó mediante mergekit, una herramienta de fusión de pesos de modelos existentes, por lo que se trata de un merge de checkpoints y no de un entrenamiento desde cero. No se especifica el método de fusión (SLERP, TIES, DARE, etc.), ni los modelos de origen, ni el número de tokens de entrenamiento o ajuste.

Tampoco hay datos sobre si hubo ajuste con RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o mecanismos de atención alternativos. El trabajo de mradermacher se limita a la cuantización estática de los pesos del modelo base a formato GGUF, con versiones adicionales ponderadas/imatrix publicadas en un repositorio separado (New-Order-24B-i1-GGUF) que suelen ofrecer mejor calidad por bit que las cuantizaciones estáticas equivalentes.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational` y `language: en`).
- Modelo de tipo base/merge sin documentación de capacidades específicas; no se confirma soporte de razonamiento avanzado, matemáticas o código.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).

## Casos de uso

- Despliegue local de un modelo de ~24B en una estación de trabajo con GPU de consumo: usando la cuantización Q4_K_M (14,4 GB) el modelo cabe en una RTX 4090 de 24 GB y permite conversaciones en inglés sin depender de la nube.
- Prototipado de asistentes conversacionales en inglés: el modelo está etiquetado como conversacional y puede integrarse en aplicaciones de chat mediante llama.cpp u Ollama para pruebas internas antes de decidir un modelo de producción.
- Evaluación de merges comunitarios: investigadores que analizan el efecto de fusiones de modelos con mergekit pueden usar estas cuantizaciones para comparar calidad percibida sin descargar los 161,4 GB del repositorio completo.
- Inferencia en servidores con CPU y offload parcial: las versiones Q2_K (9,0 GB) y Q3_K_S (10,5 GB) permiten ejecutar el modelo en máquinas sin GPU dedicada o con VRAM limitada, a costa de calidad.
- Generación de texto por lotes en inglés: con Q8_0 (25,2 GB) o Q6_K (19,4 GB) se obtiene la máxima calidad disponible en GGUF para tareas de generación offline donde la latencia no es crítica.
- Integración en pipelines basados en llama.cpp: al ser GGUF estándar, el modelo se puede cargar con llama.cpp, Ollama o servidores compatibles para experimentos de inferencia reproducible en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~9,0 GB; Q3_K_S ~10,5 GB; Q3_K_M ~11,6 GB; Q3_K_L ~12,5 GB; IQ4_XS ~13,0 GB; Q4_K_S ~13,6 GB; Q4_K_M ~14,4 GB; Q5_K_S ~16,4 GB; Q5_K_M ~16,9 GB; Q6_K ~19,4 GB; Q8_0 ~25,2 GB. Añadir margen para el contexto KV cache (no disponible la longitud de contexto, por lo que no se puede estimar con precisión).
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se necesita una GPU de 32 GB o superior (A100 40 GB, H100) o bien offload parcial a CPU.
- ¿Cabe en consumer GPU?: sí, en GPUs de 24 GB con cuantizaciones Q4_K_M o inferiores; las cuantizaciones Q6_K y Q8_0 requieren GPUs de 24 GB con margen ajustado o hardware profesional.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (por ejemplo, llama-cpp-python); el modelo base es compatible con transformers. No se confirma soporte de vLLM o TGI para GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparativa rigurosa. Como referencia estructural, se compara con otros modelos de tamaño similar en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| New-Order-24B-GGUF | ~23,6B | no disponible | no disponible | GGUF | merge con mergekit, solo inglés |
| Mistral Small 24B (referencia de categoría) | ~24B | no disponible en esta ficha | no disponible | GGUF disponible en la comunidad | modelo ampliamente documentado |
| Gemma 2 27B (referencia de categoría) | ~27B | no disponible en esta ficha | no disponible | GGUF disponible en la comunidad | modelo ampliamente documentado |

La comparativa de rendimiento no está disponible porque no se han publicado benchmarks de New-Order-24B en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: no hay model card del modelo base, ni datos de entrenamiento, ni benchmarks, lo que impide evaluar su calidad objetivamente.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar el repositorio del modelo base Sorihon/New-Order-24B antes de usarlo en producción.
- Idioma: solo inglés según los metadatos; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: al ser un merge sin documentación de ajuste (RLHF/DPO no confirmado), no hay garantías sobre fidelidad factual.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas.
- Cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; la propia model card marca Q3_K_M como "lower quality".
- El repositorio ocupa 161,4 GB en total; descargar todas las cuantizaciones no es práctico, conviene seleccionar una.
- Modelo comunitario con 0 likes y ~1.895 descargas en el momento de la consulta: no hay evidencia de adopción ni validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/New-Order-24B-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Order-24B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/New-Order-24B-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#New-Order-24B-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
