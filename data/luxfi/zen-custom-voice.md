# luxfi/zen-custom-voice

## Resumen
Zen Custom Voice es un modelo de síntesis de voz (text-to-speech) con capacidad de adaptación de voz personalizada en modo zero-shot, distribuido en el repositorio `luxfi/zen-custom-voice` (el slug `zenlm/zen-custom-voice` se conserva por compatibilidad de enlaces). Forma parte de la suite de especialistas independientes Zen LM, co-desarrollada por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. La arquitectura declarada en los metadatos es `qwen3_tts` y la librería de ejecución es `transformers`.

El modelo resuelve el problema de generar voz sintética a partir de texto incorporando una voz de referencia personalizada sin reentrenamiento, lo que permite clonar o adaptar timbres de forma zero-shot. Con 1.916.676.352 parámetros de pesos completos y un repositorio de 4,5 GB, se sitúa en la gama de los modelos TTS de tamaño medio-grande, con soporte declarado para inglés y chino y licencia Apache-2.0.

Su relevancia inmediata es doble: por un lado, la licencia Apache-2.0 facilita el uso comercial sin restricciones de atribución no estándar; por otro, el etiquetado como `12hz` sugiere una representación de audio de baja frecuencia de frame, dato que no viene acompañado de especificaciones técnicas detalladas en la información disponible. En el momento de redactar esta ficha el repositorio registra 0 descargas y 0 likes, y no constan benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_tts` (según tag de la model card); detalles internos no disponibles |
| Parametros totales | 1.916.676.352 (metadatos del Hub) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | inglés (`en`) y chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Librería | transformers |
| Tamaño del repositorio | 4,5 GB |
| Frecuencia de audio declarada | 12 Hz (según tag `12hz`; interpretación no detallada) |

## Arquitectura y entrenamiento
Los metadatos identifican la arquitectura como `qwen3_tts`, lo que la vincula a la familia de modelos Qwen 3 adaptada a síntesis de voz, si bien la model card no describe la topología interna concreta (número de capas, dimensión de atención, tipo de tokenizador de audio ni decoder). No se especifica si emplea un tokenizador de audio discreto con codec neuronal, un decoder de flujo o una arquitectura híbrida.

Tampoco hay información sobre el entrenamiento: no se indica el número de tokens ni de horas de audio utilizadas, la composición del dataset, ni si se aplicaron etapas de ajuste por preferencias humanas (RLHF/DPO) o de ajuste fino supervisado para la clonación de voz. La única señal técnica adicional es el tag `12hz`, que apunta a una tasa de frames de 12 Hz en la representación de audio, un valor habitual en codecs de voz de baja tasa, pero que la documentación no confirma ni desarrolla.

## Capacidades
- Síntesis de voz a partir de texto (text-to-speech) en inglés y chino.
- Clonación de voz zero-shot: adaptación a un timbre de referencia sin reentrenamiento.
- Soporte declarado para diseño y personalización de voz dentro de la colección Zen TTS.
- Ejecución mediante la librería `transformers` y pesos en `safetensors`.
- Compatibilidad con endpoints declarada mediante el tag `endpoints_compatible`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio de entrada.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso
- Audiolibros y narración personalizada: el modelo permite generar capítulos completos con una voz de referencia concreta, manteniendo el timbre entre fragmentos gracias a la adaptación zero-shot.
- Doblaje y localización a inglés y chino: al soportar ambos idiomas, puede emplearse para versionar contenido de audio en los dos mercados sin contratar locuciones nuevas para cada pieza.
- Asistentes de voz en producto: integración en interfaces conversacionales mediante `transformers` para generar respuestas habladas con una voz de marca consistente.
- Prototipado de personajes en videojuegos y animación: generación rápida de voces distintas a partir de muestras de referencia, útil en fases de preproducción donde no se dispone de presupuesto de doblaje final.
- Accesibilidad y lectura de contenido: conversión de artículos, documentación o correos a audio con la voz preferida del usuario, aprovechando la licencia Apache-2.0 para su distribución dentro de productos propios.
- Pruebas A/B de voces en marketing: generación de variantes de un mismo guion con distintos timbres de referencia para evaluar preferencia antes de producir la locución definitiva.
- Generación de avisos y locuciones dinámicas: piezas de audio cortas generadas bajo demanda en pipelines automatizados, con la ventaja de no depender de un servicio externo cerrado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de síntesis (MOS, WER, similitud de hablante) ni comparativas frente a otros modelos TTS.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Con 1.916.676.352 parámetros (aproximadamente 1,92 mil millones), la inferencia en fp16 requiere del orden de 3,8-4 GB solo para pesos, más memoria para el estado de atención y el decoder de audio; en int8 bajaría a unos 2 GB y en int4 a alrededor de 1 GB, aunque estas cifras son estimaciones y no constan en la documentación.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, cabría en GPUs de consumo con 8 GB o más de VRAM en fp16, pero el fabricante no publica requisitos.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más de VRAM en fp16 (estimación), sin confirmación oficial.
- Opciones de despliegue: `transformers` es la librería declarada; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen Custom Voice (este modelo) | 1.916.676.352 | no disponible | en, zh | Apache-2.0 | Hugging Face, `transformers` |
| Zen TTS 1.7B | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face (`zenlm/zen-tts-1.7b`) |
| Zen TTS 0.6B | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face (`zenlm/zen-tts-0.6b`) |
| Zen Voice Design | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face (`zenlm/zen-voice-design`) |

La comparativa se limita a los modelos hermanos de la propia colección Zen TTS, mencionados en la model card; no se dispone de datos de parámetros, contexto ni rendimiento de ellos en la información proporcionada, ni de alternativas externas verificadas.

## Limitaciones y advertencias
- Solo se declaran dos idiomas (inglés y chino); no hay soporte documentado de castellano ni de otras lenguas.
- No se publican datos de sesgos, calidad subjetiva (MOS) ni tasas de error, por lo que el rendimiento real en producción es desconocido.
- La clonación de voz zero-shot implica riesgos de suplantación de identidad y de uso no consentido de la voz de terceros; la licencia Apache-2.0 no exime de las obligaciones legales sobre derechos de imagen y voz en cada jurisdicción.
- El modelo no documenta mecanismos de marca de agua ni de detección de audio sintético.
- No se especifican límites de longitud de texto por generación ni longitud de contexto, lo que dificulta planificar la generación de piezas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y la documentación es escasa: no hay ejemplos de código más allá de la descarga, ni guía de uso de la clonación.
- El identificador del repositorio (`luxfi/zen-custom-voice`) difiere del slug original (`zenlm/zen-custom-voice`), lo que puede provocar confusión en enlaces y scripts de descarga.
- No se documenta compatibilidad con frameworks de servido de alto rendimiento (vLLM, TGI, llama.cpp), por lo que el despliegue escalado requeriría trabajo adicional.

## Enlaces
- Hugging Face: https://huggingface.co/luxfi/zen-custom-voice
- Sitio del proyecto Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Publicaciones: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen TTS: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 1.7B: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen TTS 0.6B: https://huggingface.co/zenlm/zen-tts-0.6b
- Zen Voice Design: https://huggingface.co/zenlm/zen-voice-design
