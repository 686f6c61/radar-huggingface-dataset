# ggufvault/Qwen3-ASR-1.7B-GGUF

## Resumen

Qwen3-ASR-1.7B-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-ASR-1.7B, un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo Qwen (Alibaba) y convertido a GGUF por el usuario ggufvault. El modelo emplea la arquitectura Qwen3ASRForConditionalGeneration (etiqueta de arquitectura qwen3_asr) y cuenta con aproximadamente 2,35 mil millones de parametros segun la model card, aunque los metadatos del Hub registran 2.031.739.904 parametros de pesos completos.

El repositorio ofrece cuatro niveles de cuantizacion estatica K-Quant generados con llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite ejecutar el modelo en local mediante Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gran formato. El archivo recomendado, Q4_K_M, ocupa 1,51 GB y requiere unos 2,1 GB de RAM o VRAM, lo que lo hace viable en equipos de consumo.

La relevancia de esta ficha radica en que combina una tarea especializada (reconocimiento de voz) con un formato de despliegue universal (GGUF) y una licencia permisiva (Apache 2.0), facilitando su integracion en aplicaciones de transcripcion, asistentes de voz y pipelines de audio sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASRForConditionalGeneration (qwen3_asr) |
| Parametros totales | 2,35B segun model card; 2.031.739.904 segun metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-ASR-1.7B utiliza la arquitectura Qwen3ASRForConditionalGeneration, orientada a tareas de reconocimiento automatico del habla con un backbone de tipo LLM y soporte de entrada de audio mediante tokens especiales (`<|audio_start|>`, `<|audio_pad|>`, `<|audio_end|>`), segun se observa en la plantilla Jinja2 incrustada en el GGUF. La plantilla de chat es ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporta tool calling mediante bloques `<tool_call>`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del repositorio cuantizado indica que la calibracion de las cuantizaciones se realizo con un corpus denominado `audio_speech_probes` (Audio-LLM & Neural TTS Prosody Corpus), compuesto por Speech Prosody, Codec Dialogue y Anchor, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). La configuracion de generacion por defecto del modelo base establece `temperature=1e-06`.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, segun el pipeline_tag y los tags `automatic-speech-recognition` y `qwen3_asr`.
- Generacion de texto conversacional con plantilla ChatML.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` documentado en la model card.
- Entrada multimodal de audio: la plantilla Jinja2 procesa contenidos de tipo `audio` o `audio_url` e inserta tokens de audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible.
- Capacidad de vision: no disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo puede convertir audio en texto en local, lo que resulta adecuado para entornos con requisitos de privacidad donde no se permite enviar grabaciones a APIs externas.
- Subtitulado y generacion de actas: integrado en un pipeline que alimente fragmentos de audio al modelo y agregue las transcripciones, aprovechando su tamano reducido (1,51 GB en Q4_K_M) para ejecutarse en servidores modestos.
- Asistentes de voz en tiempo real: al caber en GPU de consumo y requerir unos 2,1 GB de VRAM en Q4_K_M, puede desplegarse junto a un motor de sintesis de voz para construir un asistente conversacional local.
- Analisis de contenido audiovisual: transcripcion masiva de podcasts, videos o archivos de audio para indexacion y busqueda semantica, usando llama.cpp u Ollama para procesar lotes.
- Integracion en aplicaciones de escritorio: mediante LM Studio, Jan u Open WebUI, el modelo puede ofrecerse como servicio local de transcripcion sin infraestructura cloud.
- Pipelines de accesibilidad: generacion de subtitulos automaticos para contenido en directo o grabado, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.
- Investigacion en procesamiento de audio: el modelo puede servir como base para experimentos de ASR y evaluacion de cuantizaciones, dado que el repositorio incluye la etiqueta `eval-results`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y un corpus de calibracion, pero no incluye tablas con metricas como WER, MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (datos de la model card):
  - Q8_0: 2,17 GB de archivo, ~2,8 GB minimos.
  - Q6_K: 1,82 GB de archivo, ~2,4 GB minimos.
  - Q5_K_M: 1,66 GB de archivo, ~2,3 GB minimos.
  - Q4_K_M: 1,51 GB de archivo, ~2,1 GB minimos.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el tamano, cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores, asi como en A100 o H100 si se requiere mayor concurrencia.
- Cabe en GPU de consumo: si, en cualquiera con al menos 3 GB de VRAM libre para Q8_0 y 2,1 GB para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo compite en la categoria de ASR de ~2B parametros con otros modelos de transcripcion de codigo abierto, pero no se han encontrado datos en la busqueda web que permitan comparar parametros, contexto, rendimiento y licencia de forma rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como modelo generativo, existe riesgo de transcripciones incorrectas o inventadas, especialmente con audio de baja calidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se debe asumir cobertura multilingue sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base es Qwen/Qwen3-ASR-1.7B y conviene revisar su model card original por si existen terminos adicionales.
- Caveats para produccion: el pipeline_tag del repositorio es `text-generation` aunque el modelo es de ASR; la integracion con frameworks puede requerir configuracion manual de la plantilla de chat y de los tokens de audio. La cuantizacion Q4_K_M introduce perdida de precision respecto a BF16, aunque la model card la presenta como el mejor equilibrio velocidad-calidad. El repositorio tiene 837 descargas y 0 likes, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q8_0.gguf
