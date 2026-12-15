# editrig/expressive-indian-voices

## Resumen

Expressive Indian Voices es un paquete de voces redistribuido por Editrig (editrig.app) para su aplicación de síntesis de voz, que cubre 22 idiomas de la India y el inglés con etiquetas de emoción y énfasis de palabra. No contiene modelos entrenados por Editrig: agrupa tres artefactos de terceros convertidos o exportados, un modelo de lenguaje en formato GGUF que transforma texto en códigos de habla, un decodificador de códec en ONNX que convierte esos códigos en audio a 44,1 kHz y un codificador de hablante ONNX que extrae un embedding de voz a partir de una grabación de referencia.

El componente principal es `indic-mio-q8_0.gguf`, una copia sin modificar de `iiftekher/Indic-Mio-Q8_0-GGUF`, cuantización Q8_0 de `SPRINGLab/Indic-Mio`, un ajuste fino de `Aratako/MioTTS-0.6B` basado en Qwen3. El conjunto de pesos declarado en el Hub es de 608.894.976 parámetros y el repositorio ocupa 1,1 GB. La licencia combinada es Apache-2.0 para el modelo de lenguaje y MIT para los dos ONNX, lo que permite uso comercial con atribución.

Su relevancia práctica es que ofrece un pipeline TTS completo y ejecutable localmente con llama.cpp más ONNX Runtime sobre GPU, con cobertura de idiomas indios poco habituales (asamés, bengalí, bodo, dogri, guyaratí, hindi, canarés, cachemir, konkani, maithili, malayalam, manipurí, maratí, nepalí, oriya, panyabí, sánscrito, santalí, sindhi, tamil, telugu, urdu) además de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje tipo Qwen3 (transformer) para generacion de codigos de habla, mas decodificador de codec neuronal y codificador de hablante basado en WavLM (capas 1-2) |
| Parametros totales | 608.894.976 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje (GGUF); fp32 para los dos modelos ONNX |
| Idiomas soportados | as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur y en |
| Licencia | Apache-2.0 (modelo de lenguaje) y MIT (decodificador y codificador de hablante); declarada como apache-2.0-and-mit |
| Formato de pesos | GGUF (`indic-mio-q8_0.gguf`) y ONNX (`mio-decoder.onnx`, `mio-speaker.onnx`) |

## Arquitectura y entrenamiento

El pipeline tiene tres etapas. Primero, `indic-mio-q8_0.gguf` recibe texto y genera códigos de habla discretos; es una cuantización Q8_0 de `SPRINGLab/Indic-Mio`, a su vez ajuste fino de `Aratako/MioTTS-0.6B`, construido sobre Qwen3. Segundo, `mio-decoder.onnx` es una exportación ONNX de `Aratako/MioCodec-25Hz-44.1kHz-v2`, un decodificador de códec que reconstruye audio a 44,1 kHz a partir de los códigos, con enmascarado por longitud y precisión fp32. Tercero, `mio-speaker.onnx` es una exportación del codificador global de MioCodec sobre las capas 1-2 de `microsoft/wavlm-base-plus`, que convierte un clip de referencia en un embedding de voz para clonación.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO; la model card remite a las fichas de los modelos originales (`SPRINGLab/Indic-Mio` y `Aratako/MioTTS-0.6B`) para esa información. Tampoco se documentan innovaciones técnicas propias de Editrig: su aportación se limita a la redistribución, la exportación a ONNX y la integración en su aplicación, donde el modelo de lenguaje se ejecuta con llama.cpp y los dos ONNX con ONNX Runtime sobre GPU.

## Capacidades

- Síntesis de voz (text-to-speech) en 22 idiomas de la India y en inglés, con un único pipeline de tres modelos.
- Etiquetas de emoción en la entrada de texto, según la descripción del paquete de voces.
- Control de énfasis de palabra (word stress).
- Clonación de voz a partir de un clip corto de referencia mediante el codificador de hablante ONNX.
- Salida de audio a 44,1 kHz mediante el decodificador de códec.
- Ejecución local con llama.cpp (modelo GGUF) y ONNX Runtime (decodificador y codificador), con soporte de GPU.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá del clip de referencia para clonación.

## Casos de uso

