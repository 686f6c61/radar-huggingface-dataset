# basyauma-tech/Basyauma-ASR-Lite-MLX

## Resumen
Basyauma-ASR-Lite-MLX es un modelo de reconocimiento automático del habla (ASR) en japonés desarrollado por basyauma-tech, publicado en formato MLX para ejecutarse localmente en Macs con Apple Silicon. El modelo está diseñado para transcribir reuniones y lectura en voz alta en japonés, priorizando la legibilidad del texto resultante mediante la reducción de muletillas y repeticiones mecánicas en la decodificación. Es la conversión a MLX del modelo PyTorch original `basyauma-tech/Basyauma-ASR-Lite`, sin reentrenamiento durante la conversión.

Se distribuye bajo licencia Apache-2.0 con pesos en safetensors cuantizados en 6 bits (bloques de 128 elementos) para las principales matrices acústicas, ocupando unos 467 MB en disco. La arquitectura es un transductor autorregresivo (RNN-T) con un codificador acústico de 24 capas de anchura 1.024 y un predictor de historial de texto de anchura 1.152. Su relevancia actual radica en ofrecer ASR japonés offline y local en hardware de consumo Apple, con un rendimiento en CPU (DGX Spark) de 11,6x en tiempo real y en GPU Metal (M5 Max) de 94,9x en tiempo real sobre FLEURS.

El modelo está orientado a la generación de actas de reunión y transcripción de lectura, con un CER medio de 21,33 % en reuniones internas y 2,61 % en lectura FLEURS sin ruido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transductor autorregresivo (RNN-T): codificador acústico de 24 capas (anchura 1.024), predictor de historial (anchura 1.152, con 4 estados previos), proyección conjunta de anchura 640 |
| Parámetros totales | 557.409.094 (según model card); los metadatos del Hub indican 129.614.662 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; segmenta audio de más de 30 s en cortes de 24-29 s por baja energía. Entrada: audio mono 16 kHz |
| Tipos de cuantización | 6 bits en bloques de 128 elementos para 193 matrices acústicas principales |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |
| Tamaño del repo | 0,5 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de transductor autorregresivo (RNN-T). El codificador acústico tiene 24 capas de anchura 1.024: procesa características espectrales en dos desplazamientos de unos 10 ms con los mismos coeficientes hasta la capa 8 y promedia ambas salidas; las 16 capas restantes se calculan una sola vez. El predictor de historial de texto tiene anchura 1.152 e incorpora los 4 estados de historial más recientes. La salida conjunta combina características acústicas e historial en una proyección de anchura 640 que selecciona entre un vocabulario de 3.072 símbolos y avances temporales en el audio.

El entrenamiento se realizó sobre lectura en japonés de fuentes públicas, textos cortos, combinaciones de ambos y ruido sintético; los datasets citados son `google/fleurs` y `fixie-ai/common_voice_17_0`. Se empleó destilación del conocimiento de un modelo profesor mediante representaciones intermedias y probabilidades de la siguiente etiqueta y del avance temporal, incluyendo un profesor interno ajustado con audio no público. No se distribuyen las fuentes de audio, las transcripciones de referencia ni los pesos del profesor. La conversión a MLX no implicó reentrenamiento.

## Capacidades
- Transcripción de voz en japonés a partir de fichero de audio (mono, 16 kHz) o de array numpy float32.
- Normalización automática: conversión a mono (promedio de canales) y remuestreo a 16 kHz.
- Segmentación automática de audios largos (>30 s) en cortes de 24-29 s buscando zonas de baja energía.
- Reconocimiento de segmentos con hablante y marcas de inicio/fin proporcionados por el llamador (`transcribe_segments`), agrupando segmentos próximos del mismo hablante.
- Procesamiento por lotes (`transcribe_batch`) con control de tamaño de lote, manteniendo el orden de entrada.
- Decodificación con supresión de muletillas y reducción de repeticiones mecánicas, devolviendo cadena vacía si no detecta habla.
- Inferencia offline tras la descarga; no requiere conexión de red.
- Ejecución en CPU y en GPU Metal de Apple Silicon con multiplicación de matrices cuantizadas.
- No dispone de visión, tool calling, agentes, razonamiento multietapa ni capacidades multilingües distintas del japonés.

