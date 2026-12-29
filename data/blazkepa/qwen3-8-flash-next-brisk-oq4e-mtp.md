# blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP

## Resumen

Qwen3.8-Flash-Next-Brisk-oQ4e-MTP es un ajuste fino (finetune) del modelo Qwen3.8-Flash-Next-norev-oQ4e-MTP, publicado por el usuario blazkepa en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) cuantizado en 4 bits (formato oQ4e) y optimizado para ejecución local en Apple Silicon mediante la librería MLX y el runtime oMLX. El modelo está en inglés y orientado a generación de texto con capacidades de codificación y razonamiento.

La innovación principal de "Brisk" es un LoRA de rango 16 que enseña al modelo a detener su razonamiento una vez que ha verificado su respuesta. Según la model card, el modelo base norev, con el modo de pensamiento activado, seguía generando tokens mucho después de haber encontrado una solución válida (28 de 100 respuestas de un benchmark de código alcanzaban el límite de 32 000 tokens). El LoRA se entrenó con 210 trazas de pensamiento generadas por el propio modelo, cortadas en el punto donde la respuesta ya superaba los tests, sin introducir conocimiento nuevo ni salidas de otros modelos.

El modelo también incorpora Multi-Token Prediction (MTP) para decodificación especulativa, con una tasa de aceptación de borradores del 89 % según el autor. En el benchmark LiveCodeBench de 100 tareas, el autor reporta un pass@1 de 87 frente a modelos como Claude Opus 4.8 (85), Claude Opus 5.5 (95) o Gemini 4 Neon (96), en una comparativa que el propio autor califica de no estrictamente equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet y Multi-Token Prediction (MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona ejecuciones con contextos de hasta 19 000 tokens y límites de salida de 32 000 a 64 000 tokens) |
| Tipos de cuantizacion | oQ4e (4 bits en expertos enrutados `down_proj`; 8 bits en el LoRA mergeado) |
| Idiomas soportados | inglés (en) |
| Licencia | qwen-community-1.0 (Other) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un MoE basado en Qwen3.8-Flash-Next, con un bloque denominado "qwen4_exp" en los tags, que incorpora capas de Gated DeltaNet junto a atención estándar. Sobre el modelo base norev se ha aplicado un LoRA de rango 16 sobre las proyecciones de atención, Gated DeltaNet y el shared-expert, afectando a 300 tensores, todos ellos en 8 bits. En la revisión de diciembre de 2026, los expertos enrutados `down_proj` se re-cuantizaron de 6 a 4 bits en las 48 capas y en la cabeza MTP, sin perder la edición norev, mediante GPTQ sobre la rejilla original del modelo base. La tabla de n-gramas y la torre de visión no fueron modificadas.

El entrenamiento del LoRA consistió en muestrear las propias trazas de razonamiento de norev sobre 210 problemas de entrenamiento, localizar el punto en que la respuesta ya pasaba los tests y ajustar el modelo sobre esas trazas truncadas en ese punto. No se usaron salidas de otros modelos ni datos nuevos. Según el autor, con el pensamiento activado a esfuerzo `xhigh`, la puntuación pasa de 69 a 75 y 78 en dos ejecuciones, y menos respuestas alcanzan el límite de tokens (28 → 20 y 17). El coste es que las respuestas sin pensamiento se vuelven más largas. El modelo cuenta con decodificación especulativa MTP, con un 89 % de aceptación de borradores en el benchmark corto de código.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Codificación: resolución de problemas de programación, verificación de soluciones y generación de código.
- Decodificación especulativa mediante MTP (Multi-Token Prediction), que acelera la generación.
- Capacidades multilingües limitadas al inglés.
- Integración con tool calling / function calling: no disponible explícitamente en la model card.
- Soporte de visión: la model card menciona una torre de visión que no fue modificada, aunque los idiomas y el pipeline declared son text-generation.

## Casos de uso

- Generación de código en local sobre Apple Silicon: el modelo está optimizado para MLX y oMLX, con 108 GB en disco y unos 86 GB en memoria en un Mac de 128 GB, por lo que puede usarse en entornos sin GPU NVIDIA para tareas de programación con razonamiento activado.
- Programación asistida con verificación de soluciones: el LoRA Brisk reduce respuestas que superan el límite de 32 000 tokens, lo que lo hace adecuado para pipelines que necesitan que el modelo termine de razonar y produzca una respuesta final dentro de un presupuesto de tokens.
- Agentic coding en entornos con contexto largo: aunque la longitud de contexto no está especificada, el autor reporta ejecuciones a 19 000 tokens de contexto, lo que permite conversaciones multi-turno con código extenso.
- Investigación sobre efficiency de razonamiento: el modelo y el código asociado en github.com/blazkepa/flash-next-norev sirven como base para estudiar cuándo un modelo ha terminado de razonar, con las trazas y puntos de corte documentados.
- Evaluación de decodificación especulativa con MTP: al incorporar la cabeza MTP con un 89 % de aceptación de borradores, puede usarse para medir el rendimiento de MTP en distintos prompts y longitudes de contexto.
- Despliegue experimental en macOS para prototipado de modelos MoE cuantizados a 4 bits, mediante oMLX y la librería MLX.

