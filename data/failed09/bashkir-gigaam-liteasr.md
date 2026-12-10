# failed09/bashkir-gigaam-liteasr

## Resumen

Bashkir GigaAM LiteASR es una familia de modelos de reconocimiento automático de voz (ASR) para el idioma bashkir, derivada del modelo `AigizK/GigaAM-Bashkir-CV25` mediante una técnica de compresión denominada LiteASR, basada en reducción de rango por PCA sobre las capas lineales del encoder. El autor es `failed09` y el modelo se distribuye bajo licencia MIT. El objetivo es claro: hacer viable un ASR de calidad en dispositivos móviles y entornos de bajos recursos, reduciendo el tamaño del modelo entre un 36 % y un 47 % sin reentrenamiento.

El modelo base es un Conformer-CTC de 16 capas con dimensión oculta 768 y FFN de 3072, con 220,71 M de parámetros. Tras la compresión, se publican dos variantes: una equilibrada (`τ=0.99`, 139,72 M de parámetros, 144,01 MB en ONNX INT8) y una compacta (`τ=0.980`, 115,72 M de parámetros, 120,01 MB). Ambas se distribuyen en formato ONNX con cuantización dinámica INT8 y en LiteRT (`.tflite`) con firmas múltiples de 4, 8 y 12 segundos, sin operaciones Flex ni personalizadas.

