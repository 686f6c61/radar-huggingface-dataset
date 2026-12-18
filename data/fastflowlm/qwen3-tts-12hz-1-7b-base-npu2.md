# FastFlowLM/Qwen3-TTS-12Hz-1.7B-Base-NPU2

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-NPU2 es una variante del modelo base de síntesis de voz (text-to-speech) de la familia Qwen3-TTS, publicada en Hugging Face por el usuario FastFlowLM. El modelo original lo desarrolla el equipo Qwen de Alibaba, y esta versión concreta parece ser una redistribución o adaptación orientada a aceleradores NPU (la etiqueta "NPU2" del identificador así lo sugiere, aunque la model card no detalla la adaptación). Se trata de un modelo de 1.700 millones de parámetros con arquitectura de lenguaje discreto multi-codebook (discrete multi-codebook LM) que modela el habla de extremo a extremo, evitando el esquema clásico de LM + DiT.

El modelo destaca por su baja latencia en modo streaming, con una latencia de extremo a extremo declarada de hasta 97 ms, y por su tokenizador propio Qwen3-TTS-Tokenizer-12Hz, que comprime el audio a 12 Hz preservando información paralingüística. La variante Base está pensada para clonación rápida de voz a partir de 3 segundos de audio del usuario y como punto de partida para fine-tuning de otros modelos de la familia. Soporta 10 idiomas principales, incluido el español.

