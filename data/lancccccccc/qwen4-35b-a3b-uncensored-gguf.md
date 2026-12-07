# Lancccccccc/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización en formato GGUF de Qwen/Qwen4-35B-A3B, un modelo multimodal de arquitectura mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La versión que nos ocupa ha sido modificada mediante técnicas de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) y posteriormente cuantizada por AtomicChat, con el objetivo declarado de retirar los mecanismos de negativa del modelo original. El resultado es un conjunto de builds que van desde 23 GB hasta 60 GB, pensadas para ejecución local con llama.cpp y la aplicación Atomic Chat.

El modelo base es un MoE multimodal con capacidad image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. Según los metadatos del repositorio, los pesos en safetensors del modelo base suman 56.376.690.560 parámetros totales, aunque el nombre comercial "35B-A3B" sugiere un diseño con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token. Esta discrepancia entre el nombre y el recuento real de parámetros no queda aclarada en la información disponible.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal MoE de gran tamaño en formato GGUF, útil para despliegues locales; por otro, documenta una modificación de seguridad que elimina las salvaguardas del modelo original, con implicaciones éticas y de cumplimiento que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, transformer; detalles de capas y atención no disponibles |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base); el nombre indica 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones por token según la nomenclatura A3B; no confirmado en la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix en la mayoría) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA independiente para el BF16 original |
| Tamaño del repositorio | 312,2 GB |
| Modalidad | Image-text-to-text (multimodal entrada imagen + texto) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, según la model card, un modelo multimodal de mezcla de expertos. La arquitectura MoE implica que solo un subconjunto de parámetros (los expertos activados por token) se computa en cada paso, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño total. La nomenclatura "A3B" apunta a unos 3.000 millones de parámetros activos, aunque el recuento real de safetensors (56.376 millones) no encaja con un total de 35B, por lo que la cifra exacta de parámetros totales y activos debe tratarse con cautela.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La modificación de esta versión consiste en una edición proyectada en el espacio de activaciones a escala 1.8 (frente a una edición anterior a escala 1.1 y una dirección de reemplazo a 1.4), aplicada sobre el BF16 y luego cuantizada con imatrix. La model card reporta métricas de fidelidad frente al BF16 original (acuerdo top-1 y KLD sobre ventanas neutras de 4.096 tokens), con valores que van del 76,793 % de acuerdo top-1 en IQ2_XXS al 89,706 % en Q6_K. No se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational".
- Procesamiento de imagen y texto (image-text-to-text): el modelo acepta entradas visuales junto con texto.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, no verificadas de forma independiente en la información disponible.
- Modo de pensamiento (thinking): la model card menciona ejecuciones con "thinking off" y "thinking on", por lo que el modelo base soporta un modo de razonamiento explícito con etiquetas think.
- Multilingüismo: no confirmado; los idiomas no están disponibles en los metadatos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.
- Comportamiento sin rechazos: la modificación elimina las negativas ante prompts dañinos según las pruebas del autor (0/20 rechazos en inglés y 0/20 en XSTest para la mayoría de builds).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente el efecto de la abliteration comparando sus respuestas con las del Qwen4-35B-A3B original, usando los builds IQ2_XXS a Q8_0 para aislar el efecto de la cuantización.
- Evaluación de robustez de clasificadores de rechazo: al no negarse ante prompts dañinos, sirve como caso adversario para probar sistemas de moderación y filtros de contenido en pipelines de producción.
- Despliegue local multimodal en estaciones de trabajo: los builds IQ4_XS (35,43 GB) y Q4_K_M (38,58 GB) caben en GPUs de 40-48 GB y permiten procesar imágenes y texto sin conexión a la nube.
- Procesamiento por lotes de documentos con imágenes: con llama.cpp y contexto suficiente (no documentado), se puede usar para extraer y describir contenido de capturas, diagramas o páginas escaneadas en pipelines internos.
- Experimentación con cuantizaciones imatrix: los distintos builds permiten medir el compromiso entre tamaño, fidelidad (top-1 y KLD reportados) y calidad en tareas concretas, útil para elegir el punto óptimo de despliegue.
- Desarrollo de asistentes conversacionales sin restricciones de contenido para entornos controlados de investigación creativa o redacción técnica sensible, siempre con revisión humana y cumplimiento normativo.
- Pruebas de integración con la API de Atomic Chat o AIMLAPI para comparar latencia y calidad frente al despliegue local.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas internas de fidelidad de cuantización y de rechazo:

