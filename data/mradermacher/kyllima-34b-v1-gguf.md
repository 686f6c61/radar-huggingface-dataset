# mradermacher/Kyllima-34B-v1-GGUF

## Resumen

Kyllima-34B-v1-GGUF es la versión cuantizada en formato GGUF del modelo Kyllima-34B-v1, publicado por el usuario sirmyrrh y empaquetado por mradermacher, un conocido creador de cuantizaciones para la comunidad de llama.cpp. El modelo original es un merge (fusión) de modelos existentes realizado con la herramienta mergekit, lo que lo sitúa en la categoría de modelos derivados orientados a conversación en inglés.

El modelo cuenta con 34.388.917.248 parámetros totales (aproximadamente 34,4 mil millones), lo que lo coloca en la franja de modelos de tamaño medio-grande. La versión GGUF permite ejecutarlo en hardware de consumo mediante cuantizaciones que van desde Q2_K (12,9 GB) hasta Q8_0 (36,6 GB), pasando por variantes IQ (importancia) y K-quants. Está publicado bajo licencia Apache 2.0 y solo declara soporte para inglés.

La relevancia de esta ficha radica en que se trata de un modelo de fusión de la comunidad, sin paper ni benchmarks publicados, cuyo interés principal es la disponibilidad de cuantizaciones listas para usar en llama.cpp y entornos compatibles. No obstante, la ausencia de documentación técnica sobre el modelo base limita seriamente su evaluación rigurosa para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de un merge con mergekit; detalles no disponibles) |
| Parametros totales | 34.388.917.248 (aproximadamente 34,4 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); variantes imatrix en repo separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Kyllima-34B-v1 es el resultado de una fusión de modelos realizada con mergekit, según las etiquetas declaradas en la model card. No se dispone de información sobre la arquitectura concreta (número de capas, dimensiones ocultas, tipo de atención), los datos de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio GGUF no incluye detalles técnicos del modelo original, solo la información de las cuantizaciones.

La cuantización fue realizada por mradermacher con un proceso de conversión a GGUF (convert_type: hf) y cuantización de tensores de salida. Se ofrecen tanto cuantizaciones estáticas (este repositorio) como cuantizaciones ponderadas/imatrix en un repositorio separado (Kyllima-34B-v1-i1-GGUF), que suelen ofrecer mejor calidad por tamaño similar. No se documenta ninguna innovación técnica destacable más allá del propio proceso de fusión.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational" del repositorio.
- Razonamiento general y respuesta a instrucciones, asumiendo las capacidades heredadas de los modelos fusionados (no documentadas).
- No hay evidencia de soporte de tool calling o function calling en la información disponible.
- No hay evidencia de capacidades de agente o razonamiento multi-paso documentadas.
- Soporte multilingüe limitado al inglés según la model card.
- No se documentan capacidades especiales como modo thinking, visión o audio.
- Compatible con endpoints (etiqueta endpoints_compatible), lo que sugiere uso vía API de inferencia.

## Casos de uso

- Experimentación con modelos fusionados: investigadores que quieran evaluar el comportamiento de un merge de 34B en tareas conversacionales en inglés, usando las cuantizaciones Q4_K_M o Q5_K_M para iterar rápidamente en una sola GPU.
- Generación de texto creativo en inglés: el modelo puede producir texto narrativo o divulgativo aprovechando su tamaño de 34B, aunque sin garantías de calidad al no haber benchmarks.
- Prototipado de chatbots locales: despliegue con llama.cpp u Ollama en una estación de trabajo con 24 GB de VRAM usando Q4_K_S (19,7 GB) para conversaciones multi-turno en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 14 variantes de cuantización, lo que permite estudiar la degradación de calidad entre Q2_K y Q8_0 en un modelo de 34B.
- Fine-tuning posterior sobre dominio específico: al estar bajo Apache 2.0 y en formato safetensors en el modelo base, se puede adaptar con LoRA para tareas concretas en inglés.
- Investigación sobre fusión de modelos: análisis de las propiedades emergentes de los merges con mergekit comparando el comportamiento con los modelos originales fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~12,9 GB; Q4_K_M ~20,8 GB; Q5_K_M ~24,4 GB; Q6_K ~28,3 GB; Q8_0 ~36,6 GB. Añadir overhead de contexto KV cache (variable según longitud de contexto).
- GPU recomendadas: para Q8_0 o Q6_K, A100 40GB, H100 o RTX 6000 Ada (48 GB); para Q4_K_M, RTX 4090 (24 GB) o RTX 3090 (24 GB); para Q2_K o IQ3, RTX 4080 (16 GB) con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con Q2_K o IQ3 y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; también vía endpoints compatibles según la etiqueta del repo.
- Latencia y throughput estimados: no disponibles (dependen del hardware y la cuantización; no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kyllima-34B-v1-GGUF | ~34,4 B | no disponible | Apache 2.0 | GGUF | Merge de comunidad, sin benchmarks |
| Yi-34B (01-ai) | 34 B | 200K (en versión chat) | Apache 2.0 | safetensors, GGUF | Modelo base conocido con benchmarks publicados |
| Mixtral-8x7B (Mistral AI) | 46,7 B (12,9 B activos) | 32K | Apache 2.0 | safetensors, GGUF | MoE con benchmarks y amplia adopción |
| Command R (Cohere) | 35 B | 128K | CC-BY-NC 4.0 | safetensors | No comercial; benchmarks publicados |

La comparación es aproximada: Kyllima-34B-v1 carece de datos públicos de rendimiento, contexto y arquitectura, por lo que no se puede establecer una equivalencia rigurosa con estos modelos. Yi-34B y Mixtral-8x7B son las alternativas más cercanas en tamaño con licencia permisiva y ecosistema GGUF maduro.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de calidad en MMLU, HumanEval, GSM8K ni otras tareas, lo que impide recomendar el modelo para producción sin evaluación propia.
- Modelo de fusión sin documentación: se desconoce qué modelos se fusionaron, con qué receta y qué datos de entrenamiento subyacen, lo que dificulta evaluar sesgos y robustez.
- Solo inglés: no se declara soporte de otros idiomas, incluido el castellano.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño y agravado por la falta de información sobre alineación (RLHF/DPO).
- Sesgos desconocidos: al no documentarse la composición del dataset ni los modelos base, no se pueden anticipar sesgos de género, raza o ideológicos.
- Contexto desconocido: la longitud de contexto no está documentada, lo que impide planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad de validar el comportamiento del modelo.
- Repositorio de 279,1 GB: descarga pesada; conviene descargar solo la cuantización necesaria.
- Modelo con pocas descargas (241) y likes (2): escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kyllima-34B-v1-GGUF
- Modelo base: https://huggingface.co/sirmyrrh/Kyllima-34B-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Kyllima-34B-v1-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Kyllima-34B-v1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
