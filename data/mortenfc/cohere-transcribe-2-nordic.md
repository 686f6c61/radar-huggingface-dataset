# mortenfc/cohere-transcribe-2-nordic

## Resumen

`mortenfc/cohere-transcribe-2-nordic` es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario mortenfc que extiende el modelo base `CohereLabs/cohere-transcribe-2.0` a cuatro idiomas nordicos adicionales: danes (`da`), sueco (`sv`), noruego bokmal (`nb`/`no`) y finlandes (`fi`). El modelo conserva las 14 lenguas nativas del Cohere 2.0 original (`ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh`), cubriendo un total de 18 idiomas bajo licencia Apache-2.0, lo que lo hace apto para uso comercial.

La arquitectura es de doble decodificador con codificador compartido: un encoder FastConformer adaptado de 1,97 mil millones de parametros (48 capas) alimenta, por un lado, el decodificador nativo de 151 millones de parametros de Cohere 2.0 y, por otro, un puente Conformer-Lite de 51,6 millones de parametros que alimenta un decodificador Qwen3 de 0,6 mil millones adaptado con LoRA para los idiomas nordicos. El modelo esta entrenado especificamente para habla ruidosa y de campo lejano (far-field), con un total de 2.147.302.279 parametros de pesos y un repositorio de 5,2 GB en `bfloat16`.

Su relevancia actual radica en que ofrece una alternativa comercial-friendly para transcripcion nordica de alta calidad en condiciones acusticas adversas, un nicho tradicionalmente cubierto por modelos con licencias mas restrictivas o con menor soporte para ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-decoder con encoder FastConformer compartido (transformer convolucional) |
| Parametros totales | 2.147.302.279 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de inferencia no especificada) |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | 18: da, sv, nb, no, fi, en, de, nl, fr, es, it, pt, pl, ar, el, ja, ko, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `nordic_decoder/bridge.safetensors`, `nordic_decoder/qwen3_llm/`, `nordic_decoder/ctc/`) |

## Arquitectura y entrenamiento

El modelo se organiza en tres rutas sobre un encoder compartido. El encoder FastConformer adaptado (1,97 mil millones de parametros, 48 capas) parte del Cohere 2.0 original y se adapta mediante LoRA lineal de rango 256 (480 capas fusionadas en `bfloat16`) con media de pesos estocastica (`0,45 × step-7500 + 0,55 × step-10000`). Se entrena con alineamiento de denoising clean-to-noisy y un bloqueo de taps en capas nativas (`L8`, `L24`, `L48`) para las 14 lenguas originales, de modo que la adaptacion nordica no degrade el rendimiento nativo.

La ruta nativa de 14 idiomas emplea el decodificador Cross-Attention de 151 millones de parametros sin modificar y una cabeza de alineamiento CTC+WB de 10 ms, y es cargable con `AutoModelForSpeechSeq2Seq` estandar de `transformers`. La ruta nordica de 4 idiomas lee los tres taps del encoder a 12,5 Hz, los fusiona y remuestrea a 13,0 Hz mediante un puente Conformer-Lite de 4 capas (51,6 millones de parametros), y decodifica con un Qwen3 0,6B adaptado con LoRA de rango 64 (derivado de `mortenfc/rumble-2-flash-farfield`, con la torre de audio de 185 millones eliminada). Incluye ademas una cabeza CTC auxiliar de 13 Hz en `bfloat16` para timestamps de alineacion forzada en habla nordica.

El entrenamiento usa exclusivamente conjuntos de datos publicos seguros para uso comercial (cero datos no comerciales) y esta orientado a habla ruidosa y de campo lejano.

## Capacidades

- Reconocimiento automatico del habla en 18 idiomas, con enfasis en ruido y campo lejano.
- Transcripcion de audio con timestamps: 10 ms en la ruta nativa y alineacion forzada CTC a 13 Hz en la ruta nordica.
- Decodificacion con `beam=4` por defecto en la ruta nordica.
- Soporte de habla limpia y ruidosa (mezclas sinteticas far-field, cafe, babble).
- Integracion con `transformers` (`AutoModelForSpeechSeq2Seq`) para los 14 idiomas nativos.
- Script propio `cohere_nordic.py` para los 18 idiomas con seleccion de idioma.
- No dispone de tool calling, capacidades de agente ni vision; es un modelo puramente de ASR.

## Casos de uso

- **Transcripcion de reuniones en empresas nordicas**: el modelo maneja danes, sueco, noruego y finlandes con WER medio de 8,16 % en FLEURS limpio y 18,56 % en ruidoso, adecuado para actas automaticas en salas con reverberacion.
- **Subtitulado y accesibilidad en medios**: la cabeza CTC de 13 Hz permite generar timestamps de palabra para subtitulos sincronizados en contenido nordico.
- **Atencion al cliente por voz en call centers**: el entrenamiento far-field y la robustez frente a babble lo hacen apto para audio telefonico con ruido de fondo.
- **Transcripcion de audio de campo (entrevistas, grabaciones ambientales)**: el modelo supera al baseline Rumble Far-Field en FLEURS ruidoso con reducciones de WER de hasta 22 puntos en danes.
- **Pipelines multilingues en produccion**: al cubrir 18 idiomas con una sola licencia Apache-2.0, se puede desplegar un unico modelo para transcripcion europea sin dependencias de licencias restrictivas.
- **Generacion de datos etiquetados para entrenamiento**: los timestamps y transcripciones en nordico permiten construir corpus alineados para otros modelos.
- **Analisis de contenido audiovisual en plataformas**: transcripcion de videos en varios idiomas con un unico checkpoint, reduciendo coste operativo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (WER %, menor es mejor):

