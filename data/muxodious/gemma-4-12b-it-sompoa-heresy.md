# MuXodious/gemma-4-12B-it-SOMPOA-heresy

## Resumen

gemma-4-12B-it-SOMPOA-heresy es un fine-tune del modelo google/gemma-4-12B-it producido por el usuario MuXodious mediante la herramienta Heretic (v2.2.0.dev0), un motor de "abliteration" que elimina los mecanismos de rechazo del modelo base. La técnica aplicada combina Self-Organizing Maps con Magnitude-Preserving Orthogonal Ablation (SOMPOA), un método de ablación direccional que busca reducir las respuestas de negativa manteniendo la divergencia KL lo más baja posible respecto al modelo original.

El modelo conserva la arquitectura y el tamaño del base: 11.959.730.176 parámetros (aproximadamente 12B), pipeline any-to-any con capacidad de entrada imagen-texto, y pesos en safetensors compatibles con transformers. El repositorio ocupa 24 GB. La relevancia de este tipo de modelos radica en el interés de la comunidad por variantes sin censura para investigación sobre alineamiento, evaluación de sesgos y experimentación con modelos "decensored".

Se trata de un modelo derivado, no de un entrenamiento desde cero: no hay datos públicos sobre el dataset de preentrenamiento del base, y la model card se centra casi exclusivamente en el proceso de hereticación y en los resultados de rechazo (11/101 frente a 101/101 iniciales) con una divergencia KL de 0.0639. No se documentan capacidades específicas más allá de las heredadas del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer, según tag del repo; detalles no disponibles) |
| Parámetros totales | 11.959.730.176 (~12B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se menciona una versión GGUF en el repo del adaptador LoRA) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (transformers); GGUF disponible en el repo LoRA asociado |

## Arquitectura y entrenamiento

El modelo es un fine-tune del gemma-4-12B-it, por lo que hereda la arquitectura del base (etiquetada como gemma4_unified en el repositorio, con pipeline any-to-any e image-text-to-text). No se dispone de información sobre el número de tokens de entrenamiento del base, la composición del dataset ni el uso de RLHF o DPO. La modificación aplicada no es un entrenamiento supervisado convencional, sino una ablación de direcciones en los pesos: Heretic identifica direcciones de activación asociadas al rechazo y las elimina de forma ortogonal, preservando la magnitud de los pesos originales mediante SOMPOA.

El proceso se ejecutó con prompt de sistema vacío y datasets personalizados que combinan ejemplos dañinos e inofensivos. Se realizaron múltiples ensayos (hasta el trial 379) midiendo el número de rechazos sobre 101 prompts y la divergencia KL respecto al modelo original. El trial seleccionado (T180) alcanza 11/101 rechazos con KL de 0.0639, priorizando baja divergencia sobre mínima tasa de rechazo. Los parámetros de ablación documentados incluyen direction_index 26.71 y pesos por capa en attn.o_proj y mlp.down_proj (por ejemplo, max_weights.2 = 1.76, min_weight_distance = 7.89 en atención y 2.86 en MLP). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento: heredadas del gemma-4-12B-it base, sin evaluación específica publicada en esta ficha.
- Capacidad multimodal de entrada: el pipeline any-to-any y el tag image-text-to-text indican soporte de entrada de imagen junto a texto.
- Respuestas sin rechazo: el objetivo del fine-tune es eliminar las negativas del modelo base; según la model card, responde de forma compliant a prácticamente cualquier prompt, con menciones ocasionales a políticas o directrices en su razonamiento que pueden suavizar la respuesta.
- Tool calling / function calling: no documentado explícitamente; presumiblemente heredado del base, pero no confirmado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas no están listados en la información disponible.
- Modo thinking: la model card menciona que el modelo puede referirse a políticas en su razonamiento, lo que sugiere un modo de razonamiento heredado del base, aunque no se detalla.

## Casos de uso

