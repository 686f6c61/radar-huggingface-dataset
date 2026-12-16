# 0xwim/Irodori-TTS-v5-Small-PDD-4step-mirror

## Resumen

Irodori-TTS-v5-Small-PDD-4step-mirror es un modelo de síntesis de voz (text-to-speech) en japonés derivado de Aratako/Irodori-TTS-v5-Small mediante destilación con Parallel Decoding Distillation (PDD), una técnica descrita en el paper arXiv:2607.26004. El modelo genera audio en 4 pasos de muestreo, frente a los 40 pasos del modelo original, lo que reduce de forma directa el coste computacional de inferencia. La ficha corresponde a un mirror del checkpoint original de dena-ai, publicado por el usuario 0xwim.

La arquitectura es un transformer de flujo (flow matching) con un bloque DiT (Diffusion Transformer) como generador de latentes, acompañado de codificadores de texto y audio, un predictor de duración y un códec de audio. Solo el DiT fue destilado; el resto de componentes se mantiene idéntico al modelo base, por lo que acepta las mismas entradas: texto con etiquetas, audio de referencia y descripciones de voz y estilo.

Con 1.187.160.721 parámetros y un repositorio de 4,7 GB, el modelo está orientado a la clonación de voz (voice cloning) a partir de audio de referencia y al diseño de voz (voice design) mediante descripciones textuales. Su relevancia radica en que consigue una precisión de lectura (CER de 0,73 %) superior a la del modelo original en solo 4 pasos, con una puntuación UTMOS de 3,642, también superior a la del original (3,579).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching con DiT (Diffusion Transformer) destilado mediante PDD; incluye codificadores, predictor de duración y códec de audio |
| Parámetros totales | 1.187.160.721 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de flow matching con un DiT como red generadora de latentes de audio. El pipeline completo incluye codificadores de texto y de audio de referencia, un predictor de duración y un códec de audio que convierte los latentes en forma de onda. La destilación PDD afecta únicamente al DiT: la capa de salida se modifica para contener una cabeza de velocidad por cada paso de muestreo (4 cabezas en esta versión), y el muestreo utiliza una rejilla temporal coseno de 4 pasos desde el ruido (t=1) hasta los datos (t=0). La guía (guidance) queda destilada en los pesos, de modo que cada paso requiere una única pasada forward condicional.

El entrenamiento siguió el procedimiento data-free del paper (Algorithm 3): no se utilizó voz real como objetivo de entrenamiento, sino 40.000 ejemplos de condicionamiento construidos a partir de textos en japonés, audio de referencia y descripciones de voz y estilo. El modelo base es Aratako/Irodori-TTS-v5-Small y el runtime de referencia es el paquete irodori-tts, que debe instalarse en una revisión concreta y parchearse para soportar la capa de salida multi-cabeza y el muestreador PDD.

## Capacidades

- Síntesis de voz en japonés a partir de texto.
- Clonación de voz (voice cloning) a partir de un audio de referencia (`ref_wav`).
- Diseño de voz (voice design) mediante descripciones textuales de voz y estilo (`voice_caption`).
- Acepta texto con etiquetas y condicionamiento de estilo.
- Generación en 4 pasos de muestreo con una sola pasada forward condicional por paso (guidance destilada).
- Control mediante semilla (`seed`) para reproducibilidad.
- No dispone de soporte documentado de tool calling, agentes, visión ni audio de entrada más allá del audio de referencia para clonación.

## Casos de uso

- Clonación de voz para audiolibros en japonés: el modelo acepta un audio de referencia y sintetiza texto nuevo con la voz del hablante, con una similitud de hablante de 0,668 medida con embeddings ECAPA.
- Diseño de voz para personajes: mediante `voice_caption` se pueden generar voces descritas textualmente (por ejemplo, "voz masculina grave y calmada") sin necesidad de grabaciones de referencia.
- Atención al cliente automatizada en japonés: la generación en 4 pasos reduce la latencia frente a los 40 pasos del original, lo que facilita respuestas de voz en tiempo casi real en entornos interactivos.
- Generación de voz para vídeo y contenido corto: la precisión de lectura (CER de 0,73 %) lo hace adecuado para leer textos con kanji complejos sin errores frecuentes.
- Sistemas de accesibilidad: conversión de texto a voz para lectores de pantalla en japonés con voces personalizables por el usuario.
- Doblaje y locución sintética: combinación de clonación de voz y control de estilo para producir locuciones con la voz de un hablante concreto.
- Prototipado de interfaces de voz: integración en pipelines de desarrollo donde el coste de inferencia importa y se requiere un número bajo de pasos de muestreo.

