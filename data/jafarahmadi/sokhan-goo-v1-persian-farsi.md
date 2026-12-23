# jafarahmadi/sokhan-goo-v1-persian-farsi

## Resumen

Sokhan-Goo v1 Persian Farsi es un modelo de síntesis de voz (text-to-speech) en persa/farsi desarrollado por el usuario jafarahmadi y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) de SWivid/F5-TTS, un modelo de flow matching para TTS zero-shot con capacidad de clonación de voz, adaptado específicamente al persa coloquial y a la fonética farsi.

El modelo resuelve el problema de generar voz natural en persa con un enfoque de phoneme-to-speech, usando Vocos como vocoder y flow matching como paradigma generativo. Su relevancia radica en que el persa cuenta con pocos recursos TTS open source de calidad, y este modelo ofrece clonación de voz zero-shot bajo licencia MIT, lo que facilita su integración en aplicaciones comerciales.

Con 337 millones de parámetros y un repositorio de 0,7 GB en formato safetensors, es un modelo de tamaño medio, adecuado para inferencia en GPU de consumo. El acceso está restringido (gated) en Hugging Face y requiere aceptar las condiciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching TTS (F5-TTS) con vocoder Vocos |
| Parametros totales | 337.096.836 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa/farsi (fa), incluye persa coloquial |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en F5-TTS (Flow Matching for Speech Synthesis), una arquitectura de síntesis de voz que utiliza flow matching en lugar de difusión clásica para generar espectrogramas o representaciones acústicas a partir de texto y una referencia de voz. El pipeline es phoneme-to-speech: el texto se convierte a fonemas y el modelo genera la señal acústica, que posteriormente se decodifica mediante el vocoder Vocos.

El ajuste fino se realizó sobre el modelo base SWivid/F5-TTS, entrenado con los datasets amir0907/Persian-TTS-Speaker0 y David-ger/Persian-tts-finglish, orientados a persa y a transcripciones finglish (persa escrito con alfabeto latino). No se dispone de información detallada sobre el número de tokens, composición exacta del dataset, ni sobre si se aplicó RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de voz en persa/farsi a partir de texto, con soporte para persa coloquial.
- Clonación de voz zero-shot: permite imitar la voz de un hablante a partir de una muestra de referencia.
- Síntesis phoneme-to-speech mediante flow matching.
- Decodificación de audio con vocoder Vocos.
- Soporte de transcripciones en finglish (persa en alfabeto latino) según los datasets de entrenamiento.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso, al tratarse de un modelo TTS.

## Casos de uso

- Audiolibros en persa: el modelo puede narrar textos largos en persa estándar o coloquial, manteniendo una voz consistente gracias a la clonación zero-shot a partir de una muestra del narrador.
- Atención al cliente automatizada en farsi: integrado en un pipeline de IVR o chatbot de voz, permite responder con voz natural y personalizable por marca mediante una muestra de referencia.
- Doblaje y locución para vídeo: generación de voz en off en persa para contenidos educativos o corporativos sin necesidad de un locutor humano en cada pieza.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual o para lectura de documentos en persa en aplicaciones móviles.
- Contenido para redes sociales: creación rápida de clips de voz en persa coloquial para vídeos cortos, con voces clonadas de forma ética y consentida.
- Prototipado de asistentes de voz: evaluación de experiencias conversacionales en persa antes de invertir en modelos TTS comerciales, aprovechando la licencia MIT.
- Generación de datasets sintéticos de voz en persa: producción de audio etiquetado para entrenar otros sistemas de ASR o TTS, con control sobre la voz y el texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 337 millones de parámetros en fp32 serían aproximadamente 1,3 GB de pesos, y en fp16 unos 0,7 GB, más el overhead del vocoder Vocos y de los buffers de flow matching.
- GPU recomendadas: no se especifican; por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: la librería f5-tts es la vía principal; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sokhan-goo-v1-persian-farsi | 337 M | no disponible | no disponible | MIT | Hugging Face (gated) |
| SWivid/F5-TTS (base) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otros TTS en persa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas de TTS en persa; la única referencia clara es el modelo base SWivid/F5-TTS del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con datasets específicos de hablantes persas, la diversidad de acentos y voces puede ser limitada.
- Riesgo de alucinación: en TTS se traduce en artefactos de audio, prosodia incorrecta o pronunciación errónea de palabras fuera del dominio de entrenamiento; no hay evaluación publicada.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al persa/farsi; no se garantiza su funcionamiento en otros idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el acceso al modelo está restringido (gated) y requiere aceptar las condiciones del autor en Hugging Face.
- Caveats para producción: no hay benchmarks públicos ni métricas de calidad (MOS, WER) disponibles; el modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. La clonación de voz plantea riesgos éticos y legales que deben gestionarse con consentimiento explícito.
- No se documentan requisitos de cuantización ni compatibilidad con formatos GGUF u ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/jafarahmadi/sokhan-goo-v1-persian-farsi
- Modelo base: https://huggingface.co/SWivid/F5-TTS
- Dataset amir0907/Persian-TTS-Speaker0: https://huggingface.co/datasets/amir0907/Persian-TTS-Speaker0
- Dataset David-ger/Persian-tts-finglish: https://huggingface.co/datasets/David-ger/Persian-tts-finglish
