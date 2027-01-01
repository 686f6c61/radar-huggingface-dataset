# ggufvault/Voxtral-Mini-4B-Realtime-2602-GGUF

## Resumen

Voxtral-Mini-4B-Realtime-2602-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo mistralai/Voxtral-Mini-4B-Realtime-2602, elaborada por el usuario ggufvault con llama.cpp. El modelo base es un modelo multimodal de Mistral AI orientado a reconocimiento de voz en tiempo real y generación de texto condicionada, con arquitectura VoxtralRealtimeForConditionalGeneration y linaje en Ministral-3-3B-Base-2512.

La relevancia de esta publicación radica en que permite ejecutar en local, mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, un modelo de ~4,43 mil millones de parámetros y 3.434.118.144 parámetros en los pesos del repositorio, con licencia Apache 2.0, en cuantizaciones Q6_K, Q5_K_M y Q4_K_M de entre 2,25 y 2,92 GB.

El repositorio ocupa 7,7 GB en total e incluye únicamente los GGUF; las variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) se publican en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxtralRealtimeForConditionalGeneration (voxtral_realtime); linaje Ministral-3-3B-Base-2512 |
| Parametros totales | 4,43B (~3.434.118.144 en metadatos del Hub) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible (ejemplos de ejecución con -c 8192) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant con llama.cpp) |
| Idiomas soportados | en, fr, es, de, ru, zh, ja, it |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada es VoxtralRealtimeForConditionalGeneration (etiqueta voxtral_realtime), derivada de la familia Voxtral de Mistral AI y con linaje en Ministral-3-3B-Base-2512. El modelo combina procesamiento de voz en tiempo real con generación de texto condicionada; la model card del cuantizador incluye una figura de la arquitectura Voxtral-Realtime, pero no se detallan en la información disponible el número de capas, dimensiones, mecanismo de atención ni si emplea técnicas híbridas o de atención lineal.

Las cuantizaciones se generaron mediante conversión estática K-Quant con llama.cpp (Q8_0/Q6_K/Q5_K_M/Q4_K_M). La calibración usa el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset original, RLHF/DPO ni innovaciones específicas del modelo base.

## Capacidades

- Generación de texto condicionada a audio y reconocimiento automático de voz (tag automatic-speech-recognition, familia voxtral_realtime), orientada a flujo en tiempo real.
- Conversación multi-turno con formato de prompt Mistral: `<s>[SYSTEM_PROMPT]{system_prompt}[/SYSTEM_PROMPT][INST]{prompt}[/INST]`.
- Soporte de tool/function calling y modo de razonamiento con cadena de pensamiento según la composición del corpus de calibración; la model card no detalla las capacidades nativas del modelo base.
- Capacidades multilingües en en, fr, es, de, ru, zh, ja e it.
- Integración con runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; también aparece entre los tags mistral-common y vllm.
- No se documentan capacidades de visión, audio de salida ni pensamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Transcripción de reuniones y llamadas en tiempo real: el modelo base está diseñado para ASR en streaming en ocho idiomas, y la cuantización Q4_K_M (2,25 GB) permite ejecutarlo en portátiles con GPU integrada o CPU con AVX2.
- Atención al cliente multilingüe: permite transcribir y responder conversaciones en inglés, español, francés, alemán, ruso, chino, japonés e italiano usando el formato de prompt Mistral y los tokens de parada `[/INST]` y `</s>`.
- Despliegue local con Ollama o LM Studio: el comando `ollama run hf.co/ggufvault/Voxtral-Mini-4B-Realtime-2602-GGUF:Q4_K_M` permite servir el modelo sin conexión a internet, útil en entornos con restricciones de privacidad.
- Servidor compatible con API OpenAI: `llama-server` expone el modelo en el puerto 8080 con contexto de 8192 tokens, integrándolo en aplicaciones web existentes con prompt format Mistral.
- Asistencia de voz en dispositivos edge: con 2,9 GB de VRAM/RAM mínimo para Q4_K_M, cabe en Raspberry Pi 5 con 8 GB o en equipos con RTX 3050/3060 para inferencia en tiempo real.
- Generación de código y tareas de razonamiento puntuales: aunque el modelo está enfocado en voz, el corpus de calibración incluye código (python_code_instructions_18k_alpaca) y matemáticas (gsm8k), por lo que puede usarse en tareas auxiliares de desarrollo con Q5_K_M o Q6_K.
- Módulo de entrada de voz en pipelines RAG: la combinación de transcripción y generación condicionada permite convertir consultas habladas en búsquedas semánticas o llamadas a herramientas (tool calling).