- Audiolibros y narración en idiomas indios: el modelo cubre 22 lenguas con etiquetas de emoción, lo que permite generar narraciones con entonación variable sin depender de servicios en la nube.
- Atención al cliente en hindi, tamil, telugu, bengalí o urdu: el pipeline convierte respuestas de texto en voz a 44,1 kHz ejecutándose en local, lo que facilita el despliegue en entornos con requisitos de privacidad o conectividad limitada.
- Accesibilidad y lectura de pantalla: integración con lectores de pantalla para usuarios de lenguas regionales indias, usando el modelo GGUF con llama.cpp en equipos con GPU modesta.
- Locución publicitaria con control de énfasis: el soporte de word stress y etiquetas de emoción permite marcar palabras clave y ajustar el tono en anuncios y avisos.
- Doblaje y contenido educativo multilingüe: generar la misma locución en varios de los idiomas soportados para cursos, vídeos divulgativos o material escolar.
- Clonación de voz con consentimiento: el codificador de hablante permite reproducir la voz de un locutor autorizado a partir de un clip corto, útil para mantener consistencia de marca en series de audio.
- Sistemas de megafonía y avisos automatizados: generación de avisos en tiempo casi real en estaciones, aeropuertos o comercios con despliegue local sobre GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de lenguaje Q8_0 ocupa unos 653 MB en disco; los ONNX suman unos 493 MB en fp32 (decodificador 375,5 MB y codificador 117,4 MB). En total, el paquete pesa 1,1 GB, por lo que la huella en VRAM es del orden de 1,5 a 2 GB sumando pesos y buffers de ejecución.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegues de servidor, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con 4 GB o más de VRAM; también es viable en CPU con llama.cpp, aunque la latencia aumentará.
- Opciones de despliegue: llama.cpp para el GGUF, ONNX Runtime para los dos ONNX (con ejecución en GPU), y la propia aplicación Editrig como integración de referencia. No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Expressive Indian Voices (Editrig) | 608,9 M (modelo de lenguaje) + codec y encoder ONNX | no disponible | 22 idiomas indios + ingles | Apache-2.0 + MIT | GGUF + ONNX |
| Indic-Mio (SPRINGLab) | ~0,6 B (base MioTTS-0.6B) | no disponible | indios + ingles (segun modelo original) | Apache-2.0 | safetensors / GGUF |
| MioTTS-0.6B (Aratako) | ~0,6 B | no disponible | no disponible | no disponible | safetensors |
| Kokoro TTS | ~82 M | no disponible | varios (no centrado en indic) | Apache-2.0 | ONNX / PyTorch |

Indic-Mio y MioTTS-0.6B son los modelos originales de los que deriva este paquete; Editrig no añade pesos nuevos, solo la exportación ONNX del códec y del codificador de hablante. Frente a Kokoro, el paquete de Editrig es más grande pero cubre un conjunto mucho más amplio de lenguas indias y ofrece clonación de voz. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- El paquete es una redistribución: no hay entrenamiento propio de Editrig, y el comportamiento del modelo depende de los modelos originales `SPRINGLab/Indic-Mio` y `Aratako/MioTTS-0.6B`.
- La clonación de voz puede usarse para suplantar identidades; la model card exige consentimiento del hablante y prohíbe imitar a alguien sin permiso.
- Riesgo de alucinación y errores de pronunciación en lenguas con pocos recursos (brx, doi, ks, kok, mni, sat, sd), no cuantificado en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de calidad por idioma.
- La longitud de contexto del modelo de lenguaje no está especificada, lo que limita planificar entradas de texto largas.
- La licencia es mixta (Apache-2.0 para el GGUF, MIT para los ONNX); es necesario conservar los ficheros de licencia y el NOTICE incluidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documenta soporte para vLLM, TGI u Ollama, lo que restringe las opciones de despliegue escalable.

## Enlaces

- Hugging Face: https://huggingface.co/editrig/expressive-indian-voices
- Modelo original del GGUF: https://huggingface.co/iiftekher/Indic-Mio-Q8_0-GGUF
- Modelo base Indic-Mio: https://huggingface.co/SPRINGLab/Indic-Mio
- Modelo base MioTTS-0.6B: https://huggingface.co/Aratako/MioTTS-0.6B
- Codec original: https://huggingface.co/Aratako/MioCodec-25Hz-44.1kHz-v2
- Codificador de hablante base: https://huggingface.co/microsoft/wavlm-base-plus
- Aplicación Editrig: https://editrig.app
