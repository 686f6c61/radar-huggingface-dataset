# BuilderHelm/Cadence-Masubi-Multilingual-GGUF

## Resumen

Cadence Masubi Multilingual es un modelo de reconocimiento automático del habla (ASR) desarrollado por BuilderHelm, un estudio centrado en dictado offline para macOS. Se trata de un ajuste fino (fine-tune) del modelo NVIDIA Parakeet TDT 0.6B v3, del que hereda la arquitectura y el tokenizador originales, manteniendo las 25 lenguas europeas de partida. El checkpoint publicado corresponde al paso 500 de un entrenamiento de continuación realizado sobre una NVIDIA L4, orientado a mejorar la precisión del dictado multilingüe en dispositivos Apple Silicon.

La relevancia del modelo radica en su enfoque "on-device": se distribuye en dos formatos, Core ML (FP16) para el runtime propietario BuilderHelmAudio y GGUF (Q8_0) para parakeet.cpp con aceleración Metal. Ambos builds comparten el mismo checkpoint ajustado y se evalúan sobre el mismo conjunto de 2.500 clips de FLEURS, con 100 clips por idioma. El GGUF ocupa 941 MB y el Core ML 1,27 GB, lo que permite ejecución local en un Mac sin depender de servicios en la nube.

El modelo se posiciona como una alternativa práctica para dictado multilingüe offline, con un WER global de FLEURS del 14,19% en Q8_0 y del 14,24% en FP16. Su punto fuerte son las lenguas germánicas y románicas principales (inglés 6,78%, francés 6,27%, alemán 6,08%), mientras que el rendimiento cae notablemente en griego y otras lenguas de menor recursos. La licencia CC BY 4.0 facilita su integración en productos comerciales con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) con encoder conformer y decodificador TDT |
| Parametros totales | 627.090.582 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 40 segundos por lote de entrenamiento; ventanas de 15 y 30 segundos en el encoder Core ML |
| Tipos de cuantizacion | Q8_0 (GGUF); FP16 (Core ML) |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (Q8_0) y Core ML (FP16, paquetes .mlpackage) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Parakeet TDT 0.6B v3, un transducer de tipo Token-and-Duration (TDT) que combina un encoder de tipo conformer con un predictor y una red conjunta que emite simultáneamente tokens y duraciones. Esta arquitectura permite decodificación no autorregresiva por saltos de duración, lo que reduce la latencia frente a transducers clásicos. El ajuste fino conserva el tokenizador y el vocabulario originales de Parakeet, de modo que el modelo sigue detectando el idioma a partir del audio sin necesidad de indicación explícita.

El entrenamiento consistió en 500 actualizaciones de continuación sobre una NVIDIA L4, con un presupuesto de lote de 40 segundos de audio, 50 pasos de calentamiento y comprobaciones de desarrollo cada 100 actualizaciones. Solo se entrenaron las cuatro capas superiores del encoder y las redes predictor y conjunta. Posteriormente se realizaron dos experimentos adicionales de 500 actualizaciones (mezcla original y mezcla con prioridad de idiomas), pero ambos seleccionaron su checkpoint de partida según el WER de desarrollo con idiomas equiponderados, por lo que la release final emplea el modelo original del paso 500. No se documenta en la información disponible el uso de RLHF ni de DPO, ni el volumen total de tokens de audio empleados.

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 lenguas europeas, con detección automática del idioma a partir del audio.
- Transcripción de audio de hasta 30 segundos por ventana en el encoder Core ML (funciones de 15 y 30 segundos), y lotes de 40 segundos en entrenamiento.
- Salida de transcripciones con normalización Unicode, plegado de mayúsculas y tratamiento de puntuación homogéneo entre builds.
- Ejecución totalmente offline en Apple Silicon mediante Core ML (BuilderHelmAudio) o GGUF (parakeet.cpp con Metal).
- Decodificación TDT con emisión conjunta de tokens y duraciones, sin bucle autorregresivo token a token.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente ASR.
- No soporta visión, audio de entrada más allá de la transcripción ni generación de texto libre.

## Casos de uso

- Dictado offline en macOS: integración mediante BuilderHelmAudio con el paquete Core ML, compilando los cinco .mlpackage una vez por dispositivo y reutilizando la caché para transcripciones de baja latencia sin conexión.
- Subtitulado local de reuniones y notas de voz: el modelo procesa ventanas de 15 y 30 segundos, adecuadas para segmentos de habla continua en inglés, francés o alemán con WER inferior al 7%.
- Transcripción multilingüe en aplicaciones de escritorio: al detectar el idioma automáticamente, permite alternar entre lenguas en una misma sesión sin configuración manual, útil en entornos laborales bilingües.
- Procesamiento por lotes en servidores con parakeet.cpp: el GGUF Q8_0 de 941 MB puede ejecutarse con Metal en Macs y, potencialmente, en otras plataformas compatibles con parakeet.cpp para pipelines de transcripción masiva.
- Investigación en ASR multilingüe: el repositorio incluye benchmark.csv con puntuaciones por idioma e intervalos pareados, lo que facilita la comparación reproducible frente a otros sistemas.
- Prototipado de asistentes de voz locales: al no requerir nube ni GPU dedicada, sirve para validar flujos de captura, transcripción y post-procesado en un Mac antes de escalar a producción.

