# Harsha001/Haru-4B-ROCmFPX

## Resumen

Haru-4B-ROCmFPX es una cuantización en formato GGUF del modelo de diálogo hablado en full-duplex higurashi-ai/Haru-4B, publicada por el usuario Harsha001. El modelo original escucha y habla simultáneamente: cada 133 ms procesa una trama de audio del usuario y genera una trama de audio propio más texto, lo que permite conversaciones naturales sin turnos estrictos. La arquitectura combina un backbone de lenguaje Qwen3.5-4B con una cabeza MeanFlow que proyecta el estado oculto a un latente de audio de 64 dimensiones y un códec VibeVoice causal que lo convierte en audio a 24 kHz.

Esta variante aporta pesos cuantizados con el esquema ROCmFPX (8 y 6 bits con escalas por tensor) y un runtime nativo en C++ llamado llama-haru, integrado en un fork de llama.cpp. El objetivo es ejecutar el modelo en hardware con recursos limitados manteniendo una fidelidad numérica muy alta respecto al original en BF16. Es relevante porque los modelos de speech-to-speech full-duplex solían requerir GPUs de gama alta, y esta cuantización abre la puerta a despliegues en CPU y GPUs de consumo, aunque con limitaciones de velocidad en tiempo real.

El repositorio acumula más de 2.100 descargas y se distribuye bajo licencia Apache 2.0, con soporte declarado para nueve idiomas: inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje Qwen3.5-4B + cabeza MeanFlow + códec VibeVoice causal (full-duplex, audio-to-audio) |
| Parametros totales | 1.064.254.723 (según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX 8 bits (Q8_0_ROCMFPX) y ROCmFPX 6 bits (Q6_0_ROCMFPX); partes de audio en F16 |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime llama-haru del fork ROCmFPX de llama.cpp) |

Archivos del repositorio:

| Archivo | Tamano | Contenido |
|---|---|---|
| Haru-4B-Q8_0_ROCMFPX.gguf | 4,37 GB | Modelo de lenguaje, 8 bits con escalas por tensor (recomendado) |
| Haru-4B-Q6_0_ROCMFPX.gguf | 3,48 GB | Modelo de lenguaje, 6 bits con escalas por tensor |
| Haru-4B-audio-F16.gguf | 2,30 GB | Proyectores de audio, cabeza MeanFlow y códec (obligatorio con cualquiera de los dos anteriores) |

## Arquitectura y entrenamiento

Haru-4B es un modelo de diálogo hablado en full-duplex construido sobre el backbone de texto Qwen3.5-4B. En cada paso de 133 ms, el modelo recibe una trama de audio del interlocutor y emite simultáneamente una trama de audio propio y texto. La cabeza MeanFlow transforma el estado oculto del modelo de lenguaje en un latente de audio de 64 dimensiones, y un códec VibeVoice causal lo decodifica a audio de 24 kHz. El runtime incluye dos proyectores de audio para la entrada, la cabeza MeanFlow y el códec.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo base fue entrenado para conversación natural y que se publica como modelo base de investigación, no como asistente instruccional.

La innovación de esta variante es la cuantización ROCmFPX con escalas por tensor, que reduce el error frente a BF16 respecto a las cuantizaciones estándar de GGUF. Según las mediciones del autor sobre wiki text (40 × 512 tokens), Q8_0_ROCMFPX obtiene una divergencia KL de 0,0019 frente a 0,0031 de un Q8_0 estándar, y Q6_0_ROCMFPX obtiene 0,0113 frente a 0,0153 de un Q6_K estándar. En tramas de diálogo reales, la similitud coseno del estado oculto es de 0,9966 (Q8_0_ROCMFPX) y 0,9915 (Q6_0_ROCMFPX). La verificación componente a componente contra el código PyTorch en float32 muestra similitud coseno de 1,000000 en el códec y los proyectores, 0,999998 en los estados ocultos del modelo de lenguaje y 0,999999 en los logits de texto (mismo token top en 24 de 24 tramas).

## Capacidades

