# BuboAI/whisper-large-v3-turbo-czsk-v3-coreml

## Resumen

BuboAI/whisper-large-v3-turbo-czsk-v3-coreml es un bundle CoreML precompilado del modelo de reconocimiento automático de voz Whisper large-v3-turbo, afinado por BuboAI para eslovaco, checo e inglés. Lo publica BuboAI y está optimizado específicamente para ejecutarse en la Apple Neural Engine (ANE) mediante el formato `bubo_whisper_v1`, sin operaciones con estado (`0 MLState`), lo que permite reconocimiento de voz en tiempo real con ventana flotante en Pocket Bubo (iPhone y Apple Watch, seguro con pantalla bloqueada).

El modelo deriva de `BuboAI/whisper-large-v3-turbo-czsk-v3` y se distribuye en un bundle físico de 794,0 MB (794.047.594 bytes), con licencia MIT. Emplea una arquitectura encoder-decoder de Whisper con cuantización mixta: encoder en INT6 con LUT de 64 centroides dividido en cuatro chunks, decoder de 4 capas en INT8 casi sin pérdida (LUT de 256 centroides, group size 32) y LM head en FP16 puro con vocabulario de 51.866 tokens.

Su relevancia radica en que ofrece un pipeline ASR multilingüe (eslovaco, checo, inglés) listo para producción en dispositivos Apple, con funciones multi-bucket de 6, 12 y 30 segundos que equilibran latencia y precisión, y métricas verificadas en ANE como 73,7 ms de latencia mediana en ventanas de 6 s y 5,60 % de WER en eslovaco sobre comandos de voz no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer), formato CoreML stateless `bubo_whisper_v1` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas multi-bucket de 6, 12 y 30 segundos de audio |
| Tipos de cuantizacion | Encoder INT6 (LUT 64 centroides), decoder INT8 (LUT 256 centroides, group size 32), LM head FP16 |
| Idiomas soportados | Eslovaco (sk), checo (cs), ingles (en) |
| Licencia | MIT |
| Formato de pesos | CoreML `.mlmodelc` (bundle precompilado para ANE) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper large-v3-turbo: un encoder de 32 capas y un decoder de 4 capas, con LM head de vocabulario 51.866 tokens. Para CoreML, el encoder se divide en cuatro chunks (`enc_chunk_0..3.mlmodelc`) para compilación rápida en ANE, cuantizados en INT6 con LUT de 64 centroides, con el chunk final de proyección cross-KV en `kmeans` exacto. El decoder se cuantiza en INT8 casi sin pérdida (256 centroides, group size 32) y la LM head permanece en FP16 puro para preservar los logits de `<|nospeech|>`, `<|sot|>` (identificación de idioma en un paso) y los diacríticos del eslovaco y el checo.