## Benchmarks y rendimiento

La model card del cuantizador indica que copia directamente las cifras del modelo base, pero la información disponible no incluye ninguna tabla numérica de benchmarks (MMLU, HumanEval, GSM8K, WER de ASR, ni latencias).

"No se han publicado resultados de benchmarks en la informacion disponible."

## Requisitos de hardware

- VRAM/RAM mínima según cuantización (indicada en la model card): Q6_K ~3,5 GB; Q5_K_M ~3,2 GB; Q4_K_M ~2,9 GB.
- Tamaño de archivo en disco: Q6_K 2,92 GB; Q5_K_M 2,58 GB; Q4_K_M 2,25 GB (el repositorio completo ocupa 7,7 GB).
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (GTX 1650 4 GB, RTX 3050 6 GB, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) ejecuta Q4_K_M con offload completo (`-ngl 99`); para Q6_K se recomienda al menos 6 GB.
- En CPU: funciona con llama.cpp/Ollama en procesadores modernos con al menos 8 GB de RAM; se desaconseja en dispositivos con menos de 4 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama, LM Studio, Jan, Open WebUI; el modelo base también es compatible con vLLM y transformers/mistral-common.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card sugiere `-ngl 99 -fa auto -c 8192` para maximizar rendimiento con Flash Attention y offload total a GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Contexto/ASR en tiempo real | Estado |
|---|---|---|---|---|---|---|
| Voxtral-Mini-4B-Realtime-2602-GGUF (este) | ~4,43B | no disponible | Apache 2.0 | GGUF K-Quant | Sí (voxtral_realtime) | Publicado por ggufvault |
| mistralai/Voxtral-Mini-4B-Realtime-2602 | ~4,43B | no disponible | Apache 2.0 | Safetensors | Sí (modelo base) | Modelo oficial |
| ggufvault/Voxtral-Mini-4B-Realtime-2602-i1-GGUF | ~4,43B | no disponible | Apache 2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Sí | Cuantización alternativa con imatrix |
| Whisper large-v3 | ~1,55B | 30 s (ventana) | MIT | Safetensors / GGUF (vía whisper.cpp) | Solo transcripción (sin generación condicionada) | Disponible en OpenAI |

No se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- La cuantización puede introducir degradación de precisión frente al modelo base; la model card recomienda Q5_K_M o Q6_K para retención alta de razonamiento y código.
- El modelo está orientado a ASR en tiempo real y generación condicionada; su desempeño en tareas de texto puro (razonamiento, código) no está documentado en la información disponible.
- Riesgo de alucinación en transcripciones con ruido o en idiomas distintos de los ocho declarados (en, fr, es, de, ru, zh, ja, it).
- No se documenta una longitud de contexto oficial; los ejemplos usan 8192 tokens y deben validarse en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base (mistralai/Voxtral-Mini-4B-Realtime-2602) y su linaje Ministral-3.
- Publicación con 0 descargas y 0 likes en el momento de la consulta: no existe validación comunitaria del repo.
- Los archivos GGUF pueden estar divididos en shards (formato `00001-of-0000N`); es necesario descargar todos los fragmentos.
- El rendimiento real con llama.cpp/Ollama sobre este modelo multimodal puede variar según la versión del runtime; se recomienda usar una build reciente con soporte para voxtral_realtime.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Voxtral-Mini-4B-Realtime-2602-GGUF
- Cuantizaciones iQuant (repositorio alternativo): https://huggingface.co/ggufvault/Voxtral-Mini-4B-Realtime-2602-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Linaje: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de la arquitectura Voxtral-Realtime: https://raw.githubusercontent.com/sanchit-gandhi/notebooks/refs/heads/main/voxtral-realtime.jpeg
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Activos de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
