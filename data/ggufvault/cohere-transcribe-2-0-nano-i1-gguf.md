# ggufvault/cohere-transcribe-2.0-nano-i1-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-nano-i1-GGUF` es una cuantizacion GGUF del modelo CohereLabs/cohere-transcribe-2.0-nano, un modelo de reconocimiento automatico del habla (ASR) publicado por Cohere Labs y reorganizado en formato llama.cpp para su despliegue local. La variante i1 emplea cuantizaciones no lineales del tipo `IQ*` (IQ4_NL, IQ4_XS, IQ3_M) generadas con matrices de importancia (iMatrix) y corpus de calibracion mixto (`bartowski_v6`), manteniendo las capas de salida y embeddings en Q8_0 para preservar la calidad numerica.

El modelo original tiene 456 millones de parametros y usa la arquitectura `cohere_asr_v2` (`CohereAsrV2ForConditionalGeneration`), disenada para transcripcion de audio con generacion condicional. Su rasgo diferencial es que la interfaz de entrada se controla mediante un template Jinja2 embebido en el GGUF: el usuario envia un bloque de texto con los parametros `language` y `transcript_mode` (`verbatim` o `clean`), y el modelo genera la transcripcion como salida autoregresiva. Esto lo hace compatible con runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, todos orientados a `--jinja`.

La relevancia practica de este repositorio es el peso: la cuantizacion recomendada (IQ4_XS) ocupa ~0,05 GB (50 MB), lo que permite ejecutar transcripcion multilingue en CPU o GPUs de gama baja sin infraestructura dedicada. La licencia Apache 2.0 sin restricciones de uso comercial lo convierte en candidato directo para pipelines en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), generacion condicional de ASR con decoder autoregresivo |
| Parametros totales | 456 M (metadatos Hub: 83.901.440 tensores condensados, aprox. 456 M tras reempaquetado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (depende de la implementacion de llama.cpp y del max_length configurado) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, perfil `sota_protect`); Q8_0 para salida/embeddings |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (el template Jinja2 define 14 idiomas utiles para deteccion: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh, aunque la model card oficial solo declara los ocho primeros) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, compatible con Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

La arquitectura es `CohereAsrV2ForConditionalGeneration`, un modelo de transcripcion condicional en el que la entrada combina un bloque de audio (procesado por el encoder de audio del modelo base) con un bloque de prompt textual codificado en el template Jinja2. El prompt se construye con tokens especiales (`<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`), el modo de transcripcion (`verbatim` o `clean`) y la seleccion de idioma (`<|xx|>` o `<|unklang|>` para deteccion automatica). El modelo emite transcripcion en texto con soporte de word timestamps y forced alignment segun los tags del repositorio.

