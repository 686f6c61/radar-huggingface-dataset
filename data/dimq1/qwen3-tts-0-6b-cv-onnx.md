# DimQ1/Qwen3-TTS-0.6B-CV-ONNX

## Resumen

DimQ1/Qwen3-TTS-0.6B-CV-ONNX es un paquete de pesos convertidos y cuantizados a ONNX del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, junto con su decodificador de codec a 12 Hz. Lo publica el usuario DimQ1 para alimentar su motor de streaming en .NET (DimQ1/qwen3-tts-onnx), ejecutable sobre ONNX Runtime 1.32 con backends de CPU, CUDA y WebGPU. No es un modelo nuevo: es una redistribucion optimizada del release del equipo Qwen, con 0,6 mil millones de parametros en el componente talker y un codec de 12 Hz.

Su relevancia practica esta en que ofrece variantes listas para produccion con cuantizacion especifica por backend: int8 con rotacion Hadamard y GPTQ de 6 bits para CPU, int8 con computo fp16 y captura de grafos CUDA para GPU, y MatMulNBits int8 con computo fp32 para WebGPU. El repositorio ocupa 6,5 GB e incluye tablas de embeddings en int8, tokenizador, configuracion de runtime, un lexico de pronunciacion y un fichero de voces mixtas. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS de Qwen3 (talker + code predictor) con decodificador de codec a 12 Hz; grafo exportado a ONNX |
| Parametros totales | 0,6 B (componente talker, segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (bloque 16 / bloque 32), GPTQ 6 bits bloque 16 con act-order, fp16, fp32; embeddings en int8 bloque 32 con escala fp16 |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (MatMulNBits), embeddings en `*.q8.bin`, configuracion `qwen3_tts_onnx.json` |
| Libreria / runtime | onnxruntime (ONNX Runtime 1.32: CPU, CUDA, WebGPU) |
| Pipeline | text-to-speech (streaming) |
| Tamano del repositorio | 6,5 GB |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice y Qwen/Qwen3-TTS-Tokenizer-12Hz |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-TTS-12Hz-0.6B-CustomVoice, un sistema de sintesis de voz de Qwen que combina un componente generativo (talker) con un predictor de codec y un decodificador de audio que opera a una tasa de 12 Hz. Esta publicacion no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO); esos datos corresponden a las model cards de Qwen, no a esta conversion.

La innovacion de esta ficha esta en la conversion y optimizacion para inferencia en streaming. La variante de CPU usa talker en int8 con bloque 16, code predictor en GPTQ de 6 bits con bloque 16 y act-order (con `down_proj` de la capa 2 y la capa 4 en 8 bits), activaciones int8 y rotacion Hadamard de bloque 32 sobre las entradas de las proyecciones. La variante CUDA emplea MatMulNBits int8 con computo fp16 y grafos `talker_explicit.onnx` y `cp_frame_explicit.onnx` que evitan GroupQueryAttention para poder capturarse como grafos CUDA. La variante WebGPU usa MatMulNBits int8 con computo fp32 y un grafo `cp_frame_static.onnx` para captura. El codec incluye un decodificador en streaming con estado (`codec_post_stream`), variantes con Snake fusionada y Winograd, y una fila extra de ceros (codigo 2048) para el modo opcional `--codebooks`. Las tablas de embeddings se cuantizan a int8 con bloque 32 y una escala fp16 cada 32 valores, con una KL de 0,0002 respecto a la referencia fp16.

## Capacidades

