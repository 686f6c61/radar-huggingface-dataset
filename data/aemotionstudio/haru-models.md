# AEmotionStudio/haru-models

## Resumen

Haru-4B es un modelo fundacional de diálogo hablado continuo y full-duplex, desarrollado por higurashi-ai y distribuido en este repositorio como espejo inalterado por AEmotionStudio para su panel de compañero de diálogo MAESTRO. Resuelve el problema de la conversación por voz con latencia natural: en lugar de encadenar ASR, LLM y TTS en serie, el modelo escucha y habla simultáneamente, como en una llamada telefónica. Es relevante porque elimina el turno rígido de espera y reduce la latencia a nivel de fotograma.

Técnicamente es un modelo híbrido de lenguaje y audio: un backbone de texto Qwen3.5-4B (32 capas, dimensión oculta 2560) acoplado a un códec acústico y a una cabeza MeanFlow que genera audio en un solo paso de muestreo. Opera a 7,5 Hz, es decir, procesa y emite un fotograma cada 133 ms, con latentes de audio de 64 dimensiones y sin tokens de audio discretos.

Con 5.270.000.897 parámetros en bfloat16 y un repositorio de 10,6 GB, se publica como modelo base preentrenado para investigación, no como asistente instruido. Soporta nueve idiomas (inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano) bajo licencia Apache 2.0, con control de personaje mediante tarjeta de texto y de voz mediante un clip de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: LLM de texto (Qwen3.5-4B) + códec acústico + cabeza MLP MeanFlow |
| Parámetros totales | 5.270.000.897 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo suma tres flujos en una única posición del modelo de lenguaje: el latente de audio del usuario, el token de texto previo del modelo y el latente de audio previo del modelo. Así, cada 133 ms (7,5 Hz) el sistema consume un fotograma de audio del usuario y produce un fotograma de audio propio más un token de texto, sin que escucha y habla se bloqueen mutuamente. El backbone es Qwen3.5-4B con 32 capas y tamaño oculto 2560.

El audio se representa como un latente continuo de 64 dimensiones por fotograma, generado por el tokenizador acústico VibeVoice (causal, 24 kHz, 3200 muestras por latente). Una cabeza MLP de 4 capas con muestreo MeanFlow produce el audio en un solo paso desde el estado oculto del LLM, con escala de guía entre 1 y 2 (por defecto 1,5); no hay transformer de audio separado ni tokens de audio discretos. El control de personaje se ejerce mediante una tarjeta de texto con formato fijo y el de voz mediante un clip de referencia de un solo hablante. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Diálogo hablado continuo full-duplex: escucha y habla a la vez a 7,5 Hz, con fotogramas de 133 ms.
- Generación de audio de voz en un solo paso de muestreo mediante cabeza MeanFlow.
- Salida simultánea de audio y texto por fotograma.
- Control de personaje mediante tarjeta de sistema con formato fijo.
- Clonación y control de voz a partir de un clip de referencia de 3 segundos a 3 minutos.
- Multilingüe en nueve idiomas: inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano.
- Conversación multiturno natural con baja latencia.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo de agentes: no disponible.
- Visión o audio de entrada más allá de la voz: no disponible.

## Casos de uso

- Compañero de conversación por voz en tiempo real: el panel MAESTRO lo usa como interlocutor de diálogo; su full-duplex a 133 ms permite interrupciones y solapamiento natural sin turnos rígidos.
- Atención al cliente telefónica: puede gestionar llamadas con voz sintética consistente y cambiar de personaje mediante tarjeta de sistema, aunque al ser modelo base requiere capas de control y verificación externas.
- Práctica de idiomas: con nueve idiomas y control de voz, sirve para conversación guiada en español, inglés, japonés u otros, con un interlocutor sintético que responde sin esperas.
- Investigación en interacción hablada: base para estudiar full-duplex, latencia y solapamiento en diálogo, al ser un modelo preentrenado con código PyTorch y MLX.
- Prototipado de asistentes de voz en macOS: la implementación MLX con app nativa permite desplegar demos locales en Apple Silicon.
- Servicio de inferencia con vLLM-Omni: el plugin permite servir el modelo en infraestructura NVIDIA para experimentos de throughput y latencia.
- DoBlaje y generación de voz controlada: la clonación por referencia permite generar locuciones con una voz concreta siempre que se tengan los derechos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB en NVIDIA GPU según la model card (pesos en bfloat16).
- GPU recomendadas: NVIDIA con unos 12 GB de memoria; no se detallan modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB (por ejemplo, gama RTX xx80/xx90 recientes); no se confirma compatibilidad con modelos inferiores.
- Despliegue: servidor PyTorch (`python -m haru.server`), implementación MLX con app nativa de macOS y plugin para vLLM-Omni.
- Latencia: fotograma de 133 ms (7,5 Hz); se recomienda auriculares y micrófono con cable, ya que Bluetooth añade 100 ms o más. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-duplex | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Haru-4B | 5.270.000.897 | no disponible | Sí, 7,5 Hz | 9 | Apache 2.0 | Hugging Face, GitHub |
| Alternativas de speech-to-speech | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (speech-to-speech full-duplex) para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Es un modelo base preentrenado para investigación: no es una fuente fiable de hechos y no sigue instrucciones como un asistente.
- Riesgo de alucinación en el contenido textual y de respuestas incoherentes en conversación prolongada.
- Puede imitar la voz de un clip de referencia; solo deben usarse voces sobre las que se tengan derechos.
- No se documentan sesgos conocidos en la información disponible.
- Longitud de contexto no especificada, lo que limita planificar conversaciones de larga duración.
- El rendimiento multilingüe por idioma no está cuantificado; los nueve idiomas se declaran sin métricas.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base la responsabilidad de seguridad y moderación recae en quien lo despliega.
- Este repositorio es un espejo inalterado de higurashi-ai/Haru-4B en la revisión `8d6e83bcd3701a76fc27a764965665da1df7da78`; los hashes están en `sha256.json` y el crédito corresponde al autor original.
- La latencia depende del hardware y de los periféricos; dispositivos Bluetooth degradan la experiencia.

## Enlaces

- Repositorio espejo: https://huggingface.co/AEmotionStudio/haru-models
- Modelo original: https://huggingface.co/higurashi-ai/Haru-4B
- Código: https://github.com/higurashi-ai/Haru
- Blog técnico: https://blog.higurashi.ai/melte/haru4b/
- Blog técnico en japonés: https://blog.higurashi.ai/melte/haru4b-ja/
