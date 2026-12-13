# HimAJ/Qwen4-35B-A3B-abliterated-UD-GGUF-backup

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF-backup es una cuantización GGUF derivada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario HimAJ (referenciada en la model card como SC117). Se trata de una versión "abliterated": se han modificado quirúrgicamente las proyecciones de escritura del residual stream en las capas intermedias para eliminar la dirección de rechazo, dando lugar a un modelo "uncensored" orientado a red-teaming y generación sin restricciones de contenido.

El modelo base es un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, al que se añaden 20.500 millones de parámetros por capa de n-gram PLE, además de capacidades de visión y decodificación especulativa multi-token prediction (MTP). Esta variante concreta aplica la técnica de "Unsloth Dynamic Tensor Transplant": solo 78 de los 912 tensores (las proyecciones de escritura del residual stream en las capas L8–L33) se modifican, mientras que los 834 restantes permanecen byte-idénticos al modelo oficial, y se recuantizan con la imatrix oficial de Unsloth preservando los tipos GGML originales por capa.

Es relevante porque ofrece una alternativa sin censura de un modelo multimodal de contexto largo manteniendo la estructura y el tamaño exactos del original (±0 B de delta), lo que facilita el despliegue con llama.cpp y herramientas compatibles. La licencia Apache-2.0 permite uso comercial, aunque el carácter abliterated plantea consideraciones éticas y de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con visión y multi-token prediction (MTP); ablación de residual stream |
| Parametros totales | 35B (MoE); 20,5B adicionales por capa de n-gram PLE |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (etiquetado como "long-context") |
| Tipos de cuantizacion | GGUF dinámico Unsloth (9 tiers); tipos GGML originales por capa preservados |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 35B parámetros totales y ~3B activos, complementado con 20,5B parámetros por capa de n-gram PLE (probablemente "per-layer embeddings" o similar) y un cabezal de visión que lo habilita para tareas image-text-to-text. Incorpora además decodificación especulativa mediante multi-token prediction (MTP), con tensores dedicados en el bloque `blk.40.*`.

Esta variante abliterated no reentrena el modelo: aplica una ablación directa sobre las proyecciones de escritura del residual stream en 78 tensores de las capas L8–L33 (26 capas × 3 escritores), partiendo de BF16 sin pérdida y recuantizando con la imatrix oficial de Unsloth a los tipos GGML originales. El resto de tensores (834/912) permanecen byte-idénticos, verificados mediante hash blake2b. La model card documenta una sincronización con la actualización oficial de pesos MTP de Qwen4 (commit `e45bb952`), con 30/30 tensores MTP emparejados y ±0 B de delta. No se detallan datos de entrenamiento (número de tokens, composición del dataset) ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento, incluyendo modo de razonamiento (etiquetas think) según los tags del modelo.
- Procesamiento multimodal image-text-to-text (visión integrada).
- Generación de código y matemáticas (heredado del modelo base Qwen4).
- Soporte de contexto largo (etiquetado como "long-context").
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante MTP para acelerar la inferencia.
- Comportamiento "uncensored": la abliteración elimina la dirección de rechazo, permitiendo generar contenido que el modelo base rechazaría.
- Compatible con llama.cpp y el ecosistema GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar contenido adversario y casos límite para probar filtros y salvaguardas de sistemas de producción, aprovechando su naturaleza abliterated.
- Investigación sobre alineación y refusal: útil para estudiar cómo la ablación de direcciones de rechazo afecta al comportamiento del modelo en tareas sensibles, comparándolo con el modelo base oficial.
- Despliegue local con llama.cpp: los 9 tiers de cuantización GGUF permiten ejecutar el modelo en hardware de consumo ajustando el equilibrio entre calidad y VRAM.
- Procesamiento de documentos con imágenes: la capacidad image-text-to-text permite extraer información de capturas, diagramas o formularios en flujos de digitalización.
- Generación de código sin restricciones en entornos controlados: útil en pipelines internos donde las políticas de contenido del modelo base resultan demasiado restrictivas para tareas legítimas (por ejemplo, análisis de malware o exploits en investigación de seguridad).
- Asistentes conversacionales en inglés y chino: el soporte bilingüe y el contexto largo lo hacen adecuado para atención al cliente o resumen de conversaciones extensas en esos idiomas.
- Experimentación con decodificación especulativa: el soporte MTP permite medir ganancias de throughput en despliegues con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 272,4 GB en total (incluye los 9 tiers de cuantización); cada tier individual requiere una fracción de ese tamaño. Para un MoE de 35B con ~3B activos, las cuantizaciones Q4 requieren del orden de 20 GB y las Q8 en torno a 35–40 GB, aunque el dato exacto por tier no está disponible en la información proporcionada.
- GPU recomendadas: no disponible de forma explícita; por tamaño, GPUs con 24 GB o más (RTX 3090/4090, A6000) para tiers bajos, y A100/H100 para tiers altos o contexto largo.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores, sujeto a verificación con el tier concreto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extensión frontends compatibles como Ollama o LM Studio; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponible en la información proporcionada; la presencia de MTP sugiere mejoras de velocidad frente a decodificación autoregresiva estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B MoE | ~3B | long-context | Apache-2.0 | GGUF, uncensored, visión, MTP |
| Qwen4-35B-A3B (oficial) | 35B MoE | ~3B | long-context | Apache-2.0 | Modelo base con alineación intacta |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE | ~3B | long-context | Apache-2.0 | Cuantización GGUF oficial sin ablación |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sexualmente explícito; no es apto para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación presente, como en cualquier LLM; no se han publicado evaluaciones específicas de fidelidad para esta variante.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue de un modelo uncensored puede incumplir normativas locales o políticas de plataforma; la responsabilidad recae en el integrador.
- Solo se han modificado 78 tensores; el resto es byte-idéntico al oficial, lo que reduce el riesgo de degradación, pero no se han publicado evaluaciones de calidad tras la ablación.
- El repo es una "backup" con 0 descargas y 1 like, creado en diciembre de 2026; la procedencia y mantenimiento no están garantizados.
- Requiere hardware considerable para tiers altos; verificar el tamaño exacto del tier antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HimAJ/Qwen4-35B-A3B-abliterated-UD-GGUF-backup
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
