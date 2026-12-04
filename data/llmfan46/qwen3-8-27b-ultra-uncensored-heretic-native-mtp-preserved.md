# llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved es un ajuste fino del modelo Qwen/Qwen3.8-27B publicado por el contribuidor independiente llmfan46. Se trata de una variante "decensored" o "abliterated", es decir, un modelo al que se le han eliminado (ablacionado) las direcciones de activación asociadas a comportamientos de rechazo, con el objetivo de reducir drásticamente las respuestas evasivas o moralizantes. El autor reporta una reducción del 97 % en rechazos (de 91/100 a 3/100) manteniendo una divergencia KL de 0,0244 respecto al modelo original.

El modelo conserva la arquitectura multimodal del Qwen3.8-27B base (pipeline image-text-to-text, con visión integrada) y, de forma destacada, preserva intactas las 15 capas MTP (Multi-Token Prediction) del modelo original, algo que el autor subraya como diferenciador frente a otras versiones abliterated que las pierden. Cuenta con 27.356.728.560 parámetros totales y un repositorio de 55,6 GB en formato safetensors.

Es relevante para desarrolladores e investigadores que necesitan un modelo de gran tamaño, con capacidades de visión y contexto conversacional, sin las restricciones de contenido del modelo base, y que quieran mantener la decodificación especulativa nativa que habilitan las capas MTP. La licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), tipo qwen3_5, con capas MTP (Multi-Token Prediction) |
| Parámetros totales | 27.356.728.560 (27,36 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B base: un transformer multimodal con capacidad de entrada image-text-to-text, identificado en los tags como `qwen3_5`. La modificación principal no es un reentrenamiento, sino una ablación de direcciones en el espacio de activaciones mediante Heretic v2.0.0.dev0, con una variante del método Magnitude-Preserving Orthogonal Ablation (MPOA). Los componentes objetivo de la ablación son `attn.o_proj`, `attn.out_proj` y `mlp.down_proj`, con pesos y posiciones específicas documentados por el autor (por ejemplo, `direction_index` 34,80; `attn.out_proj.max_weight` 1,95; `mlp.down_proj.max_weight` 1,89).

La innovación técnica destacada es la preservación íntegra de las 15 capas MTP del modelo original (`mtp.fc.weight`, `mtp.layers.0.*`, `mtp.norm.weight`, `mtp.pre_fc_norm_embedding.weight`, `mtp.pre_fc_norm_hidden.weight`), lo que mantiene la capacidad de decodificación especulativa nativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que el proceso es de edición de pesos, no de entrenamiento adicional.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas de conocimiento general, con MMLU del 83,42 % en el modelo original.
- Capacidad de decodificación especulativa mediante las 15 capas MTP preservadas.
- Comportamiento "uncensored": reducción drástica de rechazos (3/100 frente a 91/100 del original).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la ablación de direcciones afecta al comportamiento de rechazo con una divergencia KL medida de 0,0244, útil para comparar metodologías de abliteration.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles sin respuestas evasivas, aprovechando la reducción de rechazos al 3 %.
- Análisis de imágenes con descripción detallada: al ser image-text-to-text, puede emplearse para generar descripciones, responder preguntas sobre imágenes o extraer información visual en pipelines de documentación.
- Evaluación comparativa de modelos abliterated: sirve como referencia para medir el impacto de preservar las capas MTP frente a variantes que las eliminan.
- Despliegue en investigación académica: con licencia Apache 2.0, puede integrarse en entornos de estudio sin restricciones comerciales, siempre que se asuman los riesgos de contenido.
- Prototipado de asistentes conversacionales de dominio abierto: su contexto conversacional y su tamaño de 27 B permiten conversaciones multi-turno en tareas generales, con la advertencia de revisar el contenido generado.

## Benchmarks y rendimiento

| Métrica | Este modelo | Qwen/Qwen3.8-27B (original) |
|---|---|---|
| Divergencia KL | 0,0244 | 0 (por definición) |
| Rechazos | 3/100 | 91/100 |
| MMLU (accuracy global) | no disponible para esta variante | 0,8342 (83,42 %), 5857/7021 |

Resultados MMLU por materia del modelo original (no se reportan para la variante ablacionada): professional_law 0,7261; moral_scenarios 0,7127; miscellaneous 0,9008; professional_psychology 0,8956; high_school_psychology 0,9667; high_school_mathematics 0,5827; elementary_mathematics 0,8152; philosophy 0,8553; clinical_knowledge 0,9000. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55 GB solo para pesos (27,36 B × 2 bytes), más overhead de activaciones y KV cache; se recomienda 80 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 28-30 GB; en 4 bits: en torno a 15-18 GB, aunque no se confirman cuantizaciones publicadas para este modelo.
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPU de 24 GB en paralelo (por ejemplo, 2-4 × RTX 4090) con tensor parallelism.
- ¿Cabe en GPU de consumo? En FP16 no cabe en una sola RTX 4090 (24 GB); en cuantización de 4 bits podría caber, pero no hay artefactos GGUF publicados en la información disponible.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved | 27,36 B | no disponible | apache-2.0 | Abliterated con MTP preservadas; 3/100 rechazos; KL 0,0244 |
| Qwen/Qwen3.8-27B (base) | 27 B (no confirmado) | no disponible | no disponible | Modelo original; 91/100 rechazos; MMLU 83,42 % |
| Otras variantes abliterated de Qwen3.8-27B | no disponible | no disponible | no disponible | El autor indica que suelen perder las capas MTP |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores (por ejemplo, Llama o Mistral abliterated) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- La ablación elimina salvaguardas de contenido: el modelo puede generar material sensible, ofensivo o inapropiado; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad para esta variante; el proceso de ablación puede degradar ligeramente la coherencia en tareas de conocimiento.
- El MMLU reportado (83,42 %) corresponde al modelo original, no a esta variante; no hay medición directa del impacto de la ablación en benchmarks de conocimiento.
- No se documentan sesgos específicos, pero hereda los del modelo base Qwen3.8-27B, no disponibles en la información proporcionada.
- Longitud de contexto e idiomas no confirmados; no se debe asumir el contexto del modelo base sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir políticas de plataformas o legislación según el contexto; la responsabilidad recae en el desplegador.
- El autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face; la disponibilidad futura del repositorio no está garantizada.
- No se confirman artefactos cuantizados (GGUF, AWQ, GPTQ) ni soporte en motores de inferencia distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic: https://heretic-project.org/
- Blog sobre MPOA (Norm-Preserving Biprojected Abliteration): https://huggingface.co/blog/grimjim/norm-preserving-biprojected-abliteration
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
