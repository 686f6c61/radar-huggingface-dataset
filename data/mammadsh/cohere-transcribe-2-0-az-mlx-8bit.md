# mammadsh/cohere-transcribe-2.0-az-mlx-8bit

## Resumen

`mammadsh/cohere-transcribe-2.0-az-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0` especializado en azerbaiyano (`az`), publicado por el usuario `mammadsh`. El modelo deriva de la variante ajustada `mammadsh/cohere-transcribe-2.0-az` y está pensado para ejecutarse localmente en Macs con Apple Silicon (M1/M2/M3/M4) mediante la librería `mlx-audio`.

El problema que resuelve es doble: por un lado, ofrece transcripción de voz en azerbaiyano, un idioma con pocos recursos y con escasa cobertura de calidad en los sistemas ASR comerciales; por otro, empaqueta un modelo de 2,15 mil millones de parámetros en 2,4 GiB, de modo que cabe en memoria unificada de equipos de consumo Apple sin depender de la nube.

Es relevante ahora porque combina una licencia permisiva (Apache 2.0), un formato nativo para el motor MLX y métricas locales declaradas de 16,27 % WER y 7,00 % CER en un conjunto de evaluación real, con una velocidad de 20,1 veces tiempo real en un M2 Max. El repositorio ocupa 2,6 GB y no registra descargas ni «likes» en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `cohere_asr_v2`, familia Cohere Transcribe 2.0) |
| Parámetros totales | 2,15 B |
| Parámetros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); el autor publica también variantes 4 bits en MLX y ONNX q4/q4f16 |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base: solo se indica el identificador de arquitectura `cohere_asr_v2` y que se trata de un modelo de tipo encoder-decoder de ASR de la familia Cohere Transcribe 2.0. La variante aquí presentada es una cuantización a 8 bits del modelo ajustado `mammadsh/cohere-transcribe-2.0-az` (4,1 GiB en PyTorch BF16), que conserva el tamaño de 2,15 B parámetros y reduce el peso a 2,4 GiB manteniendo, según el autor, un rendimiento equivalente al BF16 original.

El ajuste en azerbaiyano se realizó sobre una mezcla de conjuntos de datos de voz y texto declarados: `LocalDoc/azerbaijani_asr`, `disco-eth/WorldSpeech`, `espnet/yodas3`, `tahmaz/azerbaijani-asr-news1`, `tahmaz/azerbaijani-asr-zenfira`, `asmarhajizada/azerbaijani-audiobooks`, `LocalDoc/fleurs-azerbaijani-asr`, `Vaqif0000/sara-az-tts`, cuatro conjuntos de TTS de `ughurabbasov`, `fsicoli/common_voice_22_0` y `shunyalabs/azerbaijani-speech-dataset`. No se indica el número total de horas o tokens empleados, la composición exacta por fuente ni si hubo fases de RLHF o DPO. Tampoco se documenta el uso de decodificación especulativa ni técnicas de atención lineal.

## Capacidades

- Reconocimiento automático del habla en azerbaiyano (`az`), con decodificación greedy y beam search (beam=4) según los resultados reportados.
- Transcripción de audio de dominio general, con evaluación específica en emisiones de noticias no vistas (4,55 % WER) y en audio ruidoso con reverberación y habla rápida (21,91 % WER), siempre según las cifras locales del autor.
- Endurecimiento frente a anomalías de generación: el autor declara 0 bucles y 0 caracteres `U+0307` combinados en la evaluación real, con guardas de repetición (`ConsecutiveCycleLoopGuard` y `repetition_penalty=1.08` para beam=4).
- Normalización específica del azerbaiyano en la evaluación: Unicode NFC, conversión de `İ` a `i` e `I` a `ı`, minúsculas y eliminación de puntuación.
- Ejecución local en Apple Silicon mediante `mlx-audio` sobre el framework MLX.
- No consta soporte de tool calling, capacidades de agente, multilingüismo fuera de `az`, visión, audio de entrada más allá de la transcripción ni entrada de texto libre por el momento.

## Casos de uso

