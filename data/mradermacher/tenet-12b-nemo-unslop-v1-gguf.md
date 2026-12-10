# mradermacher/Tenet-12B-Nemo-Unslop-v1-GGUF

## Resumen

Tenet-12B-Nemo-Unslop-v1 es un modelo de lenguaje de 12.247.782.400 parámetros (aproximadamente 12,25 mil millones) desarrollado por mr-andrey-isachenko y publicado bajo licencia Apache 2.0. La versión aquí descrita es una cuantización estática en formato GGUF realizada por mradermacher, un conocido cuantizador de la comunidad que distribuye versiones optimizadas para inferencia local. El modelo base es mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1, y esta ficha se centra en la variante GGUF, pensada para su uso en llama.cpp y entornos de consumo.

El modelo está orientado a tareas agénticas, uso de herramientas (tool-use), generación de código y conversación multi-turno. Los tags de la model card mencionan explícitamente entrenamiento con GRPO (Group Relative Policy Optimization), así como compatibilidad con vLLM y OpenRouter, lo que sugiere un enfoque en despliegue en producción y razonamiento multi-paso. El nombre "Nemo" probablemente hace referencia a la familia Nemotron de NVIDIA como base arquitectónica, aunque esto no se confirma explícitamente en la información disponible.

La relevancia actual del modelo radica en su tamaño contenido (12B), su licencia permisiva (Apache 2.0) y la disponibilidad de cuantizaciones GGUF que permiten ejecutarlo en GPUs de consumo. Los idiomas declarados en los metadatos son inglés, chino y ruso, aunque la ficha de Hugging Face lista únicamente inglés en el campo de idiomas. El repositorio tiene un tamaño de 84,7 GB, lo que incluye todas las cuantizaciones publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nemo/Nemotron, no confirmado explícitamente) |
| Parámetros totales | 12.247.782.400 (≈12,25B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); versiones imatrix en repositorio separado |
| Idiomas soportados | Inglés, chino, ruso (según metadatos de la model card); inglés en el campo de idiomas de HF |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la referencia a la familia Nemo en el nombre del modelo y la etiqueta "transformers" en la librería. El tamaño de 12,25B parámetros es consistente con un transformer denso de escala media, aunque no se confirma si emplea técnicas como atención lineal, decodificación especulativa o arquitecturas híbridas SSM.

