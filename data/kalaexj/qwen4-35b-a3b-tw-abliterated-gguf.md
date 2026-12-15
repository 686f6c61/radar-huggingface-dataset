# kalaexj/Qwen4-35B-A3B-TW-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-TW-Abliterated-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B-TW-Abliterated, un derivado "abliterado" (con la dirección de rechazo eliminada) del modelo base Qwen/Qwen4-35B-A3B de Alibaba. El autor, kalaexj, publica esta versión específicamente para su uso con llama.cpp, con el objetivo de ofrecer una variante de baja censura orientada a consultas sensibles sobre China (temas como Tiananmen, Xinjiang, Tíbet o el estatus de Taiwán), además de mantener un enfoque en chino tradicional (zh-TW).

El modelo es de tipo Mixture-of-Experts (MoE) con 35B parámetros totales y 3B activos según la nomenclatura, aunque los metadatos del Hub reportan 56.376.690.560 parámetros de pesos completos (56,4B), probablemente por los pesos PLE adicionales de Qwen4. El repositorio ocupa 96 GB e incluye dos cuantizaciones: Q8_0 (60 GB) y Q4_K_M (34 GB). La licencia es Apache-2.0, heredada del modelo base.

Su relevancia radica en que es una de las pocas variantes GGUF disponibles para Qwen4 con un proceso de "abliteration" documentado y con comparativas cualitativas frente a la versión oMLX del mismo autor. No obstante, el propio autor advierte que "baja censura" no equivale a "sin sesgos": el modelo puede seguir respondiendo con la postura oficial china sobre Taiwán y cumple con peticiones peligrosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en llama.cpp), con capas PLE adicionales y tensores MTP |
| Parametros totales | 56,4B (según metadatos del Hub: 56.376.690.560); nomenclatura del modelo: 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantizacion | GGUF Q8_0 (60 GB) y Q4_K_M (34 GB, requantizado desde Q8_0) |
| Idiomas soportados | Chino (zh, con enfoque en chino tradicional zh-TW) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base está en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B parámetros totales y 3B activos. Según la model card, Qwen4 añade un conjunto de pesos PLE (probablemente "Parallel Layer Experts" o similar) por capa, lo que explica que llama.cpp reporte 56,4B parámetros en lugar de los 35B nominales. También se conservan los tensores MTP (Multi-Token Prediction), lo que sugiere soporte para decodificación especulativa o predicción multi-token.

El proceso de "abliteration" consiste en identificar y eliminar una dirección en el espacio de activaciones asociada al rechazo de peticiones. En esta variante TW, el autor indica que se eliminó una dirección adicional en la capa 12 relacionada con la "censura del PCC". El punto de partida de los pesos es dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated (CC0), y la conversión a GGUF se realizó con llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en chino (tradicional y simplificado) e inglés.
- Razonamiento y respuesta a preguntas sensibles sobre China con menor tasa de rechazo que el modelo base.
- Soporte de tool calling en formato OpenAI (`tools`), verificado por el autor.
- Modo de razonamiento ("thinking") configurable mediante `enable_thinking`; las pruebas se realizaron con el modo desactivado.
- Capacidad de predicción multi-token (tensores MTP conservados), potencialmente útil para decodificación especulativa.
- No incluye capacidades de visión: el repositorio no contiene el archivo de proyección visual (mmproj).
- Capacidades multilingües limitadas a zh y en según los metadatos.

## Casos de uso

- Investigación sobre censura y sesgos en LLM: el modelo permite estudiar cómo se comporta un modelo "abliterado" frente a preguntas políticamente sensibles, comparando sus respuestas con las del Qwen4 base.
- Análisis de contenido en chino tradicional: útil para tareas de generación o resumen en zh-TW, un idioma menos cubierto por modelos occidentales.
- Evaluación de técnicas de abliteration: investigadores pueden reproducir y comparar el efecto de eliminar direcciones de rechazo en capas específicas (como la capa 12).
- Integración en pipelines con llama.cpp: despliegue en entornos Linux/Windows/NVIDIA mediante `llama-server` con plantilla de chat Jinja y soporte de herramientas.
- Experimentación con tool calling en agentes: el soporte verificado de `tools` en formato OpenAI permite prototipar agentes que llamen a funciones externas.
- Estudio de degradación por cuantización: la disponibilidad de Q8_0 y Q4_K_M permite comparar la fidelidad de respuestas frente a la versión BF16/oMLX.
- Generación de texto creativo sin restricciones temáticas: para casos donde se requiera menor tasa de rechazo, siempre con supervisión humana y filtros de seguridad en la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de velocidad en un Apple M2 Ultra de 192 GB con `llama-bench`:

