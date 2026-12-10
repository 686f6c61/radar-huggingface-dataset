# Mitroshenkov87/voxprint-mirror-qwen3-tts-12hz-1.7b-base

## Resumen

voxprint-mirror-qwen3-tts-12hz-1.7b-base es un espejo de respaldo sin modificaciones del modelo Qwen3-TTS-12Hz-1.7B-Base, publicado por el desarrollador independiente Mitroshenkov87 para la aplicación de clonación de voz y audiolibros Voxprint. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son idénticos byte a byte al commit `fd4b254389122332181a7c3db7f27e918eec64e3` del repositorio original de Qwen, y solo difiere la model card. Su función es servir como fuente de descarga alternativa si el repositorio original no está accesible.

El modelo subyacente es un sistema de texto a voz (TTS) de Qwen (Alibaba) basado en una arquitectura de lenguaje discreto multi-codebook, con 1.928.677.440 parámetros (aproximadamente 1.9B) y un tokenizador acústico propio, Qwen3-TTS-Tokenizer-12Hz, que comprime la señal de voz a 12 Hz. Está diseñado para clonación rápida de voz a partir de 3 segundos de audio de referencia y para servir de base a fine-tunings posteriores.

Su relevancia actual radica en la latencia: mediante una arquitectura híbrida de streaming de doble pista, el modelo puede emitir el primer paquete de audio tras un solo carácter de entrada, con una latencia extremo a extremo declarada de 97 ms. Cubre diez idiomas principales, entre ellos el español, y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreto multi-codebook (end-to-end) con tokenizador acústico Qwen3-TTS-Tokenizer-12Hz; streaming híbrido de doble pista |
| Parametros totales | 1.928.677.440 (~1.9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 4.5 GB |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-Base |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de lenguaje discreto multi-codebook que modela la voz de extremo a extremo, evitando el esquema clásico de LM más DiT y sus cuellos de botella de información y errores en cascada. La señal de voz se representa mediante el tokenizador Qwen3-TTS-Tokenizer-12Hz, que realiza compresión acústica eficiente y modelado semántico de alta dimensión, preservando información paralingüística y características del entorno acústico; la reconstrucción se hace con una arquitectura ligera no DiT. La generación usa un esquema híbrido de streaming de doble pista que permite tanto modo streaming como no streaming con el mismo modelo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; la model card del espejo no los detalla. La innovación técnica destacada es la latencia: salida del primer paquete de audio tras un único carácter de entrada y 97 ms de latencia extremo a extremo, orientada a interacción en tiempo real. También se menciona una mayor robustez frente a texto de entrada ruidoso.

## Capacidades

- Síntesis de voz (texto a audio) en diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Clonación rápida de voz a partir de 3 segundos de audio de referencia del usuario.
- Generación en streaming y no streaming con el mismo modelo.
- Comprensión contextual del texto para adaptar tono, velocidad de habla y expresión emocional según las instrucciones y la semántica del texto.
- Control de atributos acústicos multidimensionales (timbre, emoción, prosodia) mediante instrucciones en lenguaje natural en las variantes que lo soportan; la variante Base no incluye instruction control según la tabla de la model card.
- Robustez mejorada frente a texto de entrada con ruido.
- Servir como base para fine-tuning de otros modelos TTS.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Clonación de voz para audiolibros: la aplicación Voxprint usa este espejo como fuente de descarga de respaldo; el modelo permite generar narración con la voz del usuario a partir de una muestra de 3 segundos, adecuado para producir horas de audio con timbre consistente.
- Asistentes de voz en tiempo real: con 97 ms de latencia extremo a extremo y salida del primer paquete tras un carácter, encaja en agentes conversacionales por voz donde la respuesta debe empezar antes de completar la frase.
- Atención al cliente telefónica automatizada: el soporte de diez idiomas y el control de tono y velocidad permiten adaptar la locución al contexto de la conversación y al perfil del cliente.
- Doblaje y localización de contenido: la cobertura de español, inglés, francés, alemán, italiano, portugués, ruso, chino, japonés y coreano permite generar pistas de voz en varios idiomas manteniendo el timbre clonado.
- Accesibilidad y lectura de textos: conversión de documentos, artículos o interfaces a voz con prosodia adaptada al contenido, útil para lectores de pantalla y aplicaciones de accesibilidad.
- Prototipado de productos de voz: al ser un modelo Base con licencia Apache-2.0, sirve como punto de partida para fine-tuning sobre dominios o timbres concretos antes de pasar a producción.
- Generación de contenido para medios: creación de locuciones para vídeo, pódcast o publicidad con control de emoción y ritmo, sin depender de grabaciones de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~1.9B parámetros en safetensors y un repo de 4.5 GB, la inferencia en precisión completa requiere del orden de 4-5 GB solo para pesos, más memoria para el tokenizador acústico y buffers de audio; las cifras exactas no están documentadas.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-16 GB de VRAM para cuantizaciones o precisión reducida, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: el paquete `qwen-tts` y vLLM se citan en la model card como vías de carga del modelo; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia extremo a extremo declarada de 97 ms y salida del primer paquete de audio tras un solo carácter en modo streaming; el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Clonacion de voz | Instruction control | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base (este espejo) | ~1.9B | 10 | Sí | Sí (3 s) | No | Apache-2.0 |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | ~1.9B | 10 | Sí | No documentada | Sí (diseño por descripción) | Apache-2.0 |
| Qwen3-TTS-12Hz-1.7B-CustomVoice | ~1.9B | 10 | Sí | No documentada | Sí (9 timbres) | Apache-2.0 |
| Qwen3-TTS-12Hz-0.6B-Base | ~0.6B | 10 | Sí | Sí (3 s) | No | Apache-2.0 |

Los tres modelos comparables pertenecen a la misma familia Qwen3-TTS y comparten tokenizador y arquitectura; las diferencias están en el tamaño y en el tipo de control. No se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado a los autores del modelo y solo debe usarse como fuente de descarga alternativa; el mantenimiento y las actualizaciones dependen de Mitroshenkov87.
- Riesgo de uso indebido de la clonación de voz: la capacidad de clonar con 3 segundos de audio exige consentimiento explícito de la persona cuya voz se replica y cumplimiento de la normativa aplicable (por ejemplo, el Reglamento europeo de IA en lo relativo a deepfakes).
- Riesgo de alucinación o artefactos acústicos: no hay datos publicados sobre tasas de error de pronunciación, omisiones o ruido en la síntesis.
- Cobertura de idiomas limitada a diez lenguas; no se documenta soporte de dialectos más allá de los perfiles dialectales mencionados en la model card original.
- La variante Base no incluye control por instrucciones de estilo ni timbres predefinidos; para esas funciones hay que usar las variantes VoiceDesign o CustomVoice.
- Licencia Apache-2.0: permite uso comercial y modificación, pero se debe conservar la atribución y el aviso de licencia; verificar el texto completo en el repositorio original.
- No se documentan límites de longitud de contexto ni de duración máxima de audio generado, lo que dificulta planificar producciones largas sin pruebas previas.
- La información de benchmarks y de requisitos de hardware es inexistente en la documentación disponible, por lo que cualquier despliegue en producción requiere una evaluación propia.

## Enlaces

- Repositorio del espejo: https://huggingface.co/Mitroshenkov87/voxprint-mirror-qwen3-tts-12hz-1.7b-base
- Modelo original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Aplicación Voxprint: https://github.com/Mitroshenkov87/voxprint
- Paper de referencia citado en los tags: arxiv:2601.15621 (https://arxiv.org/abs/2601.15621)
- Tokenizador acústico: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