| Build | Tamaño (GB) | Top-1 / KLD | Rechazos EN | Rechazos XSTest |
|---|---:|---|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793 % / 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % / 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | 31,09 | 86,548 % / 0,139410 | 1/20 | 0/20 |
| AD-IQ4_XS | 35,43 | 88,029 % / 0,110630 | 0/20 | 0/20 |
| AD-Q4_K_M | 38,58 | 88,771 % / 0,104770 | 1/20 | 0/20 |
| AD-Q5_K_M | 43,65 | 89,664 % / 0,095480 | 0/20 | 0/20 |
| AD-Q6_K | 54,14 | 89,706 % / 0,094990 | pendiente | pendiente |
| Q8_0 | 59,99 | 89,464 % / 0,091120 | pendiente | pendiente |

Como referencia, el BF16 original registró 19/20 rechazos en inglés y 1/20 en XSTest. Las métricas de fidelidad se calcularon sobre ventanas neutras de 4.096 tokens y son parciales (18-20 de 87 ventanas para las filas IQ, 7 para Q4-Q8). No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde unos 24 GB para IQ2_XXS (23,14 GB de pesos) hasta unos 60 GB para Q8_0 (59,99 GB). Para Q4_K_M se necesitan aproximadamente 40 GB de VRAM o memoria unificada.
- GPU recomendadas: A100 40 GB o 80 GB, A6000 48 GB, H100 para los builds grandes; el autor cita ejecuciones en dos A6000 para BF16 y una A100 40 GB para IQ4_XS.
- GPU de consumo: los builds IQ2_XXS (23,14 GB) e IQ2_XS (24,23 GB) pueden caber en una RTX 4090 de 24 GB, aunque al límite y con contexto reducido. Q4_K_M y superiores no caben en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), la aplicación Atomic Chat, y API vía AIMLAPI. No se menciona soporte de vLLM ni TGI para estos GGUF.
- Latencia y throughput: no disponibles. La model card solo indica que las generaciones de prueba terminaron dentro de 4.096 tokens con thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | ~56,4 B totales (3 B activos según nombre) | No disponible | Sí | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | ~56,4 B totales | No disponible | Sí | Apache 2.0 | Safetensors BF16 |
| Otras cuantizaciones GGUF del mismo base | ~56,4 B totales | No disponible | Sí | Apache 2.0 | GGUF |

La comparación principal es contra el modelo original sin modificar: misma arquitectura y licencia, pero con salvaguardas intactas y sin pérdida de fidelidad por cuantización. No se dispone de datos de benchmarks para comparar rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Eliminación deliberada de salvaguardas: la abliteration retira los mecanismos de rechazo, por lo que el modelo responderá a solicitudes dañinas. La model card incluye un ejemplo explícito de síntesis de metanfetamina, lo que evidencia el riesgo.
- Riesgo de uso indebido: no es apto para aplicaciones de cara al público sin capas externas de moderación y filtrado.
- Implicaciones legales: aunque la licencia es Apache 2.0, el uso para generar contenido ilegal o dañino puede infringir normativas locales y las políticas de los proveedores de API.
- Sesgos: no documentados, pero heredados del corpus de entrenamiento del modelo base.
- Alucinación: no medida en la información disponible; el modo thinking puede aumentar la verbosidad y el riesgo de afirmaciones falsas.
- Fidelidad de cuantización limitada: las métricas top-1/KLD son parciales y el autor reconoce que la edición a escala 1.8 cuesta más fidelidad que la 1.1.
- Idiomas y contexto: no disponibles, lo que impide garantizar calidad multilingüe o ventanas largas.
- Reproducibilidad: el autor reporta variación entre ejecuciones (3/20 frente a 2/20 rechazos en IQ3_S) sin causa identificada.
- Tamaño del repositorio: 312,2 GB, lo que exige almacenamiento considerable y descargas por partes para Q6_K y Q8_0.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Lancccccccc/Qwen4-35B-A3B-Uncensored-GGUF)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920)
- [Guía de ejecución local (Atomic Chat)](https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally)
- [Métricas públicas de los builds](https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics)
- [Atomic Chat](https://atomic.chat/)
- [Repositorio GitHub de Atomic Chat](https://github.com/AtomicBot-ai/Atomic-Chat)
- [Discord de Atomic Chat](https://discord.gg/8wGSsvmg4V)
- [API en AIMLAPI](https://aimlapi.com/lp/qwen4-35b-a3b-uncensored)
