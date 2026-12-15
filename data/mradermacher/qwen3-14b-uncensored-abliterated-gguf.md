# mradermacher/Qwen3-14B-uncensored-abliterated-GGUF

## Resumen

Qwen3-14B-uncensored-abliterated-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo base `yyyy614/Qwen3-14B-uncensored-abliterated`, una variante "abliterated" (con las capas de rechazo suprimidas mediante la técnica de abliteration) del modelo Qwen3-14B de Alibaba. El trabajo de cuantización lo firma mradermacher, un conocido publicador de quants en el ecosistema Hugging Face, que distribuye versiones estáticas en distintos niveles de precisión (Q2_K hasta Q8_0) para facilitar la ejecución local en hardware de consumo.

El modelo original cuenta con 14.768.307.200 parámetros en pesos completos, lo que lo sitúa en la categoría de 14B, un tamaño muy popular para inferencia local con cuantizaciones de 4 y 5 bits. La variante "uncensored-abliterated" elimina los mecanismos de rechazo del modelo original, lo que la hace relevante para investigadores que necesitan estudiar el comportamiento del modelo sin filtros de seguridad, o para desarrolladores que quieren un modelo base sin restricciones para fine-tuning posterior.

El repositorio ocupa 102 GB en total y ofrece 11 cuantizaciones estáticas (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 e IQ4_XS), lo que permite elegir el equilibrio entre calidad y consumo de memoria según el hardware disponible. No se dispone de información sobre la licencia ni sobre el pipeline de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-14B, no se detalla en la información disponible) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `yyyy614/Qwen3-14B-uncensored-abliterated`. Se sabe que deriva de Qwen3-14B, un transformer decoder-only de aproximadamente 14.700 millones de parámetros, pero la model card del repositorio GGUF no incluye detalles sobre capas, atención, posición de embeddings ni datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO, etc.).

La característica técnica destacable de esta variante es la "abliteration": una técnica de edición de pesos que identifica y suprime las direcciones de activación asociadas al comportamiento de rechazo (refusal) en el modelo, sin necesidad de reentrenar. El resultado es un modelo que mantiene las capacidades generales del original pero sin los mecanismos de rechazo aprendidos durante el alineamiento. No se dispone de información sobre el método exacto de abliteration aplicado ni sobre la evaluación del impacto en capacidades.

## Capacidades

- Generación de texto conversacional en inglés, según los tags del repositorio (`conversational`, `endpoints_compatible`).
- Capacidad de razonamiento, código y matemáticas heredada de Qwen3-14B (no verificada en la información disponible para esta variante concreta).
- Comportamiento sin filtros de rechazo (uncensored) gracias a la abliteration.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card (`language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo se comporta un LLM sin mecanismos de rechazo, útil para analizar sesgos, jailbreaks y dinámicas de refusal en entornos controlados de laboratorio.
- Fine-tuning sin restricciones: al carecer de filtros de rechazo, sirve como base para ajuste fino en dominios donde el modelo original rechazaría peticiones legítimas (por ejemplo, generación de contenido creativo sensible o análisis de textos con lenguaje explícito).
- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_S (8,7 GB) y Q4_K_M (9,1 GB) caben en GPUs consumer de 12 GB o más, permitiendo ejecutar un modelo de 14B en un equipo doméstico con llama.cpp.
- Prototipado de asistentes conversacionales: con cuantizaciones Q5_K_M o Q6_K (10-12 GB) se obtiene calidad cercana al original para chatbots de uso personal o interno.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantización, útil para medir el impacto de la cuantización en calidad (perplejidad) y velocidad en una misma arquitectura.
- Despliegue en entornos con recursos limitados: la cuantización Q2_K (5,9 GB) permite ejecutar el modelo en GPUs de 8 GB o incluso en CPU con suficiente RAM, a costa de calidad.
- Generación de código y texto en pipelines offline: al ser GGUF, se integra con llama.cpp, Ollama y servidores compatibles con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos. Tampoco se dispone de datos de perplejidad por cuantización más allá de la referencia genérica a la gráfica de ikawrakow sobre calidad de quants.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~5,9 GB de pesos, ~7-8 GB de VRAM con overhead.
  - Q4_K_S / Q4_K_M: ~8,7-9,1 GB de pesos, ~10-11 GB de VRAM con overhead.
  - Q5_K_M: ~10,6 GB de pesos, ~12 GB de VRAM.
  - Q6_K: ~12,2 GB de pesos, ~13-14 GB de VRAM.
  - Q8_0: ~15,8 GB de pesos, ~17 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K/Q8_0 con margen; RTX 4080/4070 Ti (16 GB) para Q5_K_M; RTX 4070/4060 Ti (12-16 GB) para Q4_K_M; GPUs de 8 GB solo con Q2_K o Q3_K_S.
- Cabe en consumer GPU: sí, desde Q2_K (8 GB) hasta Q8_0 (24 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, servidores compatibles con GGUF (vLLM con soporte GGUF limitado; TGI no soporta GGUF de forma nativa).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-uncensored-abliterated-GGUF (este) | 14,77B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3-14B (original) | ~14,7B | no disponible | no disponible | safetensors/GGUF | Hugging Face |
| Qwen2.5-14B-Instruct | ~14,7B | 32K (según documentación pública de Qwen2.5) | Apache 2.0 (según documentación pública) | safetensors/GGUF | Hugging Face |
| Llama-3.1-8B-Instruct | ~8B | 128K (según documentación pública) | Llama 3.1 Community License | safetensors/GGUF | Hugging Face |

Nota: los datos de Qwen3-14B original, Qwen2.5-14B-Instruct y Llama-3.1-8B-Instruct provienen de conocimiento general y no de la información proporcionada en esta búsqueda; se incluyen solo como referencia orientativa. La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que puede producir contenido inapropiado, ofensivo o peligroso sin advertencia; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- La abliteration puede degradar capacidades generales del modelo (razonamiento, código, seguimiento de instrucciones) respecto al Qwen3-14B original; no se han publicado evaluaciones que cuantifiquen este impacto.
- Idiomas: la model card solo declara inglés (`en`), por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; el modelo base es una modificación de Qwen3-14B, cuya licencia original debe verificarse antes de cualquier uso en producción.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos abliterated pueden mostrar mayor propensión a generar contenido inventado al no tener mecanismos de rechazo.
- Longitud de contexto no disponible: no se puede confirmar la ventana de contexto soportada.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; la model card recomienda Q4_K_S, Q4_K_M y Q8_0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo recién publicado y sin validación comunitaria.
- No se dispone de información sobre el pipeline ni sobre el proceso de cuantización (solo cuantizaciones estáticas, sin imatrix/weighted quants disponibles según la model card).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-14B-uncensored-abliterated-GGUF
- Modelo base: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Página de descargas del autor: https://hf.tst.eu/model#Qwen3-14B-uncensored-abliterated-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
