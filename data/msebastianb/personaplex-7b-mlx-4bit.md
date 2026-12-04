# msebastianb/personaplex-7b-mlx-4bit

## Resumen

PersonaPlex 7B MLX (4-bit) es una conversión cuantizada del modelo `nvidia/personaplex-7b-v1` al formato MLX de Apple, publicada por el usuario `msebastianb`. Se trata de un modelo de voz a voz full-duplex: escucha y habla simultáneamente, permite interrupciones y emite señales de retroalimentación conversacional ("mm-hm", "got it") sin esperar turnos. No hay paso intermedio de reconocimiento de voz a texto; toda la inferencia ocurre en el dispositivo.

El modelo base es un fine-tune de NVIDIA sobre Moshi de Kyutai, con 7.000 millones de parámetros y una ventana de contexto expresada en frames de audio (3000 frames, aproximadamente 4 minutos de llamada) gestionada mediante un buffer circular de tamaño fijo, de modo que el consumo de memoria no crece con la duración de la conversación.

La relevancia de esta conversión es práctica: empaqueta los pesos en 4 bits (group size 64) para que un Mac con Apple Silicon y 16 GB de memoria pueda ejecutar un agente de voz full-duplex localmente, sin GPU dedicada, sin clave de API y sin enviar audio a servidores externos. No se ha reentrenado el modelo; la conversión fue verificada numéricamente frame a frame contra el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer full-duplex basada en Moshi (Kyutai), con codec de audio Mimi; pesos convertidos a MLX |
| Parametros totales | 7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3000 frames de audio (aproximadamente 4 minutos de llamada), buffer circular de tamano fijo |
| Tipos de cuantizacion | 4-bit, group size 64 (unico formato publicado en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License (licencia del modelo base; el repo redistribuye la conversion cuantizada) |
| Formato de pesos | safetensors (MLX 4-bit), mas codec Mimi en safetensors, tokenizer SentencePiece y 18 embeddings de voz en safetensors |
| Tamano del repo | 5,6 GB |
| Audio | 24 kHz de entrada y salida, codec Mimi a 12,5 Hz con 8 codebooks |
| Voces disponibles | 18 prompts de voz (NATF0-3, NATM0-3, VARF0-4, VARM0-4); la persona se define mediante prompt de texto |
| Memoria en ejecucion | aproximadamente 7 GB |
| Velocidad | aproximadamente 26 ms por frame de 80 ms en un M4 Pro (unas 3 veces mas rapido que tiempo real) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Moshi: un transformer que procesa simultaneamente dos flujos de audio (el del usuario y el del modelo) codificados con el codec neuronal Mimi, que comprime el audio a 12,5 Hz con 8 codebooks. Esta disposición permite el funcionamiento full-duplex, es decir, generar salida de audio mientras se sigue procesando la entrada, sin segmentación por turnos. PersonaPlex añade sobre Moshi la capacidad de condicionar la voz y el comportamiento conversacional mediante prompts de texto y los 18 embeddings de voz incluidos en el repositorio.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión a MLX 4-bit es puramente numérica: no hubo reentrenamiento ni datos adicionales, y el autor declara haber verificado la equivalencia frame a frame contra el checkpoint original de 16,7 GB. La innovación técnica destacable es la combinación de full-duplex con un buffer circular de contexto fijo que acota el uso de memoria independientemente de la duración de la llamada.

## Capacidades

- Conversación de voz a voz full-duplex: escucha y habla a la vez, admite interrupciones del usuario y emite retroalimentación conversacional.
- Sin paso intermedio de ASR: el audio se procesa directamente en el espacio del codec Mimi, lo que reduce latencia.
- Definición de persona mediante prompt de texto, combinada con 18 embeddings de voz predefinidos.
- Ejecución completamente local en Apple Silicon, sin GPU dedicada ni conexión a servicios externos.
- Gestión de conversaciones de hasta aproximadamente 4 minutos por sesión gracias al buffer circular de 3000 frames.
- Entrada y salida de audio a 24 kHz.
- Capacidades de tool calling, function calling, razonamiento multi-paso, visión o matemáticas: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Agente de voz local para atención al cliente: el modelo puede mantener una conversación telefónica completa en un Mac, con interrupciones naturales y sin enviar audio a la nube, lo que simplifica el cumplimiento de requisitos de privacidad.
- Prototipado de asistentes conversacionales en investigación: permite experimentar con diálogo full-duplex y evaluación de latencia en hardware de consumo antes de desplegar en infraestructura mayor.
- Pruebas de interacción por voz en aplicaciones de accesibilidad: la capacidad de escuchar mientras habla y de retroalimentar de forma continua encaja con interfaces para usuarios que necesitan respuestas inmediatas.
- Simulación de entrevistas o role-play conversacional: el prompt de persona y los embeddings de voz permiten definir un interlocutor sintético con un rol concreto para entrenamiento o evaluación.
- Evaluación de pipelines de voz en el borde: sirve como referencia para medir latencia, uso de memoria y calidad de audio en despliegues on-device sin servidor.
- Demostraciones y docencia sobre modelos de audio generativo: al ejecutarse en un portátil con 16 GB, facilita sesiones prácticas sobre codecs neuronales y arquitecturas full-duplex.
- Banquito de pruebas para cuantización: útil para estudiar el impacto de la cuantización 4-bit en la calidad de conversaciones de voz frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la velocidad de inferencia: aproximadamente 26 ms por frame de 80 ms en un M4 Pro, lo que equivale a unas 3 veces el tiempo real.

## Requisitos de hardware

- Memoria: Mac con Apple Silicon y 16 GB o más; aproximadamente 7 GB de memoria durante la ejecución.
- Disco: alrededor de 6 GB libres para los archivos del repositorio (5,6 GB en total).
- GPU: no requiere GPU dedicada; está pensado para GPUs integradas de Apple Silicon. El rendimiento reportado corresponde a un M4 Pro.
- Cabe en GPU de consumo: sí, en el sentido de que se ejecuta en hardware de consumo Apple Silicon; no está orientado a GPUs NVIDIA de consumo en este formato.
- Despliegue: runtime MLX para la arquitectura Moshi/PersonaPlex. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia: aproximadamente 26 ms por frame de 80 ms en M4 Pro; el throughput exacto en otras variantes de chip no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| PersonaPlex 7B MLX 4-bit (este repo) | 7B | 3000 frames (~4 min de audio) | Ingles | NVIDIA Open Model License | safetensors MLX 4-bit | Comunidad, no oficial |
| nvidia/personaplex-7b-v1 | 7B | no disponible | Ingles | NVIDIA Open Model License | safetensors (16,7 GB) | Oficial, acceso restringido (gated) |
| Moshi de Kyutai | no disponible en la informacion | no disponible | no disponible | CC-BY 4.0 (pesos base) | no disponible | Repositorio publico de Kyutai |

La comparación con otros modelos de voz a voz de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe.
- La calidad es la del modelo base menos los efectos de la cuantización 4-bit; las conversaciones pueden desviarse del tema y la voz puede inventar detalles. Es un modelo conversacional, no una fuente de conocimiento.
- Riesgo de alucinación inherente a los modelos generativos de voz: las respuestas pueden ser inapropiadas o inexactas.
- La ventana de contexto está limitada a 3000 frames (aproximadamente 4 minutos) mediante un buffer circular; las sesiones más largas implican descartar el audio más antiguo.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos antes de un uso comercial; el repositorio redistribuye una conversión cuantizada y la licencia y el aviso viajan con ella.
- Conversión no oficial de la comunidad, no afiliada ni respaldada por NVIDIA ni por Kyutai.
- El modelo base está restringido (gated) en Hugging Face; este repositorio ofrece los archivos sin necesidad de cuenta, pero conviene verificar la procedencia y los avisos de licencia.
- Para sesgos, seguridad y privacidad, el autor remite a la model card del modelo base.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/msebastianb/personaplex-7b-mlx-4bit
- Modelo base: https://huggingface.co/nvidia/personaplex-7b-v1
- Repositorio de NVIDIA PersonaPlex: https://github.com/NVIDIA/personaplex
- Paper de PersonaPlex: arXiv:2602.06053
- Repositorio de Kyutai Moshi: https://github.com/kyutai-labs/moshi
- Paper de Moshi: arXiv:2410.00037
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