| Split / Dataset | Idioma | Rumble Far-Field | Este modelo (`beam=4`) | Delta |
|---|---|---:|---:|---:|
| FLEURS Clean | danes (`da`) | 12,57 % | 8,07 % | -4,51* |
| FLEURS Clean | sueco (`sv`) | 13,64 % | 8,33 % | -5,30* |
| FLEURS Clean | noruego (`nb`) | 9,06 % | 5,78 % | -3,28* |
| FLEURS Clean | finlandes (`fi`) | 9,98 % | 10,48 % | +0,50 (empate) |
| **FLEURS Clean media** | **4 nordicos** | 11,31 % | **8,16 %** | **-3,15 pts** |
| FLEURS Noisy | danes (`da`) | 42,95 % | 20,71 % | -22,24* |
| FLEURS Noisy | sueco (`sv`) | 28,20 % | 17,17 % | -11,03* |
| FLEURS Noisy | noruego (`nb`) | 24,90 % | 11,71 % | -13,19* |
| FLEURS Noisy | finlandes (`fi`) | 36,33 % | 24,65 % | -11,68* |
| **FLEURS Noisy media** | **4 nordicos** | 33,09 % | **18,56 %** | **-14,53 pts** |
| CoRal danes (`coral_da`, 400 clips) | danes | 28,01 % | 16,98 % | -11,03* |
| Common Voice noruego (`cv_nb`, 331 clips) | noruego | 22,03 % | 16,80 % | -5,23* |
| Common Voice sueco (`cv_sv`, 400 clips) | sueco | 10,71 % | 10,04 % | -0,67 |

Preservacion de lenguas nativas de Cohere 2.0 (FLEURS WER %, greedy, decodificador nativo de 151M):

| Idioma | Cohere 2.0 (Clean / Noisy) | Este modelo (Clean / Noisy) | Delta Clean |
|---|---:|---:|---:|
| Ingles (`en_us`) | 3,88 % / 6,91 % | 3,95 % / 7,14 % | +0,08 (n.s.) |
| Aleman (`de_de`) | 2,03 % / 5,00 % | 2,03 % / 6,41 % | +0,00 |
| Neerlandes (`nl_nl`) | 3,72 % / 8,08 % | 4,51 % / 8,80 % | +0,79 (n.s.) |

`*` indica diferencia estadisticamente significativa segun bootstrap pareado al 95 %.

## Requisitos de hardware

- **VRAM estimada**: el repositorio pesa 5,2 GB en `bfloat16`; la inferencia completa requiere aproximadamente 6-8 GB de VRAM si se cargan ambas rutas. La ruta nativa sola (encoder 1,97B + decodificador 151M) se aproxima a 4,5-5 GB en `bfloat16`.
- **GPU recomendadas**: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para la ruta completa sin cuantizar.
- **Consumer GPU**: cabe en RTX 3090/4090 (24 GB) en `bfloat16`; en GPUs de 8-12 GB requeriria cuantizacion (no publicada en el repositorio).
- **Opciones de despliegue**: `transformers` (ruta nativa via `AutoModelForSpeechSeq2Seq`) y el script `cohere_nordic.py` para los 18 idiomas. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento nordico (FLEURS Clean) |
|---|---|---|---|---|---|
| `mortenfc/cohere-transcribe-2-nordic` | 2,15B | No disponible | 18 | Apache-2.0 | 8,16 % WER medio |
| `mortenfc/rumble-2-flash-farfield` | No disponible | No disponible | Nordicos + otros | Apache-2.0 | 11,31 % WER medio |
| `CohereLabs/cohere-transcribe-2.0` | ~2,1B (encoder 1,97B + dec. 151M) | No disponible | 14 nativos | No disponible | No soporta nordicos |
| Whisper large-v3 (referencia habitual) | ~1,55B | 30 s por ventana | ~99 | MIT | No disponible en la informacion |

## Limitaciones y advertencias

- El finlandes no mejora de forma significativa frente al baseline Rumble Far-Field (10,48 % vs 9,98 % en FLEURS Clean), por lo que su calidad en ese idioma es inferior al resto de nordicos.
- El modelo esta orientado a ASR; no ofrece capacidades de comprension, razonamiento, tool calling ni vision.
- La ruta nordica depende de un script propio (`cohere_nordic.py`) y de un decodificador Qwen3 adaptado, lo que anade complejidad operativa respecto a un checkpoint estandar de `transformers`.
- Requiere una version reciente de `transformers` con soporte para `cohere_asr_v2` (instalable desde el repositorio Git hasta su publicacion en PyPI).
- El WER en habla ruidosa sigue siendo elevado (18,56 % medio; 24,65 % en finlandes), lo que puede ser insuficiente para aplicaciones de alta precision sin post-procesado.
- No se han publicado datos sobre sesgos, alucinaciones o comportamiento en acentos no estandar.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento provienen de conjuntos publicos cuya trazabilidad completa no se detalla.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mortenfc/cohere-transcribe-2-nordic
- Modelo base Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Rumble Far-Field: https://huggingface.co/mortenfc/rumble-2-flash-farfield
- Repositorio de transformers: https://github.com/huggingface/transformers
