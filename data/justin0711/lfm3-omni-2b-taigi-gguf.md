# justin0711/LFM3-Omni-2B-Taigi-GGUF

## Resumen

LFM3-Omni-2B-Taigi-GGUF es la version cuantizada en formato GGUF del modelo multimodal LFM3-Omni-2B-Taigi, un ajuste fino de LiquidAI/LFM3-Omni-2B orientado a reconocimiento automatico del habla (ASR) y sintesis de voz (TTS) en taigi (hokkien taiwanes, codigo de idioma `nan`), con soporte adicional de chino tradicional e ingles. El modelo base pertenece a la familia LFM3-Omni de Liquid AI, con 1.728.801.600 parametros y arquitectura multimodal any-to-any que combina codificadores de audio y vision con un modelo de lenguaje.

El repositorio publica 19 archivos GGUF: 12 cuantizaciones del modelo principal (desde BF16/F16 hasta Q2_K) y 7 variantes del proyector multimodal `mmproj`, que empaqueta el codificador de audio `lfm3a`, el Depthformer, el vocoder de 24 kHz `lfm3a_gen` y el proyector visual `lfm3vl`. Su relevancia actual radica en que permite ejecutar en CPU o GPU local, mediante `llama.cpp` (version b11960 o superior), un pipeline completo de voz a voz en taigi, un idioma con escasa cobertura en los modelos multimodales open source.

El autor es `justin0711`, que parte de su propio modelo `LFM3-Omni-2B-Taigi` (a su vez derivado de `LFM3-Omni-2B-TW` y de `LiquidAI/LFM3-Omni-2B`) y lo distribuye bajo licencia `lfm1.0` con el pipeline `any-to-any`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any basada en LFM3-Omni (modelo de lenguaje + codificador de audio `lfm3a`, Depthformer, vocoder de 24 kHz `lfm3a_gen` y proyector visual `lfm3vl`) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_M, Q2_K (modelo principal); BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 (mmproj) |
| Idiomas soportados | `nan` (taigi / hokkien taiwanes), `zh` (chino tradicional), `en` |
| Licencia | lfm1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (19 archivos; tamano total del repo 22.5 GB) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada de `justin0711/LFM3-Omni-2B-Taigi`, un ajuste fino de `LiquidAI/LFM3-Omni-2B` realizado para ASR puro y TTS de doble timbre (voz femenina y masculina) en taigi. La arquitectura subyacente es la de LFM3-Omni, de tipo multimodal any-to-any: un modelo de lenguaje de 1.728.801.600 parametros acompanado de un codificador de audio `lfm3a`, un Depthformer, un vocoder de 24 kHz `lfm3a_gen` y un proyector visual `lfm3vl`. En la distribucion GGUF, el modelo principal y el proyector multimodal se separan en archivos distintos que deben cargarse conjuntamente para las tareas de voz.

Los datos de entrenamiento mencionados en la model card son dos conjuntos de audio en hokkien: `adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample` y `ceciliayl/SuiSiann_raw_tone`, ambos orientados a ASR en taigi con representacion de tonos. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset ni la existencia de fases de RLHF o DPO. El modelo se declara explicitamente como no razonador (non-reasoning), y la model card recomienda ejecutarlo con `--reasoning off` y `--temp 0` en modo texto y servidor.

Como innovacion practica, la cuantizacion GGUF integra en los metadatos la plantilla de chat de TTS (`tokenizer.chat_template.tts`) y los parametros de muestreo de audio por defecto (temperatura 0.4, penalizacion de repeticion 1.2), de modo que `llama-tts` y `llama-server` pueden sintetizar voz sin configuracion adicional.

## Capacidades

- Generacion de texto en taigi, chino tradicional e ingles, con soporte de conversacion multi-turno.
- Reconocimiento automatico del habla (ASR) en taigi, activado mediante el prompt de sistema `Perform ASR in Taiwanese Hokkien.` y la marca de medio `<__media__>`.
- Sintesis de voz (TTS) en taigi a 24 kHz en formato WAV, con dos timbres seleccionables (`--tts-voice female` y `--tts-voice male`).
- Conversacion de voz a voz en tiempo real mediante `llama-server` (endpoints `/tts`, `/v1/audio/speech` y `/v1/realtime`), con soporte de tool calling segun la model card.
- Comprension de imagenes a traves del proyector visual `lfm3vl` incluido en el archivo `mmproj`.
- Capacidad any-to-any: entrada y salida combinando texto, audio e imagen.
- No dispone de modo de razonamiento explicito; la model card indica que es un modelo non-reasoning.

## Casos de uso