- Sintesis de voz en streaming con baja latencia de primer audio (122-134 ms en CUDA int8-fp16).
- Voces personalizadas: el repositorio incluye `voices.json` con voces mixtas construidas a partir de hablantes integrados (`warm_female`, `deep_male`, `ryan_plus` y otros).
- Correccion de pronunciacion mediante `lexicon.json`: reemplazos de palabra completa aplicados antes de la tokenizacion (por ejemplo, `съешь` → `съЕшь`, leido con e y no con yo).
- Soporte multilingue en ingles, ruso y chino.
- Ejecucion en tres backends: CPU nativa (AVX2), CUDA y WebGPU.
- Modo opcional `--codebooks` con codebooks adicionales soportados por el codec.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Atencion al cliente con voz sintetica en tiempo real: el modo streaming y la latencia de primer audio de 122-134 ms en CUDA permiten respuestas habladas casi inmediatas en lineas de atencion automatizadas, con voces mixtas predefinidas para distintos perfiles de agente.
- Lectura de contenidos en aplicaciones .NET: al estar empaquetado para el motor DimQ1/qwen3-tts-onnx, se integra directamente en aplicaciones de escritorio o servidor .NET que necesiten narrar texto sin depender de servicios en la nube.
- Despliegue en navegador mediante WebGPU: la variante int8 con computo fp32 y `cp_frame_static.onnx` permite sintetizar voz en el cliente sin GPU dedicada en servidor, util para demos, accesibilidad web y aplicaciones de bajo coste.
- Inferencia en CPU sin GPU: la variante q6 con AVX2 alcanza un RTF de 1,21, suficiente para sintesis por lotes o sistemas embebidos donde no hay acelerador grafico.
- Generacion de audiolibros y podcast en ruso o chino: el soporte de ru y zh, junto con el lexico de pronunciacion para casos como `съешь`, reduce errores de lectura en contenido en ruso.
- Prototipado de asistentes de voz multilingues: permite comparar calidad y latencia entre backends (CUDA, WebGPU, CPU) con las mismas voces y el mismo codec antes de fijar una arquitectura de produccion.
- Correccion de pronunciacion en dominios tecnicos: el lexico de reemplazos previos a la tokenizacion permite fijar la lectura de siglas, nombres propios o terminos especializados sin reentrenar el modelo.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados con Parakeet ASR sobre 6 frases en ingles y ruso por 2 semillas, con referencia fp32 (CER 1,35 %, WER 2,65 %), en una GTX 1660 Ti con i7-10750H:

| Configuracion | Stream RTF | Primer audio | CER | WER |
|---|---|---|---|---|
| CUDA int8-fp16 | 0,28 | 122-134 ms | 0,48 % | 0,76 % |
| WebGPU int8 | 0,64 | 297 ms | 0,00 % | 0,00 % |
| CPU q6 | 1,21 | 483 ms | 0,63 % | 1,52 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; al ser un modelo TTS, las metricas relevantes son CER, WER y RTF, que si aparecen en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 6,5 GB, pero cada carpeta de precision contiene solo los pesos de su backend, por lo que el consumo en ejecucion es una fraccion de ese total.
- GPU recomendadas: la model card reporta resultados en una GTX 1660 Ti (6 GB) con CUDA int8-fp16; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en GTX 1660 Ti con la variante CUDA int8-fp16.
- Opciones de despliegue: ONNX Runtime 1.32 con backends CPU (motor nativo AVX2), CUDA y WebGPU, a traves del motor DimQ1/qwen3-tts-onnx. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,28 en CUDA, 0,64 en WebGPU y 1,21 en CPU; primer audio de 122-134 ms, 297 ms y 483 ms respectivamente.
- Descarga: `hf download DimQ1/Qwen3-TTS-0.6B-CV-ONNX --local-dir models`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, del que esta publicacion es una conversion cuantizada a ONNX con mejoras de inferencia (cuantizacion por backend, captura de grafos CUDA, decodificador de codec en streaming); no se aportan metricas del modelo base para comparar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3-TTS, los sesgos del modelo original se heredan.
- Riesgo de alucinacion: en TTS se manifiesta como errores de pronunciacion o prosodia; la evaluacion reportada con Parakeet ASR muestra CER de hasta 0,63 % y WER de hasta 1,52 % en CPU q6, y la referencia fp32 ya parte de CER 1,35 % / WER 2,65 %.
- Limitaciones de idioma: solo se declaran en, ru y zh; no hay soporte documentado de castellano.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales conocidas para uso comercial, pero los pesos derivan del release de Qwen y deben consultarse las model cards originales para el uso previsto.
- Caveats de produccion: las metricas se obtuvieron con solo 6 frases por idioma y 2 semillas en una GTX 1660 Ti; la generalizacion a otros dominios y hardware no esta verificada. El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en produccion.
- El motor dependiente (DimQ1/qwen3-tts-onnx) es un proyecto de un unico autor; su mantenimiento y soporte no estan garantizados.
- La variante CPU q6 tiene RTF de 1,21, es decir, mas lento que tiempo real; no es adecuada para streaming interactivo en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/DimQ1/Qwen3-TTS-0.6B-CV-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Tokenizador de codec: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Motor de inferencia: https://github.com/DimQ1/qwen3-tts-onnx
