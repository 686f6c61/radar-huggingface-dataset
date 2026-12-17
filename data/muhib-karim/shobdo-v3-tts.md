# muhib-karim/shobdo-v3-tts

## Resumen

Shobdo-v3-tts es un checkpoint de síntesis de voz (text-to-speech) publicado por el usuario muhib-karim en Hugging Face, identificado en su model card como Qwen3-TTS-12Hz-0.6B-Base, la variante base de 0,6 mil millones de parámetros de la familia Qwen3-TTS desarrollada por QwenLM (Alibaba). El modelo resuelve la generación de voz multilingüe con clonación de voz rápida a partir de un audio de referencia de unos 3 segundos, y añade control de atributos acústicos mediante instrucciones en lenguaje natural.

La arquitectura se basa en un modelo de lenguaje discreto con múltiples codebooks (discrete multi-codebook LM) acoplado al tokenizador propio Qwen3-TTS-Tokenizer-12Hz, que comprime el audio a una tasa de 12 Hz y modela semántica de alta dimensión. Se entrenó con más de 5 millones de horas de audio en 10 idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano) y destaca por una latencia de streaming de extremo a extremo de hasta 97 ms, lo que lo hace apto para aplicaciones conversacionales en tiempo real.

El checkpoint ocupa 15,4 GB en el repositorio y declara 914.643.008 parámetros en los metadatos del Hub, una cifra que no coincide con la denominación "0.6B" de la model card; se recomienda verificar el conteo real antes de planificar el despliegue. La licencia es Apache 2.0 y el pipeline declarado es text-to-speech.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LM discreto con múltiples codebooks (discrete multi-codebook LM) sobre tokenizador Qwen3-TTS-Tokenizer-12Hz |
| Parámetros totales | 914.643.008 según metadatos del Hub (la model card lo denomina 0.6B; discrepancia no resuelta) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it (10 idiomas) más perfiles de voz dialectales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura universal de extremo a extremo basada en un LM discreto con múltiples codebooks, que modela la señal de voz completa mediante tokens discretos generados por el tokenizador Qwen3-TTS-Tokenizer-12Hz. Este tokenizador logra compresión acústica eficiente con una tasa de 12 Hz y modelado semántico de alta dimensión, lo que permite representar el audio como una secuencia compacta de tokens y sintetizarlo con baja latencia.

El entrenamiento se realizó sobre más de 5 millones de horas de datos de voz en 10 idiomas, según la model card. No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento, ni si se aplicaron etapas de RLHF o DPO. La innovación técnica destacada es la generación en streaming con latencia de extremo a extremo de hasta 97 ms, junto con el control de voz mediante instrucciones en lenguaje natural y la clonación de voz a partir de una referencia de audio de aproximadamente 3 segundos.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en 10 idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Clonación de voz rápida a partir de un audio de referencia de unos 3 segundos y su transcripción.
- Control de atributos acústicos multidimensionales mediante instrucciones en lenguaje natural (description-based control).
- Generación en streaming con latencia de extremo a extremo de hasta 97 ms, apta para interacción en tiempo real.
- Perfiles de voz dialectales adicionales más allá de los 10 idiomas principales.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada distinto de la referencia de clonación, ni modo de razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sintetizar respuestas en 10 idiomas con voces consistentes y latencia de hasta 97 ms en streaming, lo que permite integrarlo en sistemas de voz interactivos con respuestas naturales en conversaciones multi-turno.
- Clonación de voz para locuciones personalizadas: a partir de un audio de referencia de unos 3 segundos, se puede generar contenido nuevo con la voz del usuario para audiolibros, podcasts o avisos corporativos.
- Doblaje y localización de contenido: la cobertura de 10 idiomas y los perfiles dialectales permiten doblar vídeos o cursos a varios idiomas manteniendo un timbre de voz coherente mediante clonación.
- Asistentes de voz embebidos: la latencia de streaming de 97 ms y el tamaño de 0,6B (según la model card) facilitan el despliegue en dispositivos o servidores con requisitos de tiempo real.
- Accesibilidad: generación de lecturas en voz alta de documentos, noticias o interfaces para personas con discapacidad visual, con control de atributos acústicos como tono o estilo mediante instrucciones.
- Generación de contenido para medios: producción de narraciones para vídeo, audiolibros o publicidad con voces clonadas y control de estilo, reduciendo la necesidad de grabaciones humanas.
- Sistemas de IVR y notificaciones: síntesis de mensajes telefónicos o alertas en varios idiomas con voces configurables mediante descripción en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la latencia de streaming de extremo a extremo de hasta 97 ms y el entrenamiento sobre más de 5 millones de horas de audio, sin métricas comparativas de calidad (MOS, WER, similitud de hablante, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 914.643.008 parámetros en los metadatos y pesos en bfloat16 (2 bytes por parámetro), la estimación teórica de pesos es de aproximadamente 1,8 GB, más overhead de activaciones y del tokenizador de audio; el repositorio de 15,4 GB sugiere que puede incluir artefactos adicionales no detallados.
- GPU recomendadas: no se especifican en la información disponible. El ejemplo de la model card usa `device_map="cuda:0"` con `torch.bfloat16` y `flash_attention_2`, lo que indica soporte para GPU NVIDIA con FlashAttention 2.
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño de parámetros declarado sería plausible en GPU de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: paquete `qwen-tts` (`pip install -U qwen-tts`) con `Qwen3TTSModel.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de streaming de extremo a extremo de hasta 97 ms según la model card; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, la familia Qwen3-TTS incluye variantes de mayor tamaño (la model card menciona la familia completa, pero solo detalla este checkpoint de 0.6B Base), y existen otros sistemas TTS multilingües con clonación de voz en el ecosistema open source, aunque sus parámetros, contexto y licencias no están disponibles en esta información.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shobdo-v3-tts (Qwen3-TTS-12Hz-0.6B-Base) | 914.643.008 (metadatos Hub) / 0.6B (model card) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia entre el nombre del checkpoint ("0.6B") y los parámetros declarados en los metadatos del Hub (914.643.008); conviene verificar el conteo real antes de dimensionar infraestructura.
- No se documentan sesgos conocidos, pero un modelo entrenado con más de 5 millones de horas de audio multilingüe puede heredar sesgos de los datos de voz (acentos, género, edad, idioma dominante).
- Riesgo de alucinación en la síntesis: no se reportan métricas de fidelidad al texto ni de inteligibilidad (WER/MOS), por lo que la calidad real en producción no está cuantificada.
- La clonación de voz plantea riesgos de uso indebido (suplantación, deepfakes); la licencia Apache 2.0 no impone restricciones específicas de uso responsable, por lo que el cumplimiento normativo recae en el desplegador.
- Cobertura limitada a 10 idiomas; no se documenta el rendimiento en otros idiomas ni en variedades no estándar.
- No se documentan opciones de cuantización ni formatos GGUF, lo que puede limitar el despliegue en entornos con recursos restringidos.
- El repositorio ocupa 15,4 GB, muy por encima de lo esperable para pesos en bfloat16 de ~1,8 GB; se desconoce qué artefactos adicionales contiene.
- El autor del repositorio (muhib-karim) no es el desarrollador original (QwenLM); se recomienda contrastar con el checkpoint oficial de Qwen para producción.

## Enlaces

- Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-tts
- Informe técnico (arXiv): https://huggingface.co/papers/2601.15621
- Repositorio GitHub: https://github.com/QwenLM/Qwen3-TTS
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen3-TTS
- Checkpoint oficial de referencia: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
