# fotiecodes/turaco-nano-tts-wes

## Resumen

Turaco-nano-tts-wes es un modelo de síntesis de voz (text-to-speech) de tipo ligero desarrollado por el usuario fotiecodes dentro de la iniciativa Turaco, orientada a lenguas africanas de bajos recursos. Convierte texto escrito en Camerún Pidgin English (código ISO `wes`) en audio hablado, partiendo del modelo base kyutai/pocket-tts. Su arquitectura es compacta: 109.502.146 parámetros en total, incluido el códec de voz, con un fichero de pesos de 438.033.312 bytes en FP32.

El modelo se presenta como un piloto de investigación de un solo hablante y con un objetivo de despliegue claro: inferencia en CPU y una ruta hacia dispositivos de borde, aplicaciones móviles y síntesis de voz en navegador. Frente a la anterior entrega Turaco CSM (1.632.100.161 parámetros en FP16), Nano reduce el número de parámetros unas 14,9 veces y el tamaño del fichero de pesos aproximadamente 7,5 veces, lo que facilita su ejecución local sin GPU dedicada.

Es relevante ahora porque demuestra que es viable adaptar un modelo TTS preentrenado a una lengua de bajos recursos con un corpus pequeño (998 clips, unos 59 minutos, un único hablante anónimo) y un coste de entrenamiento reducido (200 pasos de optimizador en una Tesla T4). La licencia CC-BY-4.0 permite uso comercial con atribución, aunque la calidad de pronunciación y acento aún requiere validación por hablantes nativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en kyutai/pocket-tts (tokenizador y sampler acústico preentrenados, sampler congelado) |
| Parámetros totales | 109.502.146 (incluye códec de voz) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (pesos publicados); conversión Q8 WebAssembly para navegador; GGUF disponible en el repo |
| Idiomas soportados | Camerún Pidgin English (`wes`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (modelo y `voice.safetensors`), GGUF |
| Tamaño del fichero de pesos | 438.033.312 bytes (FP32, incluye códec) |
| Muestreo de audio | mono, 24 kHz |
| Modelo base | kyutai/pocket-tts (revisión `a4a6054db281f0f34f3d44d626a972a44560dc83`) |
| Librería | pocket-tts |

## Arquitectura y entrenamiento

El modelo parte de kyutai/pocket-tts y conserva su tokenizador y su sampler acústico preentrenados, con los pesos del sampler congelados durante la adaptación. La adaptación se realiza directamente sobre un estudiante ya publicado, como alternativa experimental a la adaptación del profesor upstream seguida de destilación por profundidad. El entrenamiento emplea AdamW con tasa de aprendizaje 1e-5, batch de 1 con acumulación de 8, precisión FP32 en una Tesla T4 y decaimiento EMA de 0,95. El checkpoint publicado corresponde a `checkpoint_00000200.pt` tras 200 pasos de optimizador.

Los datos provienen de Common Voice Scripted Speech 27.0 — Camerún Pidgin (Mozilla Data Collective): 998 clips seleccionados, aproximadamente 59 minutos de audio mono a 24 kHz, de un único hablante anónimo. Los splits agrupan por transcripción: 897 de entrenamiento, 50 de validación y 51 de test. La alineación forzada CTC en inglés se usa como aproximación para el Pidgin, lo que puede introducir errores de frontera. Se mantiene la ortografía original del Pidgin. El corpus fuente declara CC0.

Los resultados medidos son objetivos con semilla fija y teacher forcing, no puntuaciones de calidad perceptual. La función de pérdida de validación pasó de 0,527815 (baseline) a 0,341064 (final), una reducción relativa del 35,38 %. Por componentes: `flow_loss` de 0,439705 a 0,330442 y `eos_loss` de 0,881103 a 0,106222.

## Capacidades

- Síntesis de voz a partir de texto en Camerún Pidgin English (`wes`), con un timbre de voz piloto precalculado (`voice.safetensors`).
- Inferencia en CPU verificada en Python, pensada para entornos sin GPU.
- Conversión a Q8 WebAssembly para ejecución en navegador.
- Empaquetado con tokenizador, configuración del modelo, receta de entrenamiento y resultados medidos en el repositorio.
- Voz piloto precomputada a partir de una grabación CC0 de entrenamiento, de modo que el usuario puede probar el modelo sin disponer del corpus original.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de texto en Camerún Pidgin en aplicaciones locales: el modelo convierte frases escritas en Pidgin a audio a 24 kHz, adecuado para interfaces de lectura o avisos en comunidades donde esta lengua es de uso cotidiano.
- Síntesis de voz en navegador sin servidor: gracias a la conversión Q8 WebAssembly incluida, se puede integrar en una web para generar audio en el cliente, reduciendo la dependencia de infraestructura backend.
- Asistentes de voz en dispositivos de borde: con 109,5 M de parámetros y pesos FP32 de 438 MB, es viable en hardware con recursos limitados, como placas embebidas o móviles de gama media, previa medición de latencia en el dispositivo.
- Accesibilidad para lectores de pantalla en Pidgin: permite que personas con discapacidad visual escuchen contenido escrito en esta lengua, con la salvedad de que la calidad de pronunciación está pendiente de validación nativa.
- Investigación en TTS para lenguas de bajos recursos: sirve como referencia reproducible de adaptación de un modelo preentrenado con un corpus pequeño y una receta documentada (200 pasos, T4, FP32), útil para replicar el proceso en otras lenguas africanas.
- Generación de material de audio educativo: lectura de frases y vocabulario en Pidgin para recursos didácticos, con la voz piloto incluida y sin necesidad de grabar un hablante para cada contenido.
- Pruebas de concepto en pipelines de CI: el modelo puede integrarse en scripts de validación que generen audio de referencia y comprueben que la inferencia en CPU funciona tras cambios en los pesos, usando la receta y los ficheros de muestra del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MOS, WER, MMLU u otros) en la información disponible. Los únicos datos medidos son objetivos de entrenamiento y validación:

