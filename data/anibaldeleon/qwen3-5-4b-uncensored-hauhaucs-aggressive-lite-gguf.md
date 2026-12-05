# anibaldeleon/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-lite-GGUF

## Resumen

Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-lite-GGUF es una cuantización GGUF de un fine-tune sin censura del modelo Qwen3.5-4B, publicada por el usuario anibaldeleon. El modelo original lo desarrolla HauhauCS a partir de la base Qwen3.5-4B de Alibaba, y esta variante concreta reempaqueta los pesos en formato GGUF con cuantización Q4_K homogénea para su uso con llama.cpp en hardware de consumo.

El problema que resuelve es doble: por un lado, ofrece una versión del modelo con menos rechazos que un asistente convencional; por otro, empaqueta los pesos en un formato que cabe en 2,4 GB y se ejecuta localmente en GPUs modestas. Según la model card, el autor la midió en una AMD RX 580 contra la cuantización Q4_K_M estándar, obteniendo un 11 % más de velocidad de generación.

El modelo tiene 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), lo que lo sitúa en la gama de modelos pequeños aptos para inferencia local. La model card no detalla la longitud de contexto nativa ni la composición del entrenamiento; solo documenta un uso recomendado con `-c 16384` en llama.cpp. Es relevante para desarrolladores que necesitan un modelo conversacional ligero, sin filtros agresivos y ejecutable en local, aunque su adopción pública es todavía nula (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B); detalles no disponibles |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea 16384 tokens |
| Tipos de cuantizacion | Q4_K homogenea (todos los tensores cuantizados a Q4_K) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 2,4 GB |
| Tamano del fichero GGUF | 2,38 GB |
| Modelo base | HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive |
| SHA-256 | 1199de9688d567cd23a6b2cd65d5c6b40fce331bcac2468ee80b1e6c13cdda8d |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,2 mil millones de parámetros. La model card de esta cuantización no describe la arquitectura interna, los datos de entrenamiento ni el proceso de alineación del modelo base; solo indica que el modelo original es un fine-tune sin censura de Qwen3.5-4B. Por tanto, el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica documentada en esta ficha es puramente de cuantización: el autor reempaquetó todos los tensores cuantizados a Q4_K, mientras que la cuantización Q4_K_M pública mezcla Q6_K en algunos tensores. Según las mediciones del autor en una RX 580, esta variante Q4_K homogénea es un 11 % más rápida en generación que Q4_K_M, con una divergencia KL de 0,021 y coincidencia del token top en el 92,2 % de los casos. No se documentan innovaciones de atención, decodificación especulativa ni arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a respuestas escritas sobre notas, páginas de memoria y resúmenes (caso de uso declarado en la model card).
- Modo de razonamiento configurable: la plantilla de chat admite el parámetro `enable_thinking`; el ejemplo de uso lo desactiva explícitamente.
- Compatibilidad con la API de OpenAI a través de `llama-server` en `/v1`, lo que permite integrarlo con clientes compatibles.
- Ejecución local completa mediante llama.cpp, sin dependencia de servicios en la nube.
- Menor tasa de rechazos que un asistente convencional, según la model card (sin cifras concretas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Visión y audio: no disponibles.

## Casos de uso

- Asistente local sobre notas personales: el modelo puede responder preguntas y generar resúmenes sobre el contenido de una aplicación de notas, ejecutándose íntegramente en el ordenador del usuario mediante llama.cpp, tal como describe la model card para la app Tail.
- Chat conversacional en hardware de consumo: con 2,38 GB de pesos Q4_K, cabe en GPUs de gama media y baja, lo que permite desplegar un chatbot local sin infraestructura cloud.
- Procesamiento por lotes de textos cortos: su tamaño reducido y su velocidad de generación (un 11 % superior a Q4_K_M según el autor) lo hacen adecuado para tareas de resumen o reescritura en lote sobre CPU o GPU modesta.
- Prototipado de aplicaciones con API compatible con OpenAI: al exponer `/v1` mediante `llama-server`, se puede conectar a SDKs y frameworks existentes sin cambiar el código de integración.
- Generación creativa con menos restricciones: al ser un fine-tune sin censura, resulta útil en entornos controlados donde se requiere explorar contenido que los asistentes estándar rechazan, siempre con revisión humana.
- Entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que encaja en flujos de trabajo con información sensible que no puede enviarse a APIs externas.
- Investigación sobre cuantización: la variante Q4_K homogénea y sus métricas de divergencia KL (0,021) y coincidencia de token top (92,2 %) sirven como referencia para estudiar el impacto de esquemas de cuantización uniformes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas comparativas de cuantización medidas en una AMD RX 580:

| Metrica | Valor (frente a Q4_K_M) |
|---|---|
| Velocidad de generacion | ~11 % mas rapida |
| Divergencia KL | 0,021 |
| Coincidencia del token top | 92,2 % |
| Tamano del fichero | 2,38 GB (frente a 2,58 GB) |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K ocupan 2,38 GB; con contexto de 16384 tokens y caché KV, se recomienda al menos 4-6 GB de VRAM para GPU, o bien ejecución en CPU con RAM suficiente.
- GPU recomendadas: el autor midió el modelo en una AMD RX 580 (8 GB); cualquier GPU con 6 GB o más de VRAM debería ser suficiente. Para mayor throughput, GPUs como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM, incluidas RX 580, GTX 1660, RTX 3050/3060, RTX 4060 y equivalentes.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de plantilla Jinja (`--jinja`) y offload completo a GPU (`-ngl 99`). Compatible con clientes OpenAI. Otras opciones como Ollama o vLLM no están documentadas en la información disponible.
- Latencia y throughput: no se publican cifras absolutas; solo la mejora relativa del 11 % en generación frente a Q4_K_M en una RX 580.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-lite-GGUF (este) | 4,2 B | no disponible (ejemplo con 16k) | GGUF Q4_K | Apache-2.0 | 2,38 GB; 11 % mas rapido que Q4_K_M segun el autor |
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive (base) | 4,2 B | no disponible | safetensors (original) | Apache-2.0 | Modelo sin cuantizar del que deriva esta version |
| Qwen3.5-4B (base original) | 4,2 B | no disponible | safetensors | Apache-2.0 | Modelo alineado de Alibaba, con mas rechazos |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: rechaza menos que un asistente convencional, por lo que puede generar contenido inapropiado, ofensivo o incorrecto; la propia model card recomienda revisar lo que escribe antes de confiar en ello.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; al ser un modelo de 4,2 B, la tasa de alucinación puede ser relevante en tareas de conocimiento.
- Idiomas soportados no especificados: no hay garantía documentada de calidad multilingüe.
- Longitud de contexto no documentada: el ejemplo de uso fija 16384 tokens, pero no se confirma el máximo nativo ni el rendimiento en contextos largos.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de las métricas del autor.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base es un fine-tune sin censura; conviene revisar las implicaciones legales y de reputación del contenido generado en producción.
- Sin benchmarks estándar publicados: no hay datos de MMLU, HumanEval ni GSM8K para evaluar su calidad frente a alternativas.
- Dependencia de llama.cpp: el formato GGUF limita el despliegue a runtimes compatibles; no se documenta soporte en vLLM u otros servidores de alto rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anibaldeleon/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-lite-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
