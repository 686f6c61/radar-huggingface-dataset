# Chechen123/Duopra

## Resumen

Duopra es un modelo any-to-any de diálogo hablado en tiempo completo (full-duplex) desarrollado por el usuario Chechen123 y publicado en Hugging Face bajo licencia MIT. Se trata de un fine-tuning del modelo base inclusionAI/Realtime-Venus, orientado a la construcción de agentes de voz capaces de mantener conversaciones bidireccionales simultáneas, con soporte para streaming, tool calling y function calling. Con aproximadamente 9.370 millones de parámetros, se posiciona en el rango de modelos de tamaño medio que pueden desplegarse en infraestructura relativamente modesta.

El modelo emplea la librería transformers con código personalizado (custom_code) y se distribuye tanto en safetensors como en ONNX, lo que facilita su integración en pipelines de inferencia heterogéneos. Su pipeline declarado es any-to-any, lo que implica capacidad de procesar y generar modalidades distintas (audio y texto), aunque los idiomas soportados declarados son únicamente inglés y chino.

La relevancia de Duopra radica en su enfoque hacia el diálogo hablado full-duplex, un paradigma que permite al agente escuchar y hablar de forma simultánea, a diferencia de los sistemas por turnos tradicionales. Esto lo hace adecuado para aplicaciones de voz interactivas de baja latencia, como asistentes telefónicos o interfaces conversacionales en tiempo real. El acceso al modelo está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo any-to-any basado en inclusionAI/Realtime-Venus, con custom_code) |
| Parametros totales | 9.371.820.434 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de Duopra más allá de que se trata de un fine-tuning del modelo inclusionAI/Realtime-Venus y que requiere código personalizado (custom_code) para su carga en transformers. El pipeline any-to-any y las etiquetas speech, spoken-dialogue y full-duplex sugieren una arquitectura orientada a la conversación hablada bidireccional, probablemente con componentes de codificación y decodificación de audio junto con un núcleo de lenguaje. No se especifican detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. La presencia de formatos ONNX junto a safetensors indica que el modelo ha sido exportado para inferencia optimizada, lo que puede facilitar su despliegue en entornos de producción con aceleración por hardware. Cualquier detalle adicional sobre la arquitectura y el proceso de entrenamiento debe considerarse no disponible en la información proporcionada.

## Capacidades

- Generación de diálogo hablado en tiempo real con soporte full-duplex, permitiendo interacción simultánea de escucha y habla.
- Procesamiento any-to-any, con entrada y salida en modalidades de audio y texto.
- Soporte de tool calling y function calling, lo que permite al modelo invocar herramientas externas durante la conversación.
- Capacidades de streaming, adecuadas para aplicaciones de voz de baja latencia.
- Orientado a agentes de voz (voice-agent) y diálogo hablado (spoken-dialogue).
- Capacidades multilingües limitadas a inglés (en) y chino (zh).
- Extracción de características (feature-extraction) según los tags del modelo.
- No se documentan capacidades de visión, matemáticas avanzadas ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo puede gestionar conversaciones de voz full-duplex, escuchando y respondiendo de forma simultánea, lo que reduce la latencia percibida y mejora la naturalidad en comparación con sistemas por turnos.
- Agentes de voz para centros de contacto: gracias al soporte de tool calling, el agente puede consultar sistemas de CRM o bases de conocimiento durante la llamada y proporcionar respuestas contextualizadas en inglés o chino.
- Asistentes virtuales embebidos en dispositivos: su tamaño de ~9.370 millones de parámetros y la disponibilidad de pesos ONNX permiten desplegarlo en servidores de gama media para aplicaciones de asistencia por voz en tiempo real.
- Transcripción y respuesta conversacional en streaming: el modelo puede integrarse en pipelines de audio en vivo para generar respuestas habladas mientras se recibe el flujo de entrada, útil en aplicaciones de subtitulado interactivo o traducción oral.
- Automatización de reservas y gestión de citas: con function calling, el modelo puede interpretar la intención del usuario hablado y ejecutar acciones como reservar una cita o consultar disponibilidad en un sistema externo.
- Pruebas de concepto en investigación de diálogo hablado: al ser un modelo abierto con licencia MIT, sirve como base para experimentos académicos sobre interacción full-duplex y evaluación de agentes conversacionales.
- Integración en sistemas de voz para comercio electrónico: el agente puede gestionar consultas de productos y procesar pedidos mediante llamadas a funciones, manteniendo una conversación fluida en inglés o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.370 millones de parámetros, en precisión FP16 se requieren aproximadamente 18,7 GB de VRAM solo para los pesos, más overhead de activaciones y caché. En cuantización de 8 bits, alrededor de 9,4 GB; en 4 bits, unos 4,7 GB (estimaciones teóricas, no confirmadas para este modelo).
- GPU recomendadas: para FP16, GPU con 24 GB o más, como RTX 4090, A10G, L4 (esta última con limitaciones) o A100/H100 para mayor throughput. Para cuantización 4 bits, podría caber en GPU consumer de 8-12 GB, como RTX 3060/4060, aunque no se confirma soporte de cuantización.
- Si cabe en consumer GPU: probablemente en RTX 4090 (24 GB) en FP16, y en GPUs de 8-12 GB con cuantización, sujeto a disponibilidad de herramientas compatibles.
- Opciones de despliegue: transformers con custom_code, ONNX Runtime para los pesos exportados. No se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Duopra | 9.370 M | no disponible | en, zh | MIT | Restringido (gated) |
| inclusionAI/Realtime-Venus (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de diálogo hablado comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. El modelo base Realtime-Venus es la referencia más directa, pero no se detallan sus especificaciones en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en respuestas habladas donde la verificación es más difícil.
- No se documentan sesgos conocidos, pero al ser un fine-tuning de un modelo base no se puede descartar la herencia de sesgos del modelo original.
- Licencia MIT permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que puede limitar la redistribución.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para conversaciones de larga duración.
- Requiere código personalizado (custom_code) para su carga, lo que puede complicar la integración en herramientas estándar.
- No se confirma soporte para cuantización ni para frameworks de serving optimizado como vLLM o TGI.
- El modelo está orientado a diálogo hablado; su rendimiento en tareas de texto puro o razonamiento complejo no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Chechen123/Duopra
- Modelo base: https://huggingface.co/inclusionAI/Realtime-Venus
- Paper referenciado (arXiv:2611.25773): no se dispone de URL directa en la información proporcionada.
