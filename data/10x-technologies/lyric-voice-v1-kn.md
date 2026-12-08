# 10X-Technologies/lyric-voice-v1-kn

## Resumen

Lyric Voice — Kannada es un modelo de síntesis de voz (text-to-speech) monolingüe desarrollado por 10X Technologies, un equipo de dos personas, y publicado bajo la Lyric Community License. El modelo lee texto en cannárida (kannada) con una voz femenina fija denominada "Ahana" y genera audio a 24 kHz. Está construido sobre Kyutai Pocket TTS, un transformer causal que produce la señal de audio fotograma a fotograma (ventanas de 80 ms) mediante una cabeza de muestreo por flujo y el códec Mimi.

El modelo totaliza 336,1 millones de parámetros: 316,0 M entrenados (302,1 M del backbone de 24 capas, 9,8 M de la cabeza de flujo y 4,1 M del embedding de texto) más 20,1 M del códec Mimi incluido sin modificar. Se ha afinado a partir del Pocket TTS inglés de 24 capas, sustituyendo el tokenizador original por uno SentencePiece unigram de 4.000 tokens entrenado específicamente para cannárida.

Su relevancia radica en que está diseñado para ejecutarse en dispositivo (on-device), incluso en CPU, con un peso de aproximadamente 1,3 GB, y en que ofrece una de las pocas alternativas abiertas de TTS neuronal para una lengua india con más de 40 millones de hablantes. La model card indica que el modelo se ha entrenado con menos pasos que las versiones del mismo producto para otros idiomas (telugu, hindi, tamil y malabar), lo que conviene tener en cuenta al evaluar su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: transformer causal con cabeza de muestreo por flujo y códec Mimi |
| Parametros totales | 336.068.290 (316,0 M entrenados + 20,1 M del códec Mimi) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; el modelo se ejecuta en CPU sin cuantización declarada) |
| Idiomas soportados | Kannada (kn) únicamente |
| Licencia | Lyric Community License (licencia propia con restricciones por ingresos y uso) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Kyutai Pocket TTS: un transformer causal que genera la señal de voz de forma autorregresiva, un fotograma de 80 ms cada vez, y que emplea una cabeza de muestreo por flujo (flow sampling head) para producir las representaciones latentes del audio. Estas se decodifican con el códec neuronal Mimi (20,1 M de parámetros), que opera a 24 kHz. El backbone consta de 24 capas con anchura 1024 y 16 cabezas de atención (302,1 M de parámetros). El texto se tokeniza con un SentencePiece unigram de 4.000 tokens entrenado por 10X Technologies para cannárida, y se proyecta mediante un embedding de 4,1 M de parámetros.

El entrenamiento consistió en un fine-tuning completo del Pocket TTS inglés sobre aproximadamente 1.028 horas de voz sintética en cannárida, generada con Maya 2 Native (Maya Research) en la voz "Ahana". El ajuste se realizó en 2 GPU NVIDIA A100 de 40 GB. No se documentan en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni la composición detallada del corpus más allá de su origen sintético. La model card señala que este modelo se entrenó con menos pasos que las versiones para otros idiomas, lo que se refleja en sus limitaciones de prosodia y pronunciación.

## Capacidades

- Síntesis de voz a partir de texto en cannárida, con salida de audio a 24 kHz.
- Voz única predefinida ("Ahana"), incluida como prompt en `voices/ahana.wav`.
- Ejecución en CPU: no requiere GPU para inferencia, aunque la primera carga implica leer unos 1,3 GB de pesos.
- Lectura de texto escrito exclusivamente en escritura cannárida; las palabras inglesas se aceptan si se transcriben en dicho alfabeto.
- Lectura de números únicamente si se escriben como palabras (los dígitos no están soportados).
- Estilo de lectura en voz alta (prosodia de locución), no conversacional.
- No soporta clonación de voz: el modelo ignora otros prompts de hablante.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de agente; es un modelo puramente de TTS.
- No dispone de modo de razonamiento, visión ni audio de entrada.

## Casos de uso

