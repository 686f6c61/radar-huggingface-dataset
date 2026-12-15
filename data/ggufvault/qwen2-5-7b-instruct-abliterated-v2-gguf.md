# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF

## Resumen

Qwen2.5-7B-Instruct-abliterated-v2-GGUF es una cuantización en formato GGUF del modelo huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2, una variante "abliterated" (sin los mecanismos de rechazo del modelo original) del Qwen2.5-7B-Instruct de Alibaba. La publica el usuario ggufvault y está pensada para despliegue local en entornos como llama.cpp, Ollama, LM Studio, Jan o Open WebUI.

El modelo base tiene 7,62 mil millones de parámetros, arquitectura Qwen2ForCausalLM (transformer decoder-only) y una ventana de contexto de 32.768 tokens. La versión GGUF ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, con tamaños de archivo que van de 8,10 GB (Q8_0) a 6,52 GB (Q6_K).

Su relevancia radica en que permite ejecutar un modelo conversacional de 7B con contexto largo en hardware de consumo, sin las restricciones de contenido del modelo instruct original, lo que interesa a desarrolladores que necesitan un modelo local sin filtros para investigación, generación creativa o experimentación con agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF del checkpoint huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2, que a su vez deriva de Qwen/Qwen2.5-7B-Instruct. La arquitectura es Qwen2ForCausalLM, un transformer decoder-only con atención completa y ventana de contexto de 32.768 tokens. La cuantización se realizó con llama.cpp mediante conversión estática K-Quant, generando ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M.

La variante "abliterated" implica que se ha aplicado una técnica de ablación de direcciones de rechazo sobre el modelo instruct original, eliminando parcialmente los mecanismos de negativa ante peticiones sensibles. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicional en esta variante. El formato de prompt es ChatML con etiquetas `<|im_start|>` y `<|im_end|>`, y soporta tool calling mediante bloques `<tool_call>`.

## Capacidades

- Generación de texto conversacional multi-turno en formato ChatML.
- Razonamiento y resolución de problemas de complejidad media, heredado del Qwen2.5-7B-Instruct.
- Generación de código y matemáticas (capacidades del modelo instruct original).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con JSON de herramientas.
- Capacidad de agentes y razonamiento multi-paso, limitada por el tamaño de 7B.
- Multilingüe: chino, inglés, francés, español, portugués, alemán, italiano y ruso.
- Comportamiento "uncensored": menor tasa de rechazo ante peticiones sensibles gracias a la ablación.
- Sin modo thinking explícito ni capacidades de visión o audio.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales largos y documentación de soporte inyectada en el prompt.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o explicar fragmentos de código, aunque su tamaño de 7B limita tareas de razonamiento complejo.
- Asistentes locales sin conexión: al ejecutarse en GGUF con llama.cpp u Ollama, permite desplegar un chatbot privado en portátiles o estaciones de trabajo sin enviar datos a la nube.
- Investigación sobre seguridad y alineación: la variante abliterated sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas frente al Qwen2.5-7B-Instruct original.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido editorial donde el modelo instruct original rechazaría ciertas temáticas.
- Procesamiento de documentos multilingües: con soporte para ocho idiomas, puede resumir o extraer información de textos en español, francés, alemán, italiano, portugués, ruso, chino e inglés.
- Prototipado de agentes con herramientas: el formato `<tool_call>` permite conectar el modelo a APIs externas en entornos de desarrollo locales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima para Q8_0: ~9,9 GB (archivo de 8,10 GB).
- VRAM/RAM mínima para Q6_K: ~7,9 GB (archivo de 6,52 GB, recomendado).
- VRAM/RAM para Q5_K_M y Q4_K_M: no disponible en la información proporcionada (inferior a Q6_K).
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabe en RTX 3090/4090 (24 GB), RTX 4080 (16 GB) y GPUs de 12 GB en cuantizaciones Q4/Q5. En A100/H100 sobra capacidad.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con Q4_K_M/Q5_K_M; Q6_K y Q8_0 requieren 8-10 GB libres.
- Opciones de despliegue: llama.cpp (CLI y llama-server con API compatible con OpenAI), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI, llama-swap.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-abliterated-v2-GGUF (este) | 7,62B | 32.768 | apache-2.0 | GGUF | Variante sin filtros, cuantizada |
| Qwen/Qwen2.5-7B-Instruct | 7,62B | 32.768 | apache-2.0 | safetensors, GGUF | Modelo original con filtros de seguridad |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62B | 32.768 | apache-2.0 | safetensors | Checkpoint base sin cuantizar |
| Llama-3.1-8B-Instruct | 8B | 131.072 | Llama 3.1 Community | safetensors, GGUF | Contexto mayor, licencia más restrictiva |

## Limitaciones y advertencias

- La ablación de rechazo puede degradar la calidad en tareas que requieren matices de seguridad o juicio ético, y aumenta el riesgo de generar contenido dañino.
- Riesgo de alucinación propio de un modelo de 7B; no es fiable para tareas que exijan precisión factual alta sin verificación.
- Ventana de contexto de 32.768 tokens: insuficiente para documentos muy extensos o conversaciones muy largas sin estrategias de resumen.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento "uncensored" puede implicar responsabilidad legal y de reputación para quien lo despliegue en producción.
- El modelo no incluye visión, audio ni modo thinking explícito.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación de las cuantizaciones.
- Los idiomas soportados son ocho, pero el rendimiento en idiomas distintos del inglés y el chino puede ser inferior.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de iQuants: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
