# debdut/fluid-speech-pro-gguf-mixed_4_8_tight

## Resumen

`debdut/fluid-speech-pro-gguf-mixed_4_8_tight` es una conversión cuantizada en formato GGUF del modelo de reconocimiento automático del habla `FluidVoice-Labs/fluid-speech-pro`. El modelo original está orientado a transcripción de voz multilingüe y esta variante empaqueta los pesos en una mezcla de cuantizaciones `Q8_0` y `Q4_0` (697 tensores) para su uso con `transcribe-cpp`, una implementación ligera de inferencia en CPU/GPU.

El repositorio ocupa aproximadamente 0,5 GB y declara 627.052.166 parámetros en los metadatos del Hub. La arquitectura subyacente es Parakeet FastConformer-TDT, un encoder Conformer con decodificación Token-and-Duration Transducer, diseñada específicamente para ASR de alto rendimiento y baja latencia.

Su relevancia radica en que permite ejecutar un modelo ASR de 25 idiomas europeos en entornos con recursos limitados (portátiles, edge, servidores sin GPU dedicada) gracias a la cuantización mixta, manteniendo un WER declarado del 5,21 % en un subconjunto de 16 muestras en inglés, alemán y francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet FastConformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: `Q8_0` + `Q4_0` (697 tensores) |
| Idiomas soportados | 25 idiomas europeos: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Parakeet FastConformer-TDT. FastConformer es una variante del Conformer con submuestreo agresivo en la capa de entrada (hasta 8x) que reduce la longitud de la secuencia antes de entrar en los bloques de atención, lo que acelera notablemente la inferencia en audio largo sin degradar la precisión. La cabeza de decodificación es un Token-and-Duration Transducer (TDT), una evolución del RNN-T que predice simultáneamente el token y su duración, lo que permite saltar frames y reduce el coste computacional en pasos de decodificación.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO. Tampoco se documenta el proceso de cuantización mixta (`Q8_0` + `Q4_0`) más allá de la mención de los 697 tensores resultantes. El autor reporta una verificación de carga de 0,24 s y un RTFx de 17,6x, lo que indica un throughput de transcripción muy superior al tiempo real.

## Capacidades

- Transcripción automática del habla (ASR) en 25 idiomas europeos, incluyendo español, inglés, alemán, francés, italiano, portugués, neerlandés y la mayoría de lenguas eslavas y nórdicas.
- Reconocimiento de voz offline y de bajo consumo gracias al formato GGUF y a la cuantización mixta.
- Inferencia rápida con RTFx de 17,6x (verificado por el autor), adecuada para procesar audio en tiempo real o por lotes.
- Soporte de decodificación TDT con predicción de duración, que reduce el número de pasos por token.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en entornos sin GPU: al ocupar ~0,5 GB en disco y ejecutarse con `transcribe-cpp`, puede correr en portátiles y servidores modestos para generar actas automáticas en varios idiomas europeos.
- Subtitulado y transcripción de vídeo en pipelines de medios: el RTFx de 17,6x permite procesar horas de audio en minutos, integrándose en flujos de postproducción o archivado.
- Atención al cliente con voz: transcripción de llamadas grabadas para análisis de calidad, búsqueda semántica sobre conversaciones o generación de resúmenes posteriores con un LLM.
- Dictado y accesibilidad: integración en aplicaciones de escritorio o móviles que conviertan voz a texto en tiempo real para usuarios con discapacidad motora.
- Investigación lingüística y corpus: transcripción masiva de grabaciones en las 25 lenguas soportadas para construir datasets etiquetados o estudios dialectales.
- Sistemas de voz en edge: despliegue en dispositivos con CPU ARM o x86 sin acelerador, donde un modelo ASR de 627 M de parámetros cuantizado cabe en memoria RAM y mantiene latencia baja.
- Moderación de contenido en audio: transcripción rápida de clips subidos por usuarios para aplicar filtros de contenido antes de su publicación.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la verificación del autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Tiempo de carga | 0,24 s | `transcribe-cpp` |
| RTFx | 17,6x | Inferencia verificada por el autor |
| WER | 5,21 % | Subconjunto de 16 muestras, idiomas en/de/fr |
| CER | 1,79 % | Subconjunto de 16 muestras, idiomas en/de/fr |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable en un modelo exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita, pero con 627 M de parámetros en cuantización mixta Q8/Q4 el modelo debería ocupar del orden de 0,5–0,7 GB en memoria, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con ≥1 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100) es suficiente; el modelo no requiere aceleradores de gama alta.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: `transcribe-cpp` (formato nativo del repo), y en principio cualquier runtime compatible con GGUF para modelos ASR; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que estos están orientados a LLM y no a arquitecturas FastConformer-TDT.
- Latencia y throughput: RTFx de 17,6x y carga de 0,24 s según el autor; latencia por segmento no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| fluid-speech-pro (GGUF mixto) | 627 M | no disponible | 25 europeos | no disponible | GGUF |
| Whisper large-v3 (OpenAI) | ~1.550 M | 30 s por ventana | ~99 | MIT | safetensors, GGUF, CTranslate2 |
| Whisper small (OpenAI) | ~244 M | 30 s por ventana | ~99 | MIT | safetensors, GGUF, CTranslate2 |
| Parakeet-TDT-0.6B (NVIDIA) | ~600 M | no disponible | inglés principalmente | CC-BY-4.0 (según versión) | NeMo, safetensors |

La comparación con Whisper small es la más directa por tamaño: fluid-speech-pro cubre 25 idiomas europeos frente a los ~99 de Whisper, pero su arquitectura TDT y su cuantización mixta ofrecen un perfil de latencia distinto. Frente a Parakeet-TDT-0.6B de NVIDIA, el modelo comparte arquitectura base pero amplía la cobertura a 25 lenguas europeas. No se dispone de comparativas de WER con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo original `FluidVoice-Labs/fluid-speech-pro` antes de desplegarlo en producción.
- Cobertura limitada a 25 idiomas europeos; no soporta asiático, árabe ni lenguas africanas.
- La cuantización Q4_0 en parte de los tensores puede degradar ligeramente la precisión respecto al modelo original en fp16/bf16; el WER de 5,21 % se ha medido en un subconjunto muy pequeño (16 muestras), por lo que no es representativo.
- El modelo es exclusivamente ASR: no realiza traducción, diarización de hablantes ni puntuación avanzada salvo que el modelo original lo incluya (no documentado).
- Riesgo de alucinación en audio con ruido, música o silencios largos, típico de los modelos Transducer.
- No se documenta el proceso de cuantización ni scripts de reproducción, lo que dificulta auditar la calidad del GGUF.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación independiente.
- Fecha de creación declarada como 2026-12-18 en los metadatos del Hub, lo que sugiere que los metadatos pueden no ser fiables o proceder de un entorno local (`LocalHub`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/fluid-speech-pro-gguf-mixed_4_8_tight
- Modelo original referenciado: `FluidVoice-Labs/fluid-speech-pro` (no se proporciona URL directa en la información disponible)
- Runtime mencionado: `transcribe-cpp` (no se proporciona URL en la información disponible)