- Reconocimiento de voz en taigi para transcripcion de audio: cargando el modelo principal junto con `mmproj-Q8_0` y el prompt de sistema de ASR, se pueden transcribir grabaciones en hokkien taiwanes a texto en chino tradicional, util para archivos orales o subtitulado.
- Sintesis de voz en taigi para accesibilidad y contenidos: `llama-tts` permite generar locuciones de 24 kHz con voz masculina o femenina a partir de frases cortas en taigi, adecuado para audiolibros, avisos o materiales educativos en un idioma con pocos recursos TTS.
- Asistente conversacional de voz a voz en local: `llama-server` expone `/v1/realtime` y `/tts`, permitiendo construir un asistente que escucha taigi, razona en texto y responde con voz sintetizada, todo en una maquina sin conexion a la nube.
- Despliegue en dispositivos de bajos recursos: la combinacion `Q4_0` del modelo principal y `Q4_0` del `mmproj` ocupa aproximadamente 1,2 GB, lo que permite ejecutar ASR y TTS en moviles o mini-PC con CPU ARM.
- Traduccion y mediacion linguistica entre taigi, chino tradicional e ingles: el modelo puede recibir audio en taigi, transcribirlo y reformular la respuesta en chino o ingles, util en atencion publica o servicios turisticos en Taiwan.
- Integracion en pipelines de investigacion linguistica: la cuantizacion GGUF y la compatibilidad con `llama.cpp` facilitan la evaluacion reproducible de ASR en hokkien con distintos niveles de cuantizacion (Q8_0 frente a Q4_K_M) para medir el impacto en la precision de tonos y caracteres.
- Prototipado de aplicaciones multimodales con imagen y audio: al incluir `lfm3vl`, se pueden construir demos que reciben una imagen y una pregunta hablada en taigi y devuelven una respuesta hablada, sin salir del ecosistema `llama.cpp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,70 GiB (Q2_K) y 3,23 GiB (BF16/F16) para el modelo principal; el `mmproj` anade entre 0,25 GiB (Q4_0) y 0,88 GiB (BF16/F16). La combinacion recomendada Q4_K_M + mmproj Q8_0 suma aproximadamente 1,5 GB.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible. Por tamano, el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060 o superiores) y tambien en A100, H100 o L40S para despliegues de servidor.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M o inferiores y el `mmproj` en Q8_0 o Q4_0.
- Opciones de despliegue: `llama.cpp` version b11960 (v0.8.0) o superior, con los binarios `llama-server`, `llama-tts` y `llama-cli`. La model card advierte de que LM Studio, Ollama y versiones antiguas de `llama.cpp` no soportan la salida de voz end-to-end porque no integran la ruta del codec `LFM3A_GEN`.
- Latencia y throughput estimados: no disponible. La model card solo indica que Q4_0 es la cuantizacion mas rapida en ARM y CPU pura, y que Q8_0 es la de mayor calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| LFM3-Omni-2B-Taigi-GGUF (este) | 1.728.801.600 | no disponible | nan, zh, en | lfm1.0 | GGUF | ASR y TTS en taigi, multimodal |
| LiquidAI/LFM3-Omni-2B | no disponible | no disponible | no disponible | lfm1.0 | no disponible | Modelo base original de Liquid AI, sin ajuste en taigi |
| justin0711/LFM3-Omni-2B-Taigi | no disponible | no disponible | nan, zh, en | lfm1.0 | no disponible | Version sin cuantizar del mismo ajuste |
| justin0711/LFM3-Omni-2B-TW | no disponible | no disponible | no disponible | lfm1.0 | no disponible | Ajuste previo orientado a chino tradicional de Taiwan |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado con datasets concretos de hokkien taiwanes, el rendimiento fuera de ese dominio linguistico puede degradarse.
- Riesgo de alucinacion: no se cuantifica; como modelo de 1,7 mil millones de parametros sin fase de razonamiento, la generacion de texto libre puede ser menos fiable que en modelos mayores.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el soporte multilingue se limita a `nan`, `zh` y `en`, y el TTS recomienda frases de 20 caracteres o menos por entrada.
- Restricciones de licencia: la licencia `lfm1.0` (etiquetada como `other` en el Hub) debe revisarse antes de cualquier uso comercial; no se detallan sus terminos en la informacion disponible.
- Compatibilidad estricta: requiere `llama.cpp` b11960 o superior; versiones anteriores, LM Studio y Ollama no soportan la salida de voz end-to-end.
- Carga obligatoria del `mmproj`: sin el archivo `mmproj` correspondiente no funcionan ni el ASR ni el TTS ni la comprension visual.
- Cuantizaciones extremas: Q3_K_M y Q2_K degradan la identificacion de caracteres y tonos en taigi; la model card desaconseja Q2_K para conversacion diaria.
- Modo no razonador: debe ejecutarse con `--reasoning off` y `--temp 0` en modo texto y servidor para evitar comportamientos no deseados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi-GGUF
- Modelo base sin cuantizar: https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi
- Ajuste previo en chino tradicional de Taiwan: https://huggingface.co/justin0711/LFM3-Omni-2B-TW
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Dataset de ASR en hokkien: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample
- Dataset de tonos en hokkien: https://huggingface.co/datasets/ceciliayl/SuiSiann_raw_tone