## Casos de uso
- Actas de reunión en japonés: el modelo está entrenado y evaluado específicamente sobre reuniones internas (CER medio 21,33 %) y genera texto legible con pocos marcadores de muletilla; se usaría en pipelines de transcripción post-reunión con separación de hablantes previa para explotar `transcribe_segments`.
- Transcripción de lectura en voz alta offline: en FLEURS japonés obtiene 2,61 % de CER sin ruido y 3,14 % con ruido de 10 dB en Metal, útil para librerías de audiolibros y podcasts reproducidos en un Mac local.
- Aplicaciones privadas de notas en el dispositivo: al ejecutarse offline tras la descarga, permite transcribir entrevistas, entrevistas clínicas o reuniones confidenciales en un ordenador Apple sin enviar audio a la nube.
- Subtitulado y transcripción por lotes: procesa varios ficheros con `transcribe_batch` y control de `batch_size`, adecuado para generar actas por lotes de un servidor Mac Studio o un Mac Mini.
- Integración en aplicaciones macOS/iOS mediante MLX: la API Python `BasyaumaASRLiteMLX` permite construir herramientas de notas para desarrolladores con Apple Silicon.
- Evaluación y benchmark interno de pipelines ASR japonés: el modelo publica mediciones detalladas de CER y tiempo real en DGX Spark y M5 Max, útil como baseline de código abierto frente a modelos comerciales.
- Transcripción con segmentación asistida por VAD/diarización externa: si el cliente ya dispone de detección de actividad de voz y separación de hablantes, el modelo acepta esas marcas y devuelve el texto por segmento.
- Reducción de ruido en contenido grabado: al estar entrenado con ruido sintético y medido con ruido blanco y de cafetería a 10 dB SNR, es adecuado para audio de campo con condiciones similares.

## Benchmarks y rendimiento
Evaluación en reuniones internas (9 grabaciones, 2.493 segmentos, 46.640 caracteres; 6 de ellas con ruido de cafetería de 10 dB SNR). Medición en DGX Spark, suma de medianas de 3 ejecuciones por grabación:

| Entrada y modelo | CER normal (%) | CER con ruido (%) | CER media (%) | Tiempo (s) | Tiempo real (x) |
|---|---:|---:|---:|---:|---:|
| Modelo de comparación, CUDA | 20,943 | 24,833 | 22,888 | 16,73 | 853,5 |
| Modelo fuente, CUDA | 18,973 | 23,654 | 21,313 | 14,72 | 969,9 |
| Modelo fuente, CPU | 18,964 | 23,693 | 21,329 | 1678,38 | 8,5 |
| MLX, CPU | 18,964 | 23,693 | 21,329 | 1233,08 | 11,6 |

Evaluación en FLEURS japonés (266 ficheros, 3.389,52 s por condición, CER con normalización de números, mediana de 3 ejecuciones con lotes de hasta 8):

| Entorno | CER normal (%) | Tiempo real normal (x) | CER con ruido blanco 10 dB (%) | Tiempo real ruido (x) |
|---|---:|---:|---:|---:|
| MLX en CPU | 2,609 | 10,9 | 3,147 | 10,9 |
| MLX en Metal (M5 Max) | 2,609 | 94,9 | 3,139 | 91,8 |

Comparativa adicional del modelo fuente PyTorch en CUDA (DGX Spark) frente a un modelo de comparación:

| Modelo | CER lectura corta (236 utt.) (%) | CER lectura alternativa (650 utt.) (%) |
|---|---:|---:|
| Modelo de comparación | 9,8156 | 3,5075 |
| Basyauma-ASR-Lite | 10,9105 | 3,2565 |

El modelo de comparación, medido también sobre los 266 ficheros de FLEURS con lote 8, obtiene 2,531 % sin ruido y 3,154 % con ruido blanco de 10 dB.

Prueba auxiliar de respuestas cortas: en CUDA, de 1.464 lugares de frases de respuesta de menos de 2 s, solo 4 coincidieron al comparar la cadena completa de la grabación.

