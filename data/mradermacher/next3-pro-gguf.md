# mradermacher/next3-pro-GGUF

## Resumen

next3-pro es un modelo de lenguaje multimodal (vision-language) desarrollado por el equipo lamapi y distribuido originalmente bajo el identificador `thelamapi/next3-pro`. Esta ficha documenta la versión cuantizada en formato GGUF publicada por mradermacher, un conocido generador de cuantizaciones de la comunidad, que facilita la ejecución del modelo en hardware de consumo mediante llama.cpp y derivados. El modelo cuenta con 26.895.998.464 parámetros totales (aproximadamente 26,9 mil millones), lo que lo sitúa en la franja de modelos de tamano medio-grande con capacidades multimodales.

El modelo está etiquetado como orientado a codigo, razonamiento, uso de herramientas (tool-use), contexto largo e instrucciones, además de soportar vision. Los idiomas declarados son inglés (en) y turco (tr). La información pública disponible es limitada: la model card del repositorio GGUF es fundamentalmente una ficha de cuantización generada automáticamente por mradermacher, sin detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks. Por tanto, buena parte de las especificaciones técnicas de esta ficha deben marcarse como "no disponible".

La relevancia de esta publicación radica en que permite ejecutar un modelo multimodal de ~27B parámetros en local mediante cuantizaciones que van desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), además de incluir el proyector multimodal (mmproj) necesario para el procesamiento de imágenes. El repo pesa 189,4 GB en total por acumulación de todas las variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal vision-language, segun tags) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16 (mmproj), Q8_0 (mmproj), Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, tr |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `thelamapi/next3-pro`. Las etiquetas indican que se trata de un modelo multimodal vision-language, lo que implica un codificador visual acoplado a un modelo de lenguaje mediante un proyector (el archivo mmproj presente en el repo GGUF confirma esta estructura). El recuento de parámetros (~26,9B) corresponde al conjunto del modelo base en safetensors.

Respecto al entrenamiento, la model card únicamente lista los datasets `openai/gsm8k` y `google-research-datasets/mbpp` como referencias, lo que sugiere que el modelo fue evaluado o ajustado con datos de razonamiento matemático y generación de código Python, respectivamente. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional e instrucciones multi-turno (etiqueta instruction-tuned).
- Razonamiento y resolución de problemas matemáticos (referencia al dataset GSM8K).
- Generación de código, con especial énfasis en Python (referencia al dataset MBPP).
- Procesamiento de imágenes y comprensión visual (vision-language, multimodal).
- Uso de herramientas y function calling (etiqueta tool-use).
- Soporte de contexto largo (etiqueta long-context; longitud exacta no disponible).
- Capacidades multilingües limitadas a inglés y turco según la metadata.
- Compatible con endpoints (etiqueta endpoints_compatible), lo que sugiere despliegue mediante APIs compatibles con OpenAI.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y explicar código Python, apoyándose en su entrenamiento sobre MBPP, integrándose en editores o pipelines de CI/CD mediante llama.cpp con la cuantización Q4_K_M (16,8 GB), adecuada para GPUs de 24 GB.
- Análisis de documentos con imágenes: gracias a su naturaleza vision-language y al proyector mmproj incluido, puede procesar capturas, diagramas o formularios escaneados junto con texto para extraer información estructurada.
- Razonamiento matemático asistido: útil para resolver problemas paso a paso en entornos educativos o de validación, aprovechando su ajuste sobre GSM8K.
- Agentes con uso de herramientas: la etiqueta tool-use permite construir agentes que invoquen APIs externas, calculadoras o bases de datos en flujos multi-paso.
- Procesamiento de contexto largo: para resumir o consultar documentos extensos (contratos, informes), siempre que se confirme la ventana de contexto real del modelo base.
- Despliegue en hardware de consumo: con cuantizaciones Q3_K_M (13,6 GB) o IQ4_XS (15,5 GB) puede ejecutarse en GPUs de 16-24 GB, habilitando prototipado local sin dependencia de la nube.
- Aplicaciones en turco e inglés: atención al cliente o generación de contenido para estos dos idiomas, dado el soporte declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas. Los datasets citados (GSM8K, MBPP) aparecen como referencias de entrenamiento/evaluación, pero sin resultados asociados.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, solo pesos): Q2_K ~11,2 GB; Q3_K_S ~12,2 GB; Q3_K_M ~13,6 GB; Q3_K_L ~14,8 GB; IQ4_XS ~15,5 GB; Q4_K_S ~15,7 GB; Q4_K_M ~16,8 GB; Q5_K_S ~18,8 GB; Q5_K_M ~19,4 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB. Añadir ~0,7-1,0 GB para el proyector multimodal y margen para el contexto KV cache.
- GPU recomendadas: para Q4_K_M y superiores, RTX 4090 (24 GB), A100 40/80 GB o H100. Para Q3_K_M/IQ4_XS, RTX 4080/4090 o GPUs de 16-24 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q3_K_M o IQ4_XS; en 12 GB solo con Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con OpenAI (etiqueta endpoints_compatible). Para el modelo base en safetensors, vLLM o TGI si se confirma soporte multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| next3-pro (esta ficha) | ~26,9B | no disponible | Sí | no disponible | GGUF + safetensors |
| Qwen2.5-VL-32B | ~32B | 128K (típico) | Sí | Apache 2.0 (variantes) | HF, GGUF comunitario |
| Gemma 3 27B | ~27B | 128K (típico) | Sí | Gemma license | HF, GGUF oficial |
| InternVL2.5-26B | ~26B | hasta 128K | Sí | MIT/variable | HF |

Nota: los datos de los modelos comparables son orientativos y pueden variar según la variante; no se dispone de benchmarks de next3-pro para comparar rendimiento real.

## Limitaciones y advertencias

- Información pública muy escasa: no hay model card detallada del modelo base en la información proporcionada, lo que dificulta evaluar su calidad y comportamiento real.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; verificar la licencia del modelo base `thelamapi/next3-pro` antes de producción.
- Riesgo de alucinación: inherente a modelos de este tamano; sin benchmarks no hay evidencia de mitigación.
- Cobertura de idiomas limitada a inglés y turco; el rendimiento en castellano no está garantizado.
- Longitud de contexto no confirmada; la etiqueta "long-context" no especifica el número de tokens.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; para tareas de razonamiento o código se recomienda Q4_K_M o superior.
- El repo acumula 189,4 GB por incluir todas las variantes; descargar solo el archivo necesario.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/next3-pro-GGUF
- Modelo base: https://huggingface.co/thelamapi/next3-pro
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/next3-pro-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#next3-pro-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
