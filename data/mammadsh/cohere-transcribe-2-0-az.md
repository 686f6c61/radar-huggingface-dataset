# mammadsh/cohere-transcribe-2.0-az

## Resumen

Cohere Transcribe 2.0 AZ es un modelo de reconocimiento automático del habla (ASR) en ázerí, ajustado por el usuario mammadsh a partir del modelo base CohereLabs/cohere-transcribe-2.0. Con 2,16 mil millones de parámetros y arquitectura FastConformer, está especializado en transcripción de voz en ázerí y se distribuye bajo licencia Apache 2.0, lo que permite su uso comercial sin restricciones.

El ajuste se realizó sobre 1.025,02 horas únicas verificadas de audio en ázerí (592.317 clips sin fuga de datos) procedentes de múltiples corpus como FLEURS, Common Voice 22.0, WorldSpeech, YODAS3 y varios conjuntos de audiolibros y noticias. El modelo declara un WER del 7,06 % (CER 2,18 %) en el conjunto de test cerrado de FLEURS en ázerí y un WER del 8,55 % en el conjunto de desarrollo URL-disjoint de WorldSpeech.

Su relevancia radica en ser uno de los pocos modelos ASR de alta calidad específicamente orientados al ázerí, un idioma de bajos recursos dentro del ecosistema de IA abierta, con familia completa de variantes (MLX 4/8 bits para Apple Silicon, ONNX para navegador y una versión Nano de 456 M parámetros) que facilitan su despliegue en distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (cohere_asr_v2, transformer encoder-decoder para ASR) |
| Parametros totales | 2.164.046.199 (~2,16 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo declara max_new_tokens=512 durante la evaluación) |
| Tipos de cuantizacion | BF16 (versión principal); MLX 8 bits y 4 bits; ONNX q4f16 y q4; Nano en BF16, MLX 8 bits y ONNX |
| Idiomas soportados | Azerbaiyano (az) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch BF16); MLX; ONNX |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer, una variante de la arquitectura Conformer optimizada para reconocimiento del habla que combina bloques de atención y convoluciones para procesar secuencias de audio largas de forma eficiente. El ajuste se realizó sobre CohereLabs/cohere-transcribe-2.0, un modelo ASR de 2,15 B de parámetros, especializándolo en ázerí mediante entrenamiento supervisado sobre 1.025,02 horas únicas verificadas (592.317 clips) de audio en ázerí procedentes de 14 conjuntos de datos distintos, incluyendo FLEURS, Common Voice 22.0, WorldSpeech, YODAS3, audiolibros, noticias y datasets de TTS.

La evaluación emplea normalización específica para ázerí (Unicode NFC, conversión de İ→i e I→ı, minúsculas y eliminación de puntuación), max_new_tokens=512, repetition_penalty=1,08 en decodificación beam=4 y un mecanismo "ConsecutiveCycleLoopGuard" para evitar bucles de repetición. No se dispone de información sobre el uso de RLHF o DPO en el proceso de ajuste.

## Capacidades

- Transcripción de voz a texto en ázerí con reconocimiento automático del habla.
- Decodificación greedy y beam search (beam=4), con penalización de repetición configurable.
- Protección frente a bucles de repetición mediante ConsecutiveCycleLoopGuard.
- Evaluado en condiciones reales con ruido, reverberación y habla rápida (benchmark propio RealWorld-360).
- No se declara soporte de tool calling, agentes, visión ni capacidades multilingües más allá del ázerí.
- Compatible con el pipeline automatic-speech-recognition de transformers.

## Casos de uso

- Transcripción de noticias y boletines informativos en ázerí: el modelo obtiene un 4,63 % de WER en el subconjunto de noticias del benchmark RealWorld-360, lo que lo hace adecuado para archivar y digitalizar emisiones de radio y televisión.
- Subtitulado automático de vídeo y audio en ázerí: con 2,16 B de parámetros y decodificación greedy a 121–181× tiempo real en GPU, permite generar subtítulos en lote para plataformas de contenido.
- Digitalización de audiolibros y archivos culturales: los conjuntos de entrenamiento incluyen audiolibros y datasets de TTS, y el modelo está optimizado para voz limpia, adecuado para bibliotecas y archivos históricos.
- Atención al cliente y call centers en ázerí: la transcripción de llamadas grabadas en condiciones de ruido moderado permite análisis de calidad y búsqueda sobre conversaciones.
- Sistemas de accesibilidad para hablantes de ázerí: transcripción de voz a texto para interfaces de accesibilidad y aplicaciones de dictado.
- Investigación lingüística y sociolingüística: corpus masivos de transcripciones en ázerí para estudios de dialectos, léxico y variación.
- Integración en pipelines de datos para entrenar otros modelos de NLP en ázerí: el alto rendimiento (121–181× RT en greedy) facilita procesar grandes volúmenes de audio.

