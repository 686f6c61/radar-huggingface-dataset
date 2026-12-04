# MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit

## Resumen

Qwen3-ASR-1.7B-TermFT-MLX-8bit es un modelo de reconocimiento automatico del habla (ASR) derivado de Qwen/Qwen3-ASR-1.7B, afinado por MoYoYoTech y exportado a formato MLX cuantizado a 8 bits para su ejecucion en Apple Silicon. Su proposito especifico es transcribir charlas tecnicas en chino que intercalan terminos y nombres de producto en ingles (OpenHarmony, ArkWeb, vLLM, LLaMA Factory, Ascend, etc.), un escenario de code-switching que los sistemas ASR genericos tienden a degradar.

El modelo conserva la arquitectura original de Qwen3-ASR: un codificador de audio seguido de un decodificador de texto tipo transformer, con 2.038.052.480 parametros totales. El fine-tune se aplico exclusivamente sobre el decodificador de texto, manteniendo el codificador de audio congelado, y se entreno sobre aproximadamente 37 horas de audio que combinan datos sinteticos generados con TTS, corpus ASCEND y grabaciones reales de conferencias GOSIM con pseudo-etiquetas.

Es relevante para desarrolladores que necesitan transcripcion local en Mac con soporte de vocabulario tecnico personalizable mediante listas de palabras clave pasadas como contexto. El modelo se distribuye bajo licencia Apache 2.0, pesa 2.5 GB en el repositorio y se ejecuta mediante el crate Rust qwen3-asr-mlx del proyecto OminiX-MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + decodificador de texto transformer (Qwen3-ASR) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine con group size 64 (decodificador de texto); codificador de audio en bf16 sin cuantizar |
| Idiomas soportados | Chino (zh) e ingles (en), con enfasis en habla code-switched zh-en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de Qwen3-ASR: un codificador de audio que procesa la senal y un decodificador de texto autorregresivo que genera la transcripcion. En esta exportacion, el codificador permanece en bf16 sin cuantizar mientras que el decodificador se cuantiza a 8 bits con cuantizacion afin por grupos de 64, un esquema identico al de mlx-community/Qwen3-ASR-1.7B-8bit. El fine-tune afecto solo al decodificador de texto (el codificador quedo congelado), con learning rate 1e-5, 2 epocas y batch efectivo de 128, usando el script SFT de Qwen con una correccion para batches con padding a la izquierda.

Los datos de entrenamiento suman aproximadamente 37 horas: 7.664 frases construidas alrededor de unos 1.150 terminos y nombres tecnicos (generadas con Qwen3.8-27B), locutadas con Qwen3-TTS con 9 voces y aumentadas (12,5 h); datos de entrenamiento ASCEND en chino y code-switched (6,9 h); y 17,5 h de audio real de charlas GOSIM con pseudo-etiquetas de Qwen3-ASR y gpt-transcribe fusionadas por un LLM local. No se menciona RLHF ni DPO. La innovacion practica es el condicionamiento por palabras clave: el modelo acepta una lista separada por comas de terminos esperados en la grabacion, lo que eleva el recall de terminos tecnicos del 83,3 % al 93,8 % en la evaluacion del autor.

## Capacidades

- Transcripcion de voz a texto en chino e ingles, con manejo especifico de habla code-switched zh-en.
- Reconocimiento reforzado de terminos tecnicos y nombres de producto mediante contexto de palabras clave.
- Procesamiento de audio a 16 kHz mono.
- Generacion de transcripciones con puntuacion y numeros en formato arabe (el fine-tune incrementa el uso de digitos).
- Guardas de decodificacion integradas en el crate: penalizacion de repeticion, presupuesto de tokens por segundo de audio y re-transcripcion sin contexto si el modelo devuelve la lista de palabras clave.
- Ejecucion local en Apple Silicon mediante MLX y el crate Rust qwen3-asr-mlx.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion de charlas tecnicas y conferencias: el modelo esta afinado sobre charlas GOSIM reales y acepta la lista de productos y terminos del titulo o abstract de cada ponencia, lo que reduce errores en nombres como OpenHarmony o vLLM.
- Subtitulado de contenido divulgativo zh-en: su manejo del code-switching permite generar subtitulos donde el ponente alterna chino e ingles sin cambiar de modelo.
- Actas de reuniones de ingenieria: pasando como contexto los nombres de proyectos, APIs y componentes internos del equipo, se obtienen transcripciones con terminologia correcta para su posterior indexacion.
- Investigacion en ASR code-switched: el repositorio incluye el conjunto de evaluacion (1.232 clips, 7,6 h, segmentos y subtitulos OCR) para reproducir resultados y comparar sistemas.
- Prototipado local en Mac: desarrolladores que trabajan en Apple Silicon pueden integrar transcripcion en sus herramientas sin depender de servicios en la nube, cargando el modelo con el crate Rust.
- Generacion de datos etiquetados: las transcripciones con alto recall de terminos sirven como punto de partida para anotar corpus tecnicos en chino e ingles.

## Benchmarks y rendimiento

Evaluacion sobre 16 charlas GOSIM no vistas en entrenamiento (1.232 clips, 7,6 h), referencia obtenida por OCR de los subtitulos de los organizadores. Cada celda muestra bruto / limpiado.

