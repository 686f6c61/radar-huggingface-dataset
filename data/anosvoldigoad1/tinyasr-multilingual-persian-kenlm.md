# AnosVoldigoad1/TinyASR-Multilingual-Persian-KenLM

## Resumen

TinyASR-Multilingual-Persian-KenLM es un repositorio de modelos de reconocimiento automatico del habla (ASR) offline mantenido por P-AI Studio sobre el modelo base TelegramMessenger/TinyASR, con relacion de tipo adapter. Reune 11 paquetes de idiomas principales que cubren 18 idiomas, junto con modelos compartidos de deteccion de actividad de voz (VAD), identificacion de idioma hablado (LID) y puntuacion, ademas de un modelo de lenguaje KenLM de 4-gramas bilingue persa-ingles de 140 millones de palabras cuantizado a INT8.

El objetivo es ofrecer transcripcion de voz multilingue de alta precision con inferencia en CPU y en WebAssembly sin consumo de VRAM (0 MB VRAM), pensada para las aplicaciones del ecosistema PAI: PAI LLM Hub, PAI Agent Studio, PAI Captioner y PAI Pocket para Android. El modelo emplea arquitectura Zipformer (transductor) con fusion superficial (shallow fusion) de un KenLM de 4-gramas en el decodificado en haz, y cuantizacion INT4 en los paquetes de idioma.

Es relevante ahora porque los paquetes completos suman solo decenas de megabytes cada uno (los .tzf.gz rondan entre 28 y 37 MB), lo que permite ASR multilingue en dispositivos con recursos muy limitados, sin GPU, con deteccion de voz y puntuacion integradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (modelo transductor ASR de TelegramMessenger/TinyASR), con fusion superficial de KenLM de 4-gramas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 en los paquetes de idioma; KenLM INT8 (`-q 8 -b 8`); pesos ONNX (VAD) y binarios propios (LID, puntuacion) |
| Idiomas soportados | 18 idiomas en 11 paquetes: persa (fa), ingles (en), arabe (ar), ruso (ru), ucraniano (uk), espanol (es), italiano (it), portugues (pt), frances (fr), aleman (de), chino mandarin (zh), japones (ja), coreano (ko), turco (tr), azeri (az), hindi (hi), marathi (mr), urdu (ur); el manifiesto lista mas de 60 idiomas en 38 paquetes |
| Licencia | MIT |
| Formato de pesos | paquetes `.tzf.gz` (formato TinyASR), KenLM `.bin`, ONNX `.onnx.gz`, binarios `.bin.gz`, `.tpar.gz` |

## Arquitectura y entrenamiento

El modelo se apoya en TelegramMessenger/TinyASR, un sistema de ASR offline cuya arquitectura es de tipo Zipformer (transductor), y sobre el que este repositorio actua como adaptador (base_model_relation: adapter) anadiendo componentes de decodificado y modelos auxiliares. La inferencia se estructura en tres capas segun la model card: deteccion de voz con Silero VAD (ONNX, 1,85 MB), identificacion de idioma hablado con TinyLID (3,70 MB) y transcripcion con el paquete de idioma, seguida de puntuacion y capitalizacion con TinyPAR (0,68 MB).

Para persa e ingles se anade un KenLM de 4-gramas bilingue construido sobre 140 millones de palabras, cuantizado a INT8, que se integra mediante shallow fusion en el decodificado en haz del transductor. La decodificacion recomendada fija beam=8, alpha=0,12 y beta=0,80 para persa, y alpha=0,20 y beta=1,50 para ingles; en el resto de idiomas se desactiva el KenLM y se emplea decodificado acustico puro con beam entre 4 y 8 mas reranking multilingue de N-Best (GER). No se dispone de datos sobre el volumen de horas de audio de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transcripcion de voz offline en 18 idiomas organizados en 11 paquetes (persa, ingles, arabe, ruso, ucraniano, espanol, italiano, portugues, frances, aleman, chino, japones, coreano, turco, azeri, hindi, marathi y urdu), con manifiesto para mas de 60 idiomas en 38 paquetes.
- Deteccion de actividad de voz (VAD) integrada mediante Silero VAD.
- Identificacion automatica del idioma hablado (LID) con TinyLID.
- Puntuacion y capitalizacion automatica con TinyPAR.
- ASR en tiempo real y offline.
- Fusión superficial con LM de 4-gramas para persa e ingles (mejora de WER en decodificado en haz).
- Inferencia en CPU sin VRAM y en WebAssembly.
- Formato bilingue y multilingue con N-Best reranking por idioma.
- No se menciona soporte de vision, audio generativo, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado y transcripcion offline en movil: la app PAI Pocket (Android) puede transcribir notas de voz en persa o ingles sin conexion usando el paquete `en-fa.tzf.gz` (28,7 MB) y el KenLM de 4-gramas, con 0 MB de VRAM y puntuacion automatica.
- Atencion al cliente en centros de llamadas persa: transcripcion de llamadas con el paquete `fa.tzf.gz` y KenLM bilingue; el WER de 8,63% en FA60 y 8,60% en audio ruidoso (Noisy20) en CPU lo hace adecuado para volcado de grabaciones a texto en lote.
- Subtitulado WebAssembly en navegador: los paquetes `.tzf.gz` de 29-37 MB permiten ejecutar ASR en el cliente via WASM sin enviar audio a servidores, util en aplicaciones de privacidad.
- Dictado multilingue para desarrolladores: con los paquetes `en-es-it-pt` y `fr-de`, transcripcion en cinco idiomas europeos desde una sola maquina sin GPU, integrable en editores o terminales.
- Procesado de contenido audiovisual en lote para medios en persa, arabe y coreano: los paquetes dedicados `ar` (FLEURS 5,0% WER) y `ko` (FLEURS 5,5% WER) permiten pipelines de transcripcion masiva en CPU.
- Agentes de voz locales en el ecosistema PAI: combinando TinyLID + VAD + paquete de idioma + TinyPAR, un agente puede detectar idioma, segmentar turnos de habla y transcribir en tiempo real en dispositivos edge.
- Archivado de reuniones en turco, azeri, hindi, marathi y urdu con los paquetes `tr-az` y `hi-mr-ur` (30 MB cada uno) en entornos sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en CPU sin GPU (0 MB VRAM) con el pipeline de tres capas (TinyASR beam=8 + KenLM 4-gramas FA/EN):

