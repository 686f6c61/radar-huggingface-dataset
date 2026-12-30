# createpjf/ThisThat-VDM-Nano-1226

## Resumen

ThisThat-VDM-Nano-1226 es un modelo de reconocimiento automatico del habla (ASR) de 456 millones de parametros desarrollado por ThisThat sobre la base de CohereLabs/cohere-transcribe-2.0-nano. A diferencia de un ASR convencional, se presenta como un "Voice Decision Model" (VDM): en una sola pasada en el dispositivo emite la transcripcion y, ademas, metadatos acusticos de decision codificados en etiquetas meta (tono, dubitacion, sarcasmo, ruido de fondo y accion de dictado frente a comando).

El modelo esta pensado para ejecucion local en Apple Silicon, con exportaciones a MLX (W8A16) y CoreML para Apple Neural Engine, y cubre ingles puro, mandarin y cambio de codigo chino-ingles manteniendo un vocabulario nativo unico de 16.384 tokens. Su interes actual reside en que demuestra que un modelo por debajo de 500 millones de parametros puede igualar o superar a bases mayores en WER publico (3,51 % frente a 3,73 % de la base en los suites publicos de Artificial Analysis) con latencias de decenas de milisegundos, algo relevante para dictado y asistentes de voz sin nube.

La ficha se basa exclusivamente en los metadatos y la model card publicados en el Hub; no hay informacion adicional verificada sobre el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de CohereLabs/cohere-transcribe-2.0-nano, con adaptador bilingue y VDM; arquitectura interna no detallada) |
| Parametros totales | 455.985.527 (aprox. 456 M) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (ventana de audio de referencia en la verificacion CoreML: 15 s) |
| Tipos de cuantizacion | MLX W8A16; CoreML INT8 por bloque de 64 (MLProgram) |
| Idiomas soportados | en, zh (incluye cambio de codigo chino-ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), CoreML (.mlpackage / MLProgram) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del backbone, mas alla de indicar que deriva de CohereLabs/cohere-transcribe-2.0-nano (456 M) y que se conserva el vocabulario nativo de 16.384 tokens. El autor describe dos mejoras ortogonales aplicadas sobre esa base.

