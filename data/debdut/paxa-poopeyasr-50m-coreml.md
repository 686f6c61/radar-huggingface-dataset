# debdut/paxa-poopeyasr-50m-coreml

## Resumen

Paxa PoopeyASR-50M (CoreML FP16) es una conversion a CoreML en precision FP16 del modelo de reconocimiento automatico del habla paxalabs/paxa-poopeyasr-50m, publicada por el usuario debdut. El modelo original, de unos 50 millones de parametros, esta disenado para transcripcion de voz en tailandes e ingles, incluyendo cambio de codigo (code-switching) entre ambos idiomas y soporte para el dialecto isan. La version CoreML anade compatibilidad directa con Apple Neural Engine, GPU y CPU en dispositivos Apple, con un peso total de 170 MB.

La relevancia de esta ficha radica en que permite ejecutar ASR de calidad en hardware Apple de forma local, con marcas de tiempo a nivel de silaba y un rendimiento medido de 245,52x RTFx en muestras de FLEURS. El modelo conserva las dos cabezas de corte del original (clip completo y streaming) y exporta el decoder en safetensors y en formato Metal para integracion con Swift/iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (conversion CoreML del modelo paxa-poopeyasr-50m) |
| Parametros totales | ~50M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_mel=1500, max_enc=750 en configuracion iOS) |
| Tipos de cuantizacion | FP16 sin cuantizar |
| Idiomas soportados | Tailandes (th), ingles (en), code-switching th-en, isan |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | CoreML (`encoder_ane_0.mlmodelc`), safetensors (`decoder.safetensors`), binario Metal (`decoder_metal.bin`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder para reconocimiento automatico del habla. El encoder se exporta como `encoder_ane_0.mlmodelc` compilado para Apple Neural Engine, GPU y CPU, y produce dos salidas: la representacion oculta `h` con forma `[1, max_enc, 384]` y `cut_logits` con forma `[1, max_enc, 2]`, donde la cabeza 0 corresponde a clip completo y la cabeza 1 a streaming. El decoder se distribuye en FP16 como `decoder.safetensors` y como binario Metal (`decoder_metal.bin` / `decoder_metal.json`) para su uso en Swift/iOS mediante `PaxaMetalSpeech.swift`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card solo indica que la conversion mantiene intactas las capacidades del modelo original: idiomas y alfabetos (tailandes en escritura thai, ingles en latin minusculas con espacios y apostrofos), code-switching, isan, doble cabeza de corte y marcas de tiempo por silaba. La configuracion iOS declara `max_mel=1500` y `max_enc=750`.

## Capacidades

- Transcripcion de voz en tailandes e ingles, con soporte de code-switching entre ambos.
- Soporte del dialecto isan.
- Marcas de tiempo a nivel de silaba en segundos, con salida estructurada `{"text": ..., "syllables": [{"start", "end", "text"}]}`.
- Doble modo de corte: clip completo (cabeza 0) y streaming (cabeza 1).
- Ejecucion en Apple Neural Engine, GPU y CPU mediante CoreML.
- Integracion con Swift/iOS a traves de `PaxaMetalSpeech.swift` y el decoder Metal.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion local en iOS y macOS: el modelo se ejecuta en el Neural Engine con 170 MB de pesos, lo que permite transcribir audio sin conexion y sin enviar datos a la nube, adecuado para aplicaciones de notas de voz o dictado.
- Subtitulado con marcas de tiempo: la salida por silabas en segundos permite alinear transcripciones con audio para generar subtitulos o resaltado en tiempo real en reproductores.
- Atencion al cliente en tailandes e ingles: el soporte de code-switching cubre conversaciones reales donde el usuario alterna ambos idiomas, algo comun en Tailandia.
- Streaming de voz en tiempo real: la cabeza de corte 1 y la configuracion `max_enc=750` permiten transcripcion incremental en aplicaciones de asistencia por voz.
- Procesamiento de audio en lote: con 245,52x RTFx medido, el modelo puede transcribir grandes volumenes de grabaciones (por ejemplo, archivos de centros de llamadas) en hardware Apple en tiempos muy reducidos.
- Integracion en pipelines de accesibilidad: transcripcion de contenido audiovisual para personas con discapacidad auditiva en aplicaciones nativas de Apple, aprovechando la ejecucion local y la licencia CC-BY-SA-4.0.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 8 muestras `en` y 8 muestras `th` de FLEURS:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 3,527 s |
| RTFx global | 245,52x |
| RTFx (en) | 261,42x |
| RTFx (th) | 232,18x |
| WER global | 28,42% |
| CER global | 7,40% |
| WER (en) | 16,03% |
| CER (en) | 6,99% |
| CER (th) | 7,80% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM/tamano en disco: 170 MB de pesos totales (encoder CoreML + decoder safetensors + decoder Metal), con repo de 0,2 GB.
- GPU recomendadas: Apple Neural Engine, GPU y CPU en chips Apple; no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware consumer Apple (iPhone, iPad, Mac con Neural Engine) gracias al tamano reducido y a la compilacion CoreML.
- Opciones de despliegue: CoreML en iOS/macOS via `PaxaMetalSpeech.swift`, CLI y Python mediante `infer_coreml.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo de carga de 3,527 s y RTFx de 245,52x segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paxa PoopeyASR-50M (CoreML FP16) | ~50M | max_mel=1500, max_enc=750 | RTFx 245,52x; WER 28,42%; CER 7,40% (FLEURS) | CC-BY-SA-4.0 | Hugging Face (CoreML) |
| paxalabs/paxa-poopeyasr-50m | ~50M | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Whisper (variantes pequenas) | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de ASR en tailandes/ingles con cifras verificables.

## Limitaciones y advertencias

- El WER global de 28,42% sobre FLEURS indica un margen de error considerable; el CER en tailandes (7,80%) debe evaluarse con cautela en produccion.
- El benchmark se realizo sobre solo 16 muestras (8 en, 8 th), por lo que la varianza estadistica es alta.
- El modelo esta limitado a tailandes, ingles e isan; no se documenta soporte para otros idiomas.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir derivados bajo la misma licencia, lo que puede restringir el uso comercial propietario.
- Es una conversion CoreML: el despliegue queda ligado al ecosistema Apple (Neural Engine, Metal, Swift); no se documenta soporte para otras plataformas.
- No se documentan sesgos especificos ni tasas de alucinacion; en ASR el riesgo se manifiesta como transcripciones erroneas, especialmente en audio ruidoso o con code-switching intenso.
- No se dispone de informacion sobre el entrenamiento del modelo original, lo que dificulta evaluar sesgos y calidad en dominios concretos.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/paxa-poopeyasr-50m-coreml
- Modelo original: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