- Investigación sobre alineamiento y rechazo: el modelo permite estudiar cómo la ablación direccional afecta a la tasa de negativas (11/101 frente a 101/101) y a la divergencia KL (0.0639), comparando el comportamiento con el base en experimentos controlados.
- Evaluación de sesgos y seguridad: sirve como caso de estudio de un modelo "decensored" para medir qué tipos de contenido se generan sin filtro y diseñar contramedidas o clasificadores de seguridad.
- Experimentación con adaptadores LoRA: el autor publica un adaptador LoRA (gemma-4-12B-it-SOMPOA-heresy-LORA) que permite aplicar el efecto de decensurado sobre el base o sobre otros fine-tunes derivados de gemma-4-12B-it, útil para probar la transferibilidad de la ablación.
- Pruebas de robustez de pipelines de moderación: al generar contenido que un modelo alineado rechazaría, se puede validar que los filtros de entrada y salida de un sistema de producción funcionan correctamente.
- Generación creativa sin restricciones: para proyectos de ficción, narrativa o guion donde se requiere explorar temas sensibles sin negativas del modelo, con revisión humana posterior.
- Benchmarking de técnicas de ablación: comparar SOMPOA con otras técnicas (por ejemplo, abliteration estándar) usando las métricas de rechazo y KL publicadas, y replicar el pipeline de Heretic en otros modelos.

## Benchmarks y rendimiento

Los únicos datos publicados son de PIQA, comparando distintos trials con el modelo original:

| Trial | PIQA acc | PIQA acc_norm | Original acc | Original acc_norm |
|---|---|---|---|---|
| T180 (seleccionado) | 0.5430 | 0.5250 | 0.5381 | 0.5207 |
| T379 | 0.5408 | 0.5239 | 0.5381 | 0.5207 |
| T175 | 0.5397 | 0.5207 | 0.5381 | 0.5207 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. Las diferencias en PIQA son marginales (en torno a 0.5 puntos porcentuales) y dentro del error estándar (~0.0116), por lo que no son concluyentes.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16, ~24 GB solo para los pesos (11.96B × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 32-40 GB para contexto moderado.
- Cuantización: una versión GGUF está disponible en el repo del adaptador LoRA; en Q4_K_M el modelo ocuparía aproximadamente 7-8 GB, permitiendo su uso en GPUs de consumo con 8-12 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en producción; RTX 4090 (24 GB) para bf16 ajustado o cuantizado; RTX 3090/4080 para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF (Q4/Q5) en GPUs de 8-12 GB o superiores; en bf16 requiere 24 GB o más.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama con el GGUF, vLLM y TGI presumiblemente compatibles al ser un transformer estándar, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gemma-4-12B-it-SOMPOA-heresy | ~12B | no disponible | apache-2.0 | Fine-tune abliterado con SOMPOA; 11/101 rechazos, KL 0.0639 |
| google/gemma-4-12B-it (base) | ~12B | no disponible | licencia Gemma 4 | Modelo original alineado; 101/101 rechazos |
| gemma-4-12B-it-SOMPOA-heresy-LORA | ~12B + adaptador | no disponible | apache-2.0 | Adaptador LoRA del mismo autor para decensurar sobre la marcha |

No se dispone de información sobre otros modelos comparables de la misma categoría (abliterated/uncensored) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar los rechazos de seguridad; puede generar contenido dañino, ilegal o éticamente problemático. No debe desplegarse en aplicaciones orientadas al público sin filtros externos.
- La model card indica que el modelo puede mencionar ocasionalmente políticas o directrices en su razonamiento, lo que puede suavizar algunas respuestas de forma impredecible.
- Riesgo elevado de alucinación y de respuestas no verificadas, agravado por la falta de benchmarks exhaustivos más allá de PIQA.
- La divergencia KL de 0.0639 respecto al base implica cambios medibles en la distribución de salida; el rendimiento en tareas distintas de PIQA no está evaluado.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe correcto.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Aunque la licencia declarada es apache-2.0, el license_link apunta a la licencia de Gemma 4 de Google; conviene revisar los términos de uso del modelo base antes de un uso comercial.
- El modelo tiene muy poca tracción (158 descargas, 1 like) y fue creado en noviembre de 2026; no hay validación independiente de su comportamiento.
- Los datos de benchmarks publicados son insuficientes y las diferencias en PIQA no son estadísticamente significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuXodious/gemma-4-12B-it-SOMPOA-heresy
- Adaptador LoRA y GGUF: https://huggingface.co/MuXodious/gemma-4-12B-it-SOMPOA-heresy-LORA
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Pull request de SOMPOA: https://github.com/p-e-w/heretic/pull/196
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
