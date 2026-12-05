# Major-ux5/Qwen3-1.7B-Q4_K_M-GGUF

## Resumen

Qwen3-1.7B-Q4_K_M-GGUF es una cuantización de 4 bits del modelo Qwen3-1.7B de Alibaba Qwen, empaquetada en formato GGUF por el usuario Major-ux5 mediante el espacio GGUF-my-repo de llama.cpp. El modelo base es un transformer denso de 2.031.739.904 parámetros (aproximadamente 1,7B en nomenclatura comercial) con licencia Apache 2.0, diseñado para generación de texto y razonamiento en entornos con recursos limitados.

La relevancia de esta ficha radica en que el autor ha publicado una validación empírica concreta del comportamiento de la cuantización Q4_K_M frente a Q8_0 sobre hardware de consumo (AMD Ryzen 5 5500, 16 GB de RAM y Radeon RX 6600 de 8 GB), orientada a un asistente de recomendación cinematográfica en español. Los datos aportados permiten estimar con precisión el equilibrio entre calidad, memoria y velocidad en despliegues de borde con Ollama y llama.cpp.

El modelo conserva las capacidades del Qwen3 original: modo de razonamiento activable, soporte multilingüe (el autor declara español en la model card) y generación de código. Su tamaño reducido lo sitúa en la categoría de modelos pequeños para inferencia local, no para competición con modelos frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens configurados en la validación del autor (contexto nativo del modelo base no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_K_M (esta versión); el autor publica también Q8_0 |
| Idiomas soportados | Español declarado en la model card; resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único de 1,28 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; estos datos deben consultarse en la model card original de Qwen/Qwen3-1.7B. La model card de esta versión cuantizada no aporta información adicional sobre el preentrenamiento.

La innovación técnica relevante en esta ficha no está en la arquitectura, sino en el proceso de cuantización: conversión a GGUF mediante llama.cpp y el espacio GGUF-my-repo de ggml.ai, con cuantización Q4_K_M (4 bits con mezcla de precisión en capas seleccionadas). El autor documenta una comparación directa Q4_K_M frente a Q8_0 en el mismo equipo, con un fichero de 1,28 GB frente a 2,17 GB y un consumo de 1,6 GB frente a 2,4 GB de VRAM con `num_ctx 4096`. El modelo activa por defecto el modo de razonamiento (etiquetas think), que puede desactivarse añadiendo `/no_think` al mensaje para reducir latencia.

## Capacidades

- Generación de texto conversacional multi-turno con rol de sistema configurable.
- Razonamiento explícito mediante modo thinking activable por defecto y desactivable con `/no_think`.
- Generación de código: el autor valida código Python correcto en las preguntas 1, 2, 9 y 17 de su batería de pruebas.
- Salida estructurada en JSON: produce JSON válido con tipos correctos (`"edad": 24` como entero en Q4_K_M; Q8_0 devolvió cadena en ese campo).
- Cálculos aritméticos y respuesta a hechos: acierta en la batería de validación del autor.
- Capacidades multilingües: español validado explícitamente; el resto de idiomas del modelo base no está documentado en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Asistente de recomendación cinematográfica en español: el autor valida exactamente este escenario con CineBot, un Modelfile de Ollama con temperatura 0,2 y contexto de 4096 tokens. El modelo responde de forma breve y cercana, admite rol de sistema y cabe en 1,6 GB de VRAM, lo que permite ejecutarlo en segundo plano junto a otras aplicaciones en una GPU de 8 GB.
- Despliegue en equipos de borde o portátiles sin GPU dedicada: con 1,28 GB de fichero y 1,6 GB de memoria en GPU, es viable en iGPU o incluso CPU con llama.cpp, usando el backend Vulkan documentado por el autor.
- Generación de código auxiliar en local: produce scripts Python correctos según la validación del autor, útil para autocompletado o generación de utilidades en entornos sin conexión.
- Extracción de datos estructurados: genera JSON válido con tipos correctos (enteros en Q4_K_M), adecuado para pipelines ligeros de parsing de respuestas.
- Prototipado rápido de chatbots con Ollama: el flujo `ollama pull` + `ollama create` con Modelfile permite tener un asistente personalizado operativo en minutos, con system prompt propio.
- Tareas de razonamiento de baja latencia: con el modo thinking desactivado mediante `/no_think`, el modelo responde sin cadena de razonamiento, adecuado para clasificación o respuestas directas donde la latencia importa.
- Educación y experimentación: su tamaño y licencia Apache 2.0 permiten usarlo en aulas, talleres y pruebas de concepto sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta una batería propia de validación de 10 preguntas sobre 20 puntos y métricas de velocidad en su hardware:

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Puntuación batería propia (10 preguntas, 20 puntos) | 18 / 20 | 18 / 20 |
| Tamano del fichero GGUF | 1,28 GB | 2,17 GB |
| Memoria en GPU (`ollama ps`, `num_ctx 4096`) | 1,6 GB (100% GPU) | 2,4 GB |
| Velocidad de generación (mediana de 3 ejecuciones) | 134,44 tokens/s | 94,00 tokens/s |
| JSON con entero en campo `edad` | Sí (`"edad": 24`) | No (`"edad": "24"`) |

Equipo de prueba: AMD Ryzen 5 5500 (6 núcleos / 12 hilos), 16 GB de RAM, GPU AMD Radeon RX 6600 (8 GB VRAM), backend Vulkan en Ollama 0.40.16, Windows 11 Pro 64 bits.

## Requisitos de hardware

- VRAM estimada: 1,6 GB con `num_ctx 4096` en Q4_K_M (medido por el autor con `ollama ps`); 2,4 GB en Q8_0.
- GPU validadas: AMD Radeon RX 6600 (8 GB) con backend Vulkan. GPU NVIDIA no validadas en la información proporcionada.
- Cabe en GPU de consumo: sí, con amplio margen en tarjetas de 4 GB o más; también viable en CPU.
- Opciones de despliegue: Ollama (flujo documentado con Modelfile), llama.cpp (`llama-server --hf-repo Major-ux5/Qwen3-1.7B-Q4_K_M-GGUF --hf-file qwen3-1.7b-q4_k_m.gguf -c 4096 --port 8080`). vLLM y TGI no están documentados para este formato GGUF en la información disponible.
- Throughput: 134,44 tokens/s de mediana en la configuración del autor (Q4_K_M), un 43% más rápido que Q8_0 en el mismo equipo.
- Latencia: no se proporcionan mediciones de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Q4_K_M-GGUF (esta ficha) | 2.031.739.904 | 4096 configurado en validación | Apache 2.0 | GGUF | Hugging Face, Ollama |
| Qwen3-1.7B-Q8_0-GGUF (Major-ux5) | 2.031.739.904 | 4096 en la misma validación | Apache 2.0 | GGUF | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 2.031.739.904 | no disponible | Apache 2.0 | safetensors | Hugging Face |

La comparación con modelos de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Interferencia léxica entre idiomas: el autor detectó en Q4_K_M fragmentos como `"Ollama é"` en lugar de `"es"` y un emoji incorrecto en una pregunta sobre el Mundial 2030.
- Alucinación en detalles históricos secundarios: siendo un modelo de 1,7B, puede inventar datos si la respuesta se alarga; el autor documenta un marcador erróneo de la final de 2022 en Q8_0.
- Modo thinking activado por defecto: incrementa la latencia; debe añadirse `/no_think` si se busca respuesta directa.
- Contexto limitado: la validación usa 4096 tokens; el contexto nativo del modelo base no está documentado en la información disponible.
- Idiomas: solo el español está declarado y validado; el rendimiento en otros idiomas no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- Cuantización de 4 bits: introduce pérdida de precisión frente a Q8_0, evidenciada en la validación (JSON con entero correcto en Q4_K_M pero cadena en Q8_0, y español ligeramente más pulido en Q8_0).
- Sin datos de sesgo: no se han publicado evaluaciones de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Major-ux5/Qwen3-1.7B-Q4_K_M-GGUF
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Cuantización Q8_0 del mismo autor: https://huggingface.co/Major-ux5/Qwen3-1.7B-Q8_0-GGUF
- Espacio GGUF-my-repo de ggml.ai: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Ollama: https://ollama.com/
