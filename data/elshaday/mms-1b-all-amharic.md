# Elshaday/mms-1b-all-amharic

## Resumen

ElShaday/mms-1b-all-amharic es un ajuste fino (fine-tuning) del modelo facebook/mms-1b-all de Meta, especializado en reconocimiento automático del habla (ASR) para amárico y otras lenguas etíopes de bajos recursos. Lo publica el usuario Elshaday en Hugging Face y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated): es necesario aceptar las condiciones del repositorio antes de descargarlo.

El modelo parte de la arquitectura wav2vec2 con adaptadores específicos de idioma que caracteriza a la familia MMS (Massively Multilingual Speech). Resuelve el problema de la transcripción de voz en lenguas con pocos datos etiquetados, un caso habitual en el Cuerno de África, donde los corpus de audio transcrito son escasos. Su relevancia radica en que permite desplegar ASR para amárico y lenguas relacionadas sin entrenar desde cero sobre wav2vec2, reutilizando el preentrenamiento multilingüe de Meta.

El repositorio ocupa 3,9 GB y contiene pesos en formato safetensors compatibles con la librería transformers. Es un modelo de nicho, con 64 descargas y 1 like en el momento de la consulta, y no publica resultados de benchmarks ni detalles del proceso de ajuste.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (familia MMS, con adaptadores de idioma) |
| Parametros totales | no disponible (el recuento del Hub no está verificado; no se infiere tamaño de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; la ventana de entrada depende de la configuración de wav2vec2 del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | am (amárico), ti (tigriña), om (oromo), sid (sidamo), so (somalí), aa (afar), wal (wolayta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en facebook/mms-1b-all, un modelo de la familia MMS de Meta que aplica la arquitectura wav2vec2 con adaptadores de idioma sobre un backbone multilingüe. En MMS, el backbone se preentrena con audio de más de mil lenguas y cada idioma dispone de un adaptador que se activa durante la inferencia, lo que permite reutilizar el mismo tronco para muchas lenguas con un coste de almacenamiento reducido.

En este caso, Elshaday ha realizado un ajuste fino del modelo base para amárico, con etiquetas que declaran soporte para otras seis lenguas etíopes y del Cuerno de África (ti, om, sid, so, aa, wal). No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, la duración del ajuste, el uso de técnicas como RLHF o DPO (no habituales en ASR) ni hiperparámetros concretos. Tampoco se documenta si se han ajustado adaptadores nuevos o reutilizado los del modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en amárico como lengua principal.
- Soporte declarado para tigriña, oromo, sidamo, somalí, afar y wolayta.
- Salida de transcripción de audio a texto mediante la pipeline `automatic-speech-recognition` de transformers.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática, detección de idioma, tool calling ni razonamiento multi-paso: es un modelo puramente de ASR.

## Casos de uso

- Transcripción de grabaciones de radio y televisión en amárico: el modelo convierte audio en texto para archivos periodísticos o monitorización de medios, aprovechando el preentrenamiento multilingüe de MMS para lenguas con pocos datos.
- Subtitulado de vídeo en amárico: integrar el modelo en una pipeline que extraiga la pista de audio y genere subtítulos para plataformas educativas o divulgativas.
- Atención ciudadana por voz: transcripción de llamadas o mensajes de voz en servicios públicos en amárico antes de enviarlos a un sistema de clasificación o a un agente de texto.
- Documentación clínica dictada: conversión de notas de voz de personal sanitario a texto editable, siempre con revisión humana dada la naturaleza de nicho del modelo.
- Investigación lingüística y creación de corpus: generación de transcripciones preliminares para anotación humana en amárico y lenguas etíopes relacionadas, acelerando la construcción de datasets.
- Accesibilidad: transcripción en tiempo casi real de clases o reuniones para personas con discapacidad auditiva en comunidades amparlantes.
- Procesamiento de archivos históricos sonoros: digitalización de grabaciones etnográficas o de archivo en lenguas del Cuerno de África para su indexación y búsqueda textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que el recuento de parámetros del Hub no está verificado y no se infiere del tamaño del repo. El modelo base MMS-1B tiene del orden de mil millones de parámetros, por lo que se espera un consumo en inferencia de varios GB en fp32 y de aproximadamente 2-4 GB en fp16/bf16; estas cifras son orientativas a partir del modelo base y no están confirmadas para este ajuste.
- GPU recomendadas: para el modelo base de escala 1B, GPU con 8-16 GB de VRAM (RTX 3090, RTX 4090, A10, L4) permiten inferencia en fp16; A100/H100 solo son necesarias para procesamiento por lotes a gran escala.
- GPU de consumo: previsiblemente cabe en GPUs de consumo con 8 GB o más en fp16, aunque no hay mediciones publicadas para este ajuste concreto.
- Opciones de despliegue: transformers (biblioteca declarada), Hugging Face Inference Endpoints (tag `endpoints_compatible`); no se documenta soporte verificado con vLLM, llama.cpp, Ollama ni TGI, que además no son las rutas habituales para wav2vec2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elshaday/mms-1b-all-amharic | no disponible (base MMS-1B) | ASR de audio | am, ti, om, sid, so, aa, wal | Apache 2.0 | Hugging Face (gated) |
| facebook/mms-1b-all | ~1B (modelo base) | ASR multilingüe (más de 1000 lenguas) | Más de 1000 lenguas, incluido amárico | CC-BY-NC 4.0 (según la model card de MMS) | Hugging Face |
| facebook/wav2vec2-large-xlsr-53 | ~317M | ASR multilingüe (53 lenguas) | 53 lenguas | Apache 2.0 | Hugging Face |
| whisper-large-v3 | ~1.55B | ASR y traducción | ~99 lenguas, amárico incluido | MIT (código y pesos) | Hugging Face / OpenAI |

Nota: los datos de los modelos comparables provienen de sus fichas públicas conocidas; para este ajuste concreto solo se dispone de la información del Hub indicada arriba.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Sin benchmarks publicados: no hay métricas de WER (word error rate) por idioma que permitan evaluar su calidad real frente al modelo base.
- Documentación insuficiente del ajuste: no se especifican datos de entrenamiento, duración, hiperparámetros ni evaluación, lo que dificulta reproducir o auditar el resultado.
- Idiomas declarados sin evidencia: aunque la ficha lista siete lenguas, no hay datos que confirmen el rendimiento en ti, om, sid, so, aa o wal; es probable que el ajuste se haya centrado en amárico.
- Riesgo de alucinación y errores de transcripción: como todo modelo ASR, puede inventar palabras en audio ruidoso, con acentos no vistos o con cambios de idioma; se recomienda revisión humana en usos sensibles.
- Sesgos: probablemente hereda los sesgos del corpus de MMS, con posible peor rendimiento en voces femeninas, dialectos regionales o audio de baja calidad.
- Licencia del modelo base: es importante verificar la licencia efectiva del modelo base (facebook/mms-1b-all) antes de uso comercial, ya que el ajuste declara Apache 2.0 pero hereda restricciones del modelo original si estas aplican.
- Repositorio de baja tracción (64 descargas, 1 like): no hay comunidad que haya validado el modelo en producción.

## Enlaces

- [Elshaday/mms-1b-all-amharic en Hugging Face](https://huggingface.co/Elshaday/mms-1b-all-amharic)
- [facebook/mms-1b-all (modelo base)](https://huggingface.co/facebook/mms-1b-all)