Su relevancia radica en que combina generación de voz de alta fidelidad, streaming de baja latencia y control por instrucciones en lenguaje natural dentro de un único modelo de tamaño moderado (1,7 B), lo que facilita su despliegue en entornos de interacción en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreto multi-codebook (discrete multi-codebook LM) con tokenizador acústico Qwen3-TTS-Tokenizer-12Hz y generación híbrida dual-track en streaming |
| Parametros totales | 1.700 millones (según el nombre del modelo; no se detalla desglose en la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano, además de perfiles de voz dialectales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de lenguaje discreto multi-codebook que modela el habla de extremo a extremo a partir de códigos discretos generados por el tokenizador Qwen3-TTS-Tokenizer-12Hz. Este tokenizador realiza compresión acústica eficiente y modelado semántico de alta dimensión de la señal de voz, preservando información paralingüística y características del entorno acústico, y permite reconstruir el audio mediante una arquitectura ligera no basada en DiT. Según la model card, este enfoque evita los cuellos de botella de información y los errores en cascada típicos de los esquemas LM + DiT.

La generación utiliza una arquitectura híbrida dual-track que soporta tanto streaming como generación no streaming con un único modelo; puede emitir el primer paquete de audio tras introducir un solo carácter, con latencia de extremo a extremo declarada de hasta 97 ms. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La variante Base está diseñada para clonación rápida de voz con 3 segundos de audio y para servir de base a fine-tuning.

## Capacidades

- Síntesis de voz (text-to-speech) de extremo a extremo en 10 idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Perfiles de voz dialectales adicionales.
- Clonación rápida de voz a partir de 3 segundos de audio de referencia (capacidad propia de la variante Base).
- Generación en streaming con latencia de extremo a extremo declarada de hasta 97 ms, y también en modo no streaming.
- Comprensión contextual del texto para adaptar tono, velocidad de habla y expresión emocional según la semántica del texto.
- Robustez mejorada frente a texto de entrada ruidoso.
- No se indica soporte de tool calling, function calling ni capacidades de agente o razonamiento multi-paso; se trata de un modelo de voz, no de un LLM conversacional.
- No se indica soporte de visión ni de audio como entrada más allá de la referencia para clonación de voz.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede generar el primer paquete de audio tras un solo carácter con una latencia declarada de hasta 97 ms, lo que lo hace adecuado para agentes conversacionales por voz o interfaces de atención al cliente con respuesta inmediata.
- Audiolibros y narración automática: la capacidad de adaptar tono, ritmo y emoción según la semántica del texto permite narrar contenidos largos con prosodia variable sin intervención manual.
- Clonación de voz para doblaje y locución: la variante Base permite clonar una voz a partir de 3 segundos de audio, útil para generar locuciones con la voz del propio usuario o de un actor autorizado.
- Sistemas de accesibilidad: lectura en voz alta de contenidos para personas con discapacidad visual, con soporte en español y otros nueve idiomas.
- Integración en pipelines de generación de vídeo o pódcast: síntesis de voz por lotes en modo no streaming para producir pistas de audio sincronizadas con guiones.
- Fine-tuning para dominios específicos: al ser el modelo Base, puede usarse como punto de partida para ajustar la voz o el estilo a un dominio concreto (por ejemplo, atención sanitaria o educación) con datos propios.
- Despliegue en dispositivos con NPU: la variante NPU2 está orientada a aceleradores NPU, lo que encaja en escenarios de inferencia en el borde (edge) donde no hay GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 2,7 GB en safetensors, lo que da una referencia del tamaño de los pesos; la VRAM necesaria dependerá de la cuantización y del runtime.
- GPU recomendadas: no disponible. La variante está etiquetada como NPU2, lo que sugiere despliegue en aceleradores NPU, aunque la model card no especifica hardware compatible.
- Cabe en GPU consumer: no disponible; con 1,7 B de parámetros es plausible en GPUs consumer de gama media-alta, pero no se confirma en la información proporcionada.
- Opciones de despliegue: la model card menciona el paquete `qwen-tts` y vLLM para la carga de pesos; también se indica descarga mediante `huggingface-cli` y ModelScope. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de extremo a extremo declarada de hasta 97 ms en streaming; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Streaming | Idiomas | Licencia |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base (esta variante) | 1,7 B | No disponible | Sí (híbrido dual-track) | 10 idiomas | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7 B | No disponible | Sí | 10 idiomas | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | 1,7 B | No disponible | Sí | 10 idiomas | Apache 2.0 |
| Qwen3-TTS-12Hz-0.6B-Base | 0,6 B | No disponible | Sí | 10 idiomas | Apache 2.0 |

La comparativa se limita a los modelos de la propia familia Qwen3-TTS, ya que la información proporcionada no incluye datos de otros sistemas TTS. La diferencia principal entre variantes es funcional: Base ofrece clonación rápida de voz y fine-tuning; CustomVoice añade 9 timbres premium con control de estilo; VoiceDesign genera voces a partir de descripciones; y la versión de 0,6 B reduce el tamaño a costa de capacidad.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo; al ser un sistema TTS, existe riesgo de sesgos de voz y de idioma según los datos de entrenamiento, pero no se documenta.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de artefactos acústicos o pronunciación incorrecta en textos ruidosos o fuera de dominio; la model card afirma robustez mejorada frente a ruido, sin cuantificar.
- Limitaciones de contexto: la longitud de contexto no está disponible, por lo que no se puede garantizar el comportamiento con textos muy largos.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo original Qwen3-TTS y del tokenizador asociado.
- La variante NPU2 está publicada por un tercero (FastFlowLM) y no por el equipo Qwen; no se documenta en la model card qué cambios concretos introduce respecto al modelo original, lo que supone un riesgo para producción.
- El modelo no incluye instrucciones de control por lenguaje natural (la columna "Instruction Control" aparece vacía para la variante Base en la tabla de la model card), a diferencia de VoiceDesign y CustomVoice.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Qwen3-TTS-12Hz-1.7B-Base-NPU2
- Repositorio original de la familia Qwen3-TTS (referenciado en la model card): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Tokenizador Qwen3-TTS-Tokenizer-12Hz (referenciado): https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Paper referenciado en las etiquetas: arXiv:2601.15621 (no se proporciona URL directa en la información disponible)
- Imagen de introducción de la model card: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/qwen3_tts_introduction.png
- Imagen de arquitectura de la model card: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/overview.png
