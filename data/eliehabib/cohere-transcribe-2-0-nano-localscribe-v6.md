# eliehabib/cohere-transcribe-2.0-nano-localscribe-v6

## Resumen
Local Scribe Nano (v6) es un paquete de reconocimiento automático del habla (ASR) preempaquetado en formato Apple Silicon Metal, derivado del modelo `CohereLabs/cohere-transcribe-2.0-nano` bajo licencia Apache 2.0. Lo publica el usuario `eliehabib` en Hugging Face como parte del proyecto Local Scribe (`localscribe.app`), con el objetivo de ejecutar transcripción multilingüe de baja latencia directamente en hardware Apple con aceleración Metal, sin depender de servicios en la nube.

El paquete redistribuye los pesos del modelo base en un formato propio (`weights.bin`, `index.json`, `vocab.json`) con un tamaño de bundle de 191 MB, e incluye un adaptador LoRA opcional para sesgo de contexto bilingüe inglés/árabe. Esta versión v6 corrige defectos de entrenamiento de la v5 (separadores de triple espacio literales, inversiones cronológicas de frases bilingües y bucles de duplicación) manteniendo intactos a nivel de bit los tensores del codificador y del frontend respecto a la v4, lo que preserva la compatibilidad con la cabeza de marcas temporales a nivel de palabra.

La relevancia actual radica en dos factores: cubre 14 idiomas incluyendo árabe con cambio de código (code-switching) y mantiene un conjunto de pruebas de liberación (72 de 72 verificaciones sobre FLEURS de 14 idiomas más árabe) sin regresiones frente a versiones anteriores. El repo tiene 0 descargas y 0 likes en el momento de la ficha, y el modelo fue creado el 2027-01-01.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible de forma explícita; el modelo base es un modelo de reconocimiento automático del habla tipo encoder-decoder (se citan "encoder/frontend tensors" y "decoder LoRA") |
| Parámetros totales | No disponible (tamaño del repo: 0,2 GB; bundle de pesos: 191 MB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en formato propio `weights.bin`; no se documenta cuantización) |
| Idiomas soportados | ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle propietario Local Scribe (`weights.bin`, `index.json`, `vocab.json`); LoRA sidecar `context_lora/{adapter.json, adapter.bin}` |
| Modalidad | Speech-to-text (pipeline `automatic-speech-recognition`) |
| Plataforma objetivo | Apple Silicon con Metal |
| Modelo base | `CohereLabs/cohere-transcribe-2.0-nano` |

## Arquitectura y entrenamiento
El modelo se construye sobre los pesos de Nano v4 y aplica una pasada de calibración únicamente sobre el decodificador: una época de LoRA en el decodificador (`r=32`) con anclaje KL más calibración del embedding `<|unklang|>`, manteniendo los 952 tensores no correspondientes al decodificador (encoder y frontend) idénticos bit a bit. Esta decisión de diseño preserva la compatibilidad con la cabeza de marcas temporales por palabra del modelo original.

Los datos de entrenamiento incluyen `google/fleurs` (14 idiomas, clips cortos y completos, CC-BY-4.0), el AMI Meeting Corpus (solo reuniones de entrenamiento disjuntas; todas las reuniones de test excluidas, CC-BY-4.0), `marioraafat10/arzen-clean` (CC-BY-SA-4.0), y datasets heredados de Nano v4 como `espnet/yodas`, `facebook/omnilingual-asr-corpus`, `MohamedRashad/MASC-Arabic` e `ismaeeelxd/Egyptian-Arabic-Lectures`. Se añadieron 1.400 pares conformer-encoded multi-frase simétricos de audio real (`ar+en`, `en+ar`, `ar+eu`, `eu+ar`, `en+eu`, `eu+en`, `en+as`, `ar+ar`), tokenizados una sola vez como cadenas únicas. No se documenta el uso de RLHF ni DPO.

