# mradermacher/Tenet-8B-Llama3.1-Unslop-v1-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1 es un modelo de lenguaje de 8.030.261.312 parámetros (aproximadamente 8B) desarrollado por mr-andrey-isachenko y publicado en Hugging Face bajo licencia Apache 2.0. La ficha que nos ocupa, sin embargo, corresponde a la versión cuantizada en formato GGUF realizada por mradermacher, un conocido cuantizador de la comunidad que distribuye pesos listos para inferencia en CPU y GPU de consumo. El modelo base se construye sobre la arquitectura de Llama 3.1, lo que le confiere compatibilidad con el ecosistema de herramientas ya existente para dicha familia.

El modelo está orientado a tareas agénticas, uso de herramientas (tool calling) y generación de código, según indican sus etiquetas. Incorpora técnicas de entrenamiento por refuerzo (GRPO) y un proceso denominado "unslop", presumiblemente orientado a reducir la verbosidad y las respuestas vacías típicas de modelos ajustados de forma descuidada. Los idiomas declarados oficialmente son inglés, chino y ruso, lo que limita su uso directo en castellano sin un ajuste adicional.

La relevancia de esta ficha reside en que la versión GGUF permite ejecutar un modelo de 8B con contexto heredado de Llama 3.1 en hardware de consumo, con múltiples niveles de cuantización que van desde 3,3 GB (Q2_K) hasta 16,2 GB (f16). No obstante, la información pública disponible sobre benchmarks y detalles de entrenamiento es muy limitada, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.1) |
| Parámetros totales | 8.030.261.312 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Llama 3.1, presumiblemente 128K, sin confirmar) |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (versión cuantizada); safetensors en el modelo base |
| Tamaño del repo | 71,8 GB |
| Cuantizador | mradermacher |
| Modelo base | mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer decoder-only derivado de Llama 3.1, con 8.030.261.312 parámetros totales. No se dispone de información detallada sobre el número de capas, dimensión oculta, número de cabezas de atención ni configuración exacta del tokenizador en la información proporcionada. Al estar basado en Llama 3.1, es razonable asumir compatibilidad con el tokenizador y la configuración estándar de dicha familia, pero este extremo no se confirma en la documentación disponible.

En cuanto al entrenamiento, las etiquetas del modelo indican el uso de GRPO (Group Relative Policy Optimization) para el ajuste por refuerzo, así como datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El proceso "unslop" parece orientado a eliminar respuestas redundantes o evasivas, y el dataset de tipo SQL-RLVR sugiere un entrenamiento específico en tareas de bases de datos y razonamiento estructurado. No se especifica el número de tokens de entrenamiento, la composición exacta del corpus ni si hubo fases de SFT, DPO o RLHF adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento agéntico y multi-step reasoning, según las etiquetas del modelo.
- Tool calling y function calling, orientado a integración con agentes.
- Generación de código, con especial énfasis en consultas SQL según el dataset de entrenamiento.
- Capacidades multilingües limitadas a inglés, chino y ruso.
- Ajuste por refuerzo con GRPO orientado a reducir verbosidad ("unslop").
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Agentes autónomos con uso de herramientas: el modelo está entrenado con GRPO y etiquetado como "agentic" y "tool-use", por lo que puede integrarse en bucles de razonamiento donde invoque APIs externas y procese sus resultados en varios pasos.
- Generación y revisión de consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento específico en resolución de incidentes y consultas a bases de datos, adecuado para asistentes de analistas de datos.
- Asistencia en programación: con etiqueta "coding", puede emplearse en autocompletado, generación de funciones y explicación de código dentro de IDE o pipelines de CI/CD.
- Automatización de soporte técnico en inglés, chino o ruso: su naturaleza conversacional y su ajuste para reducir respuestas evasivas lo hacen apto para atención al cliente en esos idiomas, aunque no en castellano sin ajuste previo.
- Despliegue en hardware de consumo mediante GGUF: las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB) permiten ejecutarlo en GPUs de 8 GB de VRAM o en CPU con llama.cpp, lo que facilita prototipado local y entornos sin infraestructura cloud.
- Evaluación comparativa de técnicas de "unslop": investigadores pueden usar el modelo para estudiar cómo el ajuste por refuerzo con GRPO afecta a la verbosidad y la calidad de las respuestas frente a modelos base sin dicho ajuste.
- Experimentación con quantizaciones: la disponibilidad de 12 variantes GGUF permite analizar el impacto de la cuantización en tareas de código y SQL, donde la pérdida de precisión suele ser más sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,3 GB; Q3_K_M ~4,1 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB. A estas cifras debe añadirse el espacio para el contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4 a Q8; A100 o H100 para f16 y contextos largos.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más usando Q4_K_M o Q5_K_M; en 6 GB solo con Q2_K o Q3_K_S y contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM y TGI son opciones viables (la etiqueta "vllm" aparece en el modelo base).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1 (este) | 8,03B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste GRPO, orientado a agentes y SQL |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Referencia de la familia; licencia más restrictiva |
| Qwen2.5 7B Instruct | 7,6B | 128K | Apache 2.0 | safetensors, GGUF | Multilingüe amplio, buen rendimiento en código |
| Mistral 7B Instruct | 7,2B | 32K | Apache 2.0 | safetensors, GGUF | Contexto menor, ecosistema maduro |

La comparación con Llama 3.1 8B Instruct es la más directa por compartir arquitectura base, aunque la licencia de Meta es más restrictiva que la Apache 2.0 de Tenet. Frente a Qwen2.5 7B, Tenet cubre menos idiomas pero incorpora ajuste específico para agentes y SQL. No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Idiomas limitados a inglés, chino y ruso: no se declara soporte de castellano, por lo que su uso en español requerirá ajuste fino o dará resultados degradados.
- Ausencia de benchmarks publicados: no es posible verificar empíricamente la calidad del modelo frente a alternativas.
- Riesgo de alucinación inherente a modelos de 8B, especialmente en tareas de razonamiento complejo o contextos largos.
- El proceso "unslop" y el ajuste GRPO pueden introducir sesgos hacia respuestas concisas que omitan matices relevantes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets del autor deben verificarse por separado; la información disponible no detalla restricciones adicionales.
- La cuantización Q2_K y Q3_K_S degradan notablemente la calidad, especialmente en código y SQL; se recomienda Q4_K_M o superior para producción.
- El tamaño del repo (71,8 GB) incluye todas las cuantizaciones; la descarga individual debe hacerse archivo por archivo.
- No se documenta la longitud de contexto real del modelo ajustado, lo que impide garantizar el comportamiento en ventanas largas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Tenet-8B-Llama3.1-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF
- Página de overview del cuantizador: https://hf.tst.eu/model#Tenet-8B-Llama3.1-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
