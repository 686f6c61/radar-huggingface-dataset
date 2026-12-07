# gpillon/Nemotron-3-Diarization-GGUF-ignis

## Resumen

Nemotron 3 Diarization GGUF for ignis es una conversion a formato GGUF del modelo nvidia/Nemotron-3-Diarization, un sistema de diarizacion de hablantes (speaker diarization) desarrollado originalmente por NVIDIA. La conversion la firma gpillon y esta pensada para integrarse en ignis, un servidor de inferencia local compatible con la API de OpenAI escrito en Rust. El modelo resuelve el problema de identificar quien habla en cada momento de una conversacion, de forma que una transcripcion en vivo pueda etiquetar cada intervencion como "Speaker 1", "Speaker 2", etc.

El modelo base emplea una arquitectura streaming Sortformer, un esquema de diarizacion que procesa el audio por bloques con un pequeno look-ahead en lugar de requerir la conversacion completa. Esta version GGUF pesa aproximadamente 0,2 GB y contiene unos 99,2 millones de parametros, lo que la situa en la categoria de modelos ligeros que pueden ejecutarse en CPU sin consumir VRAM. La relevancia actual radica en que permite diarizacion en tiempo real junto a un modelo de reconocimiento de voz en la misma maquina, sin enviar audio a servicios externos.

