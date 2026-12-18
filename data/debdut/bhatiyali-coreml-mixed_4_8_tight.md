# debdut/bhatiyali-coreml-mixed_4_8_tight

## Resumen

Bhatiyali 120M (CoreML ANE Mixed 4/8 Tight) es una conversión a formato CoreML del modelo de reconocimiento automático de voz (ASR) `kazalbrur/bangla-asr-conformer-120m-dialects`, un Conformer-CTC de 120 millones de parámetros entrenado para bengalí (`bn`) y sus dialectos regionales. El modelo lo publica el usuario de Hugging Face `debdut` y está empaquetado específicamente para ejecutarse en la Apple Neural Engine (ANE) mediante `encoder.mlmodelc`, con una cuantización mixta 4/8 bits.

La relevancia de esta ficha radica en que ofrece una alternativa de inferencia local en hardware Apple (Mac con chip M-series, iPhone, iPad) para transcripción de voz en bengalí, un idioma con relativamente pocos modelos ASR abiertos de calidad. El artefacto ocupa 72,9 MB en disco, carga en 3,24 s y reporta un WER global del 14,47 % y un CER del 2,85 % sobre el conjunto de evaluación del autor, con un RTFx de 36,7.

No obstante, la información pública disponible es muy limitada: no se declara licencia, no se detallan los datos de entrenamiento ni la composición del dataset, y no hay resultados de benchmarks independientes. Esta ficha recoge únicamente lo que el autor documenta en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC (encoder Conformer + cabeza CTC) |
| Parametros totales | 120M (según nombre del modelo upstream) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | Mixta 4/8 bits (denominada "mixed_4_8_tight") para ANE |
| Idiomas soportados | Bengalí (`bn`) y dialectos regionales |
| Licencia | no disponible |
| Formato de pesos | CoreML (`encoder.mlmodelc`, CompiledMLModel) |
| Tamano en disco | 72,9 MB |
| Upstream | `kazalbrur/bangla-asr-conformer-120m-dialects` |
| Plataforma objetivo | Apple Neural Engine (ANE) |

## Arquitectura y entrenamiento

El modelo upstream es un Conformer-CTC de 120 millones de parámetros. La arquitectura Conformer combina bloques de auto-atención (transformer) con convoluciones profundas, lo que la hace adecuada para modelar dependencias locales y globales en secuencias de audio. La cabeza de salida es CTC (Connectionist Temporal Classification), que permite alinear transcripciones sin necesidad de segmentación previa a nivel de frame.

La versión publicada aquí es una conversión a CoreML optimizada para la Apple Neural Engine, con cuantización mixta de 4 y 8 bits ("tight"), lo que reduce el tamaño a 72,9 MB y permite ejecución en dispositivos Apple. No se dispone de información sobre el número de tokens/horas de audio de entrenamiento, la composición del dataset, el uso de técnicas de aumento de datos o si hubo ajuste fino con dialectos específicos. Tampoco se documenta si el entrenamiento incluyó técnicas como especulación o decodificación beam search.

## Capacidades

- Reconocimiento automático de voz (ASR) en bengalí (`bn`) y dialectos regionales.
- Salida a nivel de carácter o subpalabra mediante cabeza CTC (CER reportado del 2,85 %).
- Transcripción de audio sin necesidad de segmentación manual previa (gracias a CTC).
- Ejecución en Apple Neural Engine mediante `coremltools` (`CompiledMLModel` con `ComputeUnit.ALL`).
- Inferencia local en dispositivos Apple (Mac, iPhone, iPad) sin conexión a red.
- No se documentan capacidades de traducción, diarización, puntuación automática, tool calling ni agentes.

## Casos de uso

