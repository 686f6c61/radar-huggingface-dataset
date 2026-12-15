# mrkkucharski/mt3-guitar-pilot

## Resumen

mt3-guitar-pilot es un repositorio de checkpoints T5X/Orbax resultantes de un piloto de fine-tuning del modelo MT3 (Multi-Track Music Transcription) de Magenta para transcripcion automatica de guitarra. Lo publica el usuario mrkkucharski y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje: es un sistema de transcripcion musical que convierte audio en eventos de nota (onset, offset, pitch y programa de instrumento), y su relevancia radica en que documenta de forma inusualmente transparente el proceso de adaptacion de un modelo de transcripcion multi-instrumento a un dominio especifico (guitarra) con un corpus muy pequeno.

El checkpoint principal (`297ex_it8_norhythm_pb12_8s_checkpoint_1200000`) parte del `checkpoint_0` oficial de MT3 (paso 1.000.000) y se entrena durante 200.000 pasos adicionales sobre 297 ejemplos (48 arreglos de banda completa y 249 ejemplos de guitarra grabados o renderizados, divididos en 238 de entrenamiento y 59 de test). Alcanza un F1 conjunto de onset + offset + programa de 0,8014 en su propio split de test, el mejor de los 20 checkpoints evaluados en la ejecucion, aunque el autor advierte que la banda de 0,78-0,80 de los ultimos checkpoints esta dentro del ruido entre ejecuciones.

El repositorio ocupa 2,0 GB e incluye checkpoints historicos de iteraciones previas del corpus y de la ventana de contexto. No es cargable con `transformers`: son directorios de checkpoint T5X en bruto que requieren el paquete `mt3` de un fork concreto para restaurarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5X (transformer encoder-decoder) heredada de MT3 de Magenta |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 8,192 s (1024 frames de entrada) en el checkpoint principal; 2 s (256 frames) en `checkpoint_0`; 4 s (512 frames) en variantes `_4s`; 12 s (1536 frames) en `replay12s_checkpoint_1290000` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints T5X/Orbax en bruto (no `transformers`-loadable) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de T5X empleada por MT3, que tokeniza audio en frames y genera secuencias de eventos musicales (onset, offset, pitch, programa de instrumento) como tokens de salida. El checkpoint principal se obtiene por fine-tuning del `checkpoint_0` oficial (paso 1.000.000) hasta el paso 1.200.000 en cuatro tramos, sobre un corpus de 297 ejemplos: 48 arreglos de banda completa y 249 ejemplos de guitarra grabados o renderizados, con particion 238/59 entre entrenamiento y test.

La innovacion tecnica clave del checkpoint principal es la extension de vocabulario `pb12`, que habilita pitch bends en semitonos enteros de -12 a +12. El autor advierte que este checkpoint debe decodificarse con pitch bends activados: hacerlo sin ellos desincroniza el decodificador de notas, no se limita a omitir los bends. El vocabulario es ademas "rhythm-free" (sin ritmo). Los parametros de decodificacion (ventana del encoder, longitud objetivo, flags de vocabulario) no se almacenan en el checkpoint y deben coincidir con los de entrenamiento o la salida se degrada de forma silenciosa.

## Capacidades

- Transcripcion automatica de audio musical a eventos de nota (onset, offset, pitch y programa de instrumento).
- Transcripcion de guitarra solista y de mezclas de banda completa.
- Soporte de pitch bends en el checkpoint principal (`pb12`), limitado a semitonos enteros de -12 a +12.
- Modo sin ritmo (rhythm-free) en el checkpoint principal y en varias variantes.
- Ventanas de audio configurables segun checkpoint: 2 s, 4 s, 8,192 s y 12 s.
- No soporta tool calling, function calling, agentes ni capacidades multilingues de texto: es un modelo de audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de grabaciones de guitarra solista: el checkpoint principal, decodificado con pitch bends activados, convierte audio de guitarra en una partitura de eventos de nota con bends, adecuado para practicas de transcripcion asistida.
- Analisis de mezclas de banda completa: el modelo identifica eventos de nota y programa de instrumento en arreglos completos, util para separar y anotar pistas en estudios de produccion.
- Investigacion en transcripcion musical: el repositorio documenta 20 checkpoints con curvas de entrenamiento y composicion de corpus, lo que permite reproducir y comparar iteraciones de fine-tuning sobre dominios pequenos.
- Generacion de datasets etiquetados: usar el modelo para preanotar audio de guitarra y revisar manualmente, acelerando la creacion de corpus de transcripcion.
- Educacion musical asistida: convertir grabaciones de alumnos en representaciones de notas para comparar con la partitura de referencia.
- Prototipado de aplicaciones de notacion: integrar el paquete `mt3` del fork en un pipeline que reciba audio y emita eventos de nota para su posterior renderizado a MIDI o partitura.
- Benchmarking de fine-tuning con datos escasos: el piloto sirve como referencia metodologica para adaptar modelos de transcripcion multi-instrumento a un instrumento concreto con menos de 300 ejemplos.