La ficha se centra en esta distribucion GGUF concreta (no en el checkpoint original de NVIDIA), ya que es la que un desarrollador descargaria desde este repositorio para usar con ignis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (diarizacion de hablantes) |
| Parametros totales | 99.226.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio: chunk de 2 s con look-ahead de 0,32 s en modo live; 30,4 s en modo file) |
| Tipos de cuantizacion | F16 (pesos matmul), F32 (normas, sesgos y embedding de silencio); Q8_0 mencionado como referencia comparativa en los kernels de ignis |
| Idiomas soportados | no disponible (el modelo procesa audio; la evaluacion publicada usa conversaciones en italiano y en ingles) |
| Licencia | OpenMDW License Agreement 1.1 |
| Formato de pesos | GGUF (fichero `Nemotron-3-Diarization-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un sistema de diarizacion basado en Sortformer en variante streaming: procesa el audio de forma incremental por chunks (2 s con 0,32 s de look-ahead en el modo live, o la geometria offline de 30,4 s en el modo file) y emite probabilidades de hablante cada 10 ms. La conversion a GGUF no reentrena ni modifica pesos: se transforman las matrices a F16, se reordenan los taps de la convolucion de upsampling y se escribe la `streaming_config` del checkpoint en los metadatos del GGUF.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o las tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada. La validacion de la conversion se hizo comparando las probabilidades de hablante cada 10 ms contra el codigo Transformers original del checkpoint (FP32, mismo estado de streaming), con una diferencia maxima de 6e-6.

## Capacidades

- Diarizacion de hablantes en tiempo real sobre audio en streaming, con probabilidades de hablante cada 10 ms.
- Deteccion de actividad de voz (pipeline declarado: voice-activity-detection).
- Segmentacion por cambio de hablante: un cambio de hablante cierra la intervencion anterior.
- Modo live (audio en tiempo real) y modo file (audio alimentado mas rapido que el tiempo real).
- Integracion con transcripcion: el hablante se entrega en `ignis.input_audio_transcription.speaker` antes del evento `completed`.
- Ejecucion en CPU sin consumo de VRAM, junto al modelo de voz en la misma maquina.
- Soporte de conversaciones de 2 a 6 hablantes en la evaluacion publicada.
- No es un modelo generativo de texto: no hace tool calling, agentes ni razonamiento multi-step.

## Casos de uso

- Transcripcion de reuniones con etiquetado de hablantes: ejecutar ignis con el modelo de voz y este diarizador en paralelo permite generar actas donde cada intervencion queda atribuida a un hablante, sin salir de la maquina.
- Subtitulado en directo de reuniones o clases: el modo live con 2,32 s de latencia (chunk de 2 s mas look-ahead de 0,32 s) es adecuado para subtitulos casi en tiempo real con identificacion de quien habla.
- Analisis forense o de compliance de grabaciones: el modo file procesa audio mas rapido que el tiempo real (6,4x en un i9-10900K con 9 hilos) y permite segmentar conversaciones largas por hablante sin GPU.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en CPU y no requerir VRAM, encaja en portatiles, contenedores pequenos o servidores sin GPU donde el audio no puede salir del perimetro.
- Post-procesado de entrevistas y podcasts: separar las voces de una grabacion para generar transcripciones atribuidas por interlocutor antes de su publicacion.
- Investigacion en procesamiento de habla: servir como componente de diarizacion reproducible en pipelines academicos que ya usan modelos de ASR ligeros en CPU.
- Integracion en herramientas de accesibilidad: identificar al hablante en transcripciones en vivo para personas con discapacidad auditiva en entornos con varios interlocutores.

## Benchmarks y rendimiento

Diarization error rate (DER) con collar de 0,25 s sobre veinte conversaciones sinteticas en italiano de 2 a 6 hablantes construidas a partir de VoxPopuli, con post-procesado de NeMo-Speech.cpp:

| Geometria | ignis, este fichero | NeMo-Speech.cpp (Q8_0) |
|---|---|---|
| Live: chunk 2 s, look-ahead 0,32 s (2,32 s de latencia) | 3,57 % | 3,60 % |
| File: geometria offline de la model card (30,4 s) | 3,77 % | 3,56 % |

Otras mediciones publicadas:

| Metrica | Valor |
|---|---|
| DER con F16 (modo live) | 3,57 % |
| DER con Q8_0 en kernels de ignis (modo live) | 4,15 % |
| Diferencia maxima frente a Transformers FP32 (cada 10 ms) | 6e-6 |
| Velocidad, i9-10900K con 9 hilos (conversacion de 297 s) | 6,4x tiempo real (0,32 s por paso de 2 s) |
| Velocidad, contenedor de 4 nucleos con 3 hilos | 3,2x tiempo real |
| Uso de CPU a tiempo real (contenedor de 4 nucleos) | 23 % de los cuatro nucleos |
| DER en tres reuniones AMI (ingles, mezcla de auriculares) | 30 % (la mitad del habla de una reunion no detectada; confusion entre hablantes detectados: 2 %) |

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo se ejecuta en CPU por diseno.
- Tamano en disco: aproximadamente 0,2 GB (repositorio completo).
- GPU: no necesaria; no se ha publicado soporte de aceleracion por GPU en la informacion disponible.
- CPU: se ha medido en un i9-10900K con 9 hilos y en un contenedor de 4 nucleos con 3 hilos.
- Latencia en modo live: 2,32 s (chunk de 2 s mas look-ahead de 0,32 s); los hablantes llegan con unos 3,6 s de retraso respecto al audio cuando se ejecuta junto a Qwen3-ASR 1.7B.
- Throughput: 6,4x tiempo real en i9-10900K y 3,2x en contenedor de 4 nucleos.
- Despliegue: servidor ignis (`ignis-server model download nemotron-3-diarization`); compatible con la API de OpenAI para sesiones de transcripcion en tiempo real.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; la model card solo documenta ignis y menciona NeMo-Speech.cpp como referencia comparativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | DER medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3 Diarization GGUF (ignis) | 99,2 M | chunk 2 s + 0,32 s look-ahead (live); 30,4 s (file) | 3,57 % live; 3,77 % file (italiano sintetico) | OpenMDW 1.1 | Hugging Face, ignis |
| Nemotron 3 Diarization (checkpoint NVIDIA) | 99,2 M | misma configuracion de streaming | no disponible en la informacion | OpenMDW 1.1 | Hugging Face (nvidia) |
| NeMo-Speech.cpp (Q8_0) | no disponible | misma geometria evaluada | 3,60 % live; 3,56 % file | no disponible | referencia comparativa en la model card |

No se dispone de datos de otros diarizadores comparables (por ejemplo, pyannote) en la informacion proporcionada.

## Limitaciones y advertencias

- En tres reuniones AMI en ingles con mezcla de auriculares el DER fue del 30 %, con la mitad del habla de una reunion no detectada; el rendimiento en audio real de reunion puede degradarse notablemente frente a las conversaciones sinteticas.
- La evaluacion principal se hizo sobre conversaciones sinteticas en italiano construidas a partir de VoxPopuli; no hay garantias de comportamiento equivalente en otros idiomas o condiciones acusticas.
- La lista de idiomas soportados no esta disponible.
- El modelo no transcribe: solo asigna hablantes; requiere un modelo de voz separado para obtener texto.
- En modo live la latencia de identificacion de hablante es de aproximadamente 2,32 s, y de unos 3,6 s respecto al audio cuando se ejecuta junto al ASR.
- Riesgo de confusion entre hablantes y de perdida de habla en condiciones de solapamiento o ruido; la confusion medida en AMI fue del 2 % entre los hablantes detectados, pero con perdida de habla significativa.
- La licencia OpenMDW 1.1 impone condiciones de atribucion y distribucion; debe revisarse antes de uso comercial. El repositorio declara licencia "other" con nombre openmdw-1.1.
- Esta distribucion es una conversion no oficial de NVIDIA realizada por gpillon; la atribucion a NVIDIA y a la licencia original es obligatoria.
- El catalogo de ignis fija la revision y el hash SHA-256 del repositorio, por lo que actualizaciones fuera de ese pin no estan validadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpillon/Nemotron-3-Diarization-GGUF-ignis
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Repositorio de ignis: https://github.com/gpillon/ignis
- Ultima release de ignis: https://github.com/gpillon/ignis/releases/latest
- Issue de seguimiento de hablantes: https://github.com/gpillon/ignis/issues/361
- Documentacion de ignis: https://gpillon.github.io/ignis/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
