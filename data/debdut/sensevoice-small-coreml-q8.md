# debdut/sensevoice-small-coreml-q8

## Resumen

SenseVoiceSmall (CoreML ANE Q8) es una conversión del modelo de reconocimiento automático de voz SenseVoiceSmall, desarrollado originalmente por FunAudioLLM, a formato CoreML optimizado para la Apple Neural Engine (ANE) con cuantización de 8 bits. El repositorio, publicado por el usuario debdut, distribuye el modelo en dos chunks compilados (`sensevoice_chunk_0.mlmodelc` y `sensevoice_chunk_1.mlmodelc`) junto con los embeddings en `embed.safetensors`, con un tamaño total en disco de 236,9 MB.

El modelo resuelve la tarea de transcripción de voz (ASR) en cinco idiomas: chino, inglés, japonés, coreano y cantonés. Su relevancia radica en que permite ejecutar un modelo ASR de calidad razonable directamente sobre hardware Apple (ANE) sin necesidad de GPU dedicada ni servicios en la nube, lo que facilita despliegues locales en macOS/iOS con latencia baja.

La información disponible sobre esta conversión concreta es limitada: no se especifican parámetros totales, licencia ni pipeline en los metadatos de Hugging Face, aunque la model card sí aporta métricas de rendimiento (RTFx de 62,0, WER global del 38,86 % y CER global del 11,29 %) y detalles del formato de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAN-M CTC (SenseVoiceSmall), compilada para Apple Neural Engine |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int8 (Q8) |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja), coreano (ko), cantonés (yue) |
| Licencia | no disponible |
| Formato de pesos | CoreML ANE (`sensevoice_chunk_{0,1}.mlmodelc` Int8) + `embed.safetensors` |

## Arquitectura y entrenamiento

El modelo subyacente es SenseVoiceSmall, un sistema de reconocimiento automático de voz basado en SAN-M (Self-Attention with Memory) con cabeza CTC (Connectionist Temporal Classification), según indica la model card. Esta conversión concreta ha sido compilada para la Apple Neural Engine en dos chunks cuantizados a Int8, lo que reduce el tamaño en disco a 236,9 MB y permite la ejecución sobre el acelerador neuronal de los chips Apple.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card tampoco detalla innovaciones técnicas adicionales más allá de la compilación para ANE y la cuantización Q8. La carga del modelo reportada es de 37,33 segundos y el RTFx (Real-Time Factor) es de 62,0, lo que indica una velocidad de transcripción muy superior al tiempo real.

## Capacidades

- Reconocimiento automático de voz (ASR) en cinco idiomas: chino, inglés, japonés, coreano y cantonés.
- Transcripción con marcas de tiempo implícitas mediante la cabeza CTC.
- Ejecución local sobre Apple Neural Engine (ANE) en dispositivos Apple.
- Inferencia en tiempo real o más rápida (RTFx de 62,0).
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo de pensamiento.

## Casos de uso

- Transcripción de reuniones en macOS: el modelo puede procesar audio grabado o en streaming directamente sobre la ANE de un Mac, sin enviar datos a la nube, gracias a su RTFx de 62,0 y su tamaño de 236,9 MB.
- Subtitulado automático en aplicaciones iOS: al estar compilado en CoreML ANE, puede integrarse en apps nativas para generar subtítulos en inglés, chino, japonés, coreano o cantonés en tiempo real.
- Dictado por voz en entornos sin conexión: útil para aplicaciones de productividad que requieren privacidad y funcionamiento offline en dispositivos Apple.
- Análisis de llamadas de atención al cliente: transcripción por lotes de grabaciones en inglés o chino para extracción posterior de información, aprovechando la velocidad de procesamiento.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en directo en iOS/macOS con latencia baja gracias a la aceleración por ANE.
- Procesamiento de audio en el borde (edge computing): despliegue en dispositivos Apple sin GPU dedicada para tareas de transcripción en aplicaciones de campo o entornos con conectividad limitada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 236,9 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 37,33 s |
| RTFx | 62,0 |
| WER global | 38,86 % |
| CER global | 11,29 % |
| WER / CER en ingles | 6,41 % / 2,84 % |
| WER / CER en japones | 127,27 % / 12,89 % |
| WER / CER en coreano | 43,75 % / 11,78 % |
| WER / CER en cantonés | 100,00 % / 37,81 % |
| WER / CER en chino | 72,50 % / 9,55 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo se ejecuta sobre la Apple Neural Engine (ANE) de chips Apple.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) con Neural Engine; no se especifican GPUs NVIDIA o AMD.
- Cabe en hardware consumer Apple: sí, con un tamaño en disco de 236,9 MB y cuantización Int8.
- Opciones de despliegue: `coremltools.models.CompiledMLModel` con `compute_units=ct.ComputeUnit.ALL`; carga de `sensevoice_chunk_0.mlmodelc` y `sensevoice_chunk_1.mlmodelc`.
- Latencia y throughput: RTFx de 62,0 (aproximadamente 62 veces más rápido que tiempo real); tiempo de carga de 37,33 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall (CoreML ANE Q8) | no disponible | no disponible | WER global 38,86 %, CER 11,29 %, RTFx 62,0 | no disponible | Hugging Face (debdut) |
| Whisper (small) | ~244 M | 30 s de audio | no disponible en esta ficha | MIT (original) | OpenAI / Hugging Face |
| FunAudioLLM/SenseVoiceSmall (original) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (FunAudioLLM) |

No se dispone de datos comparativos detallados en la información proporcionada para establecer una comparativa cuantitativa rigurosa con alternativas.

## Limitaciones y advertencias

- El WER global es elevado (38,86 %), con resultados especialmente pobres en japonés (127,27 % WER), cantonés (100,00 % WER) y chino (72,50 % WER), lo que sugiere un rendimiento limitado en esos idiomas para esta conversión cuantizada.
- El CER en cantonés es del 37,81 %, notablemente superior al de los demás idiomas.
- La licencia no está especificada en los metadatos de Hugging Face, por lo que no se puede confirmar si permite uso comercial; es necesario consultar la licencia del modelo original FunAudioLLM/SenseVoiceSmall.
- El modelo está restringido a hardware Apple con Neural Engine; no es desplegable en GPUs NVIDIA, AMD ni CPUs convencionales sin conversión adicional.
- No se dispone de información sobre sesgos, riesgo de alucinación en transcripción ni limitaciones de contexto.
- El tiempo de carga de 37,33 segundos puede ser elevado para aplicaciones que requieran arranque rápido.
- La cuantización Int8 puede degradar la precisión respecto al modelo original en punto flotante; no se aportan métricas comparativas con la versión sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/sensevoice-small-coreml-q8
- Modelo original: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
