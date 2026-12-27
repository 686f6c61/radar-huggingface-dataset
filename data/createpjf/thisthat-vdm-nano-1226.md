# createpjf/ThisThat-VDM-Nano-1226

## Resumen

ThisThat-VDM-Nano-1226 es un modelo de reconocimiento automático del habla (ASR) en dispositivo desarrollado por ThisThat, derivado de CohereLabs/cohere-transcribe-2.0-nano (456 millones de parametros). Su propuesta diferencial es combinar en una sola pasada dos capacidades que tradicionalmente requieren modelos o etapas separadas: transcripcion de alta precision en ingles y chino con cambio de codigo (code-switching), y emision de "Voice Decisions" acusticas en etiquetas `meta` (tono del hablante, hesitacion, sarcasmo, ruido de fondo y accion dictado o comando), sin una segunda llamada a un LLM.

La arquitectura es un encoder-decoder de reconocimiento del habla con vocabulario ampliado de 16.384 a 19.200 tokens (2.816 tokens CJK anadidos) y un adaptador LoRA BF16 con activacion por modo, de forma que en modo ingles puro el adaptador bilingue se desactiva por completo para evitar interferencias entre idiomas. Se distribuye en dos formatos optimizados para Apple Silicon: un bundle MLX W8A16 de 0,52 GB y paquetes CoreML INT8 por bloques de 64 de aproximadamente 458-461 MB para la Neural Engine.

