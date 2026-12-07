# coder543/nemotron-3-diarization-coreai

## Resumen

Nemotron 3 Diarization for Glade es una conversión de los pesos del modelo NVIDIA Nemotron 3 Diarization a formato Core AI, orientada a la diarización de hablantes (identificación de quién habla y cuándo) sobre el Apple Neural Engine. El trabajo lo publica el usuario coder543 y no está respaldado por NVIDIA. La conversión mantiene la arquitectura del modelo original en FP16 y añade dos perfiles de ejecución autocontenidos, `fast32` y `fast128`, que difieren en la cantidad de audio nuevo procesado por paso y en la capacidad del encoder. El repositorio ocupa 0,6 GB y cada bundle unos 199,4 MB.

El modelo resuelve un problema concreto: ejecutar diarización de hasta ocho hablantes solapados en dispositivos Apple con silicio propio, preservando identidades de hablante en modo streaming. Frente a la alternativa Core ML (FluidAudio), la conversión reportada alcanza entre 1,30× y 1,69× de aceleración en un M3 MacBook Air y velocidades de 197× a 531× en tiempo real (RTFx) según el perfil. En iPhone 15 Pro Max los valores son similares, con matrices de probabilidad idénticas bit a bit a las obtenidas en Mac.

La relevancia actual está en que demuestra diarización de calidad en el Neural Engine con latencias de buffering inicial de 2,88 s (`fast32`) y 10,56 s (`fast128`), lo que habilita transcripción atribuida por hablante en local, sin nube. No es un modelo de propósito general: consume características y estado, no ficheros de audio, y exige un runtime anfitrión específico que implemente el frontend FFT/log-mel, el apilado de características y la gestión de caché de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer con atención bidireccional completa; embedding + encoder en grafos Core AI separados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 352 posiciones de encoder (`fast32`), 448 posiciones (`fast128`); 1 posición = 80 ms de audio |
| Tipos de cuantizacion | FP16 (conversión Glade); no se documentan otras |
| Idiomas soportados | no disponible (la tarea es acústica, no lingüística) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `.aimodel` (Core AI), más `metadata.json`, `mel-filter.f32`, `window.f32`, `silence.f32` |
| Audio nuevo por paso | 2,56 s (`fast32`) / 10,24 s (`fast128`) |
| Lookahead | 0,32 s en ambos perfiles |
| Caché de hablante / FIFO | 264 / 40 posiciones en ambos perfiles |
| Hablantes solapados | hasta 8 |
| Tamaño del repo | 0,6 GB (bundle individual ≈ 199,4 MB) |
| Requisitos de plataforma | Apple silicon físico, macOS 27 o iOS 27, Core AI y runtime anfitrión específico |

## Arquitectura y entrenamiento

La conversión reproduce dos grafos encadenados. `embedding.aimodel` transforma características apiladas de forma `[1,1024,1,chunk_frames+4]` en embeddings ocultos `[1,512,1,chunk_frames+4]`. `encoder.aimodel` recibe esos embeddings `[1,512,1,encoder_capacity]` junto con una máscara de prefijo válido `[1,1,1,encoder_capacity]` y devuelve logits `[1,8,8,encoder_capacity]`, donde los dos últimos ejes corresponden a subframes y posiciones de encoder. Las salidas se convierten a tramas de 10 ms en orden temporal, se aplica sigmoide independiente por hablante, se descartan las posiciones en caché y se difiere el lookahead hasta que el audio queda comprometido.

Los grafos conservan la atención bidireccional completa: no truncan contexto ni descartan audio de entrada. La caché de hablante se actualiza cada 40 posiciones (3,2 s) y mantiene orden de llegada, con una FIFO de 40 posiciones. El frontend FFT/log-mel, el apilado de características, la gestión de caché, el lookahead y el vaciado final no forman parte de los grafos y debe implementarlos el runtime anfitrión; el repositorio aporta los pesos del frontend y el embedding de silencio aprendido. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Diarización de hablantes en streaming con identidades persistentes entre pasos.
- Manejo de hasta ocho hablantes con solapamiento simultáneo.
- Detección de actividad de voz (pipeline declarado: `voice-activity-detection`), con embedding de silencio aprendido.
- Dos políticas de ejecución: `fast32` de baja latencia y `fast128` de mayor precisión y throughput.
- Ejecución íntegra en el Apple Neural Engine, con cero intervalos de GPU en el proceso objetivo según las trazas reportadas.
- Determinismo: las matrices de probabilidad en iPhone son idénticas bit a bit a las de Mac.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo acústico de diarización, no un LLM.
- No se documentan capacidades multilingües ni sensibilidad lingüística.

## Casos de uso

- Transcripción atribuida por hablante en local: el modelo etiqueta cada trama de 10 ms con el hablante correspondiente, de modo que un ASR posterior puede asignar cada segmento a una persona sin enviar audio a la nube.
- Actas de reuniones en Mac: con `fast128` se procesa una grabación de 18 minutos en 2,1 s en un M3, lo que permite generar el acta con intervenciones separadas justo al terminar la llamada.
- Notas de voz en iPhone: con `fast32` y un buffering inicial de 2,88 s, la app puede mostrar en pantalla quién habla mientras se graba, útil en entrevistas y clases.
- Subtitulado en directo con identificación de interlocutor: el lookahead de 0,32 s y el procesado en bloques de 2,56 s encajan en un pipeline de captura continua con latencia acotada.
- Análisis de centros de llamadas en dispositivo: separar agente y cliente en grabaciones mono, con cumplimiento de privacidad al no salir el audio del terminal.
- Investigación en lingüística de corpus: procesar horas de entrevistas en un portátil Apple silicon a más de 200× tiempo real, con la misma salida determinista que en el dispositivo móvil.
- Indexación de archivos de audio personales: etiquetar automáticamente conversaciones por participante para búsqueda posterior, aprovechando el bajo consumo de memoria (unos 290 MB de footprint pico en iPhone).

