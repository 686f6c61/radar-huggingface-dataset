# LyJonathan/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo mediante edición directa de pesos, sin reentrenamiento ni fine-tuning adicional. El autor, LyJonathan, publica esta versión bajo licencia Apache 2.0 y mantiene intactas las capacidades del modelo original: se carga y ejecuta exactamente igual que la versión base, con la misma arquitectura y el mismo pipeline de inferencia.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parámetros totales según los pesos en safetensors, de los cuales aproximadamente 3.000 millones se activan por token (la nomenclatura A3B del nombre lo indica). Está diseñado para tareas de imagen-texto a texto (pipeline image-text-to-text), lo que implica capacidades multimodales de entrada visual además de generación de lenguaje.

La relevancia de esta ficha radica en que documenta una técnica de "abliteration" aplicada sobre un modelo multimodal MoE de gran tamaño: la eliminación de direcciones de rechazo medidas por capa y proyectadas fuera de las escrituras al flujo residual. El autor reporta una reducción drástica de rechazos (de 98/100 a 2/100 en prompts dañinos) manteniendo e incluso mejorando ligeramente GSM8K, con un coste de divergencia KL de 0,42 en el primer token frente al original en prompts inofensivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ en la información disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |
| Tamano del repositorio | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-04 |
| Fecha de actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 256 expertos, tal como se deduce de la descripción del proceso de abliteration: el autor menciona que las direcciones de rechazo se proyectan fuera de "every write to the residual stream (attention out, shared expert and all 256 experts)". Esto indica la presencia de un experto compartido más 256 expertos enrutados, típico de los diseños MoE de Qwen. El modelo es multimodal (pipeline image-text-to-text), por lo que incorpora un codificador visual además del tronco de lenguaje.

El entrenamiento original del modelo base (Qwen4-35B-A3B) no se detalla en la información proporcionada: no se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO. La intervención de LyJonathan no modifica los pesos mediante entrenamiento, sino mediante edición geométrica: se miden direcciones de rechazo por capa a partir de pares de prompts dañinos e inofensivos (dos con el modo thinking desactivado y dos más con el modo thinking activado, cada una tras eliminar las anteriores), y luego se proyectan fuera de todas las escrituras al flujo residual. Las intensidades de proyección se seleccionaron mediante una búsqueda Optuna que optimiza el equilibrio entre reducción de rechazos y divergencia KL respecto al original. El resultado es un modelo que conserva la estructura y los pesos del original salvo en las direcciones eliminadas.

## Capacidades

- Generación de texto y razonamiento multimodal: al ser un modelo image-text-to-text, acepta imágenes y texto como entrada y genera texto.
- Razonamiento con modo thinking: el autor menciona explícitamente un modo "thinking on" y "thinking off", lo que indica soporte de razonamiento extendido con etiquetas think.
- Generación de código y matemáticas: se reporta evaluación en GSM8K, lo que confirma capacidad de resolución de problemas matemáticos.
- Comportamiento sin rechazo: el modelo responde a prompts que el original rechazaría (2/100 rechazos frente a 98/100 del original en la prueba del autor).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo thinking sugiere capacidad de razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo thinking con etiquetas think, edición de pesos para eliminar rechazos, compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la eliminación de direcciones de rechazo afecta al comportamiento del modelo, comparando respuestas con el original en conjuntos controlados de prompts. Es adecuado porque el autor documenta la metodología y las métricas de divergencia (KL de 0,42 en el primer token).
- Evaluación de robustez de salvaguardas: sirve para probar sistemas de moderación y filtros de contenido, ya que genera respuestas que el modelo original rechazaría, lo que permite validar capas de seguridad externas.
- Análisis de sesgos y comportamiento en modelos MoE multimodales: al conservar la arquitectura de 256 expertos, se puede investigar cómo la edición de pesos afecta al enrutamiento de expertos y a la coherencia multimodal.
- Generación de contenido sin restricciones en entornos controlados de investigación: para estudios que requieren respuestas no filtradas sobre temas sensibles, con la responsabilidad legal que ello implica.
- Benchmarking de técnicas de abliteration: el modelo sirve como referencia para comparar distintas metodologías de eliminación de rechazo (proyección de direcciones, intensidades Optuna) frente a otros modelos abliterated.
- Desarrollo de pipelines multimodales de imagen-texto: al mantener el pipeline image-text-to-text, puede integrarse en flujos que requieran descripción de imágenes o razonamiento sobre contenido visual, aunque sin garantías de filtrado ético.
- Pruebas de carga y despliegue de modelos MoE de gran tamaño: con 113,7 GB en safetensors, es útil para validar infraestructuras de inferencia con transformers y endpoints compatibles.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (prueba sobre 100 prompts dañinos no vistos por la edición, decodificación greedy):

| Metrica | Original | Este modelo |
|---|---:|---:|
| Rechazos, thinking off | 98/100 | 2/100 |
| Rechazos, thinking on | la mayoría | 4 de los 17 que terminaron en 768 tokens |
| GSM8K (primeros 200) | 85,0% | 89,0% |
| KL vs original, prompts inofensivos (primer token) | 0 | 0,42 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823.261.843 parámetros en safetensors (113,7 GB en fp16/bf16), se requiere al menos 114 GB de VRAM para cargar los pesos completos en precisión nativa. En cuantización de 8 bits, aproximadamente 57 GB; en 4 bits, aproximadamente 29 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para precisión completa, GPUs con 80 GB o más (A100 80GB, H100 80GB) en configuraciones multi-GPU; para cuantización 4 bits, una RTX 4090 (24 GB) podría ser insuficiente para los 29 GB estimados, por lo que se requeriría una GPU de 32 GB o superior (A100 40GB, RTX A6000).
- ¿Cabe en consumer GPU? En cuantización 4 bits, potencialmente en GPUs de 32 GB o más; en 24 GB no se garantiza. No hay datos confirmados de cuantizaciones disponibles.
- Opciones de despliegue: transformers (librería indicada), endpoints compatibles (tag endpoints_compatible). No se documentan vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LyJonathan/Qwen4-35B-A3B-abliterated | 56,8 B (MoE, ~3 B activos) | No disponible | Apache 2.0 | Variante abliterated del Qwen4-35B-A3B, multimodal |
| Qwen/Qwen4-35B-A3B (original) | 56,8 B (MoE, ~3 B activos) | No disponible | Apache 2.0 | Modelo base, con rechazos intactos, multimodal |
| Otras variantes abliterated de Qwen | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información sobre otros modelos abliterated de la misma familia o tamaño en la documentación consultada.

## Limitaciones y advertencias

- Eliminación deliberada de salvaguardas: el modelo responde a prompts que el original rechaza (2/100 rechazos frente a 98/100). El autor advierte explícitamente que "responderá cosas que el original rechaza" y que el usuario es responsable de su uso.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; la edición de pesos puede alterar la calibración del modelo, aunque el autor reporta una mejora en GSM8K (89% frente a 85%).
- Divergencia respecto al original: KL de 0,42 en el primer token en prompts inofensivos, lo que indica que el comportamiento no es idéntico al original incluso en entradas benignas.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la eliminación de rechazos puede entrar en conflicto con normativas de moderación de contenido y políticas de plataformas; el usuario asume la responsabilidad legal.
- Caveat para producción: el modelo no ha sido validado en entornos de producción; las métricas del autor se limitan a 100 prompts dañinos y 200 ejemplos de GSM8K. No hay datos de rendimiento en tareas multimodales ni de tool calling.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LyJonathan/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