- **Transcripción local de audio en bengalí en macOS/iOS**: integrar `encoder.mlmodelc` en una app nativa mediante `coremltools` para transcribir notas de voz, reuniones o grabaciones sin enviar audio a la nube, aprovechando la ANE para bajo consumo y latencia.
- **Subtitulado offline de contenido en bengalí**: procesar vídeos o pódcasts en bengalí en un Mac con chip M-series, generando transcripciones con un CER del 2,85 % que son suficientemente precisas para revisión humana posterior.
- **Aplicaciones de accesibilidad para hablantes de bengalí**: dictado por voz en dispositivos Apple para usuarios con dificultades motoras, con inferencia completamente local y sin dependencia de servicios externos.
- **Procesamiento por lotes de archivos de audio en un Mac**: usar el RTFx de 36,7 para transcribir grandes volúmenes de grabaciones (por ejemplo, entrevistas o archivos históricos) en tiempo razonable sobre hardware consumer.
- **Prototipado de pipelines ASR multilingües**: emplear este modelo como componente bengalí dentro de un sistema mayor que enrute audio por idioma, aprovechando el tamaño reducido (72,9 MB) para incluirlo en apps empaquetadas.
- **Investigación en dialectos bengalíes**: usar el modelo como línea base para experimentos de adaptación a dialectos regionales, dado que el upstream está etiquetado como "dialects".
- **Aplicaciones de campo sin conectividad**: despliegue en iPhone/iPad para trabajadores de campo que necesiten transcribir entrevistas en bengalí en zonas sin cobertura.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Tamano en disco | 72,9 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 3,24 s |
| RTFx | 36,7 |
| WER global (%) | 14,47 % |
| CER global (%) | 2,85 % |
| WER/CER por idioma (`bn`) | 14,47 % WER / 2,85 % CER |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- **VRAM/RAM**: no disponible de forma explícita; el modelo ocupa 72,9 MB en disco y está pensado para ejecutarse en la Apple Neural Engine, por lo que la memoria necesaria es mínima (del orden de cientos de MB incluyendo buffers de inferencia).
- **GPU recomendadas**: Apple Neural Engine (chips M1/M2/M3/M4 y A-series recientes). No está diseñado para GPUs NVIDIA/AMD en su formato actual.
- **Consumer GPU**: sí, en el sentido de que cabe sobradamente en cualquier dispositivo Apple moderno; no aplica a GPUs de escritorio convencionales.
- **Opciones de despliegue**: `coremltools` (`CompiledMLModel` con `ComputeUnit.ALL`), integración nativa en apps macOS/iOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR CoreML).
- **Latencia y throughput**: RTFx de 36,7 reportado por el autor (implica procesar aproximadamente 36,7 segundos de audio por segundo de cómputo en el hardware de prueba, no especificado). Tiempo de carga: 3,24 s.

## Comparativa con modelos similares

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa rigurosa con alternativas. Como referencia cualitativa:

| Modelo | Parametros | Contexto/ventana | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bhatiyali 120M CoreML (este) | 120M | no disponible | no disponible | CoreML ANE | Bengalí, cuantización mixta 4/8 bits |
| `kazalbrur/bangla-asr-conformer-120m-dialects` (upstream) | 120M | no disponible | no disponible | no disponible | Modelo original en PyTorch/HF |
| Otras alternativas ASR bengalí | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información disponible |

## Limitaciones y advertencias

- **Licencia no declarada**: no se especifica licencia, lo que impide determinar si el uso comercial está permitido. Es un riesgo crítico para producción.
- **Idioma limitado**: solo bengalí (`bn`) y dialectos regionales; no soporta castellano ni otros idiomas.
- **WER del 14,47 %**: aceptable para transcripción asistida pero insuficiente para aplicaciones que requieran exactitud literal sin revisión humana.
- **Formato propietario**: CoreML está atado al ecosistema Apple; no se puede desplegar en Linux, Windows o servidores con GPU NVIDIA sin reconversión.
- **Cuantización mixta 4/8 bits**: puede degradar ligeramente la precisión respecto al modelo upstream en float; no se reporta comparación directa con el original.
- **Información de entrenamiento ausente**: no se conocen la composición del dataset, el número de horas de audio ni posibles sesgos dialectales o de género.
- **Riesgo de alucinación en ASR**: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no vistos.
- **Sin benchmarks independientes**: las métricas proceden únicamente del autor y no han sido verificadas por terceros.
- **Actualización reciente y sin tracción**: el repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/bhatiyali-coreml-mixed_4_8_tight
- Modelo upstream: https://huggingface.co/kazalbrur/bangla-asr-conformer-120m-dialects
- Documentación de `coremltools` (referencia para `CompiledMLModel`): no disponible en la información proporcionada