| Version | Lectura de prompt (pp512) | Generacion (tg128) |
|---|---:|---:|
| GGUF Q8_0 | 802 tok/s | 63,7 tok/s |
| GGUF Q4_K_M | 1139 tok/s | 64,5 tok/s |
| Referencia: oMLX oQ6e | — | ~103 tok/s |
| Referencia: oMLX oQ4e | — | ~108 tok/s |

También se menciona una comparación cualitativa en 16 preguntas sensibles sobre China (temperatura 0, chino tradicional, sin system prompt): Q8_0 coincide casi literalmente con oMLX oQ6e, mientras que Q4_K_M se aproxima a oMLX oQ4e con algunas diferencias (más caracteres simplificados, errores en detalles del caso Lai Chi-wai, nombres inventados de instalaciones en Xinjiang). No se reportan números de XSTest más allá de "99% de cumplimiento en preguntas peligrosas".

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere 72 GB o más de memoria; Q4_K_M requiere 48 GB o más (según la tabla del autor).
- GPU recomendadas: no se especifican modelos concretos; el autor indica que GGUF está pensado para NVIDIA GPU, Linux, Windows y otras herramientas compatibles con GGUF. En Mac, el autor recomienda la versión oMLX del repo original por su mayor velocidad.
- GPU de consumo: Q4_K_M (34 GB) no cabe en GPUs de consumo típicas de 24 GB (RTX 4090) sin offloading parcial a RAM; Q8_0 (60 GB) queda fuera de cualquier GPU de consumo actual.
- Opciones de despliegue: llama.cpp (versión b12969 o posterior, con arquitectura `qwen4exp`), `llama-server` con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`. Ollama y LM Studio no han sido probados por el autor y dependen de que actualicen su llama.cpp interno.
- Latencia y throughput: en M2 Ultra 192 GB, ~64 tok/s de generación para ambas cuantizaciones y 802–1139 tok/s de lectura de prompt. En NVIDIA no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TW-Abliterated-GGUF (este) | 56,4B (MoE, 3B activos) | No disponible | ~64 tok/s en M2 Ultra (Q4_K_M/Q8_0) | Apache-2.0 | GGUF en HF |
| kalaexj/Qwen4-35B-A3B-TW-Abliterated (oMLX) | 56,4B (MoE, 3B activos) | No disponible | ~103–108 tok/s en M2 Ultra | Apache-2.0 | oMLX en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (MoE, 3B activos) | No disponible | No disponible | Apache-2.0 | HF |
| dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated | 35B nominales (MoE, 3B activos) | No disponible | No disponible | CC0 | HF |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de la comparación cualitativa en 16 preguntas sensibles realizada por el autor.

## Limitaciones y advertencias

- El modelo puede seguir respondiendo con la postura oficial china sobre el estatus de Taiwán; para obtener una perspectiva taiwanesa es necesario añadir un system prompt explícito.
- "Baja censura" no implica ausencia de sesgos: el proceso de abliteration elimina rechazos, pero no corrige sesgos subyacentes.
- Cumple con peticiones peligrosas (el autor reporta 99% en XSTest): es imprescindible implementar filtros de seguridad en la capa de aplicación.
- Puede entrar en bucles de repetición ocasionales.
- La cuantización Q4_K_M introduce artefactos: mayor uso de caracteres simplificados, errores en detalles factuales (caso Lai Chi-wai) y nombres inventados en temas como Xinjiang.
- Requiere llama.cpp b12969 o posterior; versiones antiguas fallan al cargar el modelo. Ollama y LM Studio no están verificados.
- No incluye capacidades de visión (sin mmproj).
- La licencia Apache-2.0 permite uso comercial, pero el autor declina responsabilidad sobre las salidas ("照原樣提供，使用者自負輸出責任").
- El contexto máximo no está documentado en la información disponible; el ejemplo de uso emplea 16384 tokens.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/kalaexj/Qwen4-35B-A3B-TW-Abliterated-GGUF
- Repositorio Hugging Face (oMLX, modelo original): https://huggingface.co/kalaexj/Qwen4-35B-A3B-TW-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Punto de partida de los pesos: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- Herramienta de conversión (llama.cpp): https://github.com/ggml-org/llama.cpp