La innovación principal es el formato `bubo_whisper_v1` con funciones multi-bucket (`buckets_seconds = [6, 12, 30]`): `enc_6s`/`dec_6s` se precargan para parciales en streaming de ~74 ms, mientras que 12s y 30s se cargan de forma perezosa. El bundle es completamente stateless (0 ops `MLState`), lo que permite ejecución segura con pantalla bloqueada en iPhone y Apple Watch. No se especifican en la información disponible los datos de entrenamiento (número de tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Reconocimiento automático de voz (ASR) en eslovaco, checo e inglés.
- Streaming en tiempo real con ventanas flotantes de 6, 12 y 30 segundos.
- Identificación de idioma en un paso mediante `<|sot|>` (SK/CS/EN), con 100,0 % (45/45) de acierto verificado.
- Detección de ausencia de voz con `<|nospeech|>` y soporte de hotwords (+72 tokens de hotword, 0,943 de mediana en `noSpeechProb`).
- Reconocimiento de comandos de voz (180 clips de comandos Bubo v3 no vistos).
- Ejecución en Apple Neural Engine con seguridad para pantalla bloqueada.
- Formato de puntuación ITN (inverse text normalization) verificado en las métricas.
- No se documentan capacidades de tool calling, agentes ni visión.

## Casos de uso

- Dictado por voz en iPhone y Apple Watch: el bundle stateless y seguro con pantalla bloqueada permite transcripción continua en segundo plano con ventanas de 6 s precargadas (~74 ms), adecuado para notas rápidas sin desbloquear el dispositivo.
- Aplicaciones de comandos de voz en eslovaco y checo: con 5,60 % y 6,38 % de WER ITN sobre comandos v3 no vistos, es apto para asistentes de voz domésticos y control por voz en apps regionales.
- Reconocimiento en entornos ruidosos: el rendimiento en salas con hablante competitivo lejano a 5–9 dB SNR (8,70 % sk, 6,67 % cs, 8,62 % en) lo hace viable en coche, oficina abierta o espacios con eco.
- Transcripción multilingüe con detección automática de idioma: la identificación `<|sot|>` en un paso al 100 % permite enrutar llamadas o grabaciones en eslovaco, checo e inglés sin configuración manual.
- Filtrado de voz y rechazo de silencio en pipelines de audio: `noSpeechProb` mediano de 0,943 con hotwords permite un preprocesado fiable para activar transcripción solo cuando hay habla real.
- Notebooks y apps de productividad offline en Apple Silicon: el bundle de 794 MB cabe en el dispositivo y se ejecuta en ANE sin conexión a la nube, útil para transcripciones privadas o en movilidad.
- Detección de hotword y activación por palabra clave: los +72 tokens de hotword dan soporte a wake-words personalizadas en apps de voz.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en Apple Neural Engine:

| Metrica | Resultado |
|---|---|
| Latencia mediana `enc_6s` en ANE | 73,7 ms (carga E5RT en caliente de 1,04 s) |
| Estabilidad EOT en ventanas de 6 s | 0/132 (0,0 %) bucles de repetición |
| Detección de idioma `<|sot|>` (SK/CS/EN) | 100,0 % (45/45) |
| `noSpeechProb` mediano con +72 hotwords | 0,943 (93,3 % de rechazo de no voz) |
| WER ITN, comandos v3 no vistos (sk) | 5,60 % |
| WER ITN, comandos v3 no vistos (cs) | 6,38 % |
| WER ITN, comandos v3 no vistos (en) | 3,74 % |
| WER ITN, ruido 5–9 dB SNR (sk) | 8,70 % |
| WER ITN, ruido 5–9 dB SNR (cs) | 6,67 % |
| WER ITN, ruido 5–9 dB SNR (en) | 8,62 % |

No se han publicado comparativas con MMLU, HumanEval, GSM8K ni otros benchmarks estándar de texto, pues el modelo es ASR.

## Requisitos de hardware

- Ejecución exclusiva o preferente en Apple Neural Engine (dispositivos Apple: iPhone, Apple Watch, Apple Silicon).
- Bundle físico de 794,0 MB en disco; la memoria en ejecución no está detallada.
- El encoder (`enc_6s`/`dec_6s`) requiere precarga en caliente de 1,04 s en E5RT; los buckets de 12 s y 30 s se cargan de forma perezosa.
- No cabe en GPU consumer NVIDIA ni en entornos CUDA: el formato `.mlmodelc` está orientado a CoreML y ANE.
- Opciones de despliegue: CoreML en iOS, watchOS y macOS; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia mediana de 73,7 ms por ventana de 6 s en ANE; el throughput no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI whisper-large-v3-turbo-czsk-v3-coreml | no disponible (bundle 794 MB) | 6/12/30 s | WER 5,60 % sk / 6,38 % cs / 3,74 % en (comandos) | MIT | Hugging Face (CoreML/ANE) |
| BuboAI/whisper-large-v3-turbo-czsk-v3 (modelo base) | no disponible | ventana Whisper large-v3-turbo | no disponible | no disponible | Hugging Face |
| OpenAI Whisper large-v3-turbo | ~809 M (referencia) | 30 s | no comparado en la información | MIT (referencia) | openai/whisper |

Los datos de los modelos comparables no están disponibles en la información proporcionada; solo se confirma la relación de finetune con el modelo base.

## Limitaciones y advertencias

- Solo cubre tres idiomas (sk, cs, en); no está diseñado para otros.
- El formato CoreML `.mlmodelc` limita el despliegue a entornos Apple; no es portable a CUDA ni a servidores Linux.
- No se documentan sesgos conocidos; el riesgo de alucinación en ASR y comandos de voz existe, aunque la métrica de bucles de repetición es 0/132 en ventanas de 6 s.
- La licencia MIT permite uso comercial, pero conviene revisar obligaciones de atribución del modelo base Whisper.
- Uso seguro con pantalla bloqueada solo en el ecosistema Apple descrito; otros escenarios no están verificados.
- El modelo tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/whisper-large-v3-turbo-czsk-v3-coreml
- Modelo base: https://huggingface.co/BuboAI/whisper-large-v3-turbo-czsk-v3
- Repositorio de OpenAI Whisper (referencia del modelo original): no disponible en la información proporcionada.