En cuanto al entrenamiento, la model card menciona el uso de GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo utilizada para mejorar el razonamiento y el cumplimiento de instrucciones. Los datasets referenciados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento orientado a contraste de anclas, evaluación tipo arena y generación de SQL en escenarios de incidentes. El número de tokens de entrenamiento, la composición exacta del dataset y si hubo fases de RLHF o DPO no están disponibles en la información proporcionada. La etiqueta "unslop" sugiere un proceso de limpieza o refinamiento para reducir respuestas de baja calidad.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte declarado para inglés, chino y ruso.
- Razonamiento agéntico y multi-paso, con etiquetas "agentic" en la model card.
- Uso de herramientas y function calling (tool-use), lo que permite integración con APIs y sistemas externos.
- Generación de código, con especial énfasis en SQL según el dataset Tenet-Incident-SQL-RLVR.
- Entrenamiento con GRPO, orientado a mejorar el razonamiento y la precisión en tareas complejas.
- Compatibilidad con vLLM y OpenRouter para despliegue en producción.
- Formato GGUF optimizado para llama.cpp, lo que facilita la inferencia local y en CPU/GPU híbridas.
- No se mencionan capacidades de visión, audio ni modo de pensamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés, chino y ruso, con soporte para tool calling que permite consultar sistemas de ticketing o bases de datos en tiempo real. Su tamaño de 12B permite desplegarlo en una sola GPU de 24 GB con cuantización Q4_K_M.
- Generación de código SQL en producción: el entrenamiento específico con el dataset Tenet-Incident-SQL-RLVR lo hace adecuado para generar consultas SQL en escenarios de incidentes, integrándose en pipelines de observabilidad o herramientas de BI mediante function calling.
- Agentes autónomos de resolución de tareas: las etiquetas "agentic" y "tool-use" indican que el modelo puede orquestar llamadas a herramientas en secuencia, útil para automatizar flujos de trabajo como consulta de APIs, extracción de datos y generación de informes.
- Asistente de desarrollo en local: al estar disponible en GGUF, se puede ejecutar con llama.cpp u Ollama en estaciones de trabajo con GPU de consumo (RTX 4090, 3090) para autocompletado de código, revisión de parches y generación de tests.
- Despliegue en entornos con requisitos de soberanía de datos: la licencia Apache 2.0 y la posibilidad de inferencia local permiten usar el modelo en infraestructuras privadas sin depender de APIs externas, adecuado para sectores regulados.
- Evaluación comparativa y benchmarking interno: el modelo incluye datasets de arena (Tenet-Unslop-Arena-Bench), lo que facilita su uso como candidato en evaluaciones A/B frente a otros modelos de 12B en tareas de razonamiento y código.
- Traducción y asistencia multilingüe: con soporte para inglés, chino y ruso, puede emplearse en tareas de traducción técnica o atención multilingüe, aunque la cobertura de idiomas es limitada y no incluye castellano de forma nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: ~4,9 GB (requiere al menos 6 GB de VRAM para contexto corto).
  - Q4_K_M: ~7,6 GB (recomendado para GPUs de 8-12 GB).
  - Q5_K_M: ~8,8 GB (adecuado para GPUs de 12 GB).
  - Q6_K: ~10,2 GB (GPUs de 12-16 GB).
  - Q8_0: ~13,1 GB (GPUs de 16-24 GB).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q6_K o Q5_K_M; RTX 3060/4060 Ti (12-16 GB) para Q4_K_M; GPUs de 8 GB para Q3_K_M o IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde Q3_K_M en adelante con GPUs de 8 GB o más; las cuantizaciones Q8_0 requieren 16 GB o más.
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama (si se publica el manifiesto correspondiente), vLLM (para el modelo base en safetensors, no para GGUF), TGI (para el modelo base), OpenRouter (según la model card).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia orientativa para un modelo denso de 12B en Q4_K_M sobre una RTX 4090, se espera un throughput de decenas de tokens por segundo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1 (GGUF) | 12,25B | No disponible | Apache 2.0 | GGUF | Enfoque agéntico y SQL, GRPO |
| Mistral-Nemo-12B | 12B | 128K | Apache 2.0 | Safetensors, GGUF | Base probable de la familia Nemo; contexto largo confirmado |
| Qwen2.5-14B | 14B | 32K (128K en variantes) | Apache 2.0 | Safetensors, GGUF | Multilingüe amplio, buen rendimiento en código |
| Llama-3.1-8B | 8B | 128K | Llama 3.1 Community | Safetensors, GGUF | Menor tamaño, licencia más restrictiva |

La comparativa se basa en características públicas de modelos de la misma categoría; no se dispone de datos de rendimiento comparativo del Tenet-12B frente a estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente con datos en inglés, chino y ruso, puede presentar sesgos culturales y lingüísticos de esas regiones.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 12B; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Limitaciones de contexto: la longitud de contexto no está confirmada; si se hereda de la familia Nemo, podría ser de 128K, pero no se verifica en la model card.
- Limitaciones de idioma: no se declara soporte nativo de castellano; el uso en español requeriría evaluación adicional y probablemente rendiría por debajo del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero se recomienda revisar los términos de los datasets de entrenamiento referenciados, que podrían tener licencias propias.
- Caveats para producción: el modelo es una cuantización GGUF, por lo que la calidad puede degradarse respecto al original en safetensors, especialmente en cuantizaciones Q2_K y Q3_K_S. La etiqueta "unslop" sugiere un proceso de refinamiento que no está documentado en detalle. No se dispone de información sobre estabilidad en despliegues de alta concurrencia con vLLM.
- El repositorio tiene 0 likes y 9.340 descargas en el momento de la consulta, lo que indica una adopción moderada pero no masiva; la comunidad de validación es limitada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-12B-Nemo-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24845085
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