## Benchmarks y rendimiento

| Modelo | pass@1 (LiveCodeBench, 100 tareas, 32 k, respuestas cortadas repetidas a 65 536 tokens) |
|---|---|
| Gemini 4 Neon | 96 |
| Claude Opus 5.5 | 95 |
| Claude Opus 5.6 | 94 |
| Gemini 4 Carbon | 92 (4 aún cortadas) |
| Gemini 3.8 Flash | 92 (1 aún cortada) |
| Brisk (este modelo) | 87 (7 aún cortadas) |
| Claude Opus 4.8 | 85 (6 aún cortadas) |

El autor advierte que no es una comparación estrictamente equivalente: Brisk se ejecutó en local a esfuerzo `xhigh` en una versión antigua de oMLX y en un sandbox sin numpy, mientras que los modelos API tenían numpy (sin él, Opus 5.5 obtiene 83). Además, las tareas son de febrero a abril de 2025, anteriores a todos los modelos, por lo que podrían haber sido vistas en entrenamiento. El autor opina que, en código, Brisk está al nivel de Opus 4.8 y claramente por detrás de los modelos Opus 5 y Gemini. Además, con el pensamiento activado, la puntuación del propio benchmark interno pasa de 69 a 75 y 78 en dos ejecuciones respecto a norev.

## Requisitos de hardware

- VRAM / memoria: unos 86 GB en memoria en un Mac de 128 GB para la versión de noviembre (118 GB en disco); la versión de diciembre ocupa 108 GB en disco y el autor estima que en memoria debería estar unos 10 GB por debajo, aunque no obtuvo una medición limpia.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (probado en MacBook Pro M5 Max 128 GB, macOS 26). No se indican GPU NVIDIA.
- Cabe en GPU consumer: no en GPUs de consumo convencionales por el tamaño en memoria; sí en Mac con 128 GB de memoria unificada.
- Opciones de despliegue: oMLX (runtime principal, versión 0.8.5.dev1 para la revisión de diciembre), librería MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 111 tok/s en un benchmark corto de código con oMLX 0.8.5.dev1; la versión de noviembre hacía 106–110 tok/s en una versión anterior de oMLX. El benchmark varía un 10 % o más entre ejecuciones. En contexto largo no se volvió a medir; la versión de noviembre daba 88 tok/s a 19 000 tokens de contexto. Aceptación de borradores MTP: 89 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LiveCodeBench pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brisk (este modelo) | no disponible (MoE) | no disponible (ejecutado a 19 k) | 87 | qwen-community-1.0 | Hugging Face, MLX/oMLX |
| Claude Opus 4.8 | no disponible | no disponible | 85 | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | 95 | propietaria | API |
| Gemini 4 Neon | no disponible | no disponible | 96 | propietaria | API |

La comparativa es la publicada por el autor en la model card, con las limitaciones ya señaladas (no equivalente, sin numpy, una sola ejecución, tareas posiblemente vistas). No se dispone de datos de parámetros ni de contexto de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se documenta explícitamente, pero el modelo es un finetune de un MoE cuantizado a 4 bits y comparte los riesgos habituales de los modelos de lenguaje.
- Idiomas: solo inglés; no hay soporte declarado para castellano ni otros idiomas.
- Licencia: qwen-community-1.0 (Other), con restricciones comunitarias; hay que revisar los términos en el enlace de licencia antes de uso comercial.
- Cuantización agresiva: los expertos enrutados `down_proj` están a 4 bits, lo que puede afectar a la precisión en tareas sensibles.
- El modelo está pensado para usarse con el modo de pensamiento activado (temperatura 0.6, top_p 0.95, top_k 20 según el autor); `generation_config.json` mantiene la temperatura 1.0 de Qwen, que el autor no probó.
- Se recomienda un límite de 64 000 tokens de salida en lugar de los 32 000 por defecto de oMLX; aproximadamente la mitad o más de las respuestas que alcanzan 32 k pasan cuando tienen margen para terminar (9 de 19 en esta versión).
- Las comparativas con modelos API no son equivalentes (sandbox sin numpy, esfuerzo `xhigh`, una sola ejecución, tareas potencialmente vistas en entrenamiento).
- Requiere hardware Apple Silicon de 128 GB; no hay soporte declarado para otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP
- Modelo base norev: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-norev-oQ4e-MTP
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Código y resultados: https://github.com/blazkepa/flash-next-norev
- Runtime oMLX: https://github.com/jundot/omlx
- Artículos citados en los tags: arxiv:2210.17323, arxiv:2505.03804
