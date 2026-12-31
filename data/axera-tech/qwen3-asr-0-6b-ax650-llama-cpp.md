# AXERA-TECH/Qwen3-ASR-0.6B-AX650-llama.cpp

## Resumen
AXERA-TECH/Qwen3-ASR-0.6B-AX650-llama.cpp es una distribución cuantizada en formato GGUF del modelo de reconocimiento automático de voz Qwen3-ASR-0.6B, empaquetada por AXERA-TECH para su ejecución íntegra en NPU sobre las placas AX650 y AX650N mediante el backend `ggml-axera` de llama.cpp. El modelo base lo desarrolla Qwen (Alibaba) y combina un codificador de audio Qwen3-Audio de 18 capas con un tronco de modelo de lenguaje de 28 capas y 0,6B de parámetros.

El paquete no es un modelo nuevo, sino una adaptación «day-0» de la arquitectura al backend NPU de AXERA: incluye los pesos en 8 bits (`q8_0`), el proyector multimodal del codificador de audio, binarios ARM64 de llama.cpp (versión `e0501bdf3`) y scripts de inferencia y servicio. Su relevancia actual es que permite transcripción multilingüe (chino, inglés y otros) de audio de 5 a 30 segundos a velocidades de 2,7× a 6,8× tiempo real, con un consumo pico de memoria CMM de 1.609 MiB, sin fallback a CPU.

