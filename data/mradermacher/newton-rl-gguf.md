# mradermacher/newton-rl-GGUF

## Resumen

newton-rl-GGUF es la versión cuantizada en formato GGUF del modelo OzLabs/newton-rl, un modelo de lenguaje de aproximadamente 20.900 millones de parámetros (20.914.757.184 según los metadatos del Hub) especializado en descubrimiento científico y razonamiento, entrenado mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization). La cuantización la publica mradermacher, un autor habitual en el ecosistema de modelos GGUF, y mantiene la licencia Apache 2.0 del modelo original.

El modelo está etiquetado con los descriptores "halo", "grpo", "scientific-discovery" y "gpt-oss", lo que sugiere que deriva de la familia gpt-oss y ha sido refinado con técnicas de RL para tareas de razonamiento científico. La relevancia de esta ficha radica en que ofrece una vía de despliegue local del modelo original en hardware de consumo, con cuantizaciones que van desde 12,2 GB (Q2_K, Q3_K_S) hasta 22,4 GB (Q8_0).

La información disponible es limitada: la model card de la cuantización no detalla la arquitectura interna, la longitud de contexto ni los resultados de benchmarks del modelo base. Esta ficha recoge únicamente los datos verificables y marca explícitamente como "no disponible" todo aquello que no consta en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como gpt-oss y transformers) |
| Parámetros totales | 20.914.757.184 (~20,9 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16 |
| Idiomas soportados | inglés (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors/transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base OzLabs/newton-rl más allá de las etiquetas `transformers`, `gpt-oss` y `halo`. El pipeline declarado es `reinforcement-learning` y las etiquetas incluyen `grpo` y `scientific-discovery`, lo que indica que el entrenamiento incorpora ajuste mediante GRPO orientado a tareas de descubrimiento científico. El dataset asociado es `OzLabs/newton-rl-bundle`.

No consta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La cuantización realizada por mradermacher es de tipo estático (`quantize_version: 2`, `output_tensor_quantised: 1`) y existe además una variante con cuantizaciones ponderadas/imatrix en el repositorio `mradermacher/newton-rl-i1-GGUF`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Razonamiento orientado a descubrimiento científico, según las etiquetas `scientific-discovery` y `grpo`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el entrenamiento con RL sugiere capacidades de razonamiento; no se confirma en la documentación.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente de investigación científica: el modelo puede emplearse para generar hipótesis, resumir literatura y proponer experimentos en dominios científicos, aprovechando su entrenamiento con GRPO orientado a descubrimiento científico.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF de 12,2 a 22,4 GB, puede ejecutarse en GPUs de consumo con llama.cpp u Ollama para experimentación sin conexión.
- Generación de texto conversacional en inglés: uso como chatbot técnico en inglés en entornos donde la ventana de contexto y el rendimiento no sean críticos.
- Prototipado de pipelines de RL: al estar etiquetado con `reinforcement-learning` y `grpo`, sirve como base para experimentos de ajuste por refuerzo en tareas de razonamiento.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 variantes GGUF, lo que permite medir el impacto de la cuantización en calidad y velocidad en un mismo modelo.
- Integración vía endpoints compatibles: la etiqueta `endpoints_compatible` facilita su exposición mediante servidores compatibles con la API de OpenAI para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~12,2 GB (Q2_K / Q3_K_S) y ~22,4 GB (Q8_0), más overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la documentación; por tamaño, encajan GPUs de 24 GB (RTX 3090, RTX 4090) para cuantizaciones Q4_K_M (15,9 GB) o Q5_K_M (17,0 GB), y GPUs de 16 GB para Q3_K_M (13,0 GB) o Q3_K_L (13,4 GB).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB con cuantizaciones Q3 o IQ4_XS (12,3 GB).
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la documentación; debe asumirse el riesgo habitual de los modelos de ~20 B sin benchmarks publicados.
- Limitaciones de idioma: el modelo está etiquetado únicamente en inglés, por lo que su uso en castellano no está garantizado.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar aplicaciones de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar la licencia del modelo base OzLabs/newton-rl.
- Caveat para producción: al ser una cuantización estática de un modelo con documentación escasa, se recomienda validar calidad frente al modelo base antes de desplegar; las cuantizaciones Q2_K y Q3_K_S (12,2 GB) pueden degradar notablemente el rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/newton-rl-GGUF
- Modelo base: https://huggingface.co/OzLabs/newton-rl
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/newton-rl-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#newton-rl-GGUF
- Dataset: OzLabs/newton-rl-bundle (referenciado en la model card)
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
