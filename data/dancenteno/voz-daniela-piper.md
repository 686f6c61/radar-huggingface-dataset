# Dancenteno/voz-daniela-piper

## Resumen

Daniela es una voz sintetica femenina en espanol para el motor de sintesis de voz Piper, derivada de la voz original `es_AR-daniela-high` del repositorio `rhasspy/piper-voices`. La publica el usuario Dancenteno como una version corregida y reentrenada, orientada a un caso de uso concreto: la aplicacion DriveRead, donde se califica como "voz premium". Frente a la voz original, que segun la model card era lenta (x1,07 del tiempo real) y pesada (114 MB), esta version emplea un modelo Piper de tamano `medium` de 63,5 MB y un muestreo de 22 050 Hz con una unica voz.

El pipeline de creacion es sintetico: se genero una frase de referencia con la voz original, se clono con Qwen3-TTS (Base, Apache 2.0) leyendo unas 250 frases en espanol de Common Voice (CC0), se filtraron los clips con Whisper large-v3 (244 de 247 conservados) y se afino un modelo Piper `medium` partiendo del checkpoint en espanol `davefx` de `rhasspy/piper-checkpoints`. El resultado se distribuye en formato ONNX con su fichero de configuracion `.onnx.json`, bajo licencia CC BY-SA 4.0.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de destilacion y clonacion de voz hacia Piper, un motor ligero y de codigo abierto (licencia GPL en su version 1) que permite TTS local en CPU sin dependencias de nube. La ficha documenta tanto las capacidades reales de esta voz concreta como sus limitaciones derivadas de ser un modelo `medium` afinado sobre datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS, modelo `medium`), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS; procesa texto por frases) |
| Tipos de cuantizacion | ONNX sin cuantizar; el repo ocupa 0,1 GB |
| Idiomas soportados | espanol (`es`), variante `es_AR` |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`.onnx`) con configuracion `.onnx.json` |

Datos adicionales: frecuencia de muestreo de 22 050 Hz, una sola voz femenina, tamano del modelo `medium` de 63,5 MB, dos checkpoints publicados (`-mejor_mos-` y `-ultimo-`, este ultimo tras 800 epocas).

## Arquitectura y entrenamiento

La arquitectura subyacente es Piper, un sistema TTS neuronal basado en VITS (Variational Inference for Text-to-Speech) que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial en entrenamiento. El modelo se exporta a ONNX para inferencia ligera, habitualmente en CPU mediante `piper-tts` o `piper1-gpl`. No se dispone de datos sobre el numero de parametros ni sobre la composicion exacta del dataset de Piper `medium`.

