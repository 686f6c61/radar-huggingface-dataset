# ExclusiveMoviesOfficial/KasbahTTS-V0

## Resumen
KasbahTTS-V0 es un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot entrenado específicamente para dariya argelina (الدارجة الجزائرية), el árabe dialectal que se habla en la calle en Argelia. Lo desarrolla originalmente el usuario Voice213 y esta ficha corresponde a una réplica byte a byte de esos pesos publicada por ExclusiveMoviesOfficial en diciembre de 2026, sin entrenamiento, ajuste fino ni evaluación por parte de esta organización.

El modelo se apoya en la arquitectura F5-TTS (flow matching basada en DiT) y parte del modelo base Habibi-TTS, adaptándolo a un dialecto que la mayoría de sistemas TTS árabes ignoran en favor del árabe estándar moderno. La propuesta es clonar una voz arbitraria a partir de unos segundos de audio de referencia y hacerla hablar dariya con naturalidad, un caso de uso poco cubierto por los modelos comerciales.

La relevancia actual es doble: por un lado cubre un nicho lingüístico real (dariya argelina) con pesos abiertos; por otro, la cadena de licencias presenta una ambigüedad importante (cabecera del repo en MIT frente a una licencia cc-by-nc-sa-4.0 declarada por el modelo base), algo crítico para cualquier despliegue comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | F5-TTS (DiT de flow matching) con vocoder Vocos |
| Parámetros totales | no disponible (la config DiT es dim=1024, depth=22, heads=16, ff_mult=2, text_dim=512, conv_layers=4; el recuento exacto no se publica) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (es un modelo TTS; la longitud útil depende del texto y del audio de referencia, no de una ventana de contexto LLM) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan versiones en GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | árabe, específicamente dariya argelina (ar); el modelo no soporta francés ni alfabeto latino |
| Licencia | MIT según la cabecera del repo, pero el modelo base Habibi-TTS declara cc-by-nc-sa-4.0 (ver advertencias) |
| Formato de pesos | safetensors (fichero `ALGERIA.safetensors`) más `vocab.txt`; repo de 1,4 GB |

## Arquitectura y entrenamiento
KasbahTTS-V0 hereda la arquitectura F5-TTS, un modelo de flow matching basado en un Diffusion Transformer (DiT), con un vocoder Vocos (~40 MB) descargado automáticamente en el primer uso. La configuración DiT indicada en la model card es dim=1024, depth=22, heads=16, ff_mult=2, text_dim=512 y conv_layers=4. El pipeline es de clonación zero-shot: se aporta un audio de referencia con su transcripción y el modelo genera.

En cuanto a datos de entrenamiento, la model card describe ajuste fino desde Habibi-TTS sobre "conversación argelina real", pero no detalla número de horas de audio, volumen de texto, composición del dataset ni si hubo RLHF, DPO o algún proceso de alineación. No se mencionan innovaciones técnicas propias; efectivamente el README atribuye el mérito arquitectónico a F5-TTS.

## Capacidades
- Síntesis de voz en dariya argelina con texto redactado en árabe.
- Clonación de voz zero-shot a partir de pocos segundos de audio de referencia.
- Salida de audio natural con vocoder Vocos integrado.
- Inferencia en Python mediante la librería `habibi-tts` y uso por línea de comandos.
- Soporte de control de velocidad (`speed=1.0` en la API de inferencia).
- No soporta code-switching con francés ni transcripción en alfabeto latino.
- No se documenta tool calling, agentes, visión ni otras modalidades; es un modelo puramente TTS.