## Benchmarks y rendimiento

Evaluación sobre las 13.536 frases del Joyo Kanji Yomi Benchmark: Parakeet Edition, con audio de referencia para la voz. CER en porcentaje (menor es mejor); el resto de métricas, mayor es mejor.

| Modelo | Pasos | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS |
|---|---|---|---|---|---|---|
| Original | 40 | 0,76 | 4,53 | 0,680 | 3,579 | 3,233 |
| MeanFlow | 4 | 0,89 | 4,97 | 0,670 | 3,517 | 3,234 |
| PDD 4-step (este modelo) | 4 | 0,73 | 4,57 | 0,668 | 3,642 | 3,220 |
| PDD 2-step | 2 | 0,79 | 4,70 | 0,660 | 3,526 | 3,207 |

Métricas: CER de lectura transcrita con sbintuitions/kana-whisper; similitud de hablante como similitud coseno de embeddings ECAPA; UTMOS y DNSMOS como predicciones automáticas de calidad (UTMOS22 strong y DNSMOS P.835 OVRL).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 1.187.160.721 parámetros, la inferencia en fp16 requeriría aproximadamente 2,4 GB solo para pesos, más el códec y los codificadores.
- GPU recomendadas: no disponible; el ejemplo de la model card usa `model_device="cuda"` y `codec_device="cuda"`.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: runtime irodori-tts (paquete Python con revisión fijada del repositorio de Aratako), con parche obligatorio para la capa de salida multi-cabeza y el muestreador PDD. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la reducción de 40 a 4 pasos de muestreo implica una disminución del coste de inferencia, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Pasos | Parámetros | Sentence CER | UTMOS | Licencia |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small (original) | 40 | No disponible | 0,76 | 3,579 | No disponible |
| Irodori-TTS-v5-Small-MF (MeanFlow) | 4 | No disponible | 0,89 | 3,517 | No disponible |
| Irodori-TTS-v5-Small-PDD-4step (este) | 4 | 1.187.160.721 | 0,73 | 3,642 | MIT |
| Irodori-TTS-v5-Small-PDD-2step | 2 | No disponible | 0,79 | 3,526 | No disponible |

## Limitaciones y advertencias

- La similitud de hablante (0,668) es ligeramente inferior a la del modelo original (0,680).
- El modelo solo soporta japonés; no hay capacidades multilingües documentadas.
- La versión de 2 pasos comete más errores de lectura que el original y tiene menor similitud de hablante que la de 4 pasos.
- El runtime upstream de irodori-tts no soporta la capa de salida con una cabeza por paso ni el muestreador PDD; es obligatorio parchear `irodori_tts.checkpoint.TextToLatentRFDiT` y `irodori_tts.generation.sample_euler_rf_cfg` antes de cargar el modelo.
- Las opciones de muestreo del modelo original (número de pasos, escalas de guidance) se ignoran en esta versión.
- No se han documentado sesgos específicos ni tasas de alucinación; al ser un modelo TTS, el riesgo principal es la pronunciación incorrecta o la inestabilidad prosódica en textos fuera de dominio.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base y de los componentes (códec, codificadores) antes de producción.
- El repositorio es un mirror de un tercero (0xwim) con 0 descargas y 0 likes en el momento de la consulta; se recomienda contrastar con el checkpoint original de dena-ai.

## Enlaces

- Hugging Face (este mirror): https://huggingface.co/0xwim/Irodori-TTS-v5-Small-PDD-4step-mirror
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Checkpoint original PDD 4-step: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Versión PDD 2-step: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-2step
- Versión MeanFlow: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Paper PDD: https://arxiv.org/abs/2607.26004
- Runtime Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Benchmark Joyo Kanji Yomi: https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
- Transcripción kana-whisper: https://huggingface.co/sbintuitions/kana-whisper
- Embeddings ECAPA: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- SpeechMOS (UTMOS22): https://github.com/tarepan/SpeechMOS
- README en japonés: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step/blob/main/README_JA.md