| Métrica (Auto salvo indicación) | Nano v4 | Nano v5 | Nano v6 |
|---|---:|---:|---:|
| Clips con triple espacio literal (1.974 replay + 2.788 release) | 0 | 102 | 0 |
| Inversiones cronológicas de frases bilingües (1.974 replay) | 0 | 13 | 0 |
| WER bilingüe unido: `en_ar` / `xx_ar` / `say_ea` | 17,33 % / 13,83 % / 14,26 % | 32,76 % / 35,95 % / 32,04 % | 16,89 % / 14,18 % / 0,18 % |
| WER bilingüe unido: `ami_eu` / `ami_as` / `ami_ar` | 40,22 % / 42,40 % / 32,37 % | 38,30 % / 46,49 % / 34,89 % | 22,61 % / 23,85 % / 27,69 % |
| Árabe espurio en turnos cortos de inglés no vistos (AMI TS3007, 514 clips) | 160 / 514 (31,13 %) | 19 / 514 (3,70 %) | 18 / 514 (3,50 %) |
| Árabe espurio en turnos cortos no árabes (12 idiomas, 720 clips) | 116 / 720 (16,11 %) | 45 / 720 (6,25 %) | 37 / 720 (5,14 %) |
| Puertas oficiales FLEURS 14 idiomas + árabe release | 72 / 72 pass | 72 / 72 pass | 72 / 72 pass |

## Capacidades
- Reconocimiento automático del habla multilingüe en 14 idiomas (ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko).
- Manejo de cambio de código (code-switching) árabe-inglés y otras combinaciones bilingües (árabe-euskera, inglés-euskera, inglés-asturiano según la nomenclatura `ar`, `en`, `eu`, `as` de los pares de entrenamiento).
- Modo Auto basado en el token `<|unklang|>` para detectar el idioma sin especificarlo.
- Calibración del script árabe en enunciados cortos mediante el embedding `<|unklang|>`.
- Compatibilidad con la cabeza de marcas temporales por palabra heredada del modelo base (tensores encoder/frontend intactos).
- Adaptador LoRA opcional de sesgo de contexto con soporte de `<|clean|>` y sesgo bilingüe inglés/árabe, vinculado al SHA-256 de `weights.bin`.
- No se documenta soporte de tool calling, capacidades de agente, razonamiento multi-paso, visión, audio de entrada como texto, ni thinking mode.

## Casos de uso
- Transcripción local en macOS sobre Apple Silicon: el bundle Metal permite ejecutar ASR sin conexión en equipos con chip M1/M2/M3, evitando enviar audio sensible a servicios en la nube; el tamaño de 191 MB lo hace viable incluso en portátiles con poca memoria unificada.
- Reuniones bilingües árabe-inglés: el entrenamiento específico con pares `ar+en`/`en+ar` y el LoRA de contexto bilingüe permiten transcribir sesiones mixtas con menos errores de conmutación que la v5 (WER bilingüe unido `en_ar` del 16,89 % frente al 32,76 % de v5).
- Actas de reuniones en inglés con audio tipo AMI: la métrica `ami_as` pasa de 46,49 % a 23,85 %, lo que lo hace adecuado para transcripción de reuniones con vocabulario y estructura conversacional realistas.
- Subtitulado con marcas temporales por palabra: la preservación bit a bit de la cabeza de timestamps del encoder permite generar subtítulos sincronizados sin reentrenar esa componente.
- Aplicaciones de dictado en 14 idiomas: el modo Auto con `<|unklang|>` evita que el usuario declare el idioma, útil en productos de escritorio multilingües con detección automática.
- Bias de vocabulario en dominios concretos: el LoRA opcional con `<|clean|>` y sesgo de contexto EN/AR permite corregir términos específicos (por ejemplo, jerga técnica o nombres propios) sin reentrenar el modelo base.
- Evaluación de pipelines ASR: el conjunto de pruebas de liberación (72/72 pass en FLEURS + árabe) sirve como referencia reproducible para comparar regresiones entre versiones.