La relevancia actual radica en que el bashkir es un idioma de bajos recursos y este tipo de modelos comprimidos, ejecutables en CPU o en Android mediante XNNPACK, permiten desplegar transcripción de voz sin conexión en aplicaciones reales. El modelo procesa audio de 16 kHz mono y produce tokens CTC sobre un vocabulario de 43 símbolos (41 caracteres cirílicos bashkires en minúscula, espacio y blank).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC (16 capas, hidden 768, FFN 3072) con compresión LiteASR (PCA de bajo rango en FFN y atención) |
| Parametros totales | 139,72 M (`τ=0.99`) / 115,72 M (`τ=0.980`); base original: 220,71 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 4 s, 8 s y 12 s (firmas LiteRT); sin contexto de texto |
| Tipos de cuantizacion | INT8 dinámico (pesos INT8, activaciones FP32) en ONNX y LiteRT |
| Idiomas soportados | Bashkir (`ba`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`) y LiteRT (`.tflite`); preprocesador en `.npz` y `.bin` |
| Vocabulario de salida | 43 tokens CTC (41 caracteres cirílicos bashkires + espacio + blank ID 42) |
| Entrada de audio | 16 kHz mono PCM, STFT `n_fft=320`, `hop=160` (10 ms), 64 bins log-mel (preprocesador externo) |
| Firmas LiteRT | `infer_4s` `[1,64,400]→[1,100,43]`; `infer_8s` `[1,64,800]→[1,200,43]`; `serving_default` `[1,64,1200]→[1,300,43]` |
| Operaciones Flex / Custom | 0 / 0 en las tres subgrafías (2.663 ops nativas por subgrafo, compatible con XNNPACK) |
| Compartición de pesos multi-firma | 2,997× (141,08 MB compartidos frente a 422,74 MB lógicos para `τ=0.99`) |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo base es un Conformer-CTC de 16 capas con dimensión oculta 768 y FFN de 3072, entrenado originalmente por `AigizK` sobre el corpus Common Voice 25 en bashkir. La innovación principal de esta release no reside en el entrenamiento, sino en la compresión: LiteASR aplica una factorización PCA en precisión float64 mediante el algoritmo de Chan sobre las 128 capas lineales del encoder (FFN y self-attention), calibrada con audio bashkir revisado. El resultado es una reducción de rango que disminuye el número de parámetros sin reentrenamiento y preserva la precisión en hablantes no vistos y audio literario fuera de dominio.

La compresión se controla con el umbral `τ`: `τ=0.99` produce la variante equilibrada y `τ=0.980` la compacta. Ambas se exportan a ONNX con cuantización dinámica INT8 y a LiteRT con cuantización INT8 de pesos y activaciones FP32 (`dynamic_wi8_afp32`). Las tres subgrafías de LiteRT comparten el 99,9 % de los buffers de pesos, lo que permite incluir ventanas de 4, 8 y 12 segundos en un único archivo de 152,81 MB (variante equilibrada) sin operaciones Flex. El preprocesador (ventana Hann de 320 muestras y banco de filtros mel de 161×64) se distribuye por separado en formato float32 para Python/NumPy y para motores Kotlin/C++.

## Capacidades

- Reconocimiento automático de voz offline en bashkir, con salida CTC de 43 tokens.
- Transcripción de audio de 16 kHz mono con ventanas de 4, 8 y 12 segundos.
- Ejecución en dispositivo (on-device) en Android mediante LiteRT y XNNPACK, sin operaciones Flex ni personalizadas.
- Ejecución en CPU mediante ONNX Runtime con cuantización dinámica INT8.
- Preprocesador externo reproducible en float32 (ventana Hann y banco mel) para integración en Python, Kotlin y C++.
- Soporte de audio fuera de dominio (narración de audiolibros) y de hablantes no vistos en el conjunto de evaluación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto de voz ni modo thinking; es un modelo puramente ASR.

## Casos de uso

- Transcripción de voz en aplicaciones Android sin conexión: el modelo LiteRT de 152,81 MB se ejecuta en un smartphone de gama media (MediaTek Helio G96, 6 GB RAM) con las firmas de 4, 8 y 12 segundos, lo que permite dictado y notas de voz sin enviar audio a la nube.
- Subtitulado de audiolibros y contenido literario en bashkir: el modelo mantiene precisión en audio de narración fuera de dominio, como demuestran los ejemplos con 0 % de WER en fragmentos de audiolibro, adecuado para digitalizar fondos literarios.
- Archivado y búsqueda de grabaciones en bashkir: la transcripción offline permite indexar entrevistas, registros orales y material etnográfico sin depender de servicios externos.
- Asistentes de voz locales para hablantes de bashkir: al ser un modelo pequeño y con licencia MIT, se puede integrar en asistentes de escritorio o móviles que funcionen sin conexión.
- Investigación en idiomas de bajos recursos: la técnica LiteASR y los artefactos publicados (config, especificación de E/S, hashes) sirven como referencia para comprimir otros modelos ASR Conformer sin reentrenamiento.
- Despliegue en entornos con recursos limitados (Raspberry Pi, dispositivos embebidos): la variante compacta de 120,01 MB en ONNX INT8 y la de 128,50 MB en LiteRT reducen el consumo de memoria y almacenamiento en el punto de Pareto.
- Evaluación comparativa de cuantización y compresión: los dos niveles `τ` permiten medir el compromiso entre tamaño y WER (15,19 % frente a 17,26 % en el conjunto móvil no visto) en pipelines de investigación.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a WER y CER sobre conjuntos de evaluación propios, no a benchmarks estándar como MMLU o HumanEval (no aplicables a ASR).

| Variante | Formato | WER (conjunto móvil no visto, 70 clips) | CER | WER (conjunto retenido, 712 clips) | CER |
|---|---|---:|---:|---:|---:|
| `τ=0.99` (equilibrada) | LiteRT INT8 multi-firma | 15,19 % | 3,92 % | 16,21 % | 6,59 % |
| `τ=0.980` (compacta) | LiteRT INT8 multi-firma | no disponible | no disponible | 17,26 % | 6,87 % |
| Base `AigizK/GigaAM-Bashkir-CV25` | ONNX INT8 | no disponible | no disponible | +1,06 pp respecto a `τ=0.99` | no disponible |

Ejemplos de transcripción exacta (0 % WER) sobre audio no visto con `τ=0.99` en un Android 13 de gama media: un clip de Common Voice de 10,1 s y una narración de audiolibro de 6,2 s. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en torno a 150-300 MB para la variante equilibrada en INT8, dependiendo del runtime y de los buffers de activación; la variante compacta reduce aproximadamente 24 MB.
- GPU recomendadas: no requiere GPU; está diseñado para CPU y para aceleración móvil mediante XNNPACK. En servidor puede ejecutarse en CPU (x86-64) con ONNX Runtime.
- Cabe en GPU de consumo: sí, cualquier GPU con más de 1 GB de memoria puede alojarlo, aunque no es su objetivo; el despliegue típico es CPU o Android.
- Opciones de despliegue: ONNX Runtime (CPU), LiteRT/TFLite con XNNPACK (Android, `arm64-v8a`), motores Kotlin/C++ con el preprocesador en `.bin`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras de latencia ni de RTF en la información disponible; los ejemplos se obtuvieron en un MediaTek Helio G96 con 6 GB de RAM, sin datos temporales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | WER (móvil no visto) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Bashkir GigaAM LiteASR `τ=0.99` | 139,72 M | 4/8/12 s | 15,19 % | MIT | ONNX + LiteRT |
| Bashkir GigaAM LiteASR `τ=0.980` | 115,72 M | 4/8/12 s | no disponible (17,26 % en retenido) | MIT | ONNX + LiteRT |
| `AigizK/GigaAM-Bashkir-CV25` (base) | 220,71 M | no disponible | +1,06 pp vs `τ=0.99` | no disponible | ONNX INT8 |
| Whisper (variantes pequeñas) | no disponible | 30 s | no disponible para bashkir | MIT | múltiples formatos |

No se dispone de datos comparativos de otros modelos ASR específicos para bashkir en la información proporcionada; la comparación con Whisper u otros modelos multilingües requeriría evaluación propia y no se ha publicado aquí.

## Limitaciones y advertencias

- Solo soporta bashkir (`ba`); no es multilingüe y no transcribe otros idiomas.
- Vocabulario de salida limitado a 41 caracteres cirílicos en minúscula; puede perder información de mayúsculas y puntuación.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados o vocabulario técnico fuera del corpus de entrenamiento; el WER medio es del 15-17 % en los conjuntos evaluados.
- La compresión LiteASR no incluye reentrenamiento, por lo que la pérdida de precisión frente al base es de aproximadamente +1,06 pp en WER para `τ=0.99`.
- El preprocesador es externo al `.tflite`; una implementación incorrecta de la ventana Hann o del banco mel degrada la transcripción.
- No incluye checkpoints PyTorch ni grafos FP32, lo que limita el ajuste fino o la experimentación más allá de la inferencia.
- Licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright y la atribución al modelo base `AigizK/GigaAM-Bashkir-CV25`.
- No apto para tareas de razonamiento, generación de texto, tool calling ni agentes; es exclusivamente ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/failed09/bashkir-gigaam-liteasr
- Modelo base: https://huggingface.co/AigizK/GigaAM-Bashkir-CV25
- Paper o blog de LiteASR: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
