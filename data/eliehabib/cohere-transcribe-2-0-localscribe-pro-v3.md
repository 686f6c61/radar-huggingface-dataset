# eliehabib/cohere-transcribe-2.0-localscribe-pro-v3

## Resumen

Local Scribe Pro v3 es un paquete de reconocimiento automático del habla (ASR) empaquetado para Apple Silicon con aceleración Metal, derivado de `CohereLabs/cohere-transcribe-2.0` (licencia Apache 2.0) y publicado por el usuario `eliehabib` para la aplicación Local Scribe. El bundle ocupa 961 MB e incluye `weights.bin`, `index.json`, `vocab.json` y un directorio `align/` con cabezales nativos de temporización a nivel de palabra.

La aportación principal de esta versión Pro v3 es la adaptación al árabe multi-dialectal y al cambio de código árabe-inglés (code-switching), realizada sobre el codificador superior y el decodificador del modelo base. Según la model card, esta adaptación se hizo exclusivamente con corpus de habla con licencias comercialmente permisivas (CC-BY-SA-4.0, MIT, CC-BY-4.0) y preserva la precisión en los 14 idiomas del modelo original, así como la alineación exacta de timestamps por palabra.

Es relevante porque combina dos cosas poco frecuentes en ASR open source: inferencia local en hardware de consumo de Apple (sin GPU dedicada) y cobertura de dialectos árabes con cambio de código, un caso tradicionalmente mal resuelto por los modelos multilingües genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `CohereLabs/cohere-transcribe-2.0`; la model card menciona codificador y decodificador, sin detallar el tipo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el bundle se distribuye como `weights.bin` en formato propietario Local Scribe v3) |
| Idiomas soportados | 14: ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko |
| Licencia | Apache 2.0 (modelo base); bundle derivado bajo Apache 2.0 |
| Formato de pesos | Local Scribe v3 on-device Metal bundle (`weights.bin`, `index.json`, `vocab.json`, `align/`) |
| Tamano del bundle | 961 MB (tamano del repo en Hugging Face: 1.0 GB) |
| Pipeline | automatic-speech-recognition |
| Hardware objetivo | Apple Silicon con Metal |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-2.0`; únicamente indica que la adaptación de Pro v3 se aplicó «across the upper encoder and decoder», es decir, sobre las capas superiores del codificador y sobre el decodificador. El bundle incluye además cabezales nativos de temporización a nivel de palabra (`align/`), lo que permite obtener timestamps exactos por palabra sin post-procesado externo.

El ajuste se realizó exclusivamente sobre corpus de habla con licencias permisivas para uso comercial: `marioraafat10/arzen-clean` (CC-BY-SA-4.0), `ismaeeelxd/Egyptian-Arabic-Lectures` (MIT), `MohamedRashad/MASC-Arabic` (CC-BY-4.0), `mohammedaly22/lahgtna-levantine-tts` (CC-BY-4.0) y `google/fleurs` en los subconjuntos `ar_eg` y `en_us` (CC-BY-4.0). No se indica el número de tokens, horas de audio ni si hubo etapas de RLHF o DPO. La evaluación se realizó con la opción `--beam-rescore`, lo que sugiere un decodificador con búsqueda por haz y re-puntuación, aunque la model card no detalla el procedimiento.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas: árabe, inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, vietnamita, chino, japonés y coreano.
- Adaptación específica a árabe multi-dialectal: árabe estándar moderno (MSA), dialecto del Golfo (UAE), egipcio, levantino y mezclas.
- Cambio de código árabe-inglés (code-switching), con modos `ArzEn-ar` y `ArzEn-auto`.
- Temporización a nivel de palabra mediante cabezales de alineación nativos (`align/`).
- Ejecución local en Apple Silicon con Metal, sin dependencia de servicios en la nube.
- No se mencionan capacidades de visión, audio generativo, tool calling, agentes ni modo de razonamiento; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en árabe dialectal: el modelo cubre MSA, egipcio, del Golfo y levantino, y puede procesar audio localmente en un Mac sin enviar datos a terceros, algo relevante para contenido confidencial.
- Subtitulado con sincronización por palabra: los cabezales de `align/` permiten generar subtítulos SRT/VTT con marcas de tiempo precisas por palabra, útiles para edición de vídeo y accesibilidad.
- Transcripción de contenido con code-switching árabe-inglés: en grabaciones donde el hablante alterna entre árabe e inglés dentro de la misma frase (habitual en entornos técnicos y académicos), el modo `ArzEn-auto` reduce el WER del 23,11 % al 9,82 % frente a Pro v2.
- Dictado y notas de voz en aplicaciones de escritorio para macOS: el bundle de 961 MB cabe en un Mac con Apple Silicon y se ejecuta por Metal, lo que permite integrarlo en apps nativas de productividad.
- Indexación y búsqueda de archivos de audio: combinando la transcripción con los timestamps por palabra se pueden construir índices buscables de podcasts, clases o archivos de atención al cliente.
- Pipeline de análisis de llamadas en centros de contacto: transcripción local de llamadas en árabe e inglés para extracción posterior de métricas o palabras clave, sin exponer el audio a APIs externas.
- Investigación en ASR dialectal: la model card documenta los corpus de entrenamiento y las métricas por dialecto, lo que facilita reproducir o extender la adaptación a otros dialectos árabes.

## Benchmarks y rendimiento

Resultados publicados en la model card con `--beam-rescore` (métricas de error, presumiblemente WER; la model card no especifica la métrica exacta):

| Slice | Pro v2 | Pro v3 | Delta |
|---|---:|---:|---:|
| AR-8 Pooled (11.800 palabras) | 20,88 % | 14,75 % | -6,13 pp |
| AR-7 Dialect & Code-Switch (9.916 palabras) | 24,24 % | 17,03 % | -7,21 pp |
| FLEURS-ar (MSA) | 3,18 % | 2,71 % | -0,47 pp |
| UAE-ar (Gulf) | 41,86 % | 39,56 % | -2,30 pp |
| Egypt-ar | 30,51 % | 28,80 % | -1,71 pp |
| Mixed-ar | 25,95 % | 19,56 % | -6,39 pp |
| ArzEn-ar (Code-Switch) | 23,31 % | 9,92 % | -13,39 pp |
| ArzEn-auto (Code-Switch) | 23,11 % | 9,82 % | -13,29 pp |
| FLEURS-en | 2,93 % | 2,89 % | -0,04 pp |
| FLEURS-fr (unseen) | 3,54 % | 3,35 % | -0,19 pp |
| Media de los 13 idiomas no árabes | — | — | +0,09 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es exclusivamente de reconocimiento del habla.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle pesa 961 MB, por lo que se necesita aproximadamente 1-2 GB de memoria unificada en Apple Silicon, según el runtime y el tamaño del búfer de audio.
- GPU recomendadas: Apple Silicon con soporte Metal (series M1, M2, M3 y superiores). No se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en consumer GPU: sí, en equipos Apple Silicon de gama de entrada; no hay información sobre GPUs de consumo x86.
- Opciones de despliegue: el formato es un bundle propietario de Local Scribe v3 para Metal; no se mencionan vLLM, llama.cpp, Ollama ni TGI. La integración se realiza a través de la aplicación Local Scribe (localscribe.app).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Local Scribe Pro v3 | no disponible | no disponible | WER 14,75 % en AR-8 Pooled; 2,89 % en FLEURS-en | Apache 2.0 | Bundle Metal para Apple Silicon en Hugging Face |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base en Hugging Face |
| Whisper (OpenAI) | no disponible | no disponible | no disponible | MIT (según variante; no verificado en la información) | Disponible en múltiples formatos |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas como Whisper o otros modelos ASR multilingües.

## Limitaciones y advertencias

- El rendimiento en dialectos árabes sigue siendo desigual: el WER en UAE-ar (Gulf) es del 39,56 % y en Egypt-ar del 28,80 %, muy por encima del 2,71 % en MSA (FLEURS-ar). No es adecuado para producción en esos dialectos sin revisión humana.
- La adaptación se realizó sobre corpus de habla con licencias permisivas; no se documenta el tamaño ni la composición completa, lo que limita la reproducibilidad.
- El bundle está empaquetado en un formato propietario de Local Scribe v3 para Metal; no es directamente cargable en frameworks estándar como transformers, vLLM o llama.cpp.
- No se especifican sesgos conocidos, riesgos de alucinación en transcripción ni limitaciones de longitud de contexto (duración máxima de audio).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los corpus de entrenamiento tienen sus propias atribuciones (CC-BY-SA-4.0, CC-BY-4.0, MIT) que deben respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se han publicado datos de latencia, throughput ni requisitos mínimos de memoria verificados.

## Enlaces

- Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-v3
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Aplicación Local Scribe: https://localscribe.app
- Dataset `marioraafat10/arzen-clean`: https://huggingface.co/datasets/marioraafat10/arzen-clean
- Dataset `ismaeeelxd/Egyptian-Arabic-Lectures`: https://huggingface.co/datasets/ismaeeelxd/Egyptian-Arabic-Lectures
- Dataset `MohamedRashad/MASC-Arabic`: https://huggingface.co/datasets/MohamedRashad/MASC-Arabic
- Dataset `mohammedaly22/lahgtna-levantine-tts`: https://huggingface.co/datasets/mohammedaly22/lahgtna-levantine-tts
- Dataset `google/fleurs`: https://huggingface.co/datasets/google/fleurs
