# laion/Humaneness-Voice-1.8-Streaming-GRPO-v3g-FullFT

## Resumen
Humaneness Voice 1.8 Streaming GRPO v3g FullFT es un modelo de texto a voz (TTS) en streaming, con clonación de voz, desarrollado por LAION. Parte de la arquitectura MOSS-TTS indicada en los metadatos (`moss_tts_local`, etiqueta `moss-tts`) y se publica como un ajuste fino completo (full fine-tuning) de 4.130 millones de parámetros en formato safetensors, con 8,3 GB de pesos.

El modelo ha sido entrenado mediante 680 pasos de GRPO en línea (348.160 rollouts multi-chunk con `G=16` sobre 32 GPU H100, durante 96,6 minutos, sin valores NaN, en FP32 FSDP2) partiendo de `GRPO v3f`, sobre 1.600 trayectorias en 5 idiomas (320 por idioma). Su objetivo es resolver tres problemas concretos del TTS expresivo en streaming: la deriva de timbre entre fragmentos generados, la baja naturalidad auténtica frente a la expresión vocal y el control frágil de las vocalizaciones paralingüísticas.

Su relevancia radica en que combina un triple anclaje de altavoz (referencia original, chunk 0 e inmediatamente anterior), una penalización por pendiente negativa y un bloque de genuinidad 2×, logrando 3,18% de WER medio en el conjunto SWITCH-10 y 1,44% en clonación de voz con referencia nativa sin acento, con 100% de identificación correcta de idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS-TTS local (modelo TTS autoregresivo en streaming, datos de arquitectura interna no disponibles) |
| Parametros totales | 4.129.990.144 (4,13B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin cuantizaciones GGUF declaradas) |
| Idiomas soportados | en, de, fr, es, nl |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (con código personalizado `moss_tts_local`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento
El modelo es un TTS en streaming basado en la arquitectura MOSS-TTS (`moss_tts_local` con código personalizado en el repositorio). Se ha entrenado con ajuste fino completo en doble precisión real (FP32 FSDP2) sobre 32 GPU H100, sin valores NaN durante el proceso. El ajuste consta de 680 pasos de GRPO en línea que generaron 348.160 rollouts multi-chunk con `G=16` y propagación de estado entre fragmentos, partiendo de los pesos de `GRPO v3f`.

La innovación técnica central es un mecanismo de triple anclaje de altavoz de inicio a fin, con un peso del 30–34% en la recompensa. Cada fragmento generado se ancla simultáneamente a la referencia de audio original (`cos_ref`), al chunk 0 del flujo generado (`cos_c0`) y al fragmento inmediatamente anterior (`cos_prev`), con un suelo de similitud de 0,64 y una penalización por pendiente negativa cuando un fragmento se aleja más de la referencia que su predecesor. Además, se incluye un bloque de genuinidad 2× (13–15%), un mezclado dependiente de contexto (32% / 26% / 18%) y un componente de emoción más suave (11–20%). El entrenamiento cubre 1.600 trayectorias combinadas en 5 idiomas.

## Capacidades
- Generación de voz en streaming con estado propagado entre fragmentos (multi-chunk carry-forward).
- Clonación de voz (voice cloning) a partir de audio de referencia, con acento suprimible cuando la referencia no tiene acento.
- Estabilidad de hablante de inicio a fin: continuidad entre fragmentos y anclaje al primer fragmento generado.
- Expresividad emocional: cambios abruptos de estado (sorpresa, miedo, alivio), sarcasmo e ironía con carga emocional.
- Vocalizaciones paralingüísticas bajo consigna (gasp, suspiros y otros vocal bursts), con 97,8% de activación y 0,0% de falsos positivos en SWITCH-10.
- Multilingüe en 5 idiomas: inglés, alemán, francés, español y neerlandés, con identificación de idioma nativa del 100% en el conjunto de clonación de voz.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es una capacidad de un modelo TTS).
- Salida de audio en español de España: no verificable con los datos disponibles; el idioma `es` está soportado.

