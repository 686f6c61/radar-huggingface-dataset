# mradermacher/Claude-OSS-ep1-merged-GGUF

## Resumen

Claude-OSS-ep1-merged-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generado por mradermacher a partir del modelo base allura-forge/Claude-OSS-ep1-merged. El modelo original cuenta con 36.151.104.512 parámetros (aproximadamente 36,15 mil millones) en pesos completos, según los metadatos del Hub, y se distribuye bajo la librería transformers con soporte para inferencia en el ecosistema GGUF (llama.cpp y derivados).

El problema que resuelve este repositorio es facilitar el despliegue del modelo en hardware con memoria limitada: ofrece once variantes de cuantización desde Q2_K (13,7 GB) hasta Q8_0 (38,5 GB), cubriendo desde GPUs de consumo hasta estaciones de trabajo con GPU de gama alta y servidores. El repositorio tiene 247,0 GB de tamaño total y está etiquetado para inglés (en).

Es relevante porque permite probar y ejecutar un modelo de aproximadamente 36B parámetros en entornos locales sin necesidad de infraestructura de servidores dedicada, aunque la licencia y las especificaciones detalladas del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; metadatos de arquitectura del modelo base no disponibles) |
| Parametros totales | 36.151.104.512 (36,15B) en pesos completos |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas; no hay imatrix/weighted quants por ahora) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado), modelo base en safetensors/transformers presumiblemente (no confirmado) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base allura-forge/Claude-OSS-ep1-merged: la model card del repositorio cuantizado es una ficha de cuantización de mradermacher que únicamente describe el proceso de conversión a GGUF, los tipos de cuantización disponibles y su tamaño en GB. No se indica si se trata de un transformer denso, MoE, híbrido SSM-transformer ni si usa atención estándar o lineal.

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas destacables. El nombre "Claude-OSS-ep1-merged" sugiere un modelo fusionado (merged) a partir de un proceso de entrenamiento por épocas o checkpoints, pero se trata de una inferencia a partir del nombre, no de información confirmada. La cuantización es estática (quantize_version 2, output_tensor_quantised 1, convert_type hf según los metadatos embebidos), lo que implica cuantización de tensores sin corrección de imatrix.

## Capacidades

- Generación de texto en inglés, presumiblemente con capacidades de razonamiento y conversación, aunque no hay documentación explícita sobre ello en la information disponible.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni de razonamiento multi-paso.
- Idiomas: únicamente inglés según el campo language.
- No se indica capacidad multimodal (visión, audio) ni modo de razonamiento extendido o etiquetas think.
- Capacidades de código y matemáticas: no documentadas.

## Casos de uso

- Evaluación comparativa local de modelos de aproximadamente 36B parámetros: usar la cuantización Q4_K_M (21,9 GB) para ejecutar el modelo en una GPU de 24 GB o en una estación de trabajo con memoria suficiente y comparar la salida con otros modelos evaluados en cuantizaciones equivalentes.
- Prototipado de aplicaciones en inglés: desplegar la variante Q5_K_M (25,7 GB) o Q6_K (29,8 GB) con llama.cpp para generar texto y validar prompts en un entorno sin acceso a API externa.
- Investigación en entornos con restricciones de memoria: usar Q2_K (13,7 GB) o Q3_K_S (16,0 GB) para cargar el modelo en GPUs de consumo (por ejemplo, RTX 4080/4090 con 16-24 GB) y estudiar el impacto de la cuantización en la pérdida de perplejidad.
- Despliegue en edge/local en máquinas con 16-32 GB de RAM/VRAM: servir el modelo vía llama.cpp server o Ollama para pruebas de inferencia offline y procesamiento de texto en inglés.
- Parte de un pipeline de evaluación de calidad de cuantizaciones: comparar las salidas de Q4_K_S, Q4_K_M, Q5 y Q8_0 sobre el mismo conjunto de prompts para determinar el umbral mínimo aceptable de cuantización.
- Fines de benchmarking académico o reproducción: ejecutar el modelo base merged en formato GGUF para reproducir resultados de otros modelos de tamaño similar, siempre que la licencia del modelo base lo permita una vez verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según la cuantización (tamaños del repo): Q2_K 13,7 GB; Q3_K_S 16,0 GB; Q3_K_M 17,7 GB; Q3_K_L 19,2 GB; IQ4_XS 19,8 GB; Q4_K_S 20,8 GB; Q4_K_M 21,9 GB; Q5_K_S 25,1 GB; Q5_K_M 25,7 GB; Q6_K 29,8 GB; Q8_0 38,5 GB. Hay que añadir overhead de contexto y KV cache, no especificado.
- GPU recomendadas: Q2_K y Q3_K caben en GPUs de consumo de 16-24 GB (RTX 4080/4090); Q4_K_M en una GPU de 24 GB con margen limitado (overhead de contexto reducido); Q5 y Q6 requieren GPUs de 32-48 GB (A6000, A40, L40S); Q8_0 requiere 48-80 GB (A100 80GB, H100 80GB, doble RTX 4090 por offload).
- Opciones de despliegue: llama.cpp, llama.cpp server, Ollama (si soporta la arquitectura subyacente), y herramientas compatibles con GGUF. No se indica soporte específico para vLLM, TGI ni otros servidores que requieran pesos safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Claude-OSS-ep1-merged-GGUF (este) | ~36,15B | no disponible | no disponible | no disponible | Hugging Face, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones que permitan comparar este modelo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia del modelo no está indicada en la información disponible; no se puede asumir permiso para uso comercial sin verificar la licencia del modelo base allura-forge/Claude-OSS-ep1-merged.
- Solo se declara soporte para inglés; no hay garantías de comportamiento en castellano u otros idiomas.
- La cuantización estática sin corrección de imatrix puede degradar más la calidad que las cuantizaciones ponderadas; las variantes Q2_K y Q3 tienen notable pérdida de perplejidad esperable.
- Riesgo de alucinación y sesgos: no documentados, pero no hay información sobre alineación, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- No se indican la arquitectura real ni la longitud de contexto; es necesario consultar la model card del modelo base antes del despliegue.
- No se dispone de benchmarks que avalen capacidades de código, matemáticas o tool calling, por lo que no debería usarse en producción crítica sin validación propia.
- Tamaño total del repositorio de 247,0 GB: planificar espacio en disco y ancho de banda de descarga si se van a bajar varias cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Claude-OSS-ep1-merged-GGUF
- Modelo base: https://huggingface.co/allura-forge/Claude-OSS-ep1-merged
- Página de descargas del autor para este modelo: https://hf.tst.eu/model#Claude-OSS-ep1-merged-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
