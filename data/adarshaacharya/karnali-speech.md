# adarshaacharya/karnali-speech

## Resumen

Karnali Speech es un modelo de reconocimiento automático del habla (ASR) en nepali desarrollado por adarshaacharya y publicado en Hugging Face como `adarshaacharya/karnali-speech`. Se trata de un fine-tuning de SraVaani 1.0 (ARTPARK / IISc) orientado a transcribir audio en nepali y, en menor medida, en inglés, con un enfoque explícito en el funcionamiento offline sobre ordenadores convencionales.

El modelo cuenta con aproximadamente 443,6 millones de parámetros y se distribuye en formato GGUF cuantizado (el archivo `karnali-speech-1.0-q5.gguf` ocupa 389 MB), lo que le permite ejecutarse en CPU sin GPU dedicada mediante el runtime `transcribe.cpp`. Su entrada es audio mono a 16 kHz y salida texto, con soporte opcional de listas de vocabulario personalizadas para mejorar la ortografía de nombres propios.

Es relevante porque el ASR en nepali es un campo con pocos modelos abiertos de calidad, y este trabajo reporta mejoras sustanciales frente a su modelo base en dominios concretos (números, topónimos y mezcla nepali-inglés), además de ofrecer un flujo de despliegue local sencillo para aplicaciones en regiones con conectividad limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de ARTPARK-IISc/SraVaani-1.0; familia de arquitectura del modelo base no detallada) |
| Parametros totales | 443.657.230 |
| Parametros activos | no disponible (no es MoE según los metadatos disponibles) |
| Longitud de contexto | no disponible (aplicable a segmentos de audio; formato de entrada 16 kHz, mono, 16 bits) |
| Tipos de cuantizacion | Q5 GGUF (`karnali-speech-1.0-q5.gguf`, 389 MB) |
| Idiomas soportados | ne (nepali), en (inglés) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `ARTPARK-IISc/SraVaani-1.0` (licencia MIT), tarea `automatic-speech-recognition`. La información disponible no detalla la arquitectura interna del modelo base ni el esquema exacto de entrenamiento (si es encoder-decoder, CTC, attention, etc.), por lo que este dato se marca como no disponible.

Los datos de entrenamiento citados en la model card proceden de OpenSLR 54 (Google, CC BY-SA 4.0) y Common Voice (Mozilla, CC0). Para la lista de nombres se emplearon OpenStreetMap (ODbL 1.0), Wikidata (CC0) y Wikipedia en nepali (CC BY-SA 4.0). No se especifica número de horas de audio, composición detallada del dataset ni uso de técnicas como RLHF o DPO (no aplicables de forma estándar a ASR). Sí se indica que esta lista de nombres permite pasar un vocabulario personalizado en tiempo de inferencia para mejorar la escritura de nombres propios.

## Capacidades

- Transcripción de voz a texto en nepali (escritura devanagari) y en inglés.
- Manejo de audio mono a 16.000 Hz, 16 bits, mediante el runtime `transcribe.cpp`.
- Ejecución completamente offline en ordenadores convencionales (sin GPU).
- Soporte de vocabulario personalizado en inferencia para nombres propios (por ejemplo, listas derivadas de OpenStreetMap o Wikidata).
- Mejora específica frente al modelo base en números, topónimos y mezcla de nepali con inglés.
- No se documentan capacidades de diarización, timestamps, traducción, visión, tool calling ni funcionamiento como agente.

## Casos de uso

