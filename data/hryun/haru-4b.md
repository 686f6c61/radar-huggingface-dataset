# Hryun/Haru-4B

## Resumen

Haru-4B es un modelo fundacional de diálogo hablado continuo, full-duplex y multilingüe, desarrollado por Hryun (repositorio higurashi-ai). A diferencia de los pipelines clásicos de voz (ASR → LLM → TTS), Haru escucha y habla simultáneamente, como en una llamada telefónica: cada 133 ms procesa un frame del audio del usuario y genera un frame de su propio audio y texto. Esto elimina la latencia estructural de los sistemas por turnos y permite interrupciones y solapamiento natural.

El modelo combina un backbone de texto Qwen3.5-4B (32 capas, hidden size 2560) con un códec acústico causal de VibeVoice a 24 kHz y una cabeza MLP MeanFlow que genera latentes de audio de 64 dimensiones en un solo paso de muestreo, sin tokens de audio discretos ni transformer de audio separado. Los pesos suman 5.270.000.897 parámetros en bfloat16 (repo de 10,6 GB).

Se publica como modelo base preentrenado para investigación, no como asistente instruido, bajo licencia Apache 2.0. Soporta nueve idiomas y control de personaje mediante tarjeta de texto y de voz mediante clip de referencia. Su relevancia actual radica en ser una arquitectura nativa full-duplex de bajo coste computacional (unos 12 GB de VRAM para inferencia), un enfoque poco frecuente frente a los sistemas cascados dominantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (Qwen3.5-4B) + códec acústico causal + cabeza MLP MeanFlow; full-duplex a 7,5 Hz |
| Parametros totales | 5.270.000.897 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo se organiza en cuatro componentes: un language model de 32 capas y hidden size 2560 basado en Qwen3.5-4B; un códec acústico (VibeVoice acoustic tokenizer) causal a 24 kHz que produce un latente cada 3200 muestras; proyecciones de entrada de audio (`user_audio_proj`, `model_audio_proj`); y una cabeza de audio de 4 capas MLP con muestreo MeanFlow que genera el latente de audio en un único paso, con guidance scale configurable entre 1 y 2 (por defecto 1,5). Cada frame de 133 ms suma en una misma posición del language model el latente de audio del usuario, el token de texto previo del modelo y el latente de audio previo del modelo, de modo que escucha y habla no se bloquean mutuamente.

El audio se representa como latentes continuos de 64 dimensiones por frame, sin tokens de audio discretos ni transformer de audio independiente. El control de comportamiento se realiza mediante un system prompt con formato fijo (tarjeta de personaje) y el control de voz mediante un clip de referencia de un solo hablante de entre 3 segundos y 3 minutos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Diálogo hablado full-duplex nativo: escucha y genera audio y texto simultáneamente a 7,5 Hz (un frame cada 133 ms).
- Generación de audio continuo en un solo paso de muestreo mediante cabeza MeanFlow, sin tokens de audio discretos.
- Generación de texto alineada con el audio en cada frame.
- Control de personaje mediante tarjeta de texto en el system prompt.
- Clonación y control de voz mediante clip de referencia (3 s a 3 min, un solo hablante).
- Multilingüe en nueve idiomas: inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano.
- Manejo de interrupciones y solapamiento conversacional gracias a la arquitectura full-duplex.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles (modelo base, no instruido).
- Visión: no disponible.

## Casos de uso

- Atención al cliente por voz en tiempo real: el modelo puede mantener una conversación telefónica con solapamiento e interrupciones, ya que procesa y emite audio cada 133 ms sin esperar el fin del turno del usuario.
- Agentes conversacionales para call centers multilingües: cubre nueve idiomas con el mismo conjunto de pesos, lo que simplifica el despliegue en mercados con varios idiomas.
- Investigación en interacción humano-máquina full-duplex: sirve como base preentrenada para estudiar latencia, turn-taking y solapamiento en diálogo hablado.
- Prototipos de asistentes con personalidad y voz propia: la tarjeta de personaje y el clip de referencia permiten definir carácter y timbre sin reentrenar.
- Sistemas de acompañamiento conversacional (educación, accesibilidad): la baja latencia y la capacidad de escuchar mientras habla facilitan interacciones fluidas con usuarios que necesitan respuestas inmediatas.
- Evaluación de códecs y cabezas de audio generativas: la combinación VibeVoice + MeanFlow a un paso de muestreo es un banco de pruebas para investigación en generación de audio continua.
- Integración en aplicaciones macOS nativas mediante la implementación MLX del repositorio, o en servidores con vLLM-Omni a través del plugin oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB en NVIDIA GPU según la model card (pesos en bfloat16).
- GPU recomendadas: no se especifican modelos concretos; se indica una NVIDIA GPU con unos 12 GB de memoria.
- GPU de consumo: cabe en tarjetas con 12 GB o más (por ejemplo, gama RTX xx70/xx80 con 12-16 GB), aunque el dato no está confirmado por el autor.
- Opciones de despliegue: servidor PyTorch incluido en el repositorio (`python -m haru.server`), implementación MLX con app nativa para macOS y plugin para vLLM-Omni.
- Latencia: frame de 133 ms (7,5 Hz); se recomienda audio por cable, ya que Bluetooth añade 100 ms o más.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-duplex | Idiomas | Licencia |
|---|---|---|---|---|---|
| Haru-4B | 5,27 B | no disponible | Sí, 7,5 Hz | 9 | Apache 2.0 |
| Modelos cascados ASR+LLM+TTS | variable | depende del LLM | No (por turnos) | variable | variable |
| Modelos speech-to-speech por turnos | variable | no disponible | No | variable | variable |

No se dispone de datos de benchmarks ni de modelos comparables directos publicados en la información proporcionada; la comparación con alternativas full-duplex nativas queda como no disponible.

## Limitaciones y advertencias

- Es un modelo base preentrenado para investigación: no es una fuente fiable de hechos y no sigue instrucciones como un asistente.
- Riesgo de alucinación en el contenido textual generado.
- No se han publicado datos sobre sesgos; se desconoce su comportamiento diferencial por idioma o demografía.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas.
- Puede imitar la voz del clip de referencia: solo deben usarse voces sobre las que se tenga derecho de uso.
- El rendimiento depende del hardware de audio; dispositivos Bluetooth añaden latencia (100 ms o más).
- Aunque la licencia es Apache 2.0, el estado de modelo base de investigación desaconseja su uso directo en producción sin ajuste y evaluación adicionales.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en entornos de bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Hryun/Haru-4B
- Repositorio de código: https://github.com/higurashi-ai/Haru
- Blog técnico: https://blog.higurashi.ai/melte/haru4b/
- Blog técnico en japonés: https://blog.higurashi.ai/melte/haru4b-ja/