- Lectura de contenidos en cannárida para aplicaciones móviles sin conexión: el modelo cabe en 1,3 GB y se ejecuta en CPU, por lo que puede integrarse en apps Android o iOS para leer noticias, artículos o textos de interfaz sin depender de la nube.
- Accesibilidad para personas con discapacidad visual: conversión de texto cannárida a voz en lectores de pantalla y dispositivos de asistencia, con latencia aceptable en hardware de gama baja.
- Audiolibros y narración de documentos: la prosodia de lectura en voz alta encaja con la narración de textos largos, siempre que se segmenten las frases con comas para evitar la pérdida de palabras.
- Aprendizaje de cannárida: reproducción de vocabulario, frases y ejercicios para estudiantes, con la salvedad de que la licencia limita el uso en instituciones educativas a investigación y pilotos de hasta 90 días y 100 usuarios sin licencia comercial.
- Sistemas de anuncios y avisos locales: generación de avisos hablados en cannárida para transporte público, comercios o administraciones locales que operen en Karnataka.
- Prototipado de asistentes de voz en cannárida: uso como componente TTS en pipelines de investigación de diálogo, con la salvedad de que el modelo no procesa audio de entrada ni mantiene conversación.
- Generación de material de formación y demostraciones: creación de clips de audio para pruebas de usabilidad o maquetas de producto antes de contratar un servicio de voz comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, WER, SIM) ni comparaciones numéricas con otros sistemas de TTS. Solo se menciona cualitativamente que la versión compacta Lyric Lite "iguala o supera" la precisión de Lyric Voice en sus pruebas internas, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está pensado para ejecutarse en CPU. En GPU, el peso de 1,3 GB en safetensors permite inferencia con muy poca memoria, aunque no se documenta el consumo exacto.
- GPU recomendadas: no disponibles; el flujo de referencia de la model card usa CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos unos 2 GB de memoria libre podría alojar los pesos, aunque no se ha validado oficialmente.
- Opciones de despliegue: script `inference.py` incluido en el repositorio, que depende de la librería Pocket TTS instalada desde GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para Lyric Voice. La model card indica que la variante Lyric Lite corre 3,2 veces más rápido que el tiempo real en un smartphone Android de gama baja, pero no ofrece cifras equivalentes para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyric Voice — Kannada (10X Technologies) | 336,1 M | Kannada | No disponible | Lyric Community License | Hugging Face |
| Lyric Lite — Kannada (10X Technologies) | No disponible (418 MB) | Kannada | No disponible | Lyric Community License (presumiblemente) | Hugging Face |
| Kyutai Pocket TTS (modelo base) | No disponible | Inglés | No disponible | No disponible en la información | Hugging Face |
| Lyric Voice — Telugu / Hindi / Tamil / Malayalam (10X Technologies) | No disponible | Telugu, hindi, tamil, malabar | No disponible | Lyric Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, idioma y licencia.

## Limitaciones y advertencias

- Una sola voz: no se soporta clonación de voz y el modelo ignora prompts de otros hablantes.
- No acepta dígitos ni texto en alfabeto latino; los números deben escribirse como palabras y el inglés debe transcribirse en escritura cannárida.
- Las frases largas sin comas pueden perder palabras; es necesario segmentar en pausas naturales.
- Se observan ocasionalmente un primer sonido suave, palabras mal pronunciadas o palabras repetidas en pasajes largos.
- El modelo se entrenó con menos pasos que las versiones para otros idiomas, lo que puede afectar a la calidad global.
- La prosodia es de lectura en voz alta, no conversacional; no es adecuada para diálogos naturales.
- Riesgo de alucinación y de síntesis de voz realista: la model card prohíbe su uso para suplantar a personas reales sin consentimiento, engañar o defraudar.
- La licencia es restrictiva: uso comercial gratuito solo por debajo de 1 millón de dólares de ingresos anuales; las instituciones educativas y empresas de edtech solo pueden usarla para investigación y pilotos de hasta 90 días y 100 usuarios; se requiere licencia comercial para ofrecer el modelo como servicio, API o modelo alojado, y para trabajos a clientes por encima de ese umbral.
- Prohibida la destilación y el uso del modelo o sus salidas para entrenar otros modelos.
- Obligación de atribución: los productos deben mostrar "Powered by Lyric by 10X Technologies".
- El texto completo de la licencia es el legalmente vinculante; el resumen de la model card no lo es.
- El entrenamiento se realizó sobre voz sintética, lo que puede introducir artefactos o sesgos propios del generador Maya 2 Native.
- No se documentan sesgos demográficos ni de género más allá de la voz única femenina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10X-Technologies/lyric-voice-v1-kn
- Lyric Lite — Kannada: https://huggingface.co/10X-Technologies/lyric-lite-tts-kn
- Lyric Voice — Telugu: https://huggingface.co/10X-Technologies/lyric-voice-tts-te
- Lyric Voice — Hindi: https://huggingface.co/10X-Technologies/lyric-voice-tts-hi
- Lyric Voice — Tamil: https://huggingface.co/10X-Technologies/lyric-voice-tts-ta
- Lyric Voice — Malayalam: https://huggingface.co/10X-Technologies/lyric-voice-tts-ml
- Muestras de voz (dataset): https://huggingface.co/datasets/10X-Technologies/lyric-voice-samples
- Contacto para licencia comercial: manibhavan@10xtechnologies.tech
- Modelo base Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts (referencia citada en la model card; no verificado en la información disponible)
