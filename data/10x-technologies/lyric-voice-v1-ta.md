# 10X-Technologies/lyric-voice-v1-ta

## Resumen

Lyric Voice — Tamil es un modelo de síntesis de voz (text-to-speech) desarrollado por 10X Technologies, un equipo de dos personas, especializado en voz en dispositivos (on-device). El modelo lee texto en tamil con una voz natural y clara, y está construido como un ajuste fino del modelo base kyutai/pocket-tts, al que se le ha sustituido el tokenizador y la capa de embedding de texto por unos entrenados específicamente para tamil. Cuenta con 336,1 millones de parámetros en total, de los cuales 316,0 millones corresponden al backbone entrenado y 20,1 millones al códec de audio Mimi de Kyutai, que se incluye sin modificar.

La arquitectura es un transformer causal que genera audio en tramas de 80 ms mediante una cabeza de muestreo por flujo (flow sampling) y el códec Mimi. El backbone tiene 24 capas, anchura 1024 y 16 cabezas de atención (302,1 millones de parámetros), más una cabeza de flujo de 9,8 millones y un embedding de texto de 4,1 millones. El modelo se entrenó con aproximadamente 1.013 horas de voz sintética en tamil generada con Maya 2 Native en la voz "Ahana", y se ajustó completamente en 2 GPU NVIDIA A100 de 40 GB.

Es relevante ahora porque ofrece TTS en tamil de calidad revisada por oyentes humanos con un tamaño lo bastante reducido como para ejecutarse en CPU y en dispositivos de gama baja, algo poco habitual en modelos de voz de calidad. La licencia es comunitaria y permite uso comercial gratuito por debajo de un millón de dólares de facturación anual, lo que lo hace atractivo para productos locales en el mercado tamil. El modelo es monolingüe y solo soporta tamil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: transformer causal con cabeza de flow sampling y codec Mimi |
| Parametros totales | 336.068.290 (316,0M entrenados + 20,1M del codec Mimi) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 1,3 GB) |
| Idiomas soportados | tamil (ta) |
| Licencia | Lyric Community License (licencia comunitaria propia) |
| Formato de pesos | safetensors |
| Frecuencia de salida | 24 kHz |
| Backbone | 24 capas, anchura 1024, 16 cabezas de atencion (302,1M) |
| Cabeza de flujo | 9,8M parametros |
| Embedding de texto | 4,1M parametros |
| Tokenizador | SentencePiece unigram, 4.000 tokens, entrenado para tamil |
| Codec de audio | Kyutai Mimi, 20,1M parametros, incluido sin modificar |
| Modelo base | kyutai/pocket-tts (ingles, 24 capas) |
| Voz | una sola voz, "Ahana" |
| Tamano del repo | 1,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Kyutai Pocket TTS: un transformer causal que genera habla trama a trama, con tramas de 80 ms, apoyado en una cabeza de muestreo por flujo y en el códec de audio Mimi de Kyutai. El backbone consta de 24 capas con anchura 1024 y 16 cabezas de atención, sumando 302,1 millones de parámetros; a ello se añaden una cabeza de flujo de 9,8 millones y un embedding de texto de 4,1 millones. El tokenizador es un SentencePiece unigram de 4.000 tokens entrenado específicamente para tamil por 10X Technologies, y el códec Mimi (20,1 millones) se incluye sin modificar.

El entrenamiento consistió en un ajuste fino completo (full fine-tuning) del modelo base inglés kyutai/pocket-tts, sustituyendo el tokenizador y el embedding de texto por los nuevos para tamil. Los datos de entrenamiento son aproximadamente 1.013 horas de voz sintética en tamil generada con Maya 2 Native (Maya Research) en la voz "Ahana". El ajuste se ejecutó en 2 GPU NVIDIA A100 de 40 GB. La model card no detalla si hubo RLHF, DPO ni otras fases de alineación, ni el número exacto de tokens de texto utilizados. La calidad se validó con revisión de oyentes humanos reales.

## Capacidades

- Síntesis de voz en tamil a partir de texto escrito en escritura tamil, con salida de audio a 24 kHz.
- Generación de habla en tramas de 80 ms mediante transformer causal y flow sampling.
- Ejecución en CPU: el modelo funciona sin GPU, cargando aproximadamente 1,3 GB de pesos en la primera ejecución.
- Uso on-device: el tamaño reducido permite despliegue en dispositivos con recursos limitados (la variante Lyric Lite corre 3,2 veces más rápido que tiempo real en un smartphone Android de gama baja).
- Una única voz predefinida ("Ahana"), incluida como prompt en `voices/ahana.wav`.
- Lectura de palabras en inglés cuando se escriben en escritura tamil.
- No soporta clonación de voz: el modelo ignora otros prompts de hablante.
- No soporta números en dígitos ni inglés en alfabeto latino.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No soporta visión, audio de entrada ni modo de razonamiento (thinking).

## Casos de uso