El entrenamiento de esta version es un afinado (fine-tuning) en dos etapas de generacion de datos. Primero se tomo la voz original `es_AR-daniela-high` y se genero una frase de referencia; despues se clono esa referencia con Qwen3-TTS (Base, Apache 2.0) sobre unas 250 frases en espanol de Common Voice (CC0), lo que produjo aproximadamente 22 minutos de audio. Ese audio se filtro con Whisper large-v3, conservando 244 de 247 clips. Finalmente se afino un modelo Piper `medium` partiendo del checkpoint en espanol `davefx` de `rhasspy/piper-checkpoints`, durante 800 epocas. Se publican dos checkpoints: el de mejor puntuacion de calidad automatica (`-mejor_mos-`) y el final (`-ultimo-`). No se menciona uso de RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en espanol con voz femenina unica, variante `es_AR`.
- Salida de audio a 22 050 Hz en formato WAV mediante la CLI de Piper.
- Ejecucion local en CPU con el paquete `piper-tts`, sin necesidad de GPU.
- Modelo ligero (63,5 MB) apto para dispositivos con recursos limitados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multimodal: no procesa vision ni audio de entrada.
- Capacidad multilingue limitada al espanol; no se documentan otros idiomas.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Lectura de textos largos en aplicaciones moviles: la voz esta pensada para la app DriveRead, donde se usa para leer articulos o documentos en voz alta; su tamano de 63,5 MB y su velocidad superior a la voz original la hacen adecuada para dispositivos con poca memoria.
- Asistentes de voz locales sin nube: al ejecutarse en CPU con `piper-tts`, permite integrar TTS en entornos sin conexion o con requisitos de privacidad, generando audio a partir de texto en tiempo de ejecucion.
- Accesibilidad para personas con discapacidad visual: lectura de notificaciones, correos o pantallas mediante la CLI de Piper, con una voz femenina en espanol rioplatense.
- Aplicaciones de conduccion o manos libres: la velocidad de sintesis (la model card indica que la original era lenta a x1,07 del tiempo real, y esta version se corrigio para ser mas rapida) permite reproducir avisos y contenidos mientras se conduce.
- Generacion de audiolibros o podcasts automatizados: la voz puede sintetizar frases sueltas o parrafos, aunque para textos largos conviene dividir en frases y concatenar los WAV resultantes.
- Pruebas de prototipado de interfaces conversacionales: util para validar flujos de voz en espanol antes de contratar un servicio TTS comercial, gracias a su licencia abierta y su despliegue sencillo.
- Investigacion en clonacion y destilacion de voz: el repositorio documenta el pipeline completo (referencia, clonacion con Qwen3-TTS, filtrado con Whisper, fine-tuning de Piper) y sirve como ejemplo reproducible para experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que el checkpoint `-mejor_mos-` corresponde al punto de entrenamiento con mejor puntuacion de calidad automatica (MOS), pero no se aportan valores numericos de MOS ni comparativas con otras voces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; Piper esta disenado para inferencia en CPU y no requiere GPU.
- GPU recomendadas: no aplica; el modelo es de 63,5 MB en ONNX y se ejecuta en CPU.
- Cabe en cualquier equipo consumer, incluidos moviles y Raspberry Pi, por su tamano reducido.
- Opciones de despliegue: `piper-tts` (paquete pip) o el repositorio `piper1-gpl`; tambien es posible usar el runtime ONNX directamente.
- Latencia y throughput estimados: no disponible; la model card solo indica que la voz original corria a x1,07 del tiempo real y que esta version se corrigio para ser mas rapida, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dancenteno/voz-daniela-piper | no disponible (63,5 MB ONNX) | no aplica (TTS) | no disponible | CC BY-SA 4.0 | Hugging Face |
| rhasspy/piper-voices (es_AR-daniela-high) | no disponible (114 MB) | no aplica (TTS) | x1,07 tiempo real segun model card | CC BY-SA 4.0 | Hugging Face |
| Qwen3-TTS (Base) | no disponible | no aplica (TTS) | no disponible | Apache 2.0 | Hugging Face |
| Whisper large-v3 (referencia de filtrado) | no disponible | no aplica (ASR) | no disponible | MIT | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de benchmarks para comparar calidad subjetiva ni objetiva entre ellos.

## Limitaciones y advertencias

- La voz es una clonacion sintetica de una voz original mediante Qwen3-TTS, por lo que puede conservar sesgos acusticos o artefactos de la voz de referencia.
- El dataset de entrenamiento es pequeno (unos 22 minutos de audio, 244 clips), lo que puede limitar la cobertura de entonaciones, emociones y contextos.
- Riesgo de alucinacion o artefactos en la sintesis de texto fuera de dominio (numeros, siglas, extranjerismos), no documentado.
- Solo soporta espanol; no se documentan otros idiomas ni variantes dialectales mas alla de `es_AR`.
- Restriccion de licencia: CC BY-SA 4.0 obliga a atribuir al autor original y a compartir las obras derivadas bajo la misma licencia; no permite uso propietario sin cumplir esas condiciones.
- No se han publicado metricas objetivas de calidad (MOS, WER de re-sintesis) ni evaluaciones independientes.
- El modelo no es un LLM: no admite instrucciones complejas, tool calling ni razonamiento; su unica funcion es convertir texto en audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-daniela-piper
- Repositorio base: https://huggingface.co/rhasspy/piper-voices
- Checkpoints de Piper: https://huggingface.co/rhasspy/piper-checkpoints
- Motor Piper (piper1-gpl): https://github.com/OHF-voice/piper1-gpl
- Qwen3-TTS: no disponible (mencionado en la model card sin enlace)
- Whisper large-v3: no disponible (mencionado en la model card sin enlace)