- Transcripción de noticiarios y boletines informativos azerbaiyanos: el modelo declara 4,55 % WER en emisiones no vistas, por lo que resulta adecuado para digitalizar archivos audiovisuales con audio limpio y una única voz predominante.
- Subtitulado de vídeos en local en Macs: con MLX y 2,4 GiB de pesos puede transcribir a más de 20 veces tiempo real en un M2 Max, sufficiente para procesar horas de material en minutos sin servicio externo.
- Actas y transcripciones de reuniones y entrevistas en azerbaiyano: la velocidad de 20,1 RT permite procesar grabaciones largas por lotes antes de tareas posteriores de resumen o búsqueda.
- Procesamiento de entrevistas y grabaciones de investigación con calidad variable: el modelo se ha evaluado explícitamente en condiciones de ruido, reverberación y habla acelerada, donde el autor reporta 21,91 % WER, lo que orienta sobre su fiabilidad en esos entornos.
- Archivo y digitalización de audiolibros y recursos TTS reutilizados para datos: los datasets de audiolibros y TTS declarados en el ajuste indican exposición a este tipo de audio, e puede emplear para etiquetar o validar dichos materiales.
- Sistemas de accesibilidad en dispositivos Apple locales: al no requerir conexión externa, se puede integrar en una aplicación de escritorio para dictado o lectura de contenidos en azerbaiyano.
- Validación de pipelines de ASR en centros de datos con Apple Silicon: permite servir múltiples instancias en un mismo Mac Studio dado el reducido tamaño de 2,4 GiB.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, FLEURS azerbaiyano, split de test, sobre el modelo fuente en BF16):

| Conjunto | Decodificación | WER (%) | CER (%) |
|---|---|---|---|
| FLEURS Azerbaijani (test, BF16) | beam=4 | 7,06 | 2,18 |
| FLEURS Azerbaijani (test, BF16) | greedy | 7,17 | 2,22 |

Evaluaciones locales adicionales reportadas en la model card (sin verificar):

| Modelo | Params | Decodificación | FLEURS-az test WER / CER | WorldSpeech-az dev WER / CER | RealWorld-360 WER / CER (bucles) | Velocidad |
|---|---:|---|---:|---:|---:|---:|
| `mammadsh/cohere-transcribe-2.0-az` (BF16) | 2,15 B | beam=4 | 7,06 % / 2,18 % | 8,60 % / 3,92 % | 16,32 % / 7,12 % (0) | 44-64× RT |
| `mammadsh/cohere-transcribe-2.0-az` (BF16) | 2,15 B | greedy | 7,17 % / 2,22 % | 8,55 % / 3,79 % | 16,32 % / 7,07 % (0) | 121-181× RT |
| `cohere-transcribe-2.0-az-mlx-8bit` (M2 Max) | 2,15 B | greedy | no disponible | no disponible | 16,27 % / 7,00 % (0) | 20,1× RT |
| `cohere-transcribe-2.0-az-mlx-4bit` (M2 Max) | 2,15 B | greedy | no disponible | no disponible | 16,52 % / 7,20 % (0) | 21,3× RT |
| `cohere-transcribe-2.0-nano-az` (BF16) | 456 M | beam=4 | 10,87 % / 3,21 % | 10,75 % / 4,89 % | 18,76 % / 8,71 % (0) | 92-139× RT |
| `cohere-transcribe-2.0-nano-az` (BF16) | 456 M | greedy | 11,37 % / 3,39 % | 10,96 % / 4,93 % | 19,14 % / 8,91 % (0) | 193-333× RT |
| `cohere-transcribe-2.0-nano-az-mlx-8bit` (M2 Max) | 456 M | greedy | no disponible | no disponible | 19,20 % / 8,95 % (0) | 42,9× RT |