| Sistema | CER (fillers eliminados) | MER | WER en ingles | Recall de terminos |
|---|---|---|---|---|
| Base, bf16 | 14,18 / 10,99 | 13,28 / 10,12 | 55,2 / 52,1 | 83,3 / 85,1 |
| Base + keywords por charla, bf16 | 14,09 / 10,88 | 13,25 / 10,04 | 52,1 / 48,4 | 88,8 / 90,4 |
| Fine-tuned, bf16 | 14,00 / 10,79 | 13,09 / 9,91 | 48,3 / 44,2 | 91,0 / 92,7 |
| Fine-tuned + keywords, bf16 | 13,90 / 10,69 | 13,07 / 9,87 | 46,0 / 41,7 | 93,6 / 95,0 |
| Base, crate Rust, 8-bit | 14,27 / 11,09 | 13,35 / 10,17 | 55,0 / 52,1 | 82,6 / 84,4 |
| Este modelo + keywords, crate Rust, 8-bit | 13,99 / 10,78 | 13,17 / 9,97 | 46,6 / 42,3 | 93,8 / 95,3 |
| OpenAI gpt-transcribe | 14,76 / 11,88 | 13,70 / 10,92 | 46,6 / 42,5 | 87,2 / 89,0 |

La cuantizacion a 8 bits cuesta aproximadamente 0,1 puntos de CER. En mandarin general el fine-tune degrada ligeramente: KeSpeech pasa de 5,44 a 5,77 CER y AISHELL-1 de 2,74 a 2,83 (bf16), en parte por mayor uso de digitos arabigos. En cambio, el MER code-switched de ASCEND mejora de 15,7 a 12,7.

## Requisitos de hardware

- VRAM/unificated memory estimada: unos 2,46 GB para los pesos en 8 bits, mas overhead de ejecucion; el repositorio ocupa 2,5 GB.
- Plataforma objetivo: Apple Silicon (MLX); no se documenta soporte CUDA.
- Cabe en cualquier Mac con Apple Silicon con memoria unificada suficiente (8 GB en adelante es viable por el tamano del modelo).
- Despliegue mediante el crate Rust qwen3-asr-mlx (ejemplo `transcribe` y API `Qwen3ASR::load`).
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-TermFT-MLX-8bit (este) | 2,04 B | zh, en (code-switching) | Apache 2.0 | MLX safetensors 8-bit | Afinado para terminos tecnicos; recall 93,8 % con keywords |
| Qwen/Qwen3-ASR-1.7B (base) | 1,7 B (nominal) | zh, en | Apache 2.0 | safetensors | Sin fine-tune; recall 82,6 % en 8-bit |
| mlx-community/Qwen3-ASR-1.7B-8bit | 1,7 B (nominal) | zh, en | Apache 2.0 | MLX safetensors 8-bit | Mismo layout de pesos, sin afinado de terminos |
| OpenAI gpt-transcribe (servicio) | No disponible | Multilingue | Propietaria | API | CER 14,76 / 11,88 y recall 87,2 / 89,0 en el mismo conjunto |

## Limitaciones y advertencias

- El fine-tune esta orientado a charlas tecnicas zh-en; en mandarin general empeora ligeramente (KeSpeech 5,44 a 5,77 CER; AISHELL-1 2,74 a 2,83).
- El WER en ingles absoluto (46,6 / 42,3) sobreestima el error real: en una revision manual de 60 errores, solo 15 eran fallos del modelo, 17 eran formato de numeros y 26 provenian de los subtitulos de referencia.
- Las palabras clave que no aparecen en la grabacion empujan al modelo a escribir terminos no pronunciados; deben limitarse a las presentes en el audio.
- La lista de keywords pasada con `--keywords` (envuelta en una frase en chino) rindio peor que la lista desnuda con `--context`.
- Solo soporta chino e ingles; no hay evidencia de otros idiomas.
- Riesgo de alucinacion en audio casi silencioso: el modelo puede devolver la propia lista de palabras clave, aunque el crate incluye una re-transcripcion de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (ASCEND, grabaciones GOSIM, pseudo-etiquetas de gpt-transcribe) pueden tener sus propias condiciones que conviene revisar.
- Dependencia de la plataforma MLX y del crate Rust qwen3-asr-mlx; el codigo de soporte estaba en una rama (`feat/qwen3-asr-termft-gosim`) pendiente de fusion en el momento de la publicacion.
- Modelo con muy poca traccion (28 descargas, 0 likes) y sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio OminiX-MLX: https://github.com/OminiX-ai/OminiX-MLX
- Crate qwen3-asr-mlx: https://github.com/OminiX-ai/OminiX-MLX/tree/main/qwen3-asr-mlx
- Resultados del fine-tune: https://github.com/OminiX-ai/OminiX-MLX/blob/main/qwen3-asr-mlx/finetune/RESULTS.md
- Pipeline de fine-tune: https://github.com/OminiX-ai/OminiX-MLX/tree/main/qwen3-asr-mlx/finetune
- Pull request de integracion: https://github.com/OminiX-ai/OminiX-MLX/pull/33
- Exportacion MLX equivalente: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-8bit