- Lectura de contenido en tamil para aplicaciones de accesibilidad: el modelo convierte artículos, noticias o documentos en audio a 24 kHz, y su ejecución en CPU permite integrarlo en lectores de pantalla y apps de accesibilidad sin depender de servicios en la nube.
- Asistentes de voz on-device en tamil: al caber en dispositivos de gama baja y funcionar sin GPU, se puede empaquetar en apps móviles o sistemas embebidos para respuestas habladas locales, reduciendo latencia y preservando la privacidad del usuario.
- Audiolibros y narración de textos largos: el estilo de lectura es de tipo "leído en voz alta", adecuado para narrar cuentos, material educativo o contenido editorial en tamil; conviene dividir frases largas con comas para evitar pérdida de palabras.
- Aprendizaje de tamil para estudiantes y docentes: la licencia permite uso gratuito para estudiantes y profesores individuales, lo que facilita generar material de pronunciación y ejercicios de escucha sin coste.
- Señalización y anuncios automatizados en comercios y transporte: la síntesis local permite generar avisos hablados en tamil para paneles, megafonía o terminales de autoservicio en regiones tamilófonas, sin conexión a internet.
- Prototipado de productos de voz para el mercado tamil: con licencia comercial gratuita por debajo de un millón de dólares de facturación anual, equipos pequeños pueden validar interfaces conversacionales, IVR o contenidos de audio antes de escalar.
- Generación de audio para contenido educativo y edtech en fase de piloto: instituciones educativas y plataformas edtech pueden usar el modelo en investigación y pilotos de hasta 90 días y 100 usuarios sin coste, antes de adquirir licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente menciona que la variante Lyric Lite (418 MB) "iguala o supera la precisión de Lyric Voice en nuestras pruebas" y corre 3,2 veces más rápido que tiempo real en un smartphone Android de gama baja, pero no se aportan métricas objetivas (MOS, WER, latencia) para Lyric Voice — Tamil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo puede ejecutarse en CPU, por lo que no requiere VRAM dedicada. Los pesos ocupan aproximadamente 1,3 GB en disco.
- GPU recomendadas: el ajuste fino se realizó en 2 GPU NVIDIA A100 de 40 GB, pero para inferencia no se especifican GPU concretas; al funcionar en CPU, cualquier GPU moderna (RTX 4090, A100, H100) puede acelerar la generación, aunque no se documentan requisitos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo con al menos unos pocos GB de memoria libre, dado el tamaño de 336 millones de parámetros; no se confirma oficialmente.
- Opciones de despliegue: el repositorio incluye `inference.py` y `requirements.txt` con la librería Pocket TTS instalada desde GitHub; se ejecuta con Python 3.10 o superior. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a este TTS).
- Latencia y throughput: no se publican cifras para Lyric Voice — Tamil. La comparativa interna indica que Lyric Lite corre 3,2 veces más rápido que tiempo real en un smartphone Android de gama baja; para Lyric Voice no hay dato.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyric Voice — Tamil (10X Technologies) | 336,1M (316,0M + 20,1M Mimi) | Tamil | no disponible | Lyric Community License | Hugging Face, 55 descargas |
| Lyric Lite — Tamil (10X Technologies) | no disponible (repo de 418 MB) | Tamil | no disponible | no disponible | Hugging Face |
| kyutai/pocket-tts (modelo base) | no disponible | Ingles | no disponible | no disponible | Hugging Face |
| Lyric Voice — Telugu / Hindi / Malayalam / Kannada (10X Technologies) | misma familia | Telugu, hindi, malayalam, kannada | no disponible | Lyric Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, idioma, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo es monolingüe: solo soporta tamil. No procesa otros idiomas.
- Una sola voz ("Ahana"); no soporta clonación de voz y el modelo ignora otros prompts de hablante.
- No admite números en dígitos: hay que escribirlos como palabras.
- No admite inglés en alfabeto latino; las palabras inglesas solo funcionan si se escriben en escritura tamil.
- Las frases largas sin comas pueden perder palabras; conviene dividirlas en pausas naturales.
- Puede producir ocasionalmente un primer sonido suave, una palabra mal pronunciada o una palabra repetida en pasajes largos.
- La prosodia es de estilo "leído en voz alta", no conversacional.
- Riesgo de alucinación acústica: al ser un modelo generativo de audio, puede producir pronunciaciones incorrectas o artefactos; la model card no cuantifica este riesgo.
- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento con voz sintética de una sola hablante puede limitar la variabilidad y naturalidad frente a habla real.
- Licencia: uso gratuito para uso personal, investigación y estudiantes/profesores individuales; uso comercial gratuito solo por debajo de un millón de dólares de facturación anual. Instituciones educativas y edtech solo para investigación y pilotos de hasta 90 días y 100 usuarios. Se requiere licencia comercial para empresas de un millón o más, para ofrecer el modelo o una versión modificada como modelo, API o servicio alojado, y para trabajos a clientes por encima de un millón.
- Prohibiciones: no se permite destilación ni usar Lyric o sus salidas para entrenar otros modelos.
- Atribución obligatoria: los productos deben mostrar "Powered by Lyric by 10X Technologies".
- Uso responsable: no se debe emplear para suplantar a personas reales sin consentimiento, engañar, defraudar ni presentar voz sintética como real.
- El resumen de licencia de la model card no es jurídicamente vinculante; el texto completo de la licencia prevalece.
- Para producción a escala o uso comercial por encima de los umbrales indicados, es necesario contactar con el autor (manibhavan@10xtechnologies.tech).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10X-Technologies/lyric-voice-v1-ta
- Lyric Lite — Tamil: https://huggingface.co/10X-Technologies/lyric-lite-tts-ta
- Lyric Voice — Telugu: https://huggingface.co/10X-Technologies/lyric-voice-tts-te
- Lyric Voice — Hindi: https://huggingface.co/10X-Technologies/lyric-voice-tts-hi
- Lyric Voice — Malayalam: https://huggingface.co/10X-Technologies/lyric-voice-tts-ml
- Lyric Voice — Kannada: https://huggingface.co/10X-Technologies/lyric-voice-tts-kn
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Muestras de voz: https://huggingface.co/datasets/10X-Technologies/lyric-voice-samples
- Licencia Lyric Community License: https://huggingface.co/10X-Technologies/lyric-voice-v1-ta/blob/main/LICENSE
- Contacto para licencia comercial: manibhavan@10xtechnologies.tech