## Benchmarks y rendimiento

Rendimiento medido en M3 MacBook Air de 16 GB, macOS 27 build 26A428, medianas de tres ejecuciones tras calentamiento, PCM mono a 16 kHz en bloques de 2,56 s, discurso "We choose to go to the Moon" de JFK:

| Perfil | Entrada | Core AI | RTFx | FluidAudio | Aceleración |
|---|---|---:|---:|---:|---:|
| fast32 | 20 s | 0,101 s | 197,5× | 0,131 s | 1,30× |
| fast32 | 18 min 15 s | 5,445 s | 201,2× | 7,430 s | 1,36× |
| fast128 | 20 s | 0,038 s | 531,9× | 0,062 s | 1,65× |
| fast128 | 18 min 15 s | 2,103 s | 520,9× | 3,551 s | 1,69× |

Rendimiento medido en iPhone 15 Pro Max, iOS 27 build 24A437:

| Perfil | 20 s | RTFx | 18 min 15 s | RTFx |
|---|---:|---:|---:|---:|
| fast32 | 0,104 s | 192,7× | 5,532 s | 198,0× |
| fast128 | 0,041 s | 490,0× | 2,129 s | 514,4× |

Preparaciones iniciales observadas: 24,45 s (`fast32`) y 26,20 s (`fast128`) en el primer arranque completo; posteriores, 0,04–0,16 s. Los grafos de autoría equivalentes en FP16 tardaron 23,99 s y 39,67 s en prepararse la primera vez. No se publican resultados de benchmarks de calidad de diarización (DER, WER de atribución) en la información disponible.

## Requisitos de hardware

- Dispositivo Apple silicon físico obligatorio; no se ejecuta en CPU genérica ni en GPU de otros fabricantes.
- macOS 27 o iOS 27 con Core AI y un runtime anfitrión específico del modelo.
- Memoria: footprint pico de cliente de unos 290 MB (`fast32`) y 285 MB (`fast128`) en iPhone 15 Pro Max, incluida la memoria cargada a la app; no incluye memoria de driver ni de sistema.
- Cabe en cualquier iPhone o Mac con Neural Engine reciente; no requiere GPU dedicada ni VRAM discreta.
- Despliegue mediante Core AI; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Throughput de referencia: 197–532× tiempo real en M3 y 193–514× en iPhone 15 Pro Max.
- La latencia algorítmica en vivo viene determinada por el buffering inicial (2,88 s o 10,56 s) más el lookahead de 0,32 s; los RTFx no miden latencia en vivo ni consumo energético.

## Comparativa con modelos similares

| Modelo | Formato / plataforma | Contexto de encoder | Hablantes | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Nemotron 3 Diarization for Glade (esta conversión) | Core AI, Apple silicon | 352 / 448 posiciones | hasta 8 solapados | OpenMDW-1.1 | 197–532× RTFx (M3) |
| FluidAudio (Nemotron 3 Diarization en Core ML) | Core ML, unidades de cómputo Core ML | modelos monolíticos fast32/fast128 | no disponible | no disponible | 1,30–1,69× más lento que esta conversión |
| NVIDIA Nemotron 3 Diarization (original) | pesos originales para runtime NVIDIA | no disponible | hasta 8 (heredado) | OpenMDW-1.1 | no disponible |

La comparación con alternativas fuera del ecosistema Apple no está cubierta en la información disponible.

## Limitaciones y advertencias

- Conversión no oficial: no está respaldada por NVIDIA; los resultados deben validarse antes de producción.
- No procesa audio directamente: el runtime anfitrión debe implementar FFT/log-mel, apilado de características, caché de hablantes por orden de llegada, FIFO, lookahead y vaciado final. Una implementación incorrecta degrada la calidad sin aviso.
- La geometría debe leerse de `metadata.json`; inferirla de los nombres de fichero es un error documentado.
- Solo FP16; no hay variantes cuantizadas a menor precisión ni a mayor.
- Dependencia estricta de macOS 27 / iOS 27 y Core AI: no hay retrocompatibilidad con versiones anteriores.
- El límite de ocho hablantes solapados acota el escenario; conversaciones con más participantes pueden fusionar identidades.
- Las trazas demuestran ejecución en ANE, pero no ausencia de trabajo en CPU del host ni ocupación de ALU.
- Los RTFx no miden consumo energético ni latencia algorítmica en vivo; no se aportan mediciones de energía en iPhone.
- La salida de FluidAudio emite dos tramas finales extra frente a la referencia nativa (109.531 tramas válidas en la grabación completa), diferencia a tener en cuenta al comparar.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial, aunque no se detallan restricciones específicas en la información disponible.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coder543/nemotron-3-diarization-coreai
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Referencia FluidAudio (Core ML): https://huggingface.co/FluidInference/nemotron-3-diarization-coreml
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
