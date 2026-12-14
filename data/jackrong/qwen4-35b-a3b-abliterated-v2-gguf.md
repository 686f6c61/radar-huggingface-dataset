# Jackrong/Qwen4-35B-A3B-Abliterated-v2-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-v2-GGUF es una versión modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jackrong en formato GGUF para su uso con llama.cpp. Se trata de un modelo multimodal (image-text-to-text) con arquitectura Mixture of Experts de 35B parámetros totales y aproximadamente 3B activos por token, que conserva la práctica totalidad de los pesos del modelo original pero aplica una edición quirúrgica sobre el flujo residual para eliminar una dirección global de rechazo (refusal). Es, por tanto, un artefacto de investigación orientado a estudio, red-teaming y experimentación local controlada, no un modelo ajustado para seguridad.

La modificación consiste en una ablación de rango 1 aplicada en 122 puntos de escritura del residual (proyecciones de salida de atención, proyecciones down de expertos compartidos y enrutados, el embedding de tokens y la proyección de valor PLE), con una única dirección unitaria estimada a partir de un conjunto de contraste inglés de prompts dañinos y benignos, y una única intensidad compartida por todos los sitios. El resultado se empaqueta directamente desde BF16 a GGUF en tres niveles de cuantización (Q8_0, Q6_K y Q5_K_M), en dos shards por nivel, con la tabla PLE en un shard propio y la cabeza MTP (decodificación especulativa) integrada en el shard 1.

El modelo es relevante ahora porque combina tres tendencias técnicas: arquitecturas MoE eficientes en inferencia (3B activos sobre 35B totales), capacidades multimodales con proyector de visión y decodificación especulativa integrada vía MTP, todo en un formato (GGUF) que permite ejecución local en hardware de consumo. La licencia Apache-2.0 heredada del modelo base facilita su estudio y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con visión (proyector PLE) y cabeza MTP integrada |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B según model card |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M (texto); proyector de visión en F16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dos shards por nivel más proyector de visión F16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture of Experts con aproximadamente 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. Incluye capacidades multimodales mediante un proyector de visión (PLE, per-layer embedding) y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa sin fichero adicional. Los detalles concretos de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO) no están disponibles en la información proporcionada.

La modificación introducida por Jackrong es una ablación de dirección de rechazo: se estima una única dirección unitaria a partir de un conjunto de contraste en inglés de pares de prompts dañinos y benignos, leída en el último token del prompt, y se resta del flujo residual en 122 puntos de escritura mediante una actualización de rango 1 en BF16 (aritmética en f32). La intensidad es uniforme en todos los sitios, sin ajuste por capa o módulo, y los tensores no objetivo se verifican bit a bit sin cambios. El empaquetado GGUF es una conversión directa desde BF16, con la tabla PLE en el shard 2 y la cabeza MTP como bloque `blk.40` en el shard 1. Nota de linaje: Qwen actualizó los pesos MTP del modelo base el 7 de diciembre de 2026, por lo que una cabeza MTP tomada de un snapshot anterior no es idéntica a la empaquetada aquí.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text) mediante proyector de visión.
- Razonamiento y tareas de lectura y revisión de contenido.
- Decodificación especulativa integrada vía cabeza MTP, sin necesidad de fichero separado.
- Comportamiento de rechazo reducido intencionadamente (modelo "uncensored"), orientado a investigación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la model card menciona "reasoning" y "report" dentro de un flujo de tarea.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- No se documentan capacidades de audio.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite estudiar cómo se comporta un LLM cuando se elimina una dirección de rechazo, sirviendo como banco de pruebas para medir la eficacia de filtros y salvaguardas externas.
- Investigación en interpretabilidad: la ablación de rango 1 en 122 sitios residuales es un caso de estudio controlado para analizar cómo se representa el rechazo en el espacio residual de un MoE.
- Experimentación local con modelos MoE: gracias a sus ~3B parámetros activos y a las cuantizaciones Q5_K_M/Q6_K/Q8_0 en GGUF, puede ejecutarse en estaciones de trabajo con llama.cpp para probar arquitecturas MoE multimodales sin infraestructura de datacenter.
- Análisis de comportamiento multimodal controlado: el proyector de visión en F16 permite estudiar respuestas a entradas imagen-texto en un entorno de laboratorio aislado.
- Evaluación de decodificación especulativa: la cabeza MTP integrada permite medir ganancias de throughput con decodificación especulativa en llama.cpp frente a decodificación estándar.
- Docencia y formación técnica: útil para demostrar en cursos el impacto de las técnicas de ablación de direcciones y las diferencias entre modelos alineados y no alineados.
- Pruebas de pipelines de inferencia GGUF: sirve para validar el soporte de shards múltiples, tablas PLE y bloques MTP en despliegues llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de métricas que aparece truncada ("0 / 20") sin datos utilizables.

## Requisitos de hardware

- VRAM estimada: para Q8_0, en torno a 35-40 GB (pesos de ~35B a ~8,5 bits más overhead); para Q6_K, aproximadamente 28-32 GB; para Q5_K_M, aproximadamente 24-28 GB. Estimaciones orientativas basadas en el tamaño de parámetros; no confirmadas en la información proporcionada.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0; RTX 4090 (24 GB) podría alojar Q5_K_M ajustadamente, con posible offload a CPU/RAM; configuraciones multi-GPU para los niveles superiores.
- Cabe en GPU de consumo: Q5_K_M es el nivel más viable en 24 GB, con riesgo de desbordamiento por el proyector de visión y el contexto; Q6_K y Q8_0 requieren más VRAM o offload.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (si se importa el GGUF), y servidores compatibles con endpoints (tag `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa en la información disponible.
- Latencia y throughput: no disponibles. La cabeza MTP integrada está pensada para mejorar el throughput mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v2 (este) | ~35B (56,4B en metadatos) | ~3B | no disponible | Apache-2.0 | GGUF | Ablación de rechazo, visión, MTP |
| Qwen4-35B-A3B (base) | ~35B | ~3B | no disponible | Apache-2.0 | safetensors | Modelo original alineado |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables verificables |

La comparación cuantitativa con otros modelos MoE de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no está ajustado para seguridad: el rechazo se ha reducido intencionadamente, por lo que puede producir contenido dañino, ofensivo o inseguro. No debe desplegarse en producción orientada a usuarios finales sin salvaguardas externas.
- Riesgo elevado de alucinación y de respuestas no filtradas; el autor lo describe como artefacto de investigación para estudio y red-teaming.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La ablación se estimó con un conjunto de contraste en inglés, lo que puede introducir sesgos específicos de ese idioma y cultura.
- Licencia Apache-2.0 permite uso comercial, pero el comportamiento "uncensored" traslada al operador toda la responsabilidad legal y ética sobre el contenido generado.
- La model card advierte de que los pesos MTP del modelo base se actualizaron el 7 de diciembre de 2026; mezclar cabezas MTP de snapshots distintos puede degradar la decodificación especulativa.
- El tamaño del repo (133 GB) y la fragmentación en shards complican el despliegue; el proyector de visión en F16 añade requisitos adicionales.
- Longitud de contexto no documentada; no debe asumirse un contexto largo sin verificación empírica.

## Enlaces

- Hugging Face: https://huggingface.co/Jackrong/Qwen4-35B-A3B-Abliterated-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp (referenciado por el formato): https://github.com/ggerganov/llama.cpp
- No se han encontrado en la información proporcionada papers, blogs o demos adicionales.