| Benchmark | WER | CER | Hardware |
|---|---:|---:|---|
| Persa (FA60) | 8,63% | 2,79% | CPU only (0 MB VRAM) |
| Persa ruidoso (Noisy20) | 8,60% | no disponible | CPU only (0 MB VRAM) |
| Ingles (EN60) | 7,79% | no disponible | CPU only (0 MB VRAM) |

Resultados FLEURS indicados en la tabla de paquetes:

| Paquete | FLEURS WER |
|---|---:|
| `fa.tzf.gz` (persa) | 5,5% |
| `ar.tzf.gz` (arabe) | 5,0% |
| `en-ru-uk.tzf.gz` (ingles) | 7,8% |
| `ko.tzf.gz` (coreano) | 5,5% |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ASR (Whisper, paraformer, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB (inferencia exclusiva en CPU).
- GPU recomendadas: no necesaria; el diseno apunta a CPU y WebAssembly.
- Cabe en cualquier dispositivo con CPU; el paquete mas pesado (`ja.tzf.gz`, 37,0 MB) hasta el mas ligero (`en-fa.tzf.gz`, 28,7 MB). El repo completo ocupa 1,5 GB.
- Opciones de despliegue: libreria `tinyasr` (integraciones PAI LLM Hub, PAI Pocket, PAI Agent Studio, PAI Captioner); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo basado en texto generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card afirma ASR en tiempo real pero no aporta numeros de RTF ni latencia.

## Comparativa con modelos similares

No se han encontrado datos de comparacion con modelos alternativos en la informacion proporcionada. Se incluye una tabla con lo que se conoce de este modelo y los campos marcados como no disponible:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TinyASR-Multilingual-Persian-KenLM | no disponible | no disponible | 18 (11 paquetes), 60+ via manifiesto | MIT | 0 MB VRAM, CPU/WASM, KenLM FA-EN |
| TelegramMessenger/TinyASR (base) | no disponible | no disponible | 60+ en 38 paquetes | no disponible en esta ficha | Base upstream, sin KenLM extra |
| Alternativas comparables (Whisper, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El KenLM bilingue (`bilingual_fa_en_4gram.bin`) solo cubre persa e ingles; en el resto de idiomas debe desactivarse (`tinyasr_set_lm(null, ...)`) y la `model card` recomienda decodificado acustico puro.
- Las metricas WER publicadas son de conjuntos propios del autor (FA60, Noisy20, EN60) y FLEURS; no hay evaluaciones independientes de terceros en la informacion disponible.
- No se dispone de datos de sesgos demograficos, dialectales ni acusticos conocidos; en ASR de bajo recurso y con cuantizacion INT4 es previsible mayor degradacion en acentos no representados.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o con cambio de idioma dentro del turno; el autor reporta 8,60% WER en ruido para persa, lo que indica degradacion asumible pero presente.
- La LID (TinyLID) y la puntuacion (TinyPAR) tienen tamanos muy reducidos (3,70 MB y 0,68 MB); pueden fallar en idiomas cercanos o ruido.
- Licencia MIT: permite uso comercial, con la obligacion de preservar el aviso de copyright y la propia licencia.
- El repositorio tiene 0 descargas y 0 likes; es un proyecto reciente (creado el 2026-12-31) sin validacion de la comunidad.
- La model card no documenta parametros totales, ventana de contexto ni procedimiento de entrenamiento; cualquier estimacion de coste de computo o calidad fuera de las metricas publicadas seria especulativa.
- Las integraciones PAI (LLM Hub, Pocket, Agent Studio, Captioner) son especificas del autor; fuera de ese ecosistema hay que usar la libreria `tinyasr` o convertir los paquetes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual-Persian-KenLM
- Modelo base upstream: https://huggingface.co/TelegramMessenger/TinyASR
- Organizacion PAI Studio: https://huggingface.co/P-AI-Studio
- No se han encontrado papers, blogs de terceros ni demos adicionales en la informacion proporcionada.