- Transcripción offline de reuniones y notas de voz en nepali: el modelo se ejecuta localmente con `transcribe.cpp` y el archivo GGUF Q5 de 389 MB, adecuado para portátiles sin GPU.
- Atención al cliente en nepali: transcripción de llamadas o mensajes de voz para su post-procesado con un LLM o sistema de tickets, en entornos con conectividad limitada.
- Documentación de campo en zonas rurales: grabación y transcripción de entrevistas o reportes (por ejemplo, en la provincia de Karnali) sin depender de servicios en la nube.
- Normalización de nombres propios en formularios: uso de la lista de vocabulario personalizada para mejorar la ortografía de topónimos y nombres de personas en aplicaciones administrativas.
- Subtitulado de contenido audiovisual en nepali: generación de transcripciones para vídeos educativos o divulgativos, especialmente en segmentos con números y nombres propios.
- Procesamiento de voz con mezcla de inglés y nepali: escenarios bilingües donde el hablante introduce términos técnicos en inglés dentro de frases en nepali (por ejemplo, soporte técnico).
- Prototipado de investigación ASR en lenguas de bajos recursos: base para experimentos de ajuste fino adicional o evaluación con corpus propios.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje de acierto; en las tres últimas filas son palabras correctas, 100 menos la tasa de error de palabra):

| Test | Clips | SraVaani 1.0 | Karnali Speech |
|---|---:|---:|---:|
| Números | 327 | 62,4 | 97,2 |
| Topónimos | 300 | 73,0 | 88,7 |
| Inglés | 200 | 84,8 | 86,5 |
| Nepali e inglés juntos | 150 | 49,9 | 86,0 |
| Frases cotidianas (FLEURS) | 105 | 71,5 | 72,4 |

Nota de la model card: ningún clip de test estuvo en entrenamiento, pero en el conjunto de topónimos la mayoría de hablantes sí aparecieron en entrenamiento con otras frases.

## Requisitos de hardware

- VRAM/tamaño en memoria: el archivo GGUF Q5 ocupa 389 MB; el repo completo, 0,4 GB. Con el runtime `transcribe.cpp` puede ejecutarse en CPU, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no disponible (no se documentan GPU concretas; el modelo está pensado para CPU).
- Cabe en cualquier portátil o mini-PC: el tamaño Q5 (389 MB) es compatible con equipos consumer y Raspberry Pi de gama reciente, aunque la model card no da cifras de latencia ni de throughput.
- Opciones de despliegue: `transcribe.cpp` (`pip install transcribe-cpp numpy`) según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Karnali Speech | 443,6 M | ne, en | GGUF (Q5) | CC BY-SA 4.0 | Fine-tune de SraVaani 1.0; offline vía transcribe.cpp; buenas métricas en números y topónimos |
| ARTPARK-IISc/SraVaani-1.0 | no disponible | no disponible en esta ficha | no disponible | MIT | Modelo base; en los tests reportados queda por detrás en números (62,4 vs 97,2) y en mezcla ne-en (49,9 vs 86,0) |
| Alternativas ASR para nepali | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Habla rápida: a 1,6× la velocidad normal acierta 64 de cada 100 palabras, según la model card.
- Palabras en inglés dentro de nepali: punto débil documentado; por ejemplo, `जर्नल` se transcribe como `जनरल`.
- Idiomas: solo nepali e inglés; no hay soporte para otras lenguas.
- Alucinación y sesgos: no se documentan análisis específicos de sesgo en la información disponible.
- Licencia: CC BY-SA 4.0 permite uso comercial, pero obliga a atribución y a compartir versiones modificadas bajo la misma licencia.
- La lista de nombres incluida (`nepali-names.txt`) se distribuye bajo ODbL 1.0, con obligaciones propias distintas a las del modelo.
- El runtime recomendado es `transcribe.cpp`, un proyecto con tracción limitada y documentación escasa; para producción conviene evaluar estabilidad y mantenimiento.
- En el conjunto de topónimos, la mayoría de hablantes apareció en entrenamiento con otras frases, lo que puede inflar los resultados frente a condiciones reales.
- No se han publicado cifras de latencia ni throughput, por lo que el rendimiento en producción debe medirse en destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adarshaacharya/karnali-speech
- Modelo base SraVaani 1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- OpenSLR 54: https://www.openslr.org/54/
- Common Voice: https://commonvoice.mozilla.org/en/datasets
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- OpenStreetMap (copyright): https://www.openstreetmap.org/copyright
- Wikipedia en nepali: https://ne.wikipedia.org