La huella del repositorio es de 1,0 GB y el pipeline declarado en el Hub es `automatic-speech-recognition`. La licencia es Apache-2.0, heredada del modelo base Qwen3-ASR-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de voz: codificador de audio Qwen3-Audio de 18 capas (128 mel) + tronco de lenguaje de 28 capas basado en transformer, ejecutado con llama.cpp / ggml-axera |
| Parametros totales | 596.049.920 (~0,6B) segun los metadatos de pesos completos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens (`-c 4096` en la configuracion recomendada y en los benchmarks) |
| Tipos de cuantizacion | GGUF `q8_0` (8 bits) para el modelo principal (`610 MiB`) y para el proyector multimodal (`205 MiB`); modo opcional de codificador ViT en int8 mediante `AX650_VIT_INT8=1` |
| Idiomas soportados | Chino (`zh`), ingles (`en`) y multilingue (`multilingual`) segun los metadatos del Hub; las pruebas publicadas cubren chino e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen3-asr-0.6b-q8_0.gguf` + `mmproj-qwen3-asr-0.6b-q8_0.gguf`) |

## Arquitectura y entrenamiento
El modelo base Qwen3-ASR-0.6B es un sistema de reconocimiento automático de voz sin detección de instante temporal (non-streaming): un codificador de audio Qwen3-Audio de 18 capas que genera características mel de 128 bandas, seguido de un proyector `mmproj` que adapta las representaciones al tronco de lenguaje Qwen3 de 28 capas y ~0,6B de parámetros. En esta distribución los pesos se han cuantizado a `q8_0` y se ejecutan mediante llama.cpp con `-ngl 99` (todas las capas en NPU), `-fa 1` (flash attention activada) y `-b 512 -ub 512`.

AXERA-TECH no publica detalles de entrenamiento propios: no se indican tokens de entrenamiento, composición del dataset, ni si el modelo base empleó RLHF, DPO o etapas de post-entrenamiento. Tampoco consta en la model card información sobre innovaciones técnicas específicas de la adaptación, más allá de la ejecución end-to-end en NPU sin fallback a CPU, la compatibilidad con el formato GGUF estándar y la decodificación a temperatura 0 en los ejemplos de inferencia.

## Capacidades
- Reconocimiento automático de voz (ASR) end-to-end: transcribe audio WAV a texto en chino e inglés, con soporte declarado multilingüe en los metadatos del Hub.
- Procesamiento de audio de formato mel de 128 bandas mediante el codificador Qwen3-Audio y el proyector multimodal.
- Funcionamiento con prompts personalizados: el script `run.sh` y `llama-mtmd-cli` aceptan un prompt de texto (por ejemplo, `"Transcribe the audio."`) junto al audio, por lo que puede adaptarse la instrucción de transcripción.
- API compatible con OpenAI: `llama-server` expone `/v1/chat/completions` con soporte del tipo de contenido `input_audio` (audio en base64), lo que facilita la integración con clientes OpenAI existentes.
- Modo de degradación de memoria: variable `AX650_VIT_INT8=1` para ejecutar el codificador ViT en int8 y reducir el pico de CMM.
- No dispone de tool calling, function calling, razonamiento multi-paso, generación de código ni capacidades de visión; no se menciona ningún modo de «thinking» ni etiquetas think.

## Casos de uso
- Transcripción local de audio en placa embebida: el modelo procesa un WAV de 5 a 30 segundos en 1,56 s a 4,43 s sobre AX650N (RTF 0,15× a 0,38×), por lo que resulta adecuado para dispositivos de borde que requieran privacidad sin envío a la nube.
- Subtitulado y actas de reuniones de corta duración: el contexto de 4096 tokens permite transcribir fragmentos de hasta 30 s por pasada y concatenar resultados en aplicaciones que troceen el audio.
- Atención al cliente por voz en kioscos o terminales: el servicio OpenAI-compatible en el puerto 8080 se integra en backends existentes que envíen audio en base64 mediante `input_audio`, evitando reescribir la capa de integración.
- Comandos de voz en sistemas industriales o domóticos: la transcripción en local en una placa AX650N con un pico de 1.609 MiB de CMM encaja en dispositivos con presupuestos de memoria reducidos.
- Pipelines de datos de ASR en producción: la API `/v1/chat/completions` permite procesar lotes de grabaciones cortas desde scripts de CI o ETL que llamen a un endpoint HTTP local.
- Evaluación y benchmark de despliegues en NPU: el script `bench.sh` y el binario `llama-bench` permiten medir `pp512`/`pp2048`/`tg128` en el dispositivo (1.453,18 / 973,86 / 29,98 tok/s en la placa de referencia) para validar latencias y capacidad antes de desplegar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, WER) en la información disponible. La model card sí ofrece métricas de rendimiento e imprecisiones de transcripción del despliegue en NPU.

Rendimiento de transcripción extremo a extremo en AX650N, pesos `q8_0`, `-c 4096`, codificador en 12 bits:

| Muestra | Duracion | Codificacion de audio | Prefill | Decode | Total | RTF | Tiempo real |
|---|---:|---:|---:|---:|---:|---:|---:|
| Chino | 4,16 s | 385 ms | 724 ms | 454 ms (28,65 tok/s) | 1,56 s | 0,38× | 2,7× |
| Ingles corto | 5,00 s | 392 ms | 733 ms | 454 ms (28,63 tok/s) | 1,58 s | 0,32× | 3,2× |
| Ingles medio | 10,00 s | 619 ms | 1.100 ms | 453 ms (28,69 tok/s) | 2,17 s | 0,22× | 4,6× |
| Ingles largo | 30,00 s | 1.590 ms | 2.344 ms | 492 ms (26,44 tok/s) | 4,43 s | 0,15× | 6,8× |

Rendimiento del tronco de lenguaje con `llama-bench` (`-ngl 99 -fa 1 -b 512 -ub 512 -t 4`, estado caliente):

| Prueba | Tokens/s |
|---|---:|
| `pp512` | 1.453,18 |
| `pp2048` | 973,86 |
| `tg128` | 29,98 |

Consumo de memoria en NPU:

| Modo | Pico CMM | Nota |
|---|---:|---|
| 12-bit en codificador de audio (recomendado) | 1.609 MiB | MTMD: buffer de audio < 1 MiB; pico de carga ~823 MiB |
| `AX650_VIT_INT8=1` | 1.510 MiB | Recomendado solo para audio corto con memoria limitada |

Según el autor, las 5 muestras de prueba en chino e inglés (4,16 s a 30,00 s) producen transcripciones 100% idénticas a las de la referencia en CPU x86.

## Requisitos de hardware
- Placa: AXERA AX650 o AX650N, con al menos 4 GiB de memoria CMM recomendados y 2 GiB de memoria de sistema en el host.
- Almacenamiento: aproximadamente 910 MiB para modelo + codificador + binarios; se recomienda reservar al menos 1,5 GiB libres.
- Sistema: dependencias estándar de la placa (`/soc/lib`); los scripts configuran `LD_LIBRARY_PATH`.
- Inferencia en unitaria NPU: no requiere GPU externa; el modelo no está pensado para A100, H100 ni RTX 4090 en esta distribución (no se documenta soporte de esos entornos con estos binarios).
- Despliegue: llama.cpp con `ggml-axera` (binarios ARM64 `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench`, `llama-perplexity`, versión `e0501bdf3`), scripts `run.sh` y `bench.sh`; no se documentan integraciones con vLLM, Ollama ni TGI.
- Latencia y rendimiento estimados: RTF 0,15× a 0,38× (2,7× a 6,8× tiempo real) en AX650N; prefill 1.453,18 tok/s y decoding de ~29,98 tok/s en `llama-bench`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Ejecucion |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3-ASR-0.6B-AX650-llama.cpp | ~0,6B (596.049.920) | 4096 | zh, en, multilingue | Apache-2.0 | NPU AX650/AX650N via llama.cpp (`ggml-axera`) |
| Qwen/Qwen3-ASR-0.6B (base) | ~0,6B | no disponible en la informacion | zh, en, multilingue | Apache-2.0 | GPU/CPU con el stack de Qwen |
| Otras cuantizaciones GGUF de Qwen3-ASR-0.6B | ~0,6B | no disponible | zh, en | Apache-2.0 | llama.cpp en CPU/GPU |
| Modelos ASR embebidos (p. ej. Whisper pequeño) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con Whisper u otros modelos ASR en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y plataforma de ejecución.

## Limitaciones y advertencias
- Es una distribución para AX650/AX650N: los binarios incluidos son ARM64 específicos de la NPU de AXERA; no funcionarán sin adaptación en GPU NVIDIA, CPU x86 u otros aceleradores.
- El modelo base es un ASR de 0,6B con tareas limitadas a transcripción: no ofrece tool calling, agentes, razonamiento multi-paso ni generación de código.
- Las pruebas de precisión reportadas se limitan a 5 muestras en chino e inglés; no hay evaluación pública de WER ni de idiomas adicionales pese a la etiqueta `multilingual`.
- El contexto máximo observado en la configuración es de 4096 tokens, lo que restringe el audio procesable por pasada (las pruebas llegan a 30 s por fragmento).
- No hay datos sobre sesgos del modelo base ni sobre tasas de alucinación.
- Requiere memoria CMM específica (1.609 MiB en modo por defecto, 1.510 MiB con `AX650_VIT_INT8=1`); un CMM inferior a 4 GiB puede impedir la ejecución estable.
- El servicio debe detenerse con `SIGINT` (`Ctrl+C`) para liberar la NPU y la memoria CMM; un cierre abrupto puede dejar recursos ocupados.
- Los scripts de descarga del Hub no tienen permisos de ejecución por defecto y deben invocarse con `sh`.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de adopción ni de casos de producción.
- La licencia Apache-2.0 permite uso comercial con atribución, pero las condiciones del modelo base Qwen3-ASR-0.6B deben respetarse igualmente.

## Enlaces
- Repositorio del modelo: https://huggingface.co/AXERA-TECH/Qwen3-ASR-0.6B-AX650-llama.cpp
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Licencia Apache-2.0 incluida en el repositorio: `LICENSE` del repositorio AXERA-TECH
- Documentación de llama.cpp (no enlazada en la model card): https://github.com/ggml-org/llama.cpp