- Diálogo hablado full-duplex: escucha y habla a la vez, con tramas de 133 ms.
- Generación de audio a 24 kHz mediante el códec VibeVoice causal.
- Producción simultánea de audio y texto (la transcripción aparece en terminal mientras habla).
- Clonación e imitación de voz a partir de una referencia de 3 segundos a 3 minutos de habla limpia.
- Conversación multi-turno con tarjeta de personaje (system prompt) como entrada.
- Soporte multilingüe declarado en nueve idiomas.
- Modo offline de fichero a fichero: entrada de WAV de usuario y salida de WAV mono o estéreo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Prototipado de asistentes de voz conversacionales: el modelo mantiene diálogo natural con interrupciones y solapamiento, útil para investigar interacción hablada sin montar un pipeline STT-LLM-TTS separado.
- Evaluación de clonación de voz: con una referencia de 3 segundos a 3 minutos se puede generar la misma voz del personaje en distintas respuestas, útil para estudios de síntesis y personalización.
- Investigación en modelos full-duplex: el runtime offline permite reproducir conversaciones controladas desde ficheros WAV y comparar resultados con el código PyTorch de referencia.
- Generación de audio para doblaje o audiolibros experimentales: a partir de un guion y una voz de referencia se obtienen respuestas habladas en nueve idiomas, siempre que se respeten los derechos sobre la voz.
- Benchmarking de cuantizaciones: los ficheros Q8_0 y Q6_0 ROCmFPX permiten medir el impacto de la cuantización en calidad de audio y texto frente a BF16 en un caso real de speech-to-speech.
- Integración en pipelines de investigación con CPU: al funcionar en ARM sin GPU, se puede desplegar en servidores sin acelerador para pruebas por lotes de conversaciones grabadas.
- Evaluación de modelos base para investigación lingüística: al ser un modelo base de investigación, sirve para estudiar fenómenos de diálogo espontáneo y solapamiento de turnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización:

| Modelo de lenguaje | Tamano | KLD en wiki text | Coseno de estado oculto en diálogo |
|---|---|---|---|
| Q8_0_ROCMFPX (este repo) | 4,37 GB | 0,0019 | 0,9966 |
| Q8_0 estándar (no subido) | 4,48 GB | 0,0031 | 0,9954 |
| Q6_0_ROCMFPX (este repo) | 3,48 GB | 0,0113 | 0,9915 |
| Q6_K estándar (no subido) | 3,46 GB | 0,0153 | 0,9913 |

Verificación de componentes contra PyTorch en float32:

| Componente | Similitud coseno |
|---|---|
| Codificación del códec (clip completo y streaming), decodificación en streaming | 1,000000 |
| Proyectores de audio (embeddings de entrada) | 1,000000 |
| Estados ocultos del modelo de lenguaje | 0,999998 |
| Logits de texto | 0,999999 (mismo token top en 24/24 tramas) |
| Latentes de la cabeza MeanFlow | 1,000000 |

## Requisitos de hardware

- VRAM/RAM estimada: unos 6,7 GB para Q8_0_ROCMFPX más el fichero de audio F16 (4,37 GB + 2,30 GB); unos 5,8 GB para Q6_0_ROCMFPX más el audio (3,48 GB + 2,30 GB). El repositorio completo ocupa 14,6 GB.
- GPU recomendadas: no se especifican; el autor indica que los backends de GPU no han sido probados con este runtime.
- CPU: verificado en CPU ARM; en CPU funciona más lento que el tiempo real.
- Uso en tiempo real: requiere compilación con backend de GPU, no validada todavía.
- Opciones de despliegue: runtime llama-haru del fork ROCmFPX de llama.cpp (compilación con CMake); no se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; en CPU se confirma que es más lento que tiempo real.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. A nivel estructural, la alternativa directa es el modelo original higurashi-ai/Haru-4B en BF16 (mismo modelo, pesos sin cuantizar, requiere el código PyTorch oficial), y frente a ella esta variante reduce el tamaño de los pesos de lenguaje a 4,37 GB (8 bits) o 3,48 GB (6 bits) con pérdida mínima de fidelidad. Otras alternativas de speech-to-speech full-duplex no aparecen en la información disponible, por lo que no se puede ofrecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un modelo base de investigación: mantiene conversación natural, pero no es una fuente fiable de hechos ni sigue instrucciones como un asistente.
- Riesgo de alucinación alto en contenido factual, coherente con su naturaleza de modelo base.
- En CPU funciona más lento que el tiempo real; el uso en tiempo real exige GPU y los backends de GPU no están probados con este runtime.
- El runtime es offline (fichero a fichero); no incluye modo de micrófono en vivo.
- La cuantización Q8_0_ROCMFPX requiere el fork ROCmFPX en el commit 4310e2480 o posterior; versiones anteriores redondeaban las activaciones a 8 bits y degradaban la similitud en diálogo a 0,966.
- Puede imitar la voz de un clip de referencia: solo deben usarse voces sobre las que se tengan derechos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base no está diseñado para producción como asistente.
- No hay información sobre sesgos conocidos ni sobre el número de tokens de entrenamiento.
- La longitud de contexto no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Haru-4B-ROCmFPX
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Código oficial de Haru: https://github.com/higurashi-ai/Haru
- Repositorio relacionado del autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
