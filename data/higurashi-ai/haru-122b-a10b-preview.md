# higurashi-ai/Haru-122B-A10B-Preview

## Resumen

Haru-122B-A10B-Preview es un modelo de diálogo hablado en full-duplex desarrollado por higurashi-ai: escucha y habla al mismo tiempo, como en una llamada telefónica. Se construye mediante preentrenamiento continuado a partir de Qwen/Qwen3.5-122B-A10B, un modelo de lenguaje de mezcla de expertos (MoE) con 122 000 millones de parámetros totales y 10 000 millones activos por token. La variante Haru-122B-A10B-Preview añade las partes de audio (proyecciones de audio, cabeza MeanFlow y códec de audio) sobre el modelo base y las entrena con el mismo esquema de tramas que Haru-4B.

El modelo procesa cada 133 ms una trama del audio del usuario y produce una trama de su propio audio y un token de texto. Esa cadencia fija lo convierte en un sistema de speech-to-speech de baja latencia, adecuado para conversación natural por voz. El repositorio contiene pesos en bfloat16 de aproximadamente 247 GB (123 340 813 569 parámetros reales según safetensors) y se distribuye bajo licencia Apache 2.0, con soporte para nueve idiomas: inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano.

Se trata de una versión preview orientada a investigación. El autor publica variantes cuantizadas para despliegue práctico: una versión NVFP4 con entrenamiento consciente de cuantización para una sola GPU Blackwell (RTX PRO 6000, B200, B300, DGX Spark GB10) y una versión GGUF para llama.cpp con expertos en memoria de host. La relevancia actual reside en que lleva el paradigma full-duplex a la escala de un MoE de 122B, algo poco habitual en modelos de voz abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.5-122B-A10B) con proyecciones de audio, cabeza MeanFlow y codec de audio; full-duplex por tramas de 133 ms |
| Parametros totales | 123 340 813 569 (122B nominales) |
| Parametros activos | 10B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (original); NVFP4 (expertos MoE, entrenamiento consciente de cuantizacion); GGUF con IQ2_S + IQ4_XS |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 (el codec de audio incorpora parametros del tokenizador acustico VibeVoice bajo licencia MIT) |
| Formato de pesos | safetensors (bfloat16, en shards); variantes NVFP4 y GGUF publicadas aparte |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3.5-122B-A10B, un transformer de mezcla de expertos con 122B parámetros totales y 10B activos por token. Sobre él se añaden las partes de audio: proyecciones de audio de entrada (`model_audio_proj.*`, `user_audio_proj.*`), una cabeza MeanFlow que predice el siguiente latente de audio y un códec de audio cuyos parámetros provienen del tokenizador acústico VibeVoice (licencia MIT). En cada trama de 133 ms, el latente de habla del usuario, el token de texto previo del modelo y el latente de habla previo del modelo se suman en una única posición del modelo de lenguaje, que predice el siguiente token de texto y, mediante la cabeza MeanFlow, el siguiente latente de audio. La capa de salida (`lm_head.weight`) no está atada a los embeddings.

El entrenamiento sigue cuatro etapas: (1) base Qwen3.5-122B-A10B; (2) preentrenamiento continuado con las partes de audio añadidas sobre diálogo hablado, con el mismo diseño de tramas y entrenamiento que Haru-4B; (3) ajuste supervisado corto para estabilidad conversacional sobre 300 horas de diálogo full-duplex sintético (generado con un LLM full-duplex propio para el guion y un TTS full-duplex propio para la voz) junto con grabaciones reales de conversación a dos canales; (4) entrenamiento consciente de cuantización con expertos MoE en NVFP4 y, para la build GGUF pequeña, en IQ2_S + IQ4_XS. Los detalles de las etapas 3 y 4 se publicarán más adelante según el autor. El modelo no incluye clips de voz: requiere un clip de referencia de un solo hablante, de 3 segundos a 3 minutos, para fijar la voz de salida.

## Capacidades