Su relevancia actual radica en el despliegue edge en Mac, iPhone e iPad: la model card reporta una latencia mediana de 47 ms en un Apple M4 Max para modo ingles y 36 ms para code-switching CN-EN, con 0 caracteres CJK filtrados en modo ingles puro. La licencia Apache 2.0 facilita su integracion comercial. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR (derivado de CohereLabs/cohere-transcribe-2.0-nano) con LoRA BF16 mode-gated |
| Parametros totales | 456 M (0,46 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 15 s mencionada en la evaluacion CoreML del encoder) |
| Tipos de cuantizacion | MLX W8A16; CoreML INT8 per-block-64 (MLProgram) |
| Idiomas soportados | Ingles (en) y chino mandarin (zh), con cambio de codigo CN-EN |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model_mlx.safetensors`) y CoreML `.mlpackage` |
| Tamano en disco | 0,52 GB (MLX W8A16); 458,1 MB (CoreML ANE en) / 461,1 MB (CoreML ANE bilingual_vdm) |
| Vocabulario | 16.384 tokens (modo ingles); 19.200 tokens (modo bilingue, con 2.816 tokens CJK) |
| Libreria | mlx |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte del backbone de 456 M de parametros de Cohere 2.0 Nano y aplica dos mejoras ortogonales. Primero, un backbone de ingles puro destilado con cuatro profesores heterogeneos: se minaron 185 horas (61.124 clips) de habla inglesa de dominio dificil procedentes de Earnings21 (excluyendo llamadas de desarrollo), People's Speech, AMI sdm/ihm, EdAcc y LibriSpeech train-other-500, mas 84 horas de reproduccion limpia. Esos clips se etiquetaron con los tres profesores mejor clasificados de la leaderboard de pesos abiertos de Artificial Analysis (SOV-Transcribe-1 de 26,6 B, Mistral Voxtral-Small de 24 B y NVIDIA Nemotron-3.5-Transcribe de 30 B-A4B) y se filtraron por consenso mayoritario 2-de-3 y 3-de-3. La destilacion se realizo con Forward-KL a nivel de token en linea (`T=1.5`) desde Cohere 2.0 (2,1 B) con el mismo vocabulario, junto con BatchNorm1d congelado, SpecAugment suave y una mezcla de pesos WiSE-FT de tres componentes (0,25 Base + 0,50 Stage4 + 0,25 Stage3d).

Segundo, se amplio el vocabulario base de 16.384 a 19.200 tokens anadiendo 2.816 tokens CJK de alta frecuencia, y se entreno un adaptador LoRA BF16 con activacion por modo para cambio de codigo mandarin-ingles y emision en una sola pasada de etiquetas `meta` con la forma `tone=...;hes=...;sarc=...;bg=...;act=...`. En modo ingles puro el adaptador bilingue se desactiva completamente, lo que elimina la interferencia entre lenguas y garantiza cero fugas de caracteres CJK en la salida. No se informa de datos sobre uso de RLHF o DPO en la model card. Para Apple Neural Engine se exportan paquetes CoreML INT8 con paridad exacta de texto respecto al bundle MLX W8A16.

## Capacidades

- Transcripcion de ingles puro con alta precision en dominios dificiles (financiero, conversacional, acento variado).
- Transcripcion bilingue mandarin-ingles con cambio de codigo dentro de una misma frase, mediante extension de vocabulario y adaptador mode-gated.
- Emision en una sola pasada de decisiones de voz acusticas en etiquetas `meta`: tono del hablante, hesitacion, sarcasmo, ruido de fondo y accion (dictado frente a comando).
- Deteccion de intencion dictado/comando directamente desde el audio, sin una segunda llamada a un LLM.
- Clasificacion y transcripcion en dispositivos Apple Silicon mediante MLX y CoreML Neural Engine.
- No se mencionan capacidades de tool calling, agentes multi-paso, vision ni audio generativo.

## Casos de uso

- Dictado por voz en apps de escritorio macOS y iOS: el modelo ofrece latencia mediana de 34-47 ms en M4 Max y una huella de 0,46-0,52 GB, adecuado para interfaces de dictado siempre disponibles sin conexion a la nube.
- Asistentes de voz bilingues CN-EN: usuarios que alternan mandarin e ingles en una misma frase pueden obtener transcripcion unica a traves del modo `bilingual_vdm`, con 12,29 % MER en CAiRE/ASCEND-373.
- Enrutamiento local entre dictado y comando: la etiqueta `act` de `meta` permite decidir en el propio dispositivo si una frase es texto para insertar o una orden a ejecutar, evitando llamar a un LLM auxiliar y la latencia extra que ello implica.
- Analisis de tono en atencion al cliente: las etiquetas `tone` y `sarc` se obtienen junto con la transcripcion y permiten priorizar llamadas o abrir revisaciones humanas sin un modelo adicional de clasificacion.
- Transcripcion offline en dispositivos sin conectividad o con requisitos de privacidad: todo el pipeline cabe en la Neural Engine de un iPhone o iPad con paquetes CoreML de 458-461 MB.
- Accesibilidad y subtitulado en tiempo real: la latencia de 83 ms para chino y 36-100 ms en el resto de modos permite subtitulado en directo en reuniones o contenido multimedia.
- Investigacion y desarrollo de modelos VDM: el repo incluye el motor MLX (`vdm_nano_mlx.py`) y un JSON de benchmark en M4 Max, lo que facilita reproducir evaluaciones y servir como base para nuevos adaptadores.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos localmente en Apple M4 Max con el bundle MLX W8A16 de 0,52 GB.

| Conjunto | Metrica | ThisThat-VDM-Nano-1226 | Base Cohere 2.0 Nano | Latencia mediana (M4 Max) |
|---|---|---|---|---|
| VoxPopuli-Cleaned-AA (628) | WER | 1,68 % | 1,88 % | No disponible |
| Earnings22-Cleaned-AA (6 llamadas) | WER | 5,35 % | 5,58 % | No disponible |
| AA Public Avg (50/50) | WER | 3,51 % | 3,73 % | 47 ms |
| AA-WER v2.2 estimado | WER | 2,72 % | 2,95 % | No disponible |
| CAiRE/ASCEND-373 (CN-EN public) | MER / Precision | 12,29 % / 87,71 % | No disponible | 36 ms |
| FLEURS zh (120) | CER / Precision | 8,65 % / 91,35 % | No disponible | 83 ms |
| FLEURS en (120) | WER / Precision | 5,91 % / 94,09 % | No disponible | 44 ms |
| LibriSpeech test-clean (120) | WER / Precision | 2,25 % / 97,75 % | No disponible | 34 ms |
| Golden-100 Voice Decision | VDM compuesto / Action / parse `meta` | 84,97 / 94 % / 100 % | No disponible | 100 ms (Rich) / 55 ms (Clean) |

| Modelo de referencia (Artificial Analysis oficial) | AA-WER v2.2 |
|---|---|
| Parakeet TDT 0.6B V3 (NVIDIA) | 4,5 % |
| Whisper Large v3 Turbo (OpenAI) | 4,5 % |
| ThisThat-VDM-Nano-1226 (estimado) | 2,72 % |

Advertencia: el AA-WER v2.2 estimado se calibra con el 50 % publico de los conjuntos de Artificial Analysis y excluye el conjunto privado AA-AgentTalk (50 %), por lo que no equivale a la metrica oficial.

CoreML Apple Neural Engine (M4 Max, INT8 per-block-64):

| Paquete CoreML ANE | Tamano | Latencia encoder (ventana 15 s) | Latencia decoder | Paridad frente a MLX W8A16 |
|---|---|---|---|---|
| coreml-ane/en (16.384 vocab) | 458,1 MB | 31,9 ms | 4,86 ms/token | 100 % exacta |
| coreml-ane/bilingual_vdm (19.200 vocab) | 461,1 MB | 31,8 ms | 4,13 ms/token | 100 % exacta |

## Requisitos de hardware

- Huella de memoria: 0,52 GB en MLX W8A16 y 458-461 MB en paquetes CoreML INT8, por lo que cabe en cualquier dispositivo Apple con requiere 2 GB de RAM libre o mas.
- GPU y aceleradores recomendados: Apple Silicon M1 o superior para MLX; Apple Neural Engine en iPhone, iPad y Mac con macOS 15 o iOS 18 para CoreML.
- En consumer GPU de Apple: si, el bundle MLX de 0,52 GB cabe en cualquier Mac con chip M1 o posterior, incluidos MacBook Air de 8 GB de RAM unificada. No se describe soporte para GPU NVIDIA ni AMD.
- Opciones de despliegue: MLX (`vdm_nano_mlx.py`, `model_mlx.safetensors`) y CoreML `.mlpackage` (programa ML compilado para Neural Engine). No se menciona vLLM, llama.cpp, Ollama, TGI ni runners alternativos.
- Latencia: 34 ms (LibriSpeech), 36 ms (ASCEND), 44 ms (FLEURS en), 47 ms (AA Public ingles), 83 ms (FLEURS zh) y 55-100 ms para Rich/Clean Voice Decision sobre M4 Max. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Idiomas | AA-WER v2.2 estimado/reportado | Licencia | Despliegue local Apple |
|---|---|---|---|---|---|---|
| ThisThat-VDM-Nano-1226 | 0,46 B | 0,52 GB (MLX) / 461 MB (CoreML) | en, zh (con code-switching) | 2,72 % (estimado) | Apache 2.0 | Si, MLX y CoreML ANE |
| Cohere 2.0 Nano (modelo base) | 0,46 B | No disponible | en | 3,73 % (AA Public Avg) | No disponible en la model card | No disponible |
| Parakeet TDT 0.6B V3 (NVIDIA) | 0,60 B | No disponible | en | 4,5 % | No disponible | No disponible |
| Whisper Large v3 Turbo (OpenAI) | 0,81 B | No disponible | multilingue amplio | 4,5 % | No disponible | Si, pero sin bundle nativo Apple Silicon en este repo |

## Limitaciones y advertencias

- Solo cubre ingles y chino mandarin; otras lenguas no se declaran soportadas.
- La capacidad de code-switching se limita al par CN-EN; otros pares bilingues no estan contemplados.
- El AA-WER v2.2 de 2,72 % es estimado a partir del 50 % publico de Artificial Analysis y no proviene del conjunto privado AA-AgentTalk, por lo que puede no ser directamente comparable con las cifras oficiales de otros modelos.
- Los benchmarks del base Cohere 2.0 Nano y de los modelos de referencia se citan desde la model card; no se ha verificado de forma independiente la reproducibilidad de todas las cifras.
- No se documentan sesgos conocidos, pero como sistema ASR hereda sesgos de los datos y profesores usados en la destilacion (Earnings21, AMI, LibriSpeech, etc.), que estan sesgados hacia dominios academicos y financieros en ingles.
- Al ser un modelo de reconocimiento del habla, no genera texto libre ni razona; las etiquetas `meta` son clasificaciones acusticas y pueden fallar en audio ruidoso o con solapamiento de hablantes.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de uso en produccion ni de mantenimiento continuado.
- Aunque la licencia es Apache 2.0, la model card no detalla obligaciones adicionales derivadas del modelo base CohereLabs/cohere-transcribe-2.0-nano; conviene revisar dicha licencia antes de uso comercial.
- Soportado unicamente en Apple Silicon; no hay informacion sobre soporte en Linux, Windows, GPU NVIDIA/AMD ni sobre cuantizaciones distintas a W8A16 e INT8.
- El tamano de ventana de audio observado es de 15 s en la evaluacion CoreML del encoder; audios mas largos requeriran segmentacion por parte de la aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/createpjf/ThisThat-VDM-Nano-1226
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conjunto de evaluacion CAiRE/ASCEND-373: https://huggingface.co/datasets/CAiRE/ASCEND
- Artificial Analysis (referencia para AA-WER v2.2, VoxPopuli-Cleaned-AA y Earnings22-Cleaned-AA): https://artificialanalysis.ai/
- Repositorio del proyecto ThisThat: no disponible en la informacion proporcionada
- Articulo o blog del autor sobre el modelo: no disponible en la informacion proporcionada
- Demo publica: no disponible en la informacion proporcionada