| Medición | Resultado |
|---|---:|
| GPU de entrenamiento | Tesla T4 |
| Pasos de optimizador | 200 |
| Clips train / validation / test | 897 / 50 / 51 |
| Objetivo de validación baseline | 0,527815 |
| Objetivo de validación final | 0,341064 |
| Reducción relativa del objetivo | 35,38 % |
| `flow_loss` antes / después | 0,439705 / 0,330442 |
| `eos_loss` antes / después | 0,881103 / 0,106222 |
| Parámetros (con códec) | 109.501.826 |
| Bytes del fichero de pesos | 438.033.312 |

El autor advierte explícitamente que estas cifras son mediciones de objetivo con teacher forcing y semilla fija, no puntuaciones de precisión de pronunciación ni de calidad perceptual. No se presenta ningún WER de ASR en inglés como precisión en Pidgin.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109,5 M de parámetros en FP32, los pesos ocupan unos 438 MB, por lo que la huella de memoria es reducida y compatible con CPU.
- GPU recomendadas: el autor verificó inferencia en CPU y entrenó en una Tesla T4; no se documentan requisitos de GPU para producción.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos; cabe igualmente en CPU y en entornos de borde.
- Opciones de despliegue: librería `pocket-tts` en Python (ejemplo oficial con `TTSModel.load_model`), conversión Q8 WebAssembly para navegador y pesos en formato GGUF en el repositorio.
- Latencia y throughput: no disponibles; el autor indica que la velocidad en CPU varía según el dispositivo y que las mediciones de latencia en móvil y la calidad con hablantes nativos están pendientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Fichero de pesos | Precisión publicada | Idioma | Licencia |
|---|---:|---:|---|---|---|
| Turaco Nano (este modelo) | 109.501.826 | 438.033.312 bytes | FP32 | Camerún Pidgin (`wes`) | CC-BY-4.0 |
| Turaco CSM | 1.632.100.161 | 3.297.957.042 bytes | FP16 | Camerún Pidgin (`wes`) | no disponible en la información |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | no disponible | no disponible |

Nano tiene aproximadamente 14,9 veces menos parámetros que Turaco CSM y un fichero de pesos unas 7,5 veces menor. El autor advierte que la comparación de tamaño usa los ficheros reales publicados y sus precisiones declaradas, y que un menor tamaño de pesos no demuestra por sí solo paridad de latencia móvil, uso de memoria ni calidad de voz con CSM.

## Limitaciones y advertencias

- Es un piloto de investigación de un solo hablante con frases leídas; no demuestra rendimiento con hablantes no vistos, formato largo ni conversación.
- La calidad de pronunciación, acento y entonación no está validada por hablantes nativos; las pérdidas de validación no equivalen a precisión de pronunciación ni a MOS.
- La alineación forzada CTC en inglés se usa como aproximación para el Pidgin y puede introducir errores de frontera en el entrenamiento.
- La validación usa recortes aleatorios de prefijo y la exportación emplea EMA mientras que la validación registrada usa pesos en crudo, lo que puede generar discrepancias entre métricas y comportamiento real.
- El estado de voz piloto (`voice.safetensors`) se calculó con estos pesos exactos; debe recalcularse si se modifican los pesos del modelo.
- El despliegue en navegador o móvil requiere una conversión compatible, cuantización si procede y comprobaciones medidas de calidad y tiempo de ejecución; el éxito de la exportación no implica una conclusión de calidad.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base kyutai/pocket-tts y del corpus fuente antes de producción.
- Riesgo de alucinación acústica o pronunciación incorrecta en palabras fuera del vocabulario del corpus de entrenamiento; no se documentan sesgos específicos más allá de la limitación a un único hablante y a una variedad concreta de Pidgin.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fotiecodes/turaco-nano-tts-wes
- Modelo base kyutai/pocket-tts: https://huggingface.co/kyutai/pocket-tts
- Turaco CSM (entrega anterior): https://huggingface.co/turaco-research/turaco-csm-tts-wes-1b
- Dataset Common Voice Scripted Speech 27.0 — Cameroon Pidgin: https://mozilladatacollective.com/datasets/cmu61lm5800kco107ohj0e507
