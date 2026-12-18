# Jugan1996/Qwen3-Omni-30B-A3B-WarpBit-T1.5

## Resumen

Qwen3-Omni-30B-A3B-WarpBit-T1.5 es una version cuantizada del modelo multimodal Qwen/Qwen3-Omni-30B-A3B-Instruct, publicada por el usuario Jugan1996. Se trata de un modelo any-to-any que acepta texto y audio de entrada y produce texto y voz sintetizada a 24 kHz, construido sobre una arquitectura MoE con un Thinker de 48 capas y 128 expertos enrutados y un Talker de 20 capas y 128 expertos orientado a generacion de habla.

La relevancia de esta ficha radica en la politica de cuantizacion heterogenea WarpBit v0.6, disenada para comprimir la pila completa de 35,26 B de parametros hasta 9,203 GiB en disco (frente a 65,69 GiB en BF16) manteniendo la sintesis de voz funcional en una unica GPU de consumo RTX 3060 de 12 GB sin offload a CPU, sin datos de calibracion y sin destilacion. El modelo base hereda capacidades de Qwen3-Omni: interaccion por texto en 119 idiomas, comprension de voz en 19 idiomas y generacion de voz en 10 idiomas, aunque esta build cuantizada solo se ha verificado de extremo a extremo en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Omni MoE (Thinker 48L x 128E + Talker 20L x 128E + AudioTower + Visual + CodePredictor + Code2Wav) |
| Parametros totales | 35,26 B (pila omni completa) |
| Parametros activos | no disponible en la model card (el nombre A3B sugiere ~3 B activos, dato no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.6 heterogenea: 1,50 b/w (expertos Thinker), 2,00 b/w (expertos Talker), 4,125 b/w (atencion/embeddings/encoder), BF16 sin perdida (alineacion Talker, CodePredictor, Code2Wav) |
| Idiomas soportados | en, zh (verificados en esta build); el modelo base declara 119 idiomas de texto, 19 de comprension de voz y 10 de generacion de voz |
| Licencia | Apache-2.0 (pesos); runtime AGPL-3.0 / comercial segun el repositorio WarpBit |
| Formato de pesos | safetensors (3 shards, 9,203 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-Omni, un sistema multimodal compuesto por cinco etapas: AudioTower para ASR, Thinker como nucleo MoE de razonamiento multimodal (48 capas, 128 expertos enrutados, 28,99 B de parametros), Talker como MoE de habla (20 capas, 128 expertos, 3,02 B), CodePredictor y Code2Wav como vocoder de 24 kHz. El AudioTower del modelo base se entreno sobre 20 millones de horas de audio y la generacion de habla usa multi-codebook a 12,5 Hz.

La cuantizacion WarpBit v0.6 aplica una politica de cuatro niveles con asignacion de precision minima segura por modulo, sin datos de calibracion ni destilacion. Los expertos del Thinker se cuantizan a 1,50 b/w (F2-FastReg con F2-Chirp y clave de 384 B, 8,86 dB de SQNR); los expertos del Talker a 2,00 b/w (11,82 dB de SQNR); atencion, embeddings, LM head, AudioTower y Visual a 4,125 b/w (H4-Chirp con INT4 optimizado por MSE, 19,84 dB de SQNR); y las capas de alineacion del Talker, CodePredictor y Code2Wav se conservan en BF16 nativo sin perdida. La model card justifica este ultimo punto por la existencia de valores atipicos de hasta 23 sigma en text_projection, hidden_projection, self_attn, codec_embedding y code_predictor del Talker, que controlan el enganche de fase fonema-codec; cuantizarlos a 4 bits o bajar los expertos a 1,50 b/w provoca fallos de EOS y bucles.

## Capacidades

- Generacion de texto y razonamiento multimodal con el Thinker MoE.
- Comprension de audio y reconocimiento automatico de habla (ASR) mediante AudioTower.
- Sintesis de voz a 24 kHz con voces Chelsie, Ethan y Aiden.
- Interaccion speech-to-speech de extremo a extremo.
- Procesamiento de entrada visual (modulo Visual incluido en la pila).
- Capacidades multilingues heredadas del base: 119 idiomas de texto, 19 de comprension de voz, 10 de generacion de voz (verificadas en esta build solo en en y zh).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso

- Asistente de voz en tiempo real en local: el modelo ejecuta ASR, razonamiento y TTS en una sola GPU de 12 GB, lo que permite desplegar un asistente speech-to-speech sin depender de la nube ni de offload a CPU.
- Transcripcion y respuesta hablada en ingles y chino: util para atencion al cliente bilingue en entornos con requisitos de privacidad, aprovechando el AudioTower y el Talker en la misma pila.
- Prototipado de agentes conversacionales en hardware de consumo: con 9,36 GiB de VRAM residente y 23,04 tok/s en decodificacion B=1, es viable iterar sobre prompts y flujos de dialogo en una RTX 3060.
- Verificacion de pipelines de cuantizacion: la build sirve como referencia reproducible de la politica WarpBit v0.6 con metricas publicadas (PPL de WikiText-2, CER, RTF) para comparar estrategias de compresion en modelos omni.
- Generacion de voz sintetizada para contenido en chino: la model card reporta 0,00 % CER en la verificacion round-trip de AudioTower con 40/40 caracteres exactos y terminacion EOS limpia, adecuado para narracion o doblaje automatizado.
- Evaluacion de despliegue en ROCm y GPUs de consumo: los tags incluyen rocm y edge-deployment, por lo que el modelo es candidato para probar inferencia omni en estaciones de trabajo con GPU AMD o NVIDIA de gama media.
- Investigacion sobre cuantizacion extrema de MoE: los datos de SQNR por nivel (8,86 / 11,82 / 19,84 dB) y el analisis de valores atipicos de 23 sigma aportan material para estudiar el impacto de la precision en capas de alineacion de habla.

## Benchmarks y rendimiento

Resultados medidos por el autor en una unica NVIDIA RTX 3060 de 12 GB sin offload a CPU:

| Metrica / Test | Resultado | Protocolo / Notas |
|---|---|---|
| WikiText-2 Test PPL | 12,9925 | No estandar: 16.352 tokens, ctx=512, split oficial wikitext-2-raw-v1 |
| Velocidad de decodificacion | 23,04 tok/s | B=1 |
| CER en round-trip AudioTower (chino) | 0,00 % | 40/40 caracteres exactos, EOS limpio |
| RTF extremo a extremo | 1,40 | Sintesis de voz 24 kHz |
| VRAM residente | 9,356 GiB | Pila omni completa de 5 etapas; solo Thinker texto: 6,79 GiB |
| VRAM pico en sintesis de voz | 9,692 - 9,774 GiB | Mas de 2,2 GiB de margen en GPU de 12 GB |
| Tamano en disco | 9,203 GiB | 3 shards, reduccion de 7,14x frente a BF16 (65,69 GiB) |
| Tiempo de carga | 16,67 s | GPU residente |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta build cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,36 GiB residente con la pila omni completa; 6,79 GiB si solo se usa el Thinker en modo texto; pico de 9,69-9,77 GiB durante sintesis de voz.
- GPU verificada: NVIDIA GeForce RTX 3060 de 12 GB, sin offload a CPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM (RTX 3060 12 GB verificada; RTX 4070, RTX 4080, RTX 4090 y similares tienen margen adicional).
- Opciones de despliegue: la model card referencia un runtime propio de WarpBit (repositorio Lishu-Technologies/WarpBit) con soporte ROCm; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 23,04 tok/s en decodificacion B=1 y RTF de 1,40 en sintesis de voz extremo a extremo sobre RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Omni-30B-A3B-WarpBit-T1.5 | 35,26 B (pila omni) | no disponible | PPL 12,9925 en WikiText-2 (protocolo no estandar), 23,04 tok/s en RTX 3060 | Apache-2.0 (pesos); runtime AGPL-3.0/comercial | Hugging Face, ModelScope |
| Qwen/Qwen3-Omni-30B-A3B-Instruct (base) | ~30 B (A3B MoE) | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Otras builds cuantizadas de Qwen3-Omni | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La verificacion extremo a extremo solo cubre ingles y chino; las capacidades multilingues declaradas por el modelo base (119/19/10 idiomas) no estan confirmadas en esta build cuantizada.
- La PPL de WikiText-2 se midio con un protocolo no estandar (16.352 tokens, contexto de 512), por lo que no es directamente comparable con cifras publicadas de otros modelos.
- La cuantizacion a 1,50 b/w en los expertos del Thinker y a 2,00 b/w en los del Talker introduce perdida de precision (SQNR de 8,86 y 11,82 dB respectivamente); tareas sensibles a precision pueden degradarse respecto al base BF16.
- La model card advierte que cuantizar las capas de alineacion del Talker o bajar sus expertos a 1,50 b/w provoca fallos de terminacion EOS y bucles en la sintesis de voz, por lo que no se recomienda modificar la politica de niveles.
- Riesgo de alucinacion: no se documenta evaluacion especifica de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos en la informacion disponible.
- Restricciones de licencia: los pesos son Apache-2.0, pero el runtime WarpBit se distribuye bajo AGPL-3.0 con licencia comercial separada; para uso comercial en produccion hay que revisar el archivo COMMERCIAL_LICENSE.md del repositorio.
- El modelo tiene 108 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.
- La libreria declarada es trellis, no las librerias habituales de inferencia (transformers, vLLM), lo que puede complicar la integracion en pipelines estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3-Omni-30B-A3B-WarpBit-T1.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Resultados y telemetria WarpBit v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Qwen3-Omni-30B-A3B-WarpBit-T1.5
- Paper referenciado (arXiv:2509.17765): https://arxiv.org/abs/2509.17765