La model card no acompaña los resultados de FLEURS y WorldSpeech para la variante MLX de 8 bits; solo se reportan los de RealWorld-360 en M2 Max. Todas las cifras son declaraciones del autor y aparecen marcadas como no verificadas.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 2,4 GiB de pesos en 8 bits; el tamaño del repositorio es de 2,6 GB, por lo que se necesita holgura adicional para buffers de activación y el runtime de MLX.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y M4) con MLX; el autor verificó el modelo en un M2 Max.
- El modelo no cabe en GPU de consumo NVIDIA en este formato, porque MLX es específico de Apple Silicon; para esas plataformas habría que usar las variantes PyTorch BF16 (4,1 GiB) u ONNX del autor.
- Opciones de despliegue: `mlx-audio` (librería declarada), y en caso de usar el modelo padre, PyTorch u ONNX según las variantes publicadas. No consta soporte directo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 20,1 veces tiempo real en un M2 Max con decodificación greedy, según las mediciones locales del autor; el modelo BF16 equivalente alcanza 121-181× RT y el modelo nano MLX 8 bits 42,9× RT en el mismo equipo.
- No es aplicable el uso de CUDA: el formato MLX requiere los frameworks de Apple, por lo que no se pueden usar A100, H100 ni RTX 4090 con estos pesos.

## Comparativa con modelos similares

| Modelo | Params | Formato / tamaño | WER RealWorld-360 (greedy) | Velocidad | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `mammadsh/cohere-transcribe-2.0-az-mlx-8bit` | 2,15 B | MLX 8 bits / 2,4 GiB | 16,27 % | 20,1× RT (M2 Max) | Apache 2.0 | Hugging Face |
| `mammadsh/cohere-transcribe-2.0-az` (BF16) | 2,15 B | PyTorch BF16 / 4,1 GiB | 16,32 % | 121-181× RT (GPU no especificada) | Apache 2.0 | Hugging Face |
| `mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit` | 456 M | MLX 8 bits / 542 MiB | 19,20 % | 42,9× RT (M2 Max) | Apache 2.0 | Hugging Face |
| `mammadsh/cohere-transcribe-2.0-az-mlx-4bit` | 2,15 B | MLX 4 bits / 1,5 GiB | 16,52 % | 21,3× RT (M2 Max) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y del mismo modelo base; no se han aportado en la información disponible modelos ASR de terceros con los que contrastar.

## Limitaciones y advertencias

- Cobertura lingüística restringida al azerbaiyano: no se garantiza ningún rendimiento fuera de `az` y no consta soporte multilingüe.
- El rendimiento en audio ruidoso, con reverberación o habla acelerada cae hasta un 21,91 % WER según las cifras del propio autor, frente al 4,55 % en noticias limpias; conviene no asumir el WER de FLEURS en producción.
- Todas las métricas son declaraciones del autor no verificadas por terceros; el model-index marca explícitamente `verified: false`.
- El repositorio tiene 0 descargas y 0 «likes» en el momento de la ficha, por lo que la validación comunitaria es nula.
- Formato exclusivo para Apple Silicon: no se puede desplegar en GPUs NVIDIA, servidores x86 ni servicios en la nube convencionales sin recurrir a las variantes PyTorch u ONNX del autor.
- Riesgo de alucinación y de bucles de repetición en transcripciones largas o con audio degradado; el propio autor recomienda guardas de repetición (`repetition_penalty=1.08` y `ConsecutiveCycleLoopGuard`), lo que indica que la salida no es auto-suficiente en todos los casos.
- Las métricas publicadas en FLEURS y WorldSpeech corresponden al modelo BF16; para esta variante MLX 8 bits solo consta la evaluación en RealWorld-360.
- No se documenta el número de tokens o horas de entrenamiento, la composición exacta del dataset ni las técnicas de ajuste, lo que limita la reproducibilidad del proceso de entrenamiento.
- Licencia Apache 2.0: permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Los datos de entrenamiento incluyen conjuntos de voz sintética (TTS) y de terceros con condiciones propias; conviene revisar las licencias de cada fuente antes de uso comercial en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-mlx-8bit
- Modelo base ajustado: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante MLX 4 bits: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-mlx-4bit
- Variante ONNX: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-ONNX
- Variante nano: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Conjunto de evaluación FLEURS azerbaiyano: https://huggingface.co/datasets/LocalDoc/fleurs-azerbaijani-asr