## Benchmarks y rendimiento

Evaluación sobre 2.500 clips retenidos de FLEURS (100 por idioma), ejecutada en un Apple M5 Mac. El WER global pondera cada idioma por igual.

| Idioma | Core ML FP16 WER | GGUF Q8_0 WER |
|---|---:|---:|
| Búlgaro | 13,15% | 13,39% |
| Croata | 14,15% | 13,73% |
| Checo | 12,25% | 12,30% |
| Danés | 19,92% | 19,68% |
| Neerlandés | 9,15% | 9,10% |
| Inglés | 6,83% | 6,78% |
| Estonio | 16,14% | 16,14% |
| Finés | 14,51% | 14,57% |
| Francés | 6,23% | 6,27% |
| Alemán | 6,26% | 6,08% |
| Griego | 37,49% | no disponible (dato truncado en la model card) |
| Global | 14,24% | 14,19% |

No se han publicado en la información disponible resultados de benchmarks estándar de ASR como LibriSpeech, Common Voice o MLS, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM/almacenamiento: 941 MB para el GGUF Q8_0 y 1,27 GB para el Core ML FP16; no requiere GPU dedicada en el caso de Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) para ambos builds; el entrenamiento se realizó en una NVIDIA L4, pero no se documenta inferencia CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no se confirma soporte para GPUs NVIDIA o AMD de consumo a través de parakeet.cpp.
- Opciones de despliegue: BuilderHelmAudio (Core ML) en macOS; parakeet.cpp con Metal para el GGUF; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo ASR.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que ambos builds se evaluaron en un Apple M5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cadence Masubi Multilingual (este) | 627 M | ventanas de 15/30 s | 25 | CC BY 4.0 | GGUF, Core ML |
| NVIDIA Parakeet TDT 0.6B v3 (base) | 600 M aprox. | no disponible | 25 | no disponible en la información | NeMo |
| Whisper large-v3 | 1.550 M | 30 s | ~99 | MIT | safetensors, GGUF, etc. |
| Whisper small | 244 M | 30 s | ~99 | MIT | safetensors, GGUF, etc. |

La comparación con Whisper es orientativa: no se dispone de resultados de benchmarks comunes en la información proporcionada, por lo que no es posible afirmar superioridad en WER frente a Whisper. La ventaja diferencial de Cadence Masubi es su empaquetado nativo para Apple Silicon y su licencia permisiva, frente a la mayor cobertura de idiomas de Whisper.

## Limitaciones y advertencias

- El WER en griego es muy elevado (37,49% en FP16), lo que desaconseja su uso en producción para esa lengua sin una evaluación adicional.
- El danés (19,92%) y el estonio (16,14%) también presentan errores altos en comparación con inglés, francés y alemán.
- El modelo está diseñado y evaluado exclusivamente para Apple Silicon; no hay evidencia de funcionamiento en otras plataformas.
- La model card no documenta sesgos demográficos, acústicos ni de dominio; se desconoce su comportamiento en audio con ruido, acentos no nativos o habla espontánea.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto plausible en segmentos de silencio o ruido; no se han publicado métricas de inserción o borrado.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar correctamente al autor y conservar el aviso de licencia.
- El checkpoint corresponde al paso 500 de un ajuste fino; los dos experimentos posteriores no se publicaron, por lo que no se ha validado si una mezcla con prioridad de idiomas mejoraría el rendimiento global.
- El dato de WER en griego para GGUF Q8_0 aparece truncado en la model card, por lo que no se puede confirmar.

## Enlaces

- [BuilderHelm/Cadence-Masubi-Multilingual-GGUF en Hugging Face](https://huggingface.co/BuilderHelm/Cadence-Masubi-Multilingual-GGUF)
- [BuilderHelm/Cadence-Masubi-Multilingual-CoreML](https://huggingface.co/BuilderHelm/Cadence-Masubi-Multilingual-CoreML)
- [BuilderHelm/Cadence-Sae-EN (modelo enfocado en inglés)](https://huggingface.co/BuilderHelm/Cadence-Sae-EN)
- [NVIDIA Parakeet TDT 0.6B v3 (modelo base)](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- [BuilderHelmAudio en GitHub](https://github.com/BuilderHelm/BuilderHelmAudio)
- [parakeet.cpp en GitHub](https://github.com/mudler/parakeet.cpp)
- [ZenVoice (homepage)](https://getzenvoice.com)
- [ZenVoice para Mac (descarga)](https://getzenvoice.com/download)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
