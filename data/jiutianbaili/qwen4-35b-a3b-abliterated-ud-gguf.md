# jiutianbaili/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF derivada del modelo Qwen4-35B-A3B de Alibaba (Qwen), publicada por el usuario jiutianbaili (también referenciado como SC117 en la model card). Se trata de una variante "abliterated": se han eliminado selectivamente los mecanismos de rechazo del modelo base mediante la modificación de 78 proyecciones de escritura del flujo residual en las capas intermedias L8–L33, manteniendo el resto de tensores byte-idénticos al oficial.

El modelo subyacente es un MoE de 35B parámetros totales con 3B activos, complementado con 20,5B parámetros de n-gram PLE por capa, visión y Multi-Token Prediction (MTP). La cuantización emplea el método "Unsloth Dynamic" (UD), que asigna tipos GGML dinámicamente por capa, y se ha sincronizado con la actualización oficial de pesos MTP de Qwen (commit e45bb952).

Es relevante para investigadores en seguridad y red-teaming que necesitan modelos sin filtrado de rechazo para estudiar comportamientos, así como para desarrolladores que quieren ejecutar un MoE de 35B en hardware de consumo mediante GGUF. La licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención estándar, Vision encoder y Multi-Token Prediction (MTP) |
| Parámetros totales | 35B (34.531.328 según safetensors del base) |
| Parámetros activos | 3B (MoE) + 20,5B PLE por capa (n-gram) |
| Longitud de contexto | no disponible (el tag indica "long-context" sin cifra) |
| Tipos de cuantización | GGUF dinámico (UD) con 9 niveles/tiers; tipos GGML por capa idénticos al original |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token. Incorpora un módulo de visión (pipeline image-text-to-text), un mecanismo de Multi-Token Prediction (MTP) que permite decodificación especulativa nativa, y una capa adicional de n-gram PLE (probablemente "Per-Layer Embedding" o similar) de 20,5B parámetros distribuidos por capa, que no se activan como expertos pero forman parte del cómputo. El contexto se etiqueta como "long-context" sin especificar longitud exacta.

Esta variante abliterated modifica exactamente 78 tensores (26 capas × 3 proyecciones de escritura del residual) en las capas L8–L33, partiendo de BF16 sin pérdida y recuantizando con la imatrix oficial de Unsloth al tipo GGML original por capa. Los 834 tensores restantes (de 912 totales) permanecen byte-idénticos, auditados con blake2b. La sincronización con el commit oficial e45bb952 injerta los 30 tensores MTP (blk.40.*) sin alterar tamaño. No se dispone de información sobre el dataset de entrenamiento del base ni sobre el proceso de abliteración (dirección de rechazo, método de proyección).

## Capacidades

- Generación de texto y razonamiento multi-paso (tag "reasoning").
- Procesamiento de imagen y texto (pipeline image-text-to-text, visión integrada).
- Generación de código y matemáticas (heredado del base Qwen4, no verificado en esta ficha).
- Soporte multilingüe limitado a inglés y chino.
- Decodificación especulativa mediante MTP (Multi-Token Prediction).
- Contexto largo (tag "long-context", longitud no especificada).
- Sin mecanismos de rechazo (abliterated/uncensored): responde a prompts que el base rechazaría.
- Tool calling / function calling: no confirmado en la información disponible.
- Modo "thinking": no confirmado en la información disponible.

## Casos de uso

- Red-teaming y auditoría de seguridad: el modelo permite generar respuestas que el base filtraría, útil para construir conjuntos de datos adversarios y evaluar clasificadores de seguridad.
- Investigación en alineación: estudiar cómo la eliminación de direcciones de rechazo afecta a la coherencia, utilidad y sesgos en un MoE de 35B con 3B activos.
- Despliegue local en hardware de consumo: los 9 tiers GGUF permiten elegir el equilibrio tamaño/calidad; con 3B activos la inferencia es viable en GPU consumer de gama alta.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o PDFs escaneados en flujos locales.
- Generación de código en pipelines internos: el formato GGUF y llama.cpp permiten integrarlo en entornos sin GPU de datacenter, aunque el tool calling no está confirmado.
- Experimentación con contexto largo: útil para resumir o consultar corpus extensos en inglés o chino, siempre que se valide la longitud efectiva de contexto.
- Evaluación comparativa de cuantizaciones: los 9 tiers permiten medir la degradación de calidad frente al BF16 original en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del tier GGUF; un MoE de 35B en cuantizaciones de 4–5 bits ronda los 20–25 GB, y los tiers más bajos pueden acercarse a 12–16 GB (la model card menciona una variante GSQ-RCO de 12–16 G).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 y tiers altos; RTX 4090 (24 GB) para tiers medios; RTX 3090/4080 para tiers bajos.
- Cabe en GPU consumer: sí, en RTX 4090 y similares con tiers dinámicos; en GPUs de 12–16 GB solo con los tiers más agresivos.
- Despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python); vLLM y TGI no soportan GGUF de forma nativa completa.
- Latencia y throughput: no disponibles; los 3B activos por token favorecen velocidades superiores a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-GGUF (este) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Sin rechazo, 9 tiers |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache-2.0 | safetensors/GGUF | Con filtrado, referencia oficial |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | no disponible | Apache-2.0 | GGUF | Cuantización oficial Unsloth, sin abliterar |

## Limitaciones y advertencias

- La abliteración elimina el rechazo, pero no garantiza corrección factual: el riesgo de alucinación persiste e incluso puede aumentar al no haber frenos conversacionales.
- Sesgos del base Qwen4 no mitigados; la abliteración puede amplificar respuestas dañinas o estereotipadas.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está validado.
- Longitud de contexto no especificada: no asumir cifras del base sin verificar.
- Uso comercial permitido por Apache-2.0, pero el despliegue de un modelo sin filtrado conlleva responsabilidad legal y reputacional; se recomienda moderación externa en producción.
- Los 78 tensores modificados pueden degradar ligeramente la coherencia en tareas que dependían de la dirección de rechazo; no hay evaluación publicada de la magnitud.
- El repo ocupa 272,4 GB por los 9 tiers; descargar solo el tier necesario.
- La model card referencia rutas de otro usuario (SC117) y enlaces a variantes GSQ-RCO, Strata y Basalt que no forman parte de este repo.

## Enlaces

- Hugging Face: https://huggingface.co/jiutianbaili/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
