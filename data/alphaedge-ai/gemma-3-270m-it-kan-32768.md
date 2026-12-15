# alphaedge-ai/gemma-3-270m-it-kan-32768

## Resumen
`gemma-3-270m-it-kan-32768` es una variante podada (*trimmed*) de `google/gemma-3-270m-it`, publicada por `alphaedge-ai`, especializada en el idioma kannada (`kn`). El autor reduce el vocabulario del tokenizador de 262.144 a 32.768 tokens (una reducción del 87,50 %) y, en consecuencia, el número de parámetros de 268.098.176 a 121.297.536 (un 54,76 % menos), lo que reduce el tamaño del repositorio a unos 0,2 GB.

El modelo mantiene la arquitectura `gemma3_text` de la familia Gemma 3 y la naturaleza conversacional (*instruction-tuned*) del modelo base, pero está orientado a un único idioma. La poda se realizó mediante minería de vocabulario sobre 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`, conservando los tokens más relevantes para kannada. Es relevante para despliegues en entornos con recursos muy limitados (edge, móvil, CPU) donde se necesite generación de texto en kannada con una huella de memoria mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 121.297.536 (original: 268.098.176) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del modelo sugiere 32.768, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via transformers/bitsandbytes) |
| Idiomas soportados | kannada (`kn`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 (informe técnico arXiv:2503.19786). No se ha realizado un reentrenamiento completo: la adaptación consiste en una poda del vocabulario del tokenizador (*trimming*) que elimina los tokens poco frecuentes en kannada y conserva 32.768 entradas.

La selección de tokens se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Como resultado, el modelo conserva el comportamiento conversacional del modelo base en kannada, pero pierde cobertura léxica para otros idiomas. No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset de preentrenamiento ni si hubo RLHF/DPO en el modelo base más allá de lo publicado en el informe técnico de Gemma 3.

## Capacidades
- Generación de texto conversacional en kannada.
- Razonamiento básico y respuesta a instrucciones heredadas del modelo base *instruction-tuned*.
- Soporte de plantilla de chat (`apply_chat_template`) con roles `user`/`assistant`.
- Generación de código y matemáticas: capacidad muy limitada por el tamaño (270M original, 121M tras poda) y por la especialización monolingüe.
- Tool calling / function calling: no disponible de forma explícita en la model card.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita.
- Capacidades multilingües: limitadas al kannada; el autor advierte que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens de otros idiomas.
- Capacidades especiales (visión, audio, modo *thinking*): no disponibles.

## Casos de uso
- Asistentes conversacionales en kannada en dispositivos con recursos limitados: el modelo ocupa ~0,2 GB en safetensors y puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace adecuado para aplicaciones móviles o embebidas que requieran respuestas en kannada.
- Clasificación y etiquetado de texto en kannada: con 121M de parámetros y vocabulario reducido, es viable para tareas de moderación, categorización o extracción simple en pipelines de bajo coste.
- Generación de respuestas en chatbots de atención al cliente en kannada: la plantilla de chat permite integrarlo en flujos conversacionales multi-turno, aunque el contexto efectivo debe validarse (no confirmado en la model card).
- Prototipado rápido de aplicaciones NLP en kannada: el tamaño reducido permite iterar en local sin infraestructura GPU dedicada.
- Fine-tuning ligero (LoRA/QLoRA) para dominios específicos en kannada: al ser un modelo pequeño, el ajuste fino es asequible en una sola GPU consumer.
- Servicio de inferencia de bajo coste vía TGI o endpoints compatibles: el tag `endpoints_compatible` y `text-generation-inference` indican compatibilidad con despliegues estándar de Hugging Face.
- Traducción o paráfrasis asistida dentro de un pipeline mayor donde kannada sea el idioma principal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~0,5 GB en fp16 (121M parámetros × 2 bytes) más overhead de activaciones; ~0,25 GB en int8; ~0,13 GB en int4.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con ≥1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (confirmado en la model card), `text-generation-inference` (tag), endpoints compatibles de Hugging Face; `llama.cpp`/`Ollama` no confirmados explícitamente pero viables tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-kan-32768` | 121M | no disponible | kn | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-270m-it` | 268M | no disponible | multilingüe | Gemma Terms of Use | Hugging Face |
| Otros modelos podados de la familia Gemma 3 (mismo método) | variable | no disponible | según idioma | Gemma Terms of Use | Hugging Face |

El modelo comparado más directo es el original `google/gemma-3-270m-it`, del que este es una versión podada al 45,24 % de sus parámetros. Frente a él, gana en huella de memoria y velocidad de inferencia, pero pierde cobertura multilingüe y potencialmente calidad en idiomas distintos del kannada.

## Limitaciones y advertencias
- Sesgos: hereda los sesgos del modelo base `google/gemma-3-270m-it`; no se documentan análisis específicos de sesgo para la versión podada.
- Riesgo de alucinación: alto, propio de un modelo de 121M de parámetros; no apto para tareas que exijan fiabilidad factual sin verificación.
- Limitaciones de contexto e idioma: el vocabulario reducido a 32.768 tokens elimina tokens de otros idiomas, por lo que el rendimiento fuera del kannada puede degradarse notablemente (advertencia explícita del autor).
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no está afiliado ni respaldado por Google. Es necesario revisar los términos antes de uso comercial.
- Caveats para producción: no se han publicado benchmarks; el nombre sugiere contexto de 32.768 pero no está confirmado en la model card; el modelo tiene solo 60 descargas y 0 likes, por lo que carece de validación comunitaria.
- Al ser una poda de vocabulario, el tokenizador debe cargarse junto con el modelo desde el mismo repositorio; mezclar tokenizadores del modelo original y del podado producirá errores.

## Enlaces
- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-kan-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe técnico Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
