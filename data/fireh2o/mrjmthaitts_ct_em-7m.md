# FireH2O/MrJMThaiTTS_CT_EM-7M

## Resumen

MrJMThaiTTS_CT_EM-7M es un modelo de síntesis de voz (text-to-speech) en tailandés desarrollado por FireH2O, basado en la arquitectura Kyutai Pocket TTS y afinado a partir de MrJMThaiTTS_CT-7M. Su rasgo diferencial es que incorpora control emocional explícito: recibe texto en tailandés junto con una de cinco emociones (neutral, angry, frustrated, happy, sad) y genera audio con la prosodia correspondiente. Está diseñado para ejecutarse en CPU, sin necesidad de GPU.

El modelo es extremadamente compacto: 6,6 millones de parámetros (16,4 millones contando todos los pesos del repositorio) y un fichero de pesos de 6,8 MB en cuantización de 8 bits, lo que lo convierte, según el autor, en el modelo TTS tailandés abierto más pequeño localizado en Hugging Face a fecha de 23 de diciembre de 2026. Además, puede clonar la voz de un clip de referencia (65,6 MB adicionales para la copia de voz).

Es relevante porque demuestra que es posible ofrecer TTS emocional multilingüe de calidad razonable en dispositivos con recursos muy limitados, y porque publica una evaluación comparativa detallada frente a otros modelos tailandeses (MakHamTTS, Wayu-Paxa-TTS-Edge, ThonburianTTS, MrJMThaiTTS_CT), incluyendo métricas de error de lectura, similitud de hablante y naturalidad (UTMOS).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS (modelo TTS compacto; detalles internos de capas no disponibles) |
| Parámetros totales | 6,6 M (16.388.818 pesos completos según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantización | 8 bits (fichero de 6,8 MB); versión sin cuantizar de 13,3 MB mediante `unpack_q8.py` |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC BY-SA 4.0 para los pesos; código de ejecución con todos los derechos reservados (CODE_LICENSE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Kyutai Pocket TTS, una arquitectura de síntesis de voz de muy bajo número de parámetros orientada a inferencia en dispositivo (on-device). No se dispone en la información proporcionada de detalles sobre el número de capas, tipo de atención, mecanismo de vocoder ni otras particularidades internas de la arquitectura.

El entrenamiento parte de MrJMThaiTTS_CT-7M (modelo base del mismo autor, 6,6 M de parámetros) y se afina para añadir control emocional. Los datasets citados en la model card son `pythainlp/som_tts_dataset` y `CMKL/Porjai-Thai-voice-dataset-central`. No se especifica el número de tokens, horas de audio, composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo soporta clonación de voz a partir de un clip de referencia y dispone de un front-end de texto tailandés (diccionarios y reglas de conversión a fonemas) que no se contabiliza en el tamaño del modelo.

## Capacidades

- Síntesis de voz en tailandés a partir de texto, con salida de audio.
- Control emocional con cinco etiquetas: neutral, angry, frustrated, happy, sad.
- Clonación de voz a partir de un clip de referencia (requiere 65,6 MB adicionales para copiar una voz nueva; 0,8 MB para usar una voz guardada).
- Inferencia en CPU sin GPU.
- Empaquetado en 6,8 MB en cuantización de 8 bits, con opción de desempaquetar a 13,3 MB.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje generativo).
- No se menciona soporte de visión ni audio de entrada más allá del clip de referencia para clonación.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo cabe en 6,8 MB y se ejecuta en CPU, por lo que puede integrarse en routers, altavoces inteligentes, wearables o sistemas IoT con memoria muy limitada para leer notificaciones o respuestas en tailandés.
- Atención al cliente automatizada en tailandés: puede generar respuestas habladas con tono neutro o empático (happy, sad) según el contexto de la conversación, en sistemas de IVR o chatbots telefónicos.
- Audiolibros y narración de contenidos: la capacidad de modular la emoción permite narrar diálogos o escenas con matices (angry, happy) sin intervención manual, aunque el autor advierte que sad y frustrated son sutiles.
- Accesibilidad y lectura de pantalla: conversión de texto a voz para personas con discapacidad visual en aplicaciones tailandesas, con la ventaja de ejecutarse localmente sin conexión.
- Generación de contenido para redes sociales y vídeo: producción de locuciones en tailandés con distintas emociones para vídeos cortos, publicidad o contenido educativo, usando una voz clonada con consentimiento.
- Pruebas de concepto de TTS emocional en investigación: al ser un modelo abierto y pequeño, sirve como base para experimentos de control prosódico, evaluación de emociones o fine-tuning en otros idiomas o dominios.
- Sistemas de megafonía o anuncios dinámicos: generación de avisos hablados en tailandés con tono adecuado (por ejemplo, angry o frustrated para alertas) en entornos industriales o de transporte.

## Benchmarks y rendimiento

El autor publica resultados de evaluación en la model card. Se reproducen a continuación.

### Emociones (voz de Som, 20 frases cotidianas × 3 tomas por emoción, no usadas en entrenamiento)

| Emoción | Tono frente a neutral | Naturalidad (UTMOS, sobre 5) | Error de lectura | Clips mal leídos (error > 25 %) |
|---|---|---|---|---|
| neutral | — | 3,55 | 1,6 % | 0 de 60 |
| angry | +2,9 semitonos | 3,02 | 3,7 % | 1 de 60 |
| happy | +2,1 semitonos | 3,15 | 2,7 % | 0 de 60 |
| sad | +1,2 semitonos | 3,25 | 2,3 % | 0 de 60 |
| frustrated | +1,0 semitonos | 3,33 | 2,1 % | 0 de 60 |

### 64 líneas en la voz de Som (tailandés estilo chat)

| Modelo | Error de lectura | Similitud de hablante | Naturalidad (UTMOS) |
|---|---|---|---|
| MrJMThaiTTS_CT_EM-7M, neutral (3 ejecuciones) | 0,045 / 0,045 / 0,042 | 0,942 / 0,943 / 0,942 | 3,34 / 3,35 / 3,42 |
| El mismo, fichero de 6,8 MB (1 ejecución) | 0,044 | 0,942 | 3,26 |
| MrJMThaiTTS_CT-7M (4 ejecuciones) | 0,061 / 0,060 / 0,068 / 0,066 | 0,938 / 0,939 / 0,944 / 0,943 | 3,17 / 3,25 / 3,21 / 3,24 |
| MrJMThaiTTS_CT-7M, `15m/` (2 ejecuciones) | 0,047 / 0,043 | 0,943 / 0,943 | 3,58 / 3,62 |
| MrJMThaiTTS_CT modelo principal (1 ejecución) | 0,062 | 0,946 | 3,54 |

### Examen Common Voice Thai (1.000 clips del test split de Common Voice Scripted Speech 27.0 Thai)

| Modelo | Parámetros | Error de lectura | Similitud de voz |
|---|---|---|---|
| Grabaciones humanas | — | 2,8 % | 0,64 |
| MakHamTTS, Paradee, 8 bits | 7,9 M | 3,7 % | voz fija |
| MrJMThaiTTS_CT-7M (3 ejecuciones) | 6,6 M | 4,0 / 4,4 / 4,1 % | 0,38 |
| MrJMThaiTTS_CT_EM-7M, neutral (2 ejecuciones) | 6,6 M | 4,4 / 4,3 % | 0,24 |
| El mismo, fichero de 6,8 MB (1 ejecución) | 6,6 M | 4,5 % | 0,24 |
| MrJMThaiTTS_CT (modelo principal) | ~100 M | 4,9 % | 0,37 |
| Wayu-Paxa-TTS-Edge | 82 M | 4,9 % | voces fijas |
| ThonburianTTS (en GPU) | basado en F5-TTS | 6,1 % | 0,53 |
| MrJMThaiTTS_CT-7M, `15m/` | 15,1 M | 6,7 % | 0,39 |
| MrJMThaiTTS | ~82 M | 12,1 % | voz fija |

Las métricas de error de lectura proceden de `biodatlab/whisper-th-small-combined` (error a nivel de fonema en la prueba de 64 líneas) y de `typhoon-ai/typhoon-whisper-large-v3` (tasa de error de caracteres en Common Voice). La similitud de hablante se mide con `microsoft/wavlm-base-plus-sv` y WavLM-Large.

## Requisitos de hardware

- VRAM estimada: 0 MB; el modelo está diseñado para ejecutarse en CPU. El fichero de pesos ocupa 6,8 MB (8 bits) o 13,3 MB sin cuantizar, más 0,8 MB para una voz guardada o 65,6 MB para clonar una voz nueva.
- GPU recomendadas: no requiere GPU; no se especifican GPU recomendadas.
- Cabe en cualquier GPU de consumo, aunque no es necesario usarla; también cabe en dispositivos sin GPU.
- Opciones de despliegue: el autor menciona `unpack_q8.py` para convertir el fichero de 8 bits en uno normal de 13,3 MB para programas que lo requieran. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Emociones | Clonación de voz | Licencia | Rendimiento (Common Voice, error de lectura) |
|---|---|---|---|---|---|---|
| MrJMThaiTTS_CT_EM-7M | 6,6 M | 6,8 MB (8 bits) / 13,3 MB | Sí (5 emociones) | Sí | CC BY-SA 4.0 | 4,4 / 4,3 % |
| MakHamTTS (Paradee, PyThaiNLP) | 7,9 M | 8,5 MB | No | No (voz fija) | No disponible en la información | 3,7 % |
| MrJMThaiTTS_CT-7M | 6,6 M | 13,3 MB | No | Sí | No disponible en la información | 4,0 / 4,4 / 4,1 % |
| MrJMThaiTTS_CT (modelo principal) | ~100 M | 424 MB | No | Sí | No disponible en la información | 4,9 % |
| Wayu-Paxa-TTS-Edge | 82 M | No disponible | No | Voces fijas | No disponible en la información | 4,9 % |
| ThonburianTTS | Basado en F5-TTS | No disponible | No | Sí (requiere GPU) | No disponible en la información | 6,1 % |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero el modelo se entrena con datasets tailandeses concretos (`pythainlp/som_tts_dataset` y `CMKL/Porjai-Thai-voice-dataset-central`), por lo que puede reflejar sus sesgos de hablante, dialecto y estilo.
- Riesgo de alucinación: como modelo TTS, el riesgo se traduce en errores de lectura (1,6 % en neutral, hasta 3,7 % en angry) y clips mal leídos (1 de 60 en angry). El autor advierte que precios, fechas y texto formal suenan más planos y pueden leerse peor.
- Limitaciones de contexto o idioma: solo soporta tailandés. No hay información sobre longitud máxima de texto de entrada.
- Restricciones de licencia: los pesos están bajo CC BY-SA 4.0, lo que exige atribución y compartir bajo la misma licencia las obras derivadas. El código de ejecución tiene todos los derechos reservados (CODE_LICENSE), lo que puede limitar su uso comercial sin permiso. Además, el acceso está condicionado a aceptar reglas de uso: no clonar voces sin consentimiento explícito y legal, no usar la salida para engañar y no emplear el modelo para fines ilegales, abusivos, acosadores o que invadan la privacidad.
- Caveats para producción: la evaluación emocional se hizo con un solo oyente y no con un grupo de oyentes; angry y happy son las emociones más claras, mientras que sad y frustrated son sutiles. La similitud de voz en Common Voice es baja (0,24) en comparación con grabaciones humanas (0,64) y con otros modelos (0,37-0,53). No hay datos de latencia ni throughput.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un lanzamiento muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FireH2O/MrJMThaiTTS_CT_EM-7M
- Modelo base: https://huggingface.co/FireH2O/MrJMThaiTTS_CT-7M
- Modelo principal de la familia: https://huggingface.co/FireH2O/MrJMThaiTTS_CT
- MakHamTTS (PyThaiNLP): https://huggingface.co/pythainlp/MakHamTTS
- Paper citado (JaiTTS): https://arxiv.org/abs/2604.27607
- Dataset: https://huggingface.co/datasets/pythainlp/som_tts_dataset
- Dataset: https://huggingface.co/datasets/CMKL/Porjai-Thai-voice-dataset-central
- Muestras de audio en el repositorio: `samples/neutral.wav`, `samples/angry.wav`, `samples/frustrated.wav`, `samples/happy.wav`, `samples/sad.wav`
- Script de desempaquetado: `unpack_q8.py` (en el repositorio del modelo)
