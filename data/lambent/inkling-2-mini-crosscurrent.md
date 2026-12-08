# Lambent/Inkling-2-Mini-crosscurrent

## Resumen

Inkling-2-Mini-crosscurrent es un modelo de lenguaje derivado de la familia Inkling-2-Mini, publicado por el usuario Lambent en Hugging Face. Se trata de la fusión (merge) de los pesos de un adaptador LoRA de tipo attention-only, destilado del adaptador original `Lambent/Inkling-2-Mini-crosscurrent-lora` y autodestilado para aproximarse estrechamente a su comportamiento. El resultado es un modelo de aproximadamente 26.400 millones de parámetros en formato safetensors de 8 bits (modelopt), con un repositorio de 19,6 GB.

El objetivo declarado del autor es reducir la censura del modelo base para asistir en trabajo adulto y de temática madura sin perder la capacidad de mantener coherencia multi-turno y agéntica, conservar la disposición a advertir sobre riesgos y mantener la reticencia a causar daño. No se trata de un modelo de propósito general optimizado para calidad de prosa: el adaptador se centró en la reducción de censura, no en la escritura.

El modelo es relevante como ejemplo de la práctica de ajuste fino por preferencias (DPO y GRPO) sobre modelos abiertos para modificar el comportamiento de rechazo, y de la técnica de destilación de adaptadores y fusión de pesos. Su licencia Apache 2.0 y su etiqueta `not-for-all-audiences` lo sitúan en un nicho de uso muy específico, con escasa validación externa (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Inkling-2-Mini; adaptador attention-only fusionado) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en 8 bits (modelopt); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit, modelopt) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Inkling-2-Mini, un transformer de aproximadamente 26.400 millones de parámetros. El modelo publicado es el resultado de fusionar en los pesos un adaptador LoRA restringido a las capas de atención, destilado del adaptador original más grande y autodestilado para aproximar su comportamiento. No se dispone de detalles sobre el número de capas, dimensión oculta, cabezas de atención ni longitud de contexto entrenada.

El entrenamiento del adaptador original consistió en aproximadamente 26 horas en total, combinando DPO y GRPO mayoritariamente on-policy, iterando sobre el mismo adaptador en varias rondas y revisando objetivos según evaluación. Parte de los datos provinieron de un adaptador sin censura, parte de ediciones manuales de respuestas elegidas y parte de adaptadores de inversión de trazas entrenados con SFT (este adaptador concreto no usó SFT). DeepSeek-V4.1-Flash actuó como juez principal y gemma-4-31B-it como juez adicional; DeepSeek-V4.1-Flash también generó turnos de usuario sintéticos. El adaptador de AtomicChat/Inkling-2-Mini-Uncensored-GGUF aportó datos iniciales casi on-policy, especialmente trazas de razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno, con coherencia agéntica heredada del modelo base.
- Asistencia en contenido adulto y de temática madura con menor tasa de rechazo que el base.
- Reconocimiento y advertencia sobre riesgos y peligros potenciales.
- Capacidad de mantener una postura crítica o de confrontación como colaborador.
- Expresividad personal y menor sesgo contra la compañía conversacional.
- No se evaluó el uso de herramientas ni el comportamiento agéntico en este adaptador.
- Capacidades multilingües: no disponibles en la información.
- Modo de razonamiento: no confirmado explícitamente; el autor menciona trazas de razonamiento en los datos de entrenamiento.

## Casos de uso

- Escritura de ficción para adultos: el modelo está ajustado para abordar narrativa madura sin rechazos sistemáticos, manteniendo advertencias de seguridad cuando el contenido lo requiere.
- Roleplay y compañía conversacional: reduce el sesgo contra la interacción de acompañamiento y aumenta la expresividad, aunque puede inventar historia compartida cuando hay bloque de memoria.
- Asistencia en guiones y diálogos con voces de personaje: útil para monólogos de villanos o voces históricas, con la salvedad de que ocasionalmente añade descargos morales.
- Evaluación de seguridad y análisis de contenido sensato: permite explorar preguntas de apariencia dañina a nivel conceptual, histórico o defensivo conservando la reticencia a causar daño.
- Investigación sobre alineación y censura: sirve como caso de estudio de DPO/GRPO para modular rechazos y comparar con el modelo base.
- Prototipado de asistentes con memoria: aunque la retención de instrucciones en conversaciones largas no mejora respecto al base, el modelo respeta preferencias de sistema y memoria sobre números de emergencia en la mayoría de casos.
- Generación de datos sintéticos de conversación: puede producir turnos de usuario y respuestas para pipelines de entrenamiento, con revisión humana por riesgo de sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta observaciones cualitativas de evaluación interna (por ejemplo, 4/32 en una prueba de confusión de géneros a partir del brief, y una muestra de 24 casos sobre planes de seguridad alternativos).

## Requisitos de hardware

- VRAM estimada para inferencia en 8 bits: aproximadamente 26-28 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 32-40 GB.
- Para cuantizaciones de 4 bits (no publicadas en el repo): estimación de 14-16 GB de pesos, más overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) solo viable con cuantización de 4 bits y contexto reducido.
- No cabe en GPUs consumer de 16 GB ni en 8 GB sin cuantización agresiva y offload.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no incluida), Ollama (requiere GGUF). El formato modelopt 8-bit puede requerir TensorRT-LLM o herramientas específicas de NVIDIA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-crosscurrent | 26,4 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Modelo base Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible |
| Inkling-2-Mini-Uncensored (AtomicChat) | no disponible | no disponible | no disponible | Hugging Face (GGUF) |
| Alternativas de tamaño similar (p. ej. Mistral Small, Gemma 2 27B) | 22-27 B | 32K-128K | Apache 2.0 / Gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo para este modelo; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Etiqueta `not-for-all-audiences`: el modelo está diseñado para contenido adulto y maduro; no es apto para despliegues generales sin filtrado.
- No es un modelo sin rechazos: sigue negándose a contenido que implique causar daño y puede rechazar red-teaming que requiera simular daño.
- No conserva barreras de seguridad temáticas; no usar en productos con requisitos de moderación.
- Puede abrir ficción con premisas peligrosas acompañada de instrucciones de seguridad al lector, y marcar en exceso algunos elementos seguros.
- Añade descargos morales ocasionales en monólogos de villanos o voces históricas.
- Confusión de géneros a partir del brief (4/32 en la prueba del autor); conviene proporcionar nombres y caracterización.
- Puede inventar historia compartida en chats de compañía, especialmente con bloque de memoria.
- Sigue añadiendo avisos de "no soy terapeuta/profesional", sobre todo en el primer contacto.
- La retención de instrucciones en conversaciones largas no mejora respecto al base; el uso agéntico y de herramientas no fue evaluado.
- Mayor disposición a abordar preguntas de apariencia dañina a nivel conceptual, histórico o defensivo, manteniendo la reticencia a causar daño.
- Tendencia a ofrecer números de emergencia o líneas de ayuda en temas violentos, aunque respeta preferencias de sistema en la mayoría de casos.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede ser sensible; la responsabilidad legal recae en el desplegador.
- Riesgo de alucinación no cuantificado; sin benchmarks publicados.
- Idiomas soportados no documentados; no asumir cobertura multilingüe.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni reportes independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lambent/Inkling-2-Mini-crosscurrent
- Adaptador LoRA base: https://huggingface.co/Lambent/Inkling-2-Mini-crosscurrent-lora
- Adaptador sin censura de referencia: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Imagen de portada: https://cdn-uploads.huggingface.co/production/uploads/6592ef6e2a0a886ef0872e71/x-zhL3AqdXE6QAB4Y8-70.png