## Casos de uso
- Audiolibros y narración expresiva: el modelo mantiene el timbre del narrador entre fragmentos gracias al triple anclaje (continuidad `Spk Prev` 0,795 en SWITCH-10 y 0,848 con referencia nativa), lo que evita la deriva tonal en capítulos largos generados por fragmentos.
- Doblaje y localización a 5 idiomas: la combinación de clonación de voz y 100% de identificación de idioma permite reutilizar la voz de un actor en alemán, francés, español y neerlandés manteniendo las vocalizaciones emocionales del original.
- Asistentes de voz conversacionales: el streaming con propagación de estado y WER medio de 3,18% (inglés 0,59%) reduce la latencia y los errores de pronunciación en respuestas generadas en tiempo real.
- Contenido de videojuegos y personajes: la capacidad de sarcasmo, ironía y sorpresa con control de genuinidad (EARS 4,481) permite generar réplicas de personaje con carga emocional sin grabación de actor.
- Accesibilidad y lectura de texto en voz alta: 4,13B parámetros y licencia CC-BY-4.0 permiten un despliegue local o privado para lectores de pantalla con voces clonables del usuario.
- Podcasts y resúmenes de audio automatizados: la generación en streaming de varias voces a partir de referencias distintas permite producir episodios con turnos de habla y mantener la identidad de cada locutor.
- Publicidad y avisos con énfasis emocional: los vocal bursts bajo consigna (suspiro, jadeo) al 97,8% de activación con 0% de falsos positivos permiten marcar momentos concretos del guion.

## Benchmarks y rendimiento

Resultados declarados por el autor en SWITCH-10 (60 fragmentos no vistos) y en 48 fragmentos de clonación de voz con referencia nativa sin acento:

| Modelo / condicion | WER medio ↓ | Emo Z ↑ | Switch sw_dZ ↑ | VB consigna (FP) | Spk Ref / Prev ↑ | C0 / End ↑ | EARS Gen ↑ | AudioBox PQ ↑ | Blend Loc / Ctx ↑ | P808 / OVRL ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GRPO v2 (baseline) | 11,72% | +0,793 | -0,034 | 97,8% (100,0%) | 0,674 / 0,733 | 0,707 / 0,759 | 4,221 | 7,404 | 7,57 / 7,08 | 3,65 / 3,24 |
| GRPO v3d | 9,31% | +1,222 | +0,196 | 95,6% (6,7%) | 0,703 / 0,738 | 0,713 / 0,772 | 4,421 | 7,499 | 7,86 / 7,26 | 3,69 / 3,31 |
| GRPO v3e | 4,50% | +1,432 | +0,401 | 93,3% (0,0%) | 0,674 / 0,753 | 0,677 / 0,694 | 4,422 | 7,514 | 7,87 / 7,24 | 3,72 / 3,33 |
| GRPO v3f | 5,31% | +1,452 | +0,445 | 95,6% (0,0%) | 0,728 / 0,803 | 0,765 / 0,794 | 4,438 | 7,600 | 7,89 / 7,30 | 3,79 / 3,39 |
| GRPO v3g (este modelo) | 3,18% | +1,402 | +0,369 | 97,8% (0,0%) | 0,727 / 0,795 | 0,759 / 0,782 | 4,481 | 7,545 | 7,98 / 7,42 | 3,78 / 3,38 |
| GRPO v3e + VC Native Ref | 1,67% | +1,332 | +0,367 | 91,7% (0,0%) | 0,522 / 0,815 | 0,754 / 0,739 | 4,413 | 7,805 | 8,02 / 7,54 | 3,77 / 3,40 |
| GRPO v3f + VC Native Ref | 6,26% | +1,410 | +0,501 | 91,7% (8,3%) | 0,500 / 0,775 | 0,722 / 0,741 | 4,478 | 7,795 | 8,09 / 7,70 | 3,74 / 3,38 |
| GRPO v3g + VC Native Ref | 1,44% | +1,271 | +0,259 | 97,2% (8,3%) | 0,547 / 0,848 | 0,811 / 0,809 | 4,505 | 7,780 | 8,16 / 7,68 | 3,78 / 3,42 |

Desglose de WER por idioma declarado por el autor:

| Idioma | SWITCH-10 | VC Native Ref |
|---|---:|---:|
| Inglés | 0,59% | no disponible |
| Español | 1,45% | 1,45% |
| Francés | 2,67% | 1,39% |
| Alemán | 4,43% | 0,64% |
| Neerlandés | no disponible | 2,27% |