El modelo base fue entrenado por Cohere Labs, pero la informacion proporcionada no detalla el dataset de preentrenamiento original, el numero de horas de audio, la composicion por idioma ni si hubo etapas de RLHF o DPO. La cuantizacion i1 emplea `imatrix` con un corpus de calibracion `bartowski_v6` (20.480 tokens repartidos en 40 chunks de 512) que mezcla chat, tool calling, code y chain-of-thought. Este corpus proviene de una mezcla estratificada de `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil `sota_protect` protege tensores de salida y embeddings en Q8_0 para reducir degradacion de la calidad de transcripcion.

## Capacidades

- Reconocimiento automatico del habla multilingue sobre audio (8 idiomas declarados oficialmente: ar, de, el, en, es, fr, it, ja; 14 en el template).
- Transcripcion con dos modos: `verbatim` (fiel al audio, incluidas muletillas) y `clean` (transcripcion limpia).
- Deteccion automatica de idioma cuando se deja `language` sin especificar (`<|unklang|>`).
- Soporte de word-level timestamps y forced alignment (segun tags del repositorio).
- Mode de transcripcion controlado por prompt; no es un modelo de chat generalista, aunque el template envuelve el dialogo como `messages` en formato chat.
- Integracion con el ecosistema llama.cpp: `--jinja`, plantilla embebida en el GGUF y compatibilidad con Ollama/LM Studio/Jan/Open WebUI.
- Capacidades de generacion de texto condicionada al audio; no dispone de vision ni de audio generativo.

## Casos de uso

- **Transcripcion de reuniones y llamadas en tiempo casi real**: el modelo convierte audio multilingue en texto con marcas de tiempo por palabra, por lo que resulta apto para generar actas y alinear subtitulos automaticamente. La cuantizacion IQ4_XS (50 MB) permite ejecutarlo en portatiles sin GPU.
- **Subtitulado para video y plataformas de streaming**: la capacidad de word timestamps y forced alignment reduce la necesidad de heramientas externas de alineacion. El modo `clean` sirve para subtitulos publicados y `verbatim` para transcripciones forenses.
- **Agentes de voz en local**: al combinarse con un LLM en llama.cpp, el modelo puede actuar como capa de ASR en un pipeline de agente de voz (whisper-like) sobre Ollama/Open WebUI, manteniendo datos de audio dentro de la infraestructura local.
- **Transcripcion de soporte y atencion al cliente**: la interfaz conversacional del template y los 14 idiomas del Jinja2 permiten ingerir llamadas con marcas de tiempo y alimentar sistemas de analitica o busqueda.
- **Investigacion en ASR multilingue con recursos limitados**: los Q4 i1 con perfil `sota_protect` permiten correr evaluaciones rapidas en CPU, ideales para comparar configuraciones o prototipar pipelines antes de desplegar el modelo original en precision completa.
- **Grabacion en campo o entornos sin conectividad**: el tamano del GGUF (0,05 GB para IQ4_XS) facilita distribuir el modelo junto a una aplicacion de escritorio o movil en modo offline.
- **Pipelines de accesibilidad**: transcripcion de clases, entrevistas y contenidos largos en local, con salida lista para ser procesada por un LLM para resumen o extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de WER, MMLU, HumanEval ni resultados del HF ASR Leaderboard; la model card del cuantizador se limita a describir el perfil de cuantizacion y no reporta metricas comparativas.

## Requisitos de hardware

- **VRAM estimada**: para la variante IQ4_XS (~0,05 GB de pesos) el requisito en VRAM es inferior a 1 GB incluyendo KV cache y overhead de runtime; IQ4_NL e IQ3_M se mantienen en el mismo orden de magnitud (decenas de MB de pesos).
- **GPU recomendadas**: cualquier GPU consumer con 4 GB o mas (RTX 3050, GTX 1660, RTX 4060) sobrada; A100, H100 o L40S no son necesarias y aportan poca ventaja por tratarse de un modelo de menos de 0,5 B de parametros.
- **Consumer GPU**: si, cabe incluso en iGPUs y en CPU sin GPU dedicada; el cuello de botella sera el encoder de audio del modelo base y la longitud del audio, no los pesos.
- **Opciones de despliegue**: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, Open WebUI. Para el modelo base sin cuantizar: transformers (`CohereAsrV2ForConditionalGeneration`).
- **Latencia y throughput**: no disponibles en la informacion proporcionada. Al ser un modelo de 456 M cuantizado a 4 bits, el throughput esperado en CPU moderna sera del orden de decenas de segmentos por minuto, pero no se ha medido ni publicado en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ggufvault/cohere-transcribe-2.0-nano-i1-GGUF` | 456 M | No disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Version cuantizada con iMatrix; ASR multilingue 8-14 idiomas |
| `ggufvault/cohere-transcribe-2.0-nano-GGUF` | 456 M | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K-quant estaticas del mismo autor; mas fiel pero mas pesado |
| `CohereLabs/cohere-transcribe-2.0-nano` | 456 M | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar; mejor fidelidad, mayor requisito de memoria |
| Whisper large-v3 (OpenAI) | 1.55 B | No disponible | MIT | safetensors, GGUF | Referencia ASR multilingue; ~3,4x mas parametros, mas lento, licencia permisiva equivalente |

No se dispone de comparativas de benchmarks publicadas que permitan cuantificar diferencias de WER entre estas opciones en la informacion disponible.

## Limitaciones y advertencias

- **Idiomas**: aunque los tags declaran 8 idiomas y el template Jinja2 define 14, no hay garantia de calidad uniforme en todos ellos; la model card original no reporta WER por idioma.
- **Riesgo de alucinacion en ASR**: los modelos de transcripcion pueden inventar palabras en audio ruidoso o con solapamiento de voces; no hay evaluacion cuantitativa publicada.
- **Restriccion del template**: el Jinja2 exige exactamente un bloque de texto de usuario con `language` y `transcript_mode`; los prompts mal formados lanzan excepcion. Es una interfaz estricta, no un chat libre.
- **Longitud de audio**: la longitud de contexto no esta documentada, por lo que audios largos pueden requerir segmentacion previa; no consta un mecanismo interno de chunking.
- **Cuantizacion**: IQ4_XS / IQ4_NL / IQ3_M son cuantizaciones agresivas sobre un modelo ya pequeno (456 M); se espera cierta degradacion de WER respecto al modelo base, aunque no se proporcionan numeros. IQ3_M es la opcion mas arriesgada.
- **Estado del repositorio**: creado en diciembre de 2026, con 688 descargas y 0 likes; aun no existe comunidad que valide el cuantizado en produccion.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones, pero el cuantizador no asume responsabilidad sobre el comportamiento del modelo base.
- **Pipeline declarado**: la etiqueta `pipeline: text-generation` del Hub es enganosa; se trata de ASR con generacion condicional, no de un modelo de chat general.

## Enlaces

- Hugging Face (repositorio cuantizado): https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio alternativo de K-quants: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion (referencia): `bartowski_v6` (GGUFVault v6 Hybrid)
- Datasets usados en calibracion: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`