## Casos de uso
- Audiolibros y contenido en dariya argelina: el modelo genera voz hablada natural en el dialecto local para narrativa, podcast o propaganda cultural, donde los TTS comerciales solo ofrecen árabe estándar.
- Accesibilidad para hablantes de dariya: lectura de textos en voz alta con clonación de una voz familiar, útil para personas con discapacidad visual que prefieren su dialecto cotidiano.
- Doblaje y localización de contenidos: clonar la voz de un actor o presentador usando unos segundos de referencia para doblar entrevistas, anuncios o vídeos en dariya.
- Atención al cliente en dialecto local: desplegar respuestas de voz en dariya para empresas argelinas, siempre que la licencia final permita el uso y el sistema se combine con un LLM que produzca el texto en árabe.
- Videojuegos y personajes interactivos: dotar de voz a NPCs con acento argelino y voces personalizadas, encajando el modelo en un pipeline de audio en tiempo real.
- Educación lingüística: generar grabaciones de destino en dariya para apps de aprendizaje o material didáctico, aprovechando la clonación de una voz "nativa" de referencia.
- Investigación en TTS dialectal: usar los pesos como línea base para experimentos de síntesis árabe dialectal, comparación de vocoders o estudios de naturalidad percibida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamaño del repo: 1,4 GB en safetensors; con el vocoder Vocos (~40 MB) la huella en disco ronda 1,45 GB.
- VRAM estimada: no disponible de forma explícita; para un DiT dim=1024, depth=22, un despliegue en FP16 en torno a 2-3 GB es lo esperable, pero no hay dato oficial.
- GPU recomendadas: la model card no lo indica; por el tamaño, GPUs de 8 GB o más (p. ej. RTX 3070/4060) deberían ser suficientes, y GPUs de datacenter (A100, H100, L40S) no son necesarias.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB de VRAM o más; no confirmado oficialmente.
- Opciones de despliegue: inferencia en Python con `habibi-tts` y CLI `habibi-tts_infer-cli`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son stacks para LLMs, no TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KasbahTTS-V0 | no disponible | no aplica (TTS) | sin benchmarks publicados | MIT (cabecera) / base cc-by-nc-sa-4.0 | Hugging Face, 265 descargas |
| Habibi-TTS (SWivid) | no disponible | no aplica (TTS) | no disponible en esta ficha | cc-by-nc-sa-4.0 | Hugging Face |
| F5-TTS (SWivid) | no disponible | no aplica (TTS) | no disponible en esta ficha | no disponible en esta ficha | GitHub + Hugging Face |

Los tres modelos comparten arquitectura F5-TTS; la diferencia clave es la especialización dialectal (KasbahTTS) frente a modelos genéricos. No hay datos de rendimiento para comparar en la información disponible.

## Limitaciones y advertencias
- Ambigüedad de licencia: la cabecera declara MIT y un badge enlaza a un LICENSE que no existe en el repositorio fuente, mientras que el modelo base Habibi-TTS es cc-by-nc-sa-4.0. Cualquier uso comercial debe tratarse con cautela hasta resolverse.
- Esta ficha corresponde a una réplica publicada por ExclusiveMoviesOfficial, no al repositorio original de Voice213; las afirmaciones de entrenamiento y calidad son responsabilidad de los autores originales.
- Solo soporta árabe dariya en escritura árabe; mezclar francés o alfabeto latino produce resultados impredecibles (limitación explícita de la model card).
- Riesgo de artefactos y alucinación acústica: no se publican métricas de MOS, WER ni similares.
- No se documenta el dataset de entrenamiento, por lo que no se pueden evaluar sesgos de voz, género, acento regional (Argel, Orán, Constantina) o calidad en entornos ruidosos.
- Requiere un audio de referencia limpio y su transcripción correcta para la clonación zero-shot; errores en esa transcripción degradan la salida.
- Primera ejecución depende de descargar el vocoder Vocos desde Hugging Face; el resto puede ejecutarse offline.
- No apto para uso con hablantes que esperen árabe estándar o dialectos marroquíes, tunecinos o egipcios.

## Enlaces
- Repositorio (réplica): https://huggingface.co/ExclusiveMoviesOfficial/KasbahTTS-V0
- Repositorio fuente: https://huggingface.co/Voice213/KasbahTTS-V0
- Fichero de procedencia: https://huggingface.co/ExclusiveMoviesOfficial/KasbahTTS-V0/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Modelo base Habibi-TTS: https://huggingface.co/SWivid/Habibi-TTS
- Repositorio F5-TTS: https://github.com/SWivid/F5-TTS
- Librería habibi-tts: pip install habibi-tts
- Referencia en arXiv mencionada en los tags: arxiv:2601.13802
