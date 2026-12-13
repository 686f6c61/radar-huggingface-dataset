# ggufvault/cohere-transcribe-2.0-nano-i1-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-nano-i1-GGUF` es una versión cuantizada en formato GGUF del modelo `CohereLabs/cohere-transcribe-2.0-nano`, un sistema de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs. El modelo base emplea la arquitectura `CohereAsrV2ForConditionalGeneration` (identificador `cohere_asr_v2`) y está orientado a transcripción de audio, generación de marcas de tiempo a nivel de palabra y alineación forzada (forced alignment). Esta ficha cubre específicamente la conversión a GGUF realizada por el usuario `ggufvault` con cuantizaciones no lineales del tipo `IQ*` calibradas mediante importance matrix (imatrix).

La relevancia de esta publicación radica en que permite ejecutar un modelo ASR de forma local en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de infraestructura en la nube. Las cuantizaciones `IQ4_NL`, `IQ4_XS` e `IQ3_M` reducen el peso a entre 0,05 y 0,06 GB, lo que hace viable su despliegue en prácticamente cualquier equipo con unos 0,7 GB de RAM o VRAM disponibles.

Existe una discrepancia notable entre los metadatos del repositorio (que declaran 83.901.440 parámetros en safetensors) y la model card del cuantizador (que indica 456M de parámetros para el modelo base). Esta ficha refleja ambos datos y advierte sobre la inconsistencia en la sección de limitaciones. La licencia es Apache 2.0 y el modelo declara soporte para ocho idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`), orientada a ASR |
| Parametros totales | 83.901.440 segun safetensors del repo; la model card del cuantizador indica 456M para el modelo base (dato discrepante) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan `-c 8192`, pero no se confirma como contexto nativo del modelo) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); los K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en otro repositorio |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura `CohereAsrV2ForConditionalGeneration`, una variante especifica para reconocimiento de voz y generacion condicional dentro de la familia Cohere ASR v2. La model card del cuantizador no detalla la composicion interna (tipo de encoder de audio, mecanismo de atencion ni estrategia de decodificacion), por lo que no se puede confirmar si emplea un encoder convolucional, un transformer de audio o una combinacion hibrida. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica documentada en esta publicacion se refiere al proceso de cuantizacion, no al entrenamiento del modelo. El cuantizador aplica cuantizaciones no lineales `IQ*` con proteccion de tensores de salida y embeddings en `Q8_0`, usando un perfil denominado `sota_protect` con corpus de referencia `bartowski_v6`. Segun la model card, `IQ4_NL` supera a `Q4_K_S` con tamano similar, e `IQ3_M` supera a `Q3_K_M` gracias a la calibracion por importance matrix. Las cuantizaciones I-quant ofrecen mejor calidad por bit a 4,5 bpw o menos en cuBLAS (NVIDIA), rocBLAS (AMD) y Metal (Apple), aunque resultan algo mas lentas en inferencia pura de CPU.

## Capacidades

- Transcripcion automatica de voz (ASR) en ocho idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano y japones.
- Generacion de marcas de tiempo a nivel de palabra (word timestamps), util para subtitulado y sincronizacion.
- Alineacion forzada (forced alignment) entre audio y transcripcion.
- Generacion condicional de texto a partir de audio, segun la arquitectura `ForConditionalGeneration`.
- Compatibilidad con endpoints OpenAI a traves de `llama-server`, lo que permite integrarlo en aplicaciones que ya consumen la API de OpenAI.
- Soporte de ejecucion en Ollama, llama.cpp, LM Studio, Jan, KoboldCpp y Open WebUI.
- Capacidad de tool calling nativo mediante el flag `--jinja` en llama-server, segun la configuracion de ejemplo de la model card (aunque no se detalla su comportamiento en tareas ASR).
- No se documentan capacidades de vision, audio de salida, modo thinking ni razonamiento multi-paso explicito.

## Casos de uso

- Subtitulado automatico de video: el modelo genera marcas de tiempo a nivel de palabra, lo que permite producir ficheros de subtitulos sincronizados (SRT/VTT) a partir de pistas de audio en cualquiera de los ocho idiomas soportados, ejecutandose en local con `llama-server` y el flag `--jinja`.
- Transcripcion de reuniones y notas de voz: al caber en unos 0,7 GB de RAM/VRAM con `IQ4_XS`, se puede desplegar en portatiles y equipos de sobremesa para transcribir conversaciones sin enviar audio a servicios externos, lo que reduce riesgos de privacidad.
- Generacion de corpus etiquetados para entrenamiento ASR: la funcion de alineacion forzada permite emparejar audio con transcripciones existentes y producir marcas de tiempo que sirvan como datos supervisados para otros modelos.
- Accesibilidad en tiempo real: integrado en aplicaciones de escritorio mediante la API compatible con OpenAI de `llama-server`, puede alimentar sistemas de subtitulado en vivo para personas con discapacidad auditiva.
- Procesamiento por lotes en pipelines de datos: la cuantizacion `IQ3_M` (~3,66 bpw) permite procesar grandes volumenes de audio en CPU o GPU de gama baja, priorizando throughput sobre precision cuando el caso de uso lo tolera.
- Transcripcion multilingue en atencion al cliente: con soporte para arabe, aleman, griego, espanol, frances, italiano, japones e ingles, se puede usar para analizar llamadas o chats de voz en centros de soporte con presencia internacional.
- Investigacion en ASR de bajo coste: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve como linea base reproducible para experimentos de cuantizacion, comparacion de K-quants frente a I-quants y evaluacion de degradacion por compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de WER (word error rate), MMLU, HumanEval ni GSM8K, ni comparaciones cuantitativas con otros modelos ASR. Tampoco se proporcionan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,7 GB minimos para cualquiera de las tres cuantizaciones (`IQ4_NL`, `IQ4_XS`, `IQ3_M`), segun la tabla de la model card.
- Tamano de fichero: 0,06 GB (`IQ4_NL`), 0,05 GB (`IQ4_XS`) y 0,05 GB (`IQ3_M`).
- GPU recomendadas: no se especifican modelos concretos; la model card menciona compatibilidad con cuBLAS (NVIDIA), rocBLAS (AMD) y Metal (Apple). Cabe en cualquier GPU de consumo moderna (RTX 3060 o superior, Apple Silicon, iGPU con suficiente memoria compartida).
- CPU: viable en inferencia pura de CPU, aunque las cuantizaciones I-quant son algo mas lentas que las K-quant en ese escenario.
- Opciones de despliegue: Ollama (`ollama run hf.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF:IQ4_XS`), llama.cpp CLI, llama-server (API compatible con OpenAI), LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (i1-GGUF) | 83,9M (safetensors) / 456M (model card) | no disponible | 8 | Apache 2.0 | GGUF | Cuantizaciones IQ* con imatrix; ASR con timestamps |
| cohere-transcribe-2.0-nano (GGUF estandar) | mismo modelo base | no disponible | 8 | Apache 2.0 | GGUF | K-quants Q8_0, Q6_K, Q5_K_M, Q4_K_M en `ggufvault/cohere-transcribe-2.0-nano-GGUF` |
| Whisper (variantes small/medium) | no disponible en esta informacion | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas ASR de forma rigurosa (WER, latencia, cobertura idiomatica). La unica comparacion documentada es interna: frente a los K-quants estandar del mismo modelo base, las I-quants ofrecen mejor relacion calidad/tamano a 4,5 bpw o menos.

## Limitaciones y advertencias

- Discrepancia de parametros: los safetensors del repositorio declaran 83.901.440 parametros, mientras que la model card indica 456M para el modelo base. Conviene verificar el modelo original antes de asumir un tamano concreto.
- El pipeline declarado en Hugging Face es `text-generation`, pero las etiquetas y la arquitectura corresponden a ASR. Esta inconsistencia puede provocar que algunas herramientas automaticas carguen el modelo de forma incorrecta.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni WER por idioma; no hay evidencia publicada sobre su comportamiento en acentos, ruido de fondo o audio de baja calidad.
- Cobertura limitada a ocho idiomas; no se declara soporte para portugues, neerlandes, chino, coreano ni otras lenguas.
- Las cuantizaciones I-quant pueden degradar la precision de transcripcion en comparacion con el modelo en precision completa; `IQ3_M` es la opcion mas agresiva y, por tanto, la mas expuesta a perdida de calidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y los terminos del modelo base `CohereLabs/cohere-transcribe-2.0-nano` por si anaden restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-13; se trata de una publicacion reciente sin validacion comunitaria.
- El contexto de 8192 tokens que aparece en los ejemplos de ejecucion corresponde al flag `-c` de llama.cpp, no necesariamente a la ventana nativa del modelo; no se debe asumir como limite oficial.
- La model card menciona tool calling mediante `--jinja`, pero no documenta su utilidad en tareas de transcripcion; podria no estar implementado de forma funcional en este modelo ASR.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de funcionalidades de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizacion GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39
