# kevinhermawan/whisper-medium.en-CoreAI

## Resumen

Whisper medium.en-CoreAI es una conversión del modelo de reconocimiento automático del habla Whisper medium.en de OpenAI al formato CoreAI de Apple, pensada para inferencia en dispositivo (on-device) en el ecosistema de Apple. El modelo original es un transformer encoder-decoder entrenado con supervisión débil a gran escala para transcripción de audio en inglés, y esta versión lo descompone en tres artefactos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) que permiten ejecutar el pipeline completo en hardware Apple sin depender de un servidor.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una mejora algorítmica, sino de una reempaquetadura de pesos para un runtime concreto. El repositorio ocupa 1,5 GB, declara licencia MIT (heredada de OpenAI) y solo soporta inglés. No hay métricas propias publicadas ni datos de adopción (0 descargas y 0 likes en el momento de la consulta).

Para desarrolladores que necesiten transcripción local en dispositivos Apple, esta conversión ofrece una vía directa con paridad de tokens verificada frente a `generate` de Transformers en el clip de prueba `jfk.flac`. Para cualquier otro caso de uso, conviene acudir al modelo base original o a otras distribuciones (GGUF, safetensors) del mismo Whisper medium.en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a formato CoreAI en tres submodelos |
| Parametros totales | no disponible (el modelo base Whisper medium.en tiene 769 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio de entrada, 448 tokens de contexto del decodificador (valores estandar de Whisper, no confirmados en la model card) |
| Tipos de cuantizacion | no se declara cuantizacion explicita; encoder y decoder en float16, modelo de features en float32 |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | CoreAI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper medium.en de OpenAI, un transformer encoder-decoder que procesa espectrogramas log-mel de 30 segundos a 16 kHz y genera transcripciones token a token con decodificacion autoregresiva. El entrenamiento original se describe en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022), basado en supervisión débil a gran escala sobre audio y texto emparejados de internet; la model card de esta conversión no aporta detalles adicionales sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

La innovación de esta distribución es puramente de despliegue: el pipeline se divide en tres artefactos. `features.aimodel` recibe 30 segundos de muestras mono a 16 kHz y devuelve características log-mel en float16 (computando internamente en float32). `encoder.aimodel` toma esas características y emite las claves y valores de cross-attention de cada capa del decodificador. `decoder.aimodel` recibe tokens y devuelve logits junto con las puntuaciones de cross-attention de las cabezas de alineamiento. El autor verifica que, en el clip `jfk.flac`, los tokens greedy de la conversión coinciden con los de `generate` de Transformers.

## Capacidades

- Transcripción de voz a texto en inglés a partir de audio de hasta 30 segundos por ventana.
- Extracción de características log-mel integrada en el propio paquete (`features.aimodel`).
- Decodificacion greedy con paridad verificada frente a la implementación de referencia de Transformers.
- Soporte de cabezas de alineamiento para obtener marcas temporales a nivel de token (las puntuaciones de cross-attention se exponen en la salida del decodificador).
- Ejecución on-device en el ecosistema CoreAI de Apple, sin llamadas a servidor.
- No soporta otros idiomas distintos del inglés (el sufijo `.en` del modelo base implica entrenamiento solo en inglés).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local en apps de notas de voz para iOS y macOS: el paquete CoreAI permite procesar grabaciones de hasta 30 segundos por segmento directamente en el dispositivo, sin enviar audio a la nube y con la ventaja de privacidad que ello implica.
- Subtitulado automático de contenido en inglés en herramientas de edición para Apple: las cabezas de alineamiento expuestas por el decodificador permiten generar marcas temporales por token y construir subtítulos sincronizados.
- Dictado por voz en aplicaciones de productividad: al ejecutarse on-device, la latencia no depende de la red y el modelo puede integrarse en flujos de entrada de texto continuos segmentando el audio en ventanas de 30 segundos.
- Indexación y búsqueda de archivos de audio en inglés: transcripción por lotes de reuniones o podcasts para alimentar un motor de búsqueda o un sistema de resumen posterior.
- Prototipado de pipelines ASR en el ecosistema Apple: desarrolladores que ya usan CoreAI pueden evaluar el comportamiento de Whisper medium.en sin convertir pesos por su cuenta, gracias a la paridad de tokens verificada.
- Análisis de llamadas de atención al cliente en inglés: transcripción local de grabaciones para extraer texto que luego se procese con un LLM, manteniendo el audio dentro de la infraestructura del cliente.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con dificultades auditivas en entornos donde no hay conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobación cualitativa de paridad de tokens greedy frente a `generate` de Transformers en el clip `jfk.flac`; no se incluyen cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo está pensado para memoria unificada de dispositivos Apple. El repositorio ocupa 1,5 GB y los pesos se almacenan en float16 (encoder y decoder) y float32 (features).
- Hardware objetivo: dispositivos con soporte CoreAI de Apple (iPhone, iPad, Mac con chip de la serie M o posterior). No se documentan requisitos mínimos concretos.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que está atado al runtime CoreAI.
- Opciones de despliegue: exclusivamente el runtime CoreAI de Apple; no se ofrecen pesos en GGUF, safetensors ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-medium.en-CoreAI | no disponible (base: 769 M, no confirmado) | 30 s por ventana | en | MIT | CoreAI |
| openai/whisper-medium.en | no disponible (aprox. 769 M, no confirmado) | 30 s por ventana | en | MIT | safetensors / PyTorch |
| openai/whisper-medium | no disponible (aprox. 769 M, no confirmado) | 30 s por ventana | multilingue | MIT | safetensors / PyTorch |

La comparación relevante es frente al modelo base: misma arquitectura y mismos pesos en esencia, pero distinto formato y runtime. La versión CoreAI solo tiene sentido si el destino es hardware Apple; en cualquier otro entorno, el modelo original de OpenAI es la opción natural. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el sufijo `.en` implica que el modelo no fue entrenado para otros idiomas y su rendimiento fuera del inglés no está garantizado.
- Ventana de audio limitada a 30 segundos por segmento; audios más largos requieren segmentación externa y pueden perder contexto entre fragmentos.
- Riesgo de alucinación en pasajes con ruido, silencios largos o audio musical, comportamiento documentado en la familia Whisper; no hay evaluación específica en esta conversión.
- Sesgos heredados del entrenamiento con supervisión débil a gran escala: posible peor rendimiento en acentos no estándar, habla con ruido de fondo o dominios técnicos.
- Dependencia total del runtime CoreAI de Apple: no es portable a Linux, Windows, Android ni a GPUs NVIDIA.
- Ausencia de benchmarks publicados: no hay cifras de WER ni de latencia que permitan validar el rendimiento en producción.
- Licencia MIT heredada de OpenAI; permite uso comercial, pero conviene revisar los términos del modelo base y las marcas de Apple y OpenAI, ya que el repositorio declara no estar afiliado a ninguna de las dos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni historial de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kevinhermawan/whisper-medium.en-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-medium.en
- Paper de Whisper: https://arxiv.org/abs/2212.04356
