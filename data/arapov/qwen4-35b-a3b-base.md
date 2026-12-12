# arapov/qwen4-35b-a3b-base

## Resumen
El modelo `arapov/qwen4-35b-a3b-base` es una publicación derivada del modelo base `Qwen/Qwen4-35B-A3B` de Alibaba Qwen, distribuida por el usuario arapov en Hugging Face bajo licencia Apache 2.0. Se trata de una variante "abliterated" (es decir, con las capas de rechazo eliminadas quirúrgicamente mediante técnicas de ablación de direcciones de activación) del modelo original, orientada a usos sin restricciones de contenido. La model card referencia explícitamente el trabajo de huihui-ai, lo que sugiere que la publicación de arapov replica o redistribuye la versión `Huihui-Qwen4-35B-A3B-abliterated`.

El modelo conserva la arquitectura MoE del Qwen4 original, con un pipeline declarado `image-text-to-text` que indica capacidades multimodales (visión y texto). El recuento real de parámetros en los safetensors es de 56.823.261.843, aunque la nomenclatura comercial lo denomine "35B-A3B" (35 mil millones totales, 3 mil millones activos por token, presumiblemente). Esta discrepancia entre el nombre y el peso real de los ficheros debe tenerse en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que documenta una variante sin censura de un modelo multimodal de gran tamaño, un tipo de publicación que interesa a investigadores en seguridad de IA, red teaming y estudios de alineación, pero que también plantea riesgos importantes de uso indebido. La información disponible es escasa (0 descargas, 0 likes, creado el 12 de diciembre de 2026) y muchos datos técnicos no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B, no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe versión Ollama `huihui_ai/Qwen4-abliterated`; el repo incluye parches safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); parches en `abliterated-patch-all`; GGUF vía Ollama no confirmado en esta ficha |

## Arquitectura y entrenamiento
El modelo base `Qwen/Qwen4-35B-A3B` es un transformer con arquitectura de mezcla de expertos (MoE) y capacidades multimodales, según el pipeline `image-text-to-text` declarado. La variante publicada por arapov aplica abliteration, una técnica que identifica la dirección de activación asociada a los rechazos en el espacio latente y la proyecta fuera de las capas del modelo para eliminar la tendencia a negarse a responder. Según la model card de huihui-ai referenciada, se ablacionan únicamente las capas 3 a 31 (indexadas desde 0), lo que deja intactas las capas iniciales y finales.

El repositorio incluye un directorio `abliterated-patch-all` con ficheros de parche que permiten ajustar la intensidad de la ablación capa por capa sobre el modelo original Qwen4-35B-A3B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La técnica de abliteration no requiere reentrenamiento: es una modificación post-hoc de los pesos.

## Capacidades
- Generación de texto conversacional multilingüe (idiomas no especificados en la información disponible).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), lo que sugiere capacidades de visión.
- Razonamiento de múltiples pasos, presumiblemente con modo de pensamiento (la model card menciona etiquetas think en el código de ejemplo).
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen4, no verificadas en esta información).
- Tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente: no confirmado.
- Comportamiento sin rechazos (uncensored): el modelo está diseñado para no negarse a responder a peticiones que el modelo base rechazaría.

## Casos de uso
- Investigación en seguridad y alineación de IA: el modelo sirve para estudiar cómo la abliteration afecta a la distribución de respuestas y a las capacidades del modelo base, comparando ambos en tareas controladas de red teaming.
- Red teaming y evaluación de robustez: permite generar respuestas que un modelo alineado rechazaría, lo que facilita la construcción de conjuntos de datos adversarios para entrenar clasificadores de seguridad.
- Análisis de sesgos y contenido dañino en entornos de laboratorio: útil para medir qué tipos de contenido emergen cuando se eliminan las capas de rechazo, con fines de auditoría.
- Prototipado de aplicaciones creativas sin restricciones editoriales: escritura de ficción con temáticas sensibles, guiones o narrativa adulta en contextos donde el equipo asume la responsabilidad del contenido generado.
- Investigación sobre mecanismos de refusal en modelos MoE multimodales: la posibilidad de aplicar parches por capas (`abliterated-patch-all`) permite estudiar qué capas concentran la dirección de rechazo.
- Evaluación comparativa de técnicas de ablación: comparar la versión de arapov con la de huihui-ai y con el modelo base para medir el impacto en benchmarks de capacidad y seguridad.
- Docencia y divulgación sobre técnicas de modificación de pesos: ejemplo práctico de cómo se altera un modelo sin reentrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 113,6 GB solo para los pesos (56.823 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: ~57 GB; en 4 bits: ~28-30 GB (estimación teórica, no confirmada para este modelo).
- GPU recomendadas para bfloat16: múltiples A100 80GB o H100 80GB (al menos 2, posiblemente 4 según el contexto y el batch).
- En consumer GPU: no cabe en una sola RTX 4090 (24 GB) en bfloat16; en cuantización de 4 bits podría caber en una RTX 4090 o en dos RTX 3090/4090, pero no está confirmado para esta variante.
- Opciones de despliegue: `transformers` con `device_map="auto"` (el código de ejemplo de la model card usa `AutoModelForCausalLM` con `trust_remote_code=True`); Ollama mediante `huihui_ai/Qwen4-abliterated`; vLLM, TGI y llama.cpp no confirmados para esta variante concreta.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos (según nomenclatura), el throughput por token debería ser comparativamente alto respecto a un modelo denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| arapov/qwen4-35b-a3b-base (esta ficha) | 56,8B totales (3B activos según nombre) | no disponible | imagen-texto | Apache 2.0 | Variante abliterated, 0 descargas |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | mismo base | no disponible | imagen-texto | Apache 2.0 | Fuente original de la abliteration, con parches por capas |
| Qwen/Qwen4-35B-A3B | 35B-A3B (según nombre) | no disponible | imagen-texto | Apache 2.0 | Modelo base alineado, con rechazos |
| Qwen2.5-VL-32B (referencia de generación anterior) | 32B densos | 128K (típico en Qwen2.5-VL) | imagen-texto | Apache 2.0 | Alternativa densa multimodal de tamaño comparable, sin ablación |

## Limitaciones y advertencias
- La abliteration elimina los mecanismos de rechazo, lo que incrementa sustancialmente el riesgo de generar contenido dañino, ilegal o sexualmente explícito. No es apto para aplicaciones de cara al público sin filtros adicionales.
- La técnica de abliteration puede degradar capacidades del modelo base (razonamiento, instrucciones, coherencia) al alterar direcciones de activación que también participan en otras funciones; no hay evaluaciones publicadas que cuantifiquen esta degradación.
- Riesgo elevado de alucinación: no hay datos de benchmarks que permitan estimar la fiabilidad factual.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado y su distribución.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- El pipeline declarado es `image-text-to-text`, pero el código de ejemplo usa `AutoModelForCausalLM`, lo que puede indicar una configuración incorrecta o incompleta para uso multimodal.
- La discrepancia entre el nombre "35B" y los 56,8B reales en safetensors debe verificarse antes de dimensionar la infraestructura.
- El directorio `abliterated-patch-all` contiene parches que no se cargan directamente; requieren aplicar sobre el modelo base, lo que añade complejidad operativa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/arapov/qwen4-35b-a3b-base
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión de huihui-ai referenciada: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- README de parches safetensors: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/blob/main/abliterated-patch-all/README-safetensors-patch.md
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/main/abliterated-patch-all
- Repositorio de la técnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- Releases de Ollama: https://github.com/ollama/ollama/releases