## Benchmarks y rendimiento

Todos los resultados son declarados por el autor del modelo. La normalización aplicada es específica para ázerí (Unicode NFC, İ→i, I→ı, minúsculas, sin puntuación).

### FLEURS Azerbaijani (test) y WorldSpeech Azerbaijani (dev, 524 clips)

| Metrica | Valor |
|---|---|
| WER (beam=4) — FLEURS-az test | 7,06 % |
| CER (beam=4) — FLEURS-az test | 2,18 % |
| WER (greedy) — FLEURS-az test | 7,17 % |
| CER (greedy) — FLEURS-az test | 2,22 % |
| WER (greedy) — WorldSpeech-az dev | 8,55 % |
| CER (greedy) — WorldSpeech-az dev | 3,79 % |

### Benchmark real-world propio (RealWorld-360, 360 clips, greedy)

| Metrica | Valor |
|---|---|
| WER / CER | 16,32 % / 7,07 % |
| Bucles detectados | 0 |
| WER en subconjunto de noticias | 4,63 % |
| WER en subconjunto con ruido/reverberación/habla rápida | 21,07 % |

### Comparativa con la variante Nano del mismo autor (456 M, v5 KD, BF16)

| Modelo | FLEURS-az test WER / CER (beam=4) | WorldSpeech-az dev WER / CER (beam=4) | RealWorld-360 WER / CER | Velocidad |
|---|---|---|---|---|
| Flagship AZ (2,15 B) | 7,06 % / 2,18 % | — | 16,32 % / 7,12 % (0 bucles) | 44–64× RT (beam=4), 121–181× RT (greedy) |
| Nano AZ (456 M) | 10,87 % / 3,21 % | 10,75 % / 4,89 % | 18,76 % / 8,71 % (0 bucles) | 92–139× RT |

### Variantes MLX (Apple M2 Max, greedy)

| Modelo | RealWorld-360 WER / CER | Velocidad |
|---|---|---|
| MLX 8 bits | 16,27 % / 7,00 % (0 bucles) | 20,1× RT |
| MLX 4 bits | 16,52 % / 7,20 % (0 bucles) | 21,3× RT |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 4,1 GiB en BF16 (tamaño del repositorio principal: 4,4 GB).
- GPU recomendadas: cualquier GPU con al menos 6–8 GB de VRAM para BF16; A100, H100 y RTX 4090 son opciones sobradas.
- En consumer GPU: cabe en tarjetas con 8 GB o más (RTX 3060, RTX 4070, etc.). Las variantes MLX 8 bits (2,4 GiB) y 4 bits (1,5 GiB) están pensadas para Apple Silicon (M2 Max medido a 20–21× RT). La versión ONNX q4f16 ocupa 1,66 GB y puede ejecutarse en navegador vía WebGPU/WASM.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), MLX para Apple Silicon, ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 121–181× tiempo real con decodificación greedy en GPU; 44–64× RT con beam=4. En M2 Max, 20,1× RT (MLX 8 bits) y 21,3× RT (MLX 4 bits). La Nano alcanza 92–139× RT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLEURS-az) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mammadsh/cohere-transcribe-2.0-az | 2,15 B | No disponible | WER 7,06 % (beam=4) | Apache 2.0 | Hugging Face, variantes MLX/ONNX/Nano |
| mammadsh/cohere-transcribe-2.0-nano-az | 456 M | No disponible | WER 10,87 % (beam=4) | Apache 2.0 | Hugging Face, variantes MLX/ONNX |
| CohereLabs/cohere-transcribe-2.0 (base) | ~2,15 B | No disponible | No disponible para ázerí | No disponible en la información | Hugging Face |

No se dispone de datos de otros modelos ASR comparables en ázerí en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para ázerí; no debe esperarse buen rendimiento en otros idiomas.
- El rendimiento cae significativamente en condiciones de ruido, reverberación o habla rápida: 21,07 % de WER en el subconjunto difícil del benchmark RealWorld-360 frente al 4,63 % en noticias limpias.
- Riesgo de alucinación y bucles de repetición: la evaluación usa ConsecutiveCycleLoopGuard y repetition_penalty=1,08 para mitigarlos; en producción conviene configurar mecanismos equivalentes.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base CohereLabs/cohere-transcribe-2.0 y de los datasets empleados.
- El tamaño del contexto y la duración máxima de audio procesable no se especifican en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante MLX 8 bits: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-mlx-8bit
- Variante MLX 4 bits: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-mlx-4bit
- Variante ONNX: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-ONNX
- Variante Nano: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Variante Nano MLX 8 bits: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- Variante Nano ONNX: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX
