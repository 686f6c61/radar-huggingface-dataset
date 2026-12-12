# bharatgenai/sooktam2

## Resumen

Sooktam2 es un modelo de síntesis de voz (text-to-speech) multilingüe desarrollado por BharatGen AI, orientado específicamente al ecosistema de lenguas índicas. Se distribuye a través de Hugging Face bajo el identificador `bharatgenai/sooktam2` y está construido sobre la arquitectura F5-TTS, un sistema de TTS basado en flow matching y modelos de difusión que permite clonación de voz zero-shot a partir de audio de referencia corto. El modelo cubre doce idiomas: inglés y once lenguas del subcontinente indio (hindi, maratí, guyaratí, tamil, telugu, kannada, bengalí, malabar, oriya, urdu y panyabí).

La relevancia de Sooktam2 radica en su cobertura lingüística: la mayoría de sistemas TTS de alta calidad se centran en inglés y un puñado de lenguas europeas, dejando desatendidas las lenguas índicas, muchas de ellas con decenas o cientos de millones de hablantes. Sooktam2 ofrece una alternativa open source (licencia Apache 2.0) para aplicaciones de accesibilidad, doblaje, asistentes de voz y generación de contenido en estos idiomas.

El repositorio tiene un tamaño de 6,7 GB, lo que sugiere pesos en precisión completa (probablemente fp32 o fp16) junto con vocoder y checkpoints auxiliares. El acceso es restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La librería de referencia es `transformers` con código personalizado (`custom_code`), lo que implica que el modelo requiere `trust_remote_code=True` para su carga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | F5-TTS (flow matching con transformer DiT y decodificación por difusión) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos presumiblemente en fp32/fp16) |
| Idiomas soportados | en, hi, mr, gu, ta, te, kn, bn, ml, or, ur, pa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,7 GB, librería transformers) |

## Arquitectura y entrenamiento

Sooktam2 se basa en F5-TTS, una arquitectura de síntesis de voz que combina flow matching con un transformer de difusión (DiT) para generar mel-espectrogramas a partir de texto y una referencia de audio. A diferencia de los sistemas TTS autorregresivos clásicos, F5-TTS rellena el audio mediante un proceso de transporte óptimo condicionado, lo que permite generación paralela y clonación de voz zero-shot sin necesidad de ajuste fino por hablante. La entrada de texto se alinea con la referencia acústica mediante un mecanismo de padding y alineación implícita, evitando dependencias de alineadores fonéticos externos.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición exacta del corpus multilingüe ni si se aplicaron etapas de RLHF o ajuste preferencial. Dado el perfil del proyecto (BharatGen, iniciativa orientada a lenguas índicas), es razonable suponer que el corpus incluye grabaciones nativas en las once lenguas índicas además de inglés, pero estos detalles no están publicados en la información disponible. Tampoco se documentan innovaciones adicionales más allá de las propias de F5-TTS.

## Capacidades

- Síntesis de voz multilingüe en doce idiomas: inglés, hindi, maratí, guyaratí, tamil, telugu, kannada, bengalí, malabar, oriya, urdu y panyabí.
- Clonación de voz zero-shot: genera habla con la timbre y el estilo de un audio de referencia proporcionado en inferencia.
- Generación de habla condicionada por texto con control de prosodia a través de la referencia acústica.
- Soporte de entrada de texto en escritura nativa de cada lengua (devanagari, tamil, telugu, kannada, bengalí, guyaratí, oriya, arábigo-urdu, gurmuji).
- Integración con la librería `transformers` mediante pipeline `text-to-speech`.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue como servicio gestionado.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de audio de entrada más allá de la referencia de voz.

## Casos de uso

- Accesibilidad para personas con discapacidad visual en la India: lectura de contenido web, documentos y notificaciones en hindi, tamil, telugu y otras lenguas índicas, usando una voz de referencia para personalizar el timbre.
- Doblaje y localización de vídeo: generación de pistas de voz en varias lenguas índicas a partir de un guion, manteniendo coherencia de hablante mediante la misma referencia acústica en todos los segmentos.
- Asistentes de voz para atención al cliente: síntesis de respuestas en tiempo casi real en centros de contacto que operan en múltiples lenguas regionales, con la ventaja de que un único modelo cubre todo el repertorio.
- Audiolibros y contenido educativo: conversión de material didáctico a audio en lenguas con escasa oferta de TTS comercial, aprovechando la licencia Apache 2.0 para uso institucional.
- Sistemas de anuncios públicos y transporte: generación de mensajes pregrabados en lenguas regionales para estaciones, aeropuertos y servicios municipales.
- Prototipado de interfaces conversacionales: investigadores que necesitan un TTS multilingüe open source para experimentos de diálogo por voz sin depender de APIs propietarias.
- Generación de contenido para redes sociales y pódcast: creación de voces sintéticas en lenguas índicas para creadores que no disponen de hablantes nativos en plantilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 6,7 GB, por lo que en fp16 se puede inferir en GPUs con 8-12 GB de VRAM, aunque el consumo real depende del vocoder y del tamaño del lote.
- GPU recomendadas: no documentadas por el autor. Por el tamaño del repo, una RTX 3090, RTX 4090 o A10G deberían ser suficientes para inferencia interactiva; A100/H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay confirmación oficial.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son motores orientados a LLM, no a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sooktam2 | TTS F5-TTS | 12 (en + 11 índicas) | Apache 2.0 | Hugging Face (gated) |
| F5-TTS (original) | TTS F5-TTS | Principalmente en y zh | MIT (repo original) | Hugging Face / GitHub |
| XTTS-v2 (Coqui) | TTS autorregresivo | 17 (incluye hi) | Coqui Public Model License (no comercial) | Hugging Face |
| IndicTTS / sistemas AI4Bharat | TTS específico índico | Varias índicas | Varía por modelo | Hugging Face |

Sooktam2 se diferencia de F5-TTS original por su cobertura de lenguas índicas, y de XTTS-v2 por su licencia Apache 2.0 (permite uso comercial) frente a la licencia restrictiva de Coqui. No se dispone de comparaciones cuantitativas de calidad (MOS, WER) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación acústica: los modelos TTS basados en difusión pueden generar artefactos, repeticiones o pronunciaciones incorrectas en textos largos o con signos de puntuación atípicos.
- Sesgos de hablante: la calidad de la clonación depende de la referencia; acentos, edades y géneros poco representados en el corpus pueden producir resultados degradados.
- Cobertura desigual entre idiomas: es habitual que las lenguas con más hablantes (hindi, bengalí, tamil) tengan mejor calidad que las de menor representación (oriya, panyabí), aunque no hay datos publicados que lo confirmen.
- Acceso restringido: el modelo es gated; es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad en pipelines automatizados.
- Requiere `trust_remote_code=True`: el código personalizado debe auditarse antes de ejecutarlo en entornos de producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales del gate de Hugging Face y las obligaciones de atribución.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (MOS, SIM, WER) que permitan comparar con alternativas; la evaluación debe hacerse empíricamente.
- Uso responsable: la clonación de voz zero-shot puede emplearse para suplantación; es responsabilidad del integrador implementar consentimiento y detección de voz sintética.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bharatgenai/sooktam2
- Repositorio F5-TTS (arquitectura base): https://github.com/SWivid/F5-TTS
- Paper F5-TTS: https://arxiv.org/abs/2410.06885
- Organización BharatGen AI: https://huggingface.co/bharatgenai
- XTTS-v2 (comparativa): https://huggingface.co/coqui/XTTS-v2