## Requisitos de hardware
- Peso en disco: 467,0 MB (repo de 0,5 GB). La memoria de ejecución requerida supera el tamaño del fichero según la model card.
- Control de caché: el script de inferencia limita el caché de buffers libres de MLX a 384 MiB (no incluye pesos ni arrays en cálculo), restableciendo la configuración tras cada llamada.
- Mac con Apple Silicon (GPU Metal): soporte de multiplicación cuantizada en GPU; medido a 94,9x tiempo real sobre FLEURS en M5 Max. Funciona en cualquier Apple Silicon compatible con MLX.
- CPU (DGX Spark, GB10): 11,6x tiempo real en el benchmark de reuniones y 10,9x en FLEURS; en CPU se descomprimen los pesos de 6 bits.
- No cabe en GPU sin soporte de MLX; las GPUs NVIDIA no son destino principal de este paquete. Para CUDA existe la variante ONNX/PyTorch (Basyauma-ASR-Lite y Basyauma-ASR-Lite-ONNX).
- Opciones de despliegue: script `basyauma_asr_lite_mlx.py` y API Python `BasyaumaASRLiteMLX`; no hay integración oficial publicada con vLLM, llama.cpp, Ollama ni TGI.
- Control de memoria: usar `--batch-size 1` para reducir consumo; el modelo agrupa por lotes con reducción de tamaño según la longitud de entrada.
- Reproducibilidad: la model card recomienda fijar la revisión con `--revision` y verificar integridad con `SHA256SUMS` (`sha256sum -c` o `shasum -a 256 -c`).
- Latencia y throughput: ver tablas de benchmarks (11,6x en CPU DGX Spark y 94,9x en Metal M5 Max en reuniones/FLEURS respectivamente).

## Comparativa con modelos similares
Comparativa con el modelo de comparación citado en la model card (no identificado en el texto) y con las variantes del propio modelo:

| Modelo | Formato / entorno | CER reuniones normales (%) | CER FLEURS normal (%) | CER FLEURS con ruido (%) | Tiempo real reuniones (CPU DGX Spark) | Licencia |
|---|---|---:|---:|---:|---:|---|
| Basyauma-ASR-Lite-MLX | MLX / safetensors | 18,964 | 2,609 (Metal y CPU) | 3,147 (CPU) / 3,139 (Metal) | 11,6x | Apache-2.0 |
| Basyauma-ASR-Lite (PyTorch) | PyTorch / CUDA | 18,973 | — | — | 969,9x (CUDA) | Apache-2.0 |
| Basyauma-ASR-Lite-ONNX | ONNX | — | — | — | — | Apache-2.0 |
| Modelo de comparación (CUDA, no identificado) | PyTorch / CUDA | 20,943 | 2,531 (266 ficheros FLEURS) | 3,154 | 853,5x | No disponible |

En lectura corta (236 utt.) el modelo de comparación obtiene 9,8156 % frente a 10,9105 % de Lite; en lectura alternativa (650 utt.) Lite obtiene 3,2565 % frente a 3,5075 %. No hay disponibles otros modelos comparables identificados con nombre en la información proporcionada.

## Limitaciones y advertencias
- Orientado a actas de reunión legibles: omite muletillas, respuestas de asentimiento breves, reformulaciones y repeticiones reales. En la prueba auxiliar de 1.464 respuestas cortas solo 4 se conservaron íntegras. No apto para transcripción literal ni para detectar la presencia de respuestas.
- Errores probables con solapamiento de hablantes, silencios largos, ruido intenso, terminología especializada, nombres propios, cifras y negaciones. Las decisiones y cifras deben verificarse contra el audio original.
- La heurística de detección de silencio, el límite de decodificación sin avance temporal y la re-reconocimiento de repeticiones no eliminan por completo errores de salida.
- Diferencias de redondeo entre entornos o tamaños de lote pueden cambiar la cadena resultante; los resultados no son bit-exactos.
- El CER en reuniones (21,33 %) se midió sobre audio interno no público; no se garantiza el mismo rendimiento con otros hablantes, micrófonos o dominios.
- La evaluación de reuniones excluye asentimientos aislados de la transcripción de referencia; el CER es, por tanto, sobre texto normalizado.
- Aspecto de licencia: Apache-2.0 permite uso comercial, pero la model card remite a NOTICE para detalles de procedencia y cambios y avisa de que el modelo incorpora conocimiento destilado de un profesor interno con audio no público; conviene revisar NOTICE antes de redistribución.
- Requiere Mac con Apple Silicon para el paquete MLX; en CPU no-Apple el rendimiento es bajo (8,5-11,6x tiempo real en DGX Spark) y no hay soporte oficial documentado para GPU NVIDIA en esta variante.
- El modelo solo admite japonés; entradas en otros idiomas pueden producir transcripciones erróneas o vacías.

## Enlaces
- Hugging Face: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-MLX
- Variante PyTorch: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite
- Variante ONNX: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-ONNX
- Licencia: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-MLX/blob/main/LICENSE
- NOTICE: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-MLX/blob/main/NOTICE
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/fixie-ai/common_voice_17_0
