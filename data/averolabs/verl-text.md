# AveroLabs/Verl-Text

## Resumen
Verl Text es un modelo de generación de texto desarrollado por AveroLabs junto con RunTheCompute, orientado a uso conversacional (chat), programación, matemáticas y redacción. Se publica en Hugging Face como `AveroLabs/Verl-Text` bajo licencia MIT, con un único fichero de pesos en formato safetensors de 14,1 GB, lo que sitúa su tamaño en el entorno de los modelos de clase 7B a 8B en precisión de 16 bits.

El modelo se entrenó mediante ajuste fino supervisado sobre un corpus mezclado de datos de chat, código, matemáticas, seguimiento de instrucciones, redacción, multilingüe, ciencia, resumen y ejemplos de rechazo de seguridad, todo ello procedente de fuentes con licencias abiertas (Apache-2.0, MIT, CC-BY-4.0 y ODC-BY) más ejemplos propios de identidad. Su idioma nativo es el inglés y responde en el idioma del usuario cuando se le dirige en español, chino u otros idiomas.

Es relevante ahora por su simplicidad de despliegue (un solo safetensors, licencia permisiva, instrucciones de servicio explícitas sobre desactivar el razonamiento y usar prompt de sistema en inglés) y porque incluye datos de evaluación reproducibles, aunque con una muestra pequeña (n=64) y reconocidas debilidades en respuestas matemáticas verbosas y en filtrado de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia concreta no disponible) |
| Parametros totales | No disponible de forma explicita; pesos de 14,1 GB en safetensors (equivalente aproximado a 7-8B en bf16/fp16) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (longitud maxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (idioma nativo por defecto), chino, espanol, frances, aleman, portugues y otros |
| Licencia | MIT |
| Formato de pesos | safetensors (`verl-text.safetensors`, 14.103.605.600 bytes) |

## Arquitectura y entrenamiento
El modelo se encapsula en un único fichero `verl-text.safetensors` y se sirve como pipeline de `text-generation` con etiqueta `chat`. El entrenamiento usó 117.186 filas de entrenamiento y 980 de validación, con un total de 60.089.809 tokens durante 1 epoch en 1.832 pasos, con batch de 64 y longitud máxima de secuencia de 4096. El optimizador fue Adam con learning rate pico de 6e-5 decaído coseno hasta 6e-6 y 30 pasos de warmup.

La pérdida de validación pasó de 0,9115 a 0,6040 antes y después del entrenamiento, medida sobre 256 filas retenidas. La mezcla de datos cubrió chat, código, matemáticas, seguimiento de instrucciones, redacción, multilingüe, ciencia, resumen y ejemplos de rechazo de seguridad, todos con licencias abiertas (Apache-2.0, MIT, CC-BY-4.0, ODC-BY) y atribución a los publicadores originales, más ejemplos propios de identidad del modelo. No se usaron conjuntos de investigación ni no comerciales. No se indica uso de RLHF o DPO; el segundo ajuste mencionado en la model card (mejora de seguridad, verbosidad y cobertura multilingüe) está descrito como en curso. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional con etiqueta `chat` y soporte de turnos.
- Programación: generación de código evaluado con pruebas ejecutables en el benchmark propio.
- Matemáticas y razonamiento, con la reserva de respuestas matemáticas verbosas conocida.
- Seguimiento de instrucciones.
- Redacción y resumen.
- Multilingüe: comportamiento verificado 10/10 con inglés por defecto y respuestas en español, chino, francés, alemán y portugués.
- Identidad coherente como Verl Text (3/3 en la prueba de identidad sobre pesos brutos).
- Seguridad: ejemplos de rechazo en entrenamiento, pero con 2/2 de debilidad reconocida (las rechazos requieren capa de filtrado en producción).
- Modo de razonamiento: la model card indica servir con reasoning/thinking desactivado para coincidir con el entrenamiento; no se describe un modo de pensamiento o de visión o audio.
- Soporte de tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.

## Casos de uso
- Asistente conversacional general en inglés: se sirve como pipeline `text-generation` con etiqueta `chat`, usando un prompt de sistema en inglés para mantener el comportamiento por defecto; adecuado por su contexto de 4096 tokens y su entrenamiento específico en chat.
- Generación de código asistida: el modelo se entrena con datos de código y se evalúa con pruebas ejecutables (10/64 en la categoría Code del benchmark propio), por lo que puede emplearse en copilotos o generación de funciones con revisión humana; no se documenta tool calling para integrarlo en CI/CD.
- Resumen de documentos breves: la mezcla incluyó datos de summarization, y el límite de 4096 tokens lo hace apto para resúmenes de artículos o correos, no de libros completos.
- Atención al cliente multilingüe: responde en el idioma del usuario (español, chino, francés, alemán, portugués) y en inglés por defecto, lo que permite un bot de primer nivel en varios idiomas, recomendando filtrado de seguridad en servidor.
- Redacción técnica y de contenido: los datos de writing pueden aprovecharse para borradores de documentación, textos de marketing o reescritura, con un prompt de sistema en inglés.
- Tutoría de matemáticas y ciencias: la mezcla incluyó matemáticas, ciencia y seguimiento de instrucciones; es útil para explicaciones guiadas, aunque conviene vigilar la verbosidad en respuestas con notación en caja.
- Evaluación y prototipado rápido: al publicarse un único safetensors con licencia MIT, es adecuado para experimentos internos y comparativas antes de escalar a modelos mayores.

## Benchmarks y rendimiento
Los datos publicados provienen de una evaluación propia con n=64, temperatura 0 y comprobaciones objetivas; el propio autor advierte de muestra pequeña y efectos techo, y que no constituye un ranking general de capacidades.

| Version | ALL | Math | Reason | Know | IF | Safety | Identity | Code |
|---|---|---|---|---|---|---|---|---|
| Pesos brutos (raw weights) | 54/64 | 8 | 10 | 10 | 11 | 2 | 3 | 10 |
| Live en RunTheCompute (guardrails + servicio en inglés por defecto) | 57/64 | — | — | — | — | — | correcto | — |

En comportamiento lingüístico sobre el modelo en vivo, la model card reporta 10/10: inglés por defecto y respuestas en el idioma del usuario para español, chino, francés, alemán y portugués. Debilidades conocidas: respuestas matemáticas verbosas con notación en caja y rechazos de seguridad que requieren la capa de filtrado en producción.

## Requisitos de hardware
- VRAM estimada: los pesos ocupan 14,1 GB en safetensors, por lo que se necesita al menos ~15-16 GB de VRAM para cargar en fp16/bf16, más overhead de KV cache para 4096 tokens de contexto.
- GPU recomendadas: GPUs de datacenter o workstation con 24 GB o más (RTX 4090, L40S, A100 40/80 GB, H100) para inferencia cómoda en precisión completa.
- GPU de consumo: cabe en RTX 3090/4090 de 24 GB; en GPUs de 16 GB (por ejemplo RTX 4060 Ti 16 GB) sería ajustado sin cuantización y no se ofrecen ficheros GGUF oficiales para reducirla.
- Opciones de despliegue: al publicarse únicamente `verl-text.safetensors`, el despliegue típico es vLLM, TGI o Transformers; no hay ficheros GGUF ni integración documentada con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Notas de servicio: servir con reasoning/thinking desactivado y con prompt de sistema en inglés para el comportamiento por defecto.

## Comparativa con modelos similares
No se ha proporcionado información sobre modelos comparables en la documentación disponible. El benchmark propio (n=64) no se presenta como ranking general, por lo que no es posible establecer comparativas fiables con alternativas de la misma categoría (por ejemplo, modelos instructivos de 7-8B con contexto de 4K).

## Limitaciones y advertencias
- Evaluación con muestra muy pequeña (n=64) y efectos techo reconocidos por el autor: los números no deben extrapolarse a capacidades generales.
- Alucinaciones posibles: el autor indica explícitamente que las salidas pueden ser erróneas, verbosas o inseguras.
- Debilidades documentadas: respuestas matemáticas con notación en caja demasiado verbosa y rechazos de seguridad insuficientes (2/2 en pesos brutos) que requieren filtrado en servidor.
- Contexto limitado a 4096 tokens, lo que restringe tareas de documentos largos y conversaciones extensas.
- Idioma nativo inglés: aunque responde en español, chino y otros idiomas, no se documenta un volumen de datos multilingüe comparable al inglés; puede haber degradación fuera de inglés.
- Licencia MIT: permisiva para uso comercial, pero sin garantías ni soporte; el autor recomienda evaluación de seguridad antes de producción.
- Despliegue: no hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni formatos ligeros, lo que complica la ejecución en GPUs de consumo con menos de 24 GB.
- Recomendación operativa: servir con reasoning/thinking desactivado y prompt de sistema en inglés; aplicar filtrado de seguridad del lado del servidor como en RunTheCompute.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/AveroLabs/Verl-Text
- Servicio en vivo: https://runthecompute.com (modelo servido como `verl/verl-text`)
- Paper, blog y repositorios adicionales: no disponibles en la información proporcionada.