Mejoras declaradas entre `v3f` y `v3g` con referencia nativa: `Spk Prev` de 0,7748 a 0,8483 (+0,0735), `Spk C0` de 0,7221 a 0,8114 (+0,0893) y `Spk End` de 0,7411 a 0,8093 (+0,0682). EARS Gen de 4,505 en `v3g` con referencia nativa.

## Requisitos de hardware
- VRAM estimada para inferencia: con 4,13B parámetros en BF16/FP16 se necesitan aproximadamente 8,3 GB solo para pesos, más activaciones y cachés de audio; en FP32 serían aproximadamente 16,5 GB de pesos. Los metadatos no publican cifras de VRAM medidas.
- GPU recomendadas: el entrenamiento se realizó en 32× H100. Para inferencia, una GPU de 24 GB (RTX 4090, A10G, L4) debería ser suficiente en FP16/BF16; una A100 o H100 de 40/80 GB ofrece margen para mayor longitud de fragmento y batching.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090 y RTX 4080 con pesos en BF16; en GPUs de 16 GB requeriría cuantización, que no se publica en el repositorio.
- Opciones de despliegue: el repositorio usa `moss_tts_local` con código personalizado, por lo que requiere `transformers` con `trust_remote_code=True`. No se publican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El entrenamiento sí documenta 96,6 minutos para 680 pasos de GRPO con 348.160 rollouts sobre 32 H100, pero no hay medidas de inferencia en tiempo real.
- Espacio en disco: 8,3 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | TTS en streaming | Clonacion de voz | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Humaneness Voice 1.8 Streaming GRPO v3g | 4,13B | no disponible | CC-BY-4.0 | Sí | Sí | en, de, fr, es, nl | Hugging Face (0 descargas, 0 likes) |
| Humaneness Voice 1.8 Streaming GRPO v3f | no disponible | no disponible | CC-BY-4.0 | Sí | Sí | en, de, fr, es, nl | Hugging Face (modelo base) |
| GRPO v3e | no disponible | no disponible | no disponible | Sí | Sí | en, de, fr, es, nl | no disponible |
| Otros modelos TTS (XTTS, Bark, Kokoro) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no puede elaborarse con los datos suministrados; las únicas cifras disponibles corresponden a las versiones anteriores de la misma familia.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos en la información disponible; el conjunto de evaluación (SWITCH-10 y 48 fragmentos de VC) es reducido (108 fragmentos en total), por lo que las métricas pueden no generalizar a dominios acústicos distintos.
- Riesgo de alucinación: al ser un modelo TTS, el riesgo se traduce en errores de pronunciación o inserciones no presentes en el texto. El WER medio de 3,18% en SWITCH-10 y de 4,43% en alemán indica que aún se producen errores.
- Limitaciones de contexto o idioma: no se declara longitud de contexto. El español de España no tiene métricas separadas; el único dato para español es un WER de 1,45% sin distinción de variante dialectal.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución obligatoria a LAION y a los contribuyentes. No hay cláusula de uso restringido más allá de la atribución, pero conviene revisar el código personalizado `moss_tts_local` y la licencia del modelo base MOSS-TTS, no disponible en esta ficha.
- Caveats para producción: el modelo requiere código personalizado (`trust_remote_code`), lo que implica ejecutar código no auditado del repositorio en un entorno de inferencia. No se publican cuantizaciones oficiales, medidas de VRAM ni latencia, y el repositorio tiene 0 descargas y 0 likes en la fecha de publicación (2026-12-25), lo que apunta a una versión de investigación recién publicada.
- La generación en streaming con propagación de estado hace que los errores en un fragmento se arrastren a los siguientes; el triple anclaje mitiga la deriva de timbre, no los errores de contenido.
- El entrenamiento se realizó con 1.600 trayectorias en 5 idiomas (320 por idioma), un volumen modesto que puede limitar la cobertura de acentos, registros y ruido de fondo.

## Enlaces
- Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3g-FullFT
- Modelo base (GRPO v3f): https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3f-FullFT
- Demo interactiva (Space): https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Muestras de audio en el repositorio: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3g-FullFT/resolve/main/samples/
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