La primera es un backbone de ingles puro destilado de cuatro profesores: se minaron 185 h (61.124 clips) de voz inglesa dificil de 8 dominios abiertos (Earnings21 excluyendo llamadas de desarrollo, People's Speech, AMI sdm/ihm, EdAcc, LibriSpeech train-other-500) mas 84 h de replay limpio. Las etiquetas se generaron con tres profesores heterogeneos (SOV-Transcribe-1 26.6B, Mistral Voxtral-Small 24B y NVIDIA Nemotron-3.5-Transcribe 30B-A4B) y se filtraron por consenso 2-de-3 / 3-de-3, con destilacion Forward-KL a nivel de token (T=1.5) desde Cohere 2.0 (2.1B), BatchNorm1d congelado, SpecAugment suave y un Model Soup WiSE-FT de tres vias (0.25 Base + 0.50 Stage4 + 0.25 Stage3d).

La segunda es un adaptador bilingue y VDM con compuerta de modo (R5 Sequence-KD + Forward-KL en linea): mantiene congelados el backbone de ingles y los 16.384 embeddings base para preservar la generalizacion byte-level del chino, y destila voz leida y formal en mandarin (WenetSpeech-S puntuado con Cohere 2.0 2.1B, mas FLEURS zh), cambio de codigo CN-EN (ASCEND) y decisiones de voz en una sola pasada con el formato `tone=...;hes=...;sarc=...;bg=...;act=...`.

## Capacidades

- Reconocimiento automatico del habla en ingles con supresion de fugas de caracteres CJK en modo ingles puro (la model card reporta 0 fugas en los suites evaluados).
- ASR en mandarin y cambio de codigo chino-ingles con un unico vocabulario de 16.384 tokens, sin expansion de vocabulario.
- Decisiones de voz acusticas en una sola pasada: tono del hablante, dubitacion, sarcasmo, ruido de fondo y accion (dictado frente a comando), emitidas como etiquetas meta.
- Dos modos de salida: "Rich" (con metadatos) y "Clean" (solo transcripcion).
- Ejecucion en dispositivo en Apple Silicon via MLX y CoreML para Neural Engine.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Dictado en dispositivo en macOS/iOS: el modelo emite transcripcion y etiquetas meta en decenas de milisegundos (mediana de 0,025-0,079 s en M4 Max), adecuado para captura de voz continua sin conexion a la nube.
- Asistentes de voz con enrutado de intencion: la etiqueta de accion distingue dictado de comando en la misma pasada, evitando una segunda llamada a un LLM para clasificar la intencion.
- Transcripcion bilingue chino-ingles en soporte al cliente: el manejo de cambio de codigo (MER 12,63 % en ASCEND-373) permite transcribir conversaciones donde el hablante alterna idiomas.
- Analisis de calidad de llamadas: las etiquetas de dubitacion, sarcasmo y ruido de fondo permiten segmentar y priorizar grabaciones para revision humana sin postprocesado adicional.
- Subtitulado y notas de reuniones: con latencias de 0,025-0,05 s por fragmento y tamanos de 0,46-0,51 GB, es viable en portatiles Apple para transcripcion en tiempo real de reuniones en ingles o chino.
- Procesado por lotes en el borde: 0,46 GB de peso CoreML permiten desplegar el modelo en dispositivos con Neural Engine para tareas de transcripcion offline en entornos sin conectividad.

## Benchmarks y rendimiento

Los datos proceden de mediciones del autor en Apple M4 Max con el paquete MLX W8A16 (0,51 GB).

| Suite | Metrica | ThisThat-VDM-Nano-1226 | Base Cohere 2.0 Nano | Latencia mediana (M4 Max) |
|---|---|---|---|---|
| VoxPopuli-Cleaned-AA (628) | WER | 1,68 % | 1,88 % | no disponible |
| Earnings22-Cleaned-AA (6 llamadas) | WER | 5,35 % | 5,58 % | no disponible |
| Media publica AA (50/50) | WER | 3,51 % | 3,73 % | 0,047 s (modelo) / 0,048 s (base) |
| AA-WER v2.2 estimado (calibrado sobre el 50 % publico) | WER | 2,72 % (estimado) | 2,95 % (estimado) | no disponible |
| Google FLEURS zh (120) | CER / precision | 5,92 % / 94,08 % | no disponible | 0,079 s |
| CAiRE/ASCEND-373 | MER / precision | 12,63 % / 87,37 % | no disponible | 0,036 s |
| Common Voice 17 zh-CN (400, ciego) | CER / precision | 12,86 % / 87,14 % | no disponible | 0,059 s |
| Common Voice 17 en (400, ciego) | WER / CER | 6,73 % / 3,54 % | no disponible | 0,025 s |
| Google FLEURS en (120) | WER / precision | 5,91 % / 94,09 % | no disponible | 0,045 s |
| LibriSpeech test-clean (120) | WER / precision | 2,25 % / 97,75 % | no disponible | 0,035 s |

Referencias externas citadas por el autor (valores oficiales de Artificial Analysis, no medidos por el autor): Parakeet TDT 0.6B V3 con 4,5 % AA-WER y Whisper Large v3 Turbo con 4,5 % AA-WER.

Evaluacion VDM (Golden-100): compuesto VDM 82,49; precision bilingue 82,83 %; accion 89 %; parseo de etiquetas meta 100 % con 0 fugas en modo limpio; latencia mediana 0,094 s (Rich) y 0,052 s (Clean).

Verificacion CoreML en Neural Engine (M4 Max): paquete en de 458,1 MB con latencia de encoder 31,9 ms (ventana de 15 s) y 4,86 ms/token en decoder; paquete bilingual_vdm de 458,1 MB con 31,3 ms de encoder y 3,65 ms/token, con coincidencia exacta de texto frente a MLX W8A16 (100 % exacta en modo limpio y metadatos Rich verificados).

## Requisitos de hardware

- VRAM/memoria: aproximadamente 0,46-0,51 GB de pesos en las cuantizaciones publicadas (CoreML INT8 y MLX W8A16); la memoria total de trabajo no se documenta.
- GPU/SoC recomendados: Apple M4 Max es la plataforma de referencia de las mediciones del autor; el paquete CoreML apunta a Apple Neural Engine y los tags del repositorio incluyen apple-silicon y apple-neural-engine.
- GPU de consumo: no hay datos publicados sobre ejecucion en RTX 4090, A100, H100 u otras GPUs no Apple.
- Opciones de despliegue: MLX (libreria del repo) y CoreML para Neural Engine; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medianas de 0,025-0,094 s por fragmento en M4 Max segun tarea, con encoder CoreML de ~31 ms por ventana de 15 s y decoder de 3,65-4,86 ms/token. El throughput agregado no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThisThat-VDM-Nano-1226 | 456 M | no disponible (ventana audio 15 s en verificacion) | AA publica 3,51 % WER; FLEURS zh 5,92 % CER | apache-2.0 | Hugging Face (MLX y CoreML) |
| CohereLabs/cohere-transcribe-2.0-nano | 456 M | no disponible | AA publica 3,73 % WER | no disponible en la informacion | Hugging Face |
| Parakeet TDT 0.6B V3 (NVIDIA) | 600 M | no disponible | 4,5 % AA-WER (valor oficial de AA citado por el autor) | no disponible en la informacion | no disponible |
| Whisper Large v3 Turbo (OpenAI) | 810 M | no disponible | 4,5 % AA-WER (valor oficial de AA citado por el autor) | no disponible en la informacion | no disponible |

Las cifras de Parakeet y Whisper proceden de la comparativa de la model card y corresponden a la metrica completa AA-WER v2.2, mientras que el 3,51 % de ThisThat es la media de los suites publicos (50 % de la evaluacion); el autor estima 2,72 % al calibrar el AA-WER v2.2. No son directamente equiparables.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Alucinacion: no se publican tasas de alucinacion; en ASR de vocabulario abierto el riesgo existe especialmente con audio ruidoso (la etiqueta de fondo sugiere que el modelo puede detectarlo, pero no lo corrige).
- Idiomas: solo se declaran en y zh; no hay soporte documentado para otros idiomas.
- Evaluacion: parte de los resultados son estimaciones ("Est. AA-WER v2.2") calibradas sobre el 50 % publico de Artificial Analysis, no sobre la suite privada completa; las comparaciones con Parakeet y Whisper usan metricas distintas.
- Hardware: las mediciones y los formatos publicados estan orientados a Apple Silicon (MLX/CoreML); no hay datos de rendimiento en GPU convencionales ni evidencias de despliegue en servidores Linux.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano antes de producción, ya que su licencia no se detalla en la informacion disponible.
- Madurez: el repositorio tiene 123 descargas y 0 likes en el momento de la consulta, con creacion el 2026-12-27; se trata de un artefacto muy reciente y poco validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/createpjf/ThisThat-VDM-Nano-1226
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano (referenciado en los metadatos)
- No se encontraron otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