## Benchmarks y rendimiento

| Metrica | Valor | Checkpoint | Notas |
|---|---|---|---|
| Onset + offset + program F1 (full) | 0,8014 | `297ex_it8_norhythm_pb12_8s_checkpoint_1200000` | Sobre su propio split de test de 59 ejemplos; mejor de 20 checkpoints evaluados |
| Banda de F1 de los ultimos checkpoints | 0,78-0,80 | Varios | Dentro del ruido entre ejecuciones, segun el autor |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los checkpoints anteriores se midieron contra sus propios splits de test y sus metricas no son comparables entre si.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,0 GB, pero el tamano de un checkpoint individual y su huella en memoria no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: restauracion mediante el paquete `mt3` de un fork concreto de T5X/Orbax; no es cargable con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt3-guitar-pilot | no disponible | 8,192 s (principal) | F1 0,8014 en test propio | Apache 2.0 | Hugging Face, checkpoints T5X en bruto |
| MT3 oficial (`checkpoint_0`) | no disponible | 2 s (256 frames) | no disponible en la informacion | no disponible en la informacion | Bucket publico de Google; incluido en este repo |
| Alternativas de transcripcion musical | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas de transcripcion musical como Basic Pitch, Onsets and Frames o MT3 completo mas alla de la referencia al `checkpoint_0` oficial incluido en el propio repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: el checkpoint principal emite pitch bends en guitarra solista pero practicamente ninguno en mezclas de banda completa. Solo 55 de los 297 ejemplos de entrenamiento contienen etiquetas de bend, todos de guitarra solista, y la mitad de banda completa del corpus tuvo los bends eliminados; la senal de entrenamiento indica que los bends no ocurren en mezclas. Es una propiedad del corpus, no un fallo de decodificacion.
- Riesgo de degradacion silenciosa: los parametros de decodificacion no se guardan en el checkpoint. Si la ventana del encoder, la longitud objetivo o los flags de vocabulario no coinciden con el entrenamiento, la salida se degrada sin lanzar errores.
- Restriccion de decodificacion: cualquier checkpoint con `pb12` en el nombre debe decodificarse con pitch bends activados; el resto, sin ellos. Decodificar el principal sin bends desincroniza el decodificador de notas.
- Incompatibilidad de herramientas: no es cargable con `transformers`; requiere el paquete `mt3` de un fork concreto.
- Comparabilidad de metricas: los checkpoints anteriores se evaluaron contra splits de test distintos, por lo que sus metricas no son comparables entre si. El ranking de los 20 checkpoints evaluados es debil, ya que los ultimos caen en una banda de 0,78-0,80 dentro del ruido.
- Licencia: Apache 2.0 permite uso comercial, pero el `checkpoint_0` subyacente procede de MT3 de Magenta y su licencia original no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- Alcance limitado: modelo de transcripcion musical, sin capacidades de texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/mrkkucharski/mt3-guitar-pilot
- Repositorio fuente con `MODAL_TRAINING_SETUP_PLAN.md`, `MT3_guitar_transcription_plan.md` y `PROJECT_LOG.md`: no disponible (no se incluye URL en la informacion proporcionada)
- MT3 de Magenta (checkpoint oficial `checkpoint_0`): no disponible (no se incluye URL en la informacion proporcionada)