## Benchmarks y rendimiento
Los únicos datos de benchmark publicados en la información disponible son las métricas de regresión frente a Nano v4 y v5 mostradas en la sección de arquitectura y entrenamiento: WER bilingüe unido (`en_ar` 16,89 %, `xx_ar` 14,18 %, `say_ea` 0,18 %, `ami_eu` 22,61 %, `ami_as` 23,85 %, `ami_ar` 27,69 %), tasa de árabe espurio en 17,45 %… (3,50 % y 5,14 % en los conjuntos de evaluación citados), y 72/72 pruebas superadas en FLEURS de 14 idiomas más árabe. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otros estándares de NLP, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el bundle de pesos ocupa 191 MB y el repo completo 0,2 GB, lo que implica un consumo de memoria del orden de centenares de MB en inferencia de precisión sin cuantizar.
- GPU recomendadas: no hay GPU discretas recomendadas en la información disponible; el objetivo declarado es Apple Silicon con Metal (etiquetas `apple-silicon`, `metal`).
- Cabe en CPU/GPU consumer: sí, por tamaño; el formato está diseñado para chips Apple (M-series), no se documenta compatibilidad con GPUs NVIDIA ni ROCm.
- Opciones de despliegue: Local Scribe (`localscribe.app`) como vía principal de ejecución del bundle; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato de pesos (`weights.bin`) es propietario y específico de Metal.
- Latencia y throughput: no disponibles en la información proporcionada.
- Espacio en disco: 191 MB para el bundle más 6,95 MB para el adaptador LoRA opcional de contexto.

## Comparativa con modelos similares

| Modelo | Plataforma | Idiomas | Tamaño de pesos | Licencia | Estado en la ficha |
|---|---|---|---|---|---|
| Local Scribe Nano v6 (este) | Apple Silicon Metal | 14 (incl. árabe) | 191 MB | Apache 2.0 | Repo con 0 descargas y 0 likes; v6 publicado |
| Cohere Transcribe 2.0 Nano (base) | No especificado en la ficha | No disponible explícitamente, aunque hereda los del linaje | No disponible | Apache 2.0 | Modelo base original |
| Local Scribe Nano v5 | Apple Silicon Metal | 14 | 191 MB | Apache 2.0 | Versión anterior con defectos de triple espacio y WER bilingüe peor |
| Local Scribe Nano v4 | Apple Silicon Metal | 14 | 191 MB | Apache 2.0 | Versión base de la v6, sin calibración `unklang` corta |

## Limitaciones y advertencias
- Sesgos y regresiones conocidas: aunque la v6 corrige los defectos de la v5, persiste una tasa de árabe espurio del 3,50 % en 514 clips cortos de inglés no vistos (AMI TS3007) y del 5,14 % en 720 clips cortos no árabes de 12 idiomas.
- Riesgo de alucinación en ASR: los bucles de duplicación y la inserción de texto en silencios son riesgos propios de modelos decoder-only de ASR; la v6 los reduce pero no se documenta una erradicación total más allá de los conjuntos de prueba citados.
- Restricción de licencia: aunque la licencia del repo es Apache 2.0, los datasets de entrenamiento incluyen `marioraafat10/arzen-clean` bajo CC-BY-SA-4.0 y `espnet/yodas`, `facebook/omnilingual-asr-corpus`, `MohamedRashad/MASC-Arabic` e `ismaeeelxd/Egyptian-Arabic-Lectures` heredados de la v4; conviene verificar las implicaciones de atribución y share-alike antes de uso comercial.
- Dependencia de plataforma: el formato de pesos no es estándar (no hay safetensors ni GGUF), por lo que la portabilidad a otros runtimes o GPUs queda limitada al ecosistema Local Scribe y Metal.
- Restricciones de contexto e idioma: la longitud de contexto no se publica; puede haber límites en grabaciones largas que habría que validar empíricamente.
- Caveat de producción: el repo tiene 0 descargas y 0 likes; el modelo base `CohereLabs/cohere-transcribe-2.0-nano` no está validado en la ficha con benchmarks independientes, y el adaptador LoRA de contexto está vinculado al SHA-256 de `weights.bin`, por lo que cualquier nueva versión de pesos invalidará el sidecar.
- No se documenta el uso de RLHF ni de evaluaciones de toxicidad, sesgo demográfico o sesgo de acento, lo que aumenta la incertidumbre en despliegues sobre poblaciones no representadas en FLEURS o AMI.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-nano-localscribe-v6
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Aplicación Local Scribe: https://localscribe.app
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Datasets citados: `google/fleurs`, `marioraafat10/arzen-clean`, `espnet/yodas`, `facebook/omnilingual-asr-corpus`, `MohamedRashad/MASC-Arabic`, `ismaeeelxd/Egyptian-Arabic-Lectures` (enрез un Hugging Face)