- Diálogo hablado full-duplex: escucha y habla simultáneamente, procesando y emitiendo tramas de audio cada 133 ms.
- Speech-to-speech directo: entrada de audio del usuario y salida de audio propio, con predicción paralela de tokens de texto.
- Generación de texto asociada a la conversación (el modelo predice el siguiente token de texto en cada trama).
- Multilingüe en nueve idiomas: en, es, pt, de, fr, zh, ja, ru, ko.
- Clonación de voz mediante clip de referencia (bring your own voice), con un solo hablante y audio limpio.
- Conversación multi-turno en tiempo real gracias al esquema de tramas continuo.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio de entrada más allá del habla, ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente por voz en tiempo real: el modelo puede mantener una conversación telefónica natural porque procesa audio y responde en tramas de 133 ms, lo que permite interrupciones y solapamiento de turnos propios de una llamada.
- Asistentes de voz integrados en aplicaciones: al ser speech-to-speech, evita la cadena separada de ASR, LLM y TTS, reduciendo latencia y pérdida de prosodia en interfaces conversacionales.
- Sistemas de interpretación y atención multilingüe: con soporte para nueve idiomas, puede atender usuarios en español, inglés, portugués, alemán, francés, chino, japonés, ruso o coreano dentro del mismo despliegue.
- Investigación en diálogo full-duplex: la versión preview y sus variantes cuantizadas sirven para estudiar modelos de voz que escuchan y hablan a la vez, con pesos abiertos y licencia Apache 2.0.
- Prototipos de agentes de voz con voz personalizada: el mecanismo de clip de referencia permite fijar una voz concreta (de 3 s a 3 min) para demos y productos experimentales, siempre que se tengan derechos sobre la voz.
- Evaluación de despliegues en hardware Blackwell: la variante NVFP4 permite probar un modelo de 122B en una sola GPU Blackwell (RTX PRO 6000, B200, B300, DGX Spark GB10), útil para laboratorios con ese hardware.
- Experimentación con llama.cpp: la build GGUF con expertos en memoria de host y el resto en GPU permite ejecutar el modelo de lenguaje en equipos con menos VRAM para investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos originales en bfloat16: unos 247 GB en disco y aproximadamente 250 GB de memoria en total para inferencia.
- Despliegue de referencia con `haru_vllm` sobre vLLM-Omni: configuración incluida con 4 GPU de 80 GB o más en paralelo de tensores; en una sola GPU que aloje el modelo (por ejemplo, B300) se ajusta `devices: "0"` y `tensor_parallel_size: 1`.
- Variante NVFP4: pensada para una sola GPU Blackwell (RTX PRO 6000, B200, B300, DGX Spark GB10).
- Variante GGUF: para llama.cpp mediante `haru_llama`, con expertos en memoria de host y el resto en una GPU; build NVFP4 e IQ2_S + IQ4_XS.
- El paquete PyTorch `haru` puede cargar el modelo con `--device auto` repartiendo capas entre todas las GPU visibles, pero el autor indica que no es suficientemente rápido para tiempo real.
- No cabe en GPU de consumo convencionales; se requiere hardware de centro de datos o Blackwell de gama profesional.
- Latencia y throughput estimados: no disponibles, salvo la cadencia de trama de 133 ms que define el ritmo de procesamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haru-122B-A10B-Preview | 122B totales, 10B activos | no disponible | Si | Apache 2.0 | Pesos safetensors, NVFP4 y GGUF en Hugging Face |
| Haru-4B | 4B densos | no disponible | Si (mismo esquema de tramas) | no disponible en la informacion | Hugging Face; ejecutable con `haru`, `haru_mlx`, `haru_vllm` |
| Qwen3.5-122B-A10B | 122B totales, 10B activos | no disponible | No (modelo de lenguaje base) | no disponible en la informacion | Hugging Face |

La comparación con modelos full-duplex de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Versión preview: el autor la publica para investigación, no como producto listo para producción.
- Requiere un clip de voz de referencia de un solo hablante (3 s a 3 min) y solo debe usarse con voces sobre las que se tengan derechos.
- Los detalles del ajuste supervisado y del entrenamiento consciente de cuantización se publicarán más adelante, por lo que la reproducibilidad completa no está documentada.
- Riesgo de alucinación y de respuestas inestables en conversaciones largas: el ajuste de estabilidad se basa en 300 horas de diálogo sintético más grabaciones reales, sin benchmarks publicados que cuantifiquen la fiabilidad.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5-122B-A10B y de datos sintéticos propios, puede heredar sesgos del modelo base y del generador de diálogo.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; el soporte multilingüe se limita a los nueve idiomas declarados.
- Licencia Apache 2.0 para los pesos, pero el códec de audio incorpora parámetros del tokenizador acústico VibeVoice bajo MIT, que debe respetarse por separado.
- El despliegue en tiempo real exige hardware específico (unos 250 GB en total o una GPU Blackwell para NVFP4); la carga con `--device auto` no alcanza velocidad de tiempo real.
- Solo 5 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa aún muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview
- Variante NVFP4: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-NVFP4
- Variante GGUF: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-GGUF
- Haru-4B: https://huggingface.co/higurashi-ai/Haru-4B
- Modelo base Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Código: https://github.com/higurashi-ai/Haru
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Blog de Haru-4B (arquitectura y entrenamiento): https://blog.higurashi.ai/melte/haru4b/
- Blog de Haru-4B en japonés: https://blog.higurashi.ai/melte/haru4b-ja/
