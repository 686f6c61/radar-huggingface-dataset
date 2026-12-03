# eschmidbauer/GigaAM-v4-c

## Resumen

GigaAM-v4-c es un runtime en C11 sin dependencias externas para reconocimiento de voz en streaming, construido sobre el modelo ai-sage/GigaAM-v4 (arquitectura RNN-T, idiomas ruso e inglés). No se trata de un modelo nuevo entrenado desde cero, sino de una reimplementación de inferencia y de un pipeline de conversión que transforma el checkpoint original de PyTorch en un único fichero de modelo que el runtime C lee directamente. El autor es eschmidbauer, que publica el resultado con licencia MIT.

El problema que resuelve es el despliegue de ASR en streaming en entornos donde no se quiere arrastrar PyTorch, ONNX Runtime ni bibliotecas BLAS: el runtime implementa a mano kernels NEON (ARM) y AVX2 (x86), admite un modelo compartido de solo lectura con múltiples flujos independientes y ofrece resultados parciales con ventanas de contexto de 160, 320 o 640 ms. Incluye dos cabeceras de salida: `e2e` (con puntuación y mayúsculas) y `raw` (minúsculas).

La relevancia actual está en la portabilidad: compila con solo un compilador de C, genera binarios estáticos para arm64 y amd64 vía Docker, y puede ejecutarse también como WebAssembly (SIMD128 + threads) en el navegador. El repo ocupa 0,8 GB y el fichero de modelo convertido en f16 pesa 489 MB (287 MB en la variante int8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) heredada de ai-sage/GigaAM-v4; runtime de inferencia en C11 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de streaming de 160, 320 o 640 ms |
| Tipos de cuantizacion | f16 (por defecto, sin perdida) e int8 (pesos del encoder y activaciones, una escala por cada 32 valores) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | fichero propio `.gigaam` (489 MB f16, 287 MB int8); el checkpoint original se exporta a ONNX antes de convertir |
| Tamano del repo | 0,8 GB |
| Modelo base | ai-sage/GigaAM-v4 |
| Numero de tensores | 361 (verificados identicos al `model.safetensors` original con `make check`) |
| Requisitos de CPU | arm64 con ARMv8 NEON (sdot y smmla para int8, deteccion en tiempo de ejecucion); x86-64-v3 con AVX2, FMA y F16C (sin dispatch en runtime) |
| Entrada de audio | WAV mono a 16 kHz, o PCM crudo 16 kHz 16 bits mono por stdin |

## Arquitectura y entrenamiento

El modelo subyacente es ai-sage/GigaAM-v4, un sistema de reconocimiento de voz basado en RNN-T (transducer) que emite transcripciones de forma incremental. El runtime GigaAM-v4-c no reentrena ni modifica los pesos: exporta los grafos ONNX de streaming del checkpoint original y los convierte a un formato binario propio, aplicando una conversión f16 sin pérdida (todos los tensores coinciden exactamente con el original). El pipeline se ejecuta con cuatro pasos encadenados (`make fetch`, `make onnx`, `make model`, `make model-int8`), cada uno disponible por separado, con la revisión del modelo fijada (pinned revision) para reproducibilidad.

La innovación técnica está en el motor de inferencia: kernels escritos a mano para NEON y AVX2, ausencia total de BLAS y de variables globales, un modelo inmutable tras la carga que puede compartirse entre hilos sin bloqueos, y la posibilidad de repartir un paso entre varios hilos (`--stream-threads`) o de procesar varios flujos como lote (`gigaam_stream_push` + `gigaam_batch_step`, leyendo los pesos una sola vez). Existe además una compilación de referencia contra OpenBLAS o Accelerate para validación. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si el modelo base usó RLHF o DPO.

## Capacidades

- Reconocimiento de voz en streaming con resultados parciales incrementales cada 160, 320 o 640 ms de contexto.
- Dos cabeceras de salida: `e2e` (texto con puntuación y mayúsculas) y `raw` (texto en minúsculas).
- Transcripción bilingüe ruso e inglés, incluyendo audio con mezcla de ambos idiomas.
- Procesamiento de ficheros WAV y de audio en vivo (micrófono en macOS, PCM crudo por stdin en Linux).
- Multiplexación de flujos: un único modelo compartido sirve cualquier número de flujos independientes sin bloqueos.
- Procesamiento por lotes de varios flujos en un solo paso de modelo para servidores.
- Segmentación de un paso entre varios hilos para reducir latencia.
- Detección de fin de intervención configurable (`--endpoint-ms`).
- Ejecución en navegador como WebAssembly con SIMD128 y threads.
- API en C (`src/gigaam.h`, `libgigaam.a`) con carga desde fichero o desde memoria.
- Referencia en Python (`stream_transcribe.py`) con backend PyTorch u ONNX Runtime para validación.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Subtitulado en directo de reuniones o retransmisiones: el runtime emite parciales cada 160-640 ms y permite segmentar cada paso entre hilos para minimizar la latencia, lo que encaja en la generación de subtítulos incrementales sin esperar al cierre de la frase.
- Asistentes de voz embebidos en dispositivos ARM: al compilar con solo un compilador de C y usar kernels NEON, el binario estático puede desplegarse en placas arm64 sin arrastrar PyTorch ni ONNX Runtime.
- Transcripción de audio telefónico en servidores: el modelo compartido de solo lectura y el procesamiento por lotes (`gigaam_batch_step`) permiten atender muchos flujos concurrentes leyendo los pesos una vez, con una variante int8 que duplica la velocidad a cambio de un 2-5 % de palabras distintas.
- Dictado y notas de voz en el navegador: la compilación WebAssembly con SIMD128 y threads permite transcribir el micrófono o un fichero dentro de la pestaña, sin enviar el audio a un servidor.
- Transcripción de contenido audiovisual ruso-inglés: el soporte bilingüe y la cabecera `e2e` con puntuación y mayúsculas facilitan la generación de transcripciones legibles sin postprocesado.
- Integración en pipelines de datos por línea de comandos: `gigaam_bench` y `gigaam_mic` aceptan PCM crudo por stdin, de modo que se pueden encadenar con `ffmpeg` o `arecord` para procesar lotes de ficheros de audio.
- Validación y auditoría de motores ASR: `make check` compara los 361 tensores del fichero `.gigaam` con el `model.safetensors` original y `stream_transcribe.py` sirve como referencia para verificar que las transcripciones coinciden con PyTorch u ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la equivalencia de transcripciones frente al modelo original de PyTorch:

| Comparación | Resultado reportado |
|---|---|
| f16, contexto 640 y 320 ms, ambas cabeceras | Transcripciones idénticas a PyTorch y ONNX Runtime |
| f16, contexto 160 ms, cabecera `e2e` | Idéntica a PyTorch |
| f16, contexto 160 ms, cabecera `raw` | Diferencia de una palabra en 475, en un punto donde dos salidas puntúan con diferencia menor de 0,001 |
| f16, distintos hilos, lotes, arm64/amd64 y build OpenBLAS | Idéntico |
| int8 | 2-5 % de palabras distintas respecto a f16, sobre todo en tramos con ruido; velocidad aproximadamente 2x |
| Pesos redondeados a bf16 (comparación) | No cambian nada (frase incompleta en la model card) |

El audio de referencia empleado son 256 s de audio telefónico con ruido, en ruso e inglés, sin transcripción de referencia disponible.

## Requisitos de hardware

- VRAM: no aplica; es un runtime de CPU. El fichero de modelo ocupa 489 MB en f16 y 287 MB en int8.
- CPU arm64: requiere ARMv8 NEON; las instrucciones `sdot` y `smmla` se usan para int8 cuando la CPU las soporta, con detección en tiempo de ejecución.
- CPU x86: requiere AVX2, FMA y F16C (nivel x86-64-v3); no hay dispatch en tiempo de ejecución, por lo que un binario compilado para x86-64-v3 no arranca en CPUs anteriores.
- GPU: no se menciona soporte de GPU; el diseño es exclusivamente de CPU.
- Opciones de despliegue: binarios estáticos para Linux arm64 y amd64 generados con Docker (`docker buildx build --platform linux/arm64,linux/amd64 --target export -o dist .`), biblioteca `libgigaam.a` enlazable desde C, y WebAssembly en navegador con SIMD128 y threads.
- Build de referencia contra OpenBLAS (`make BLAS=openblas`) o Accelerate en macOS (`make BLAS=accelerate`).
- Latencia y throughput: no se publican cifras concretas; la model card solo indica que la variante int8 es aproximadamente 2x más rápida que f16 y que `--stream-threads` reduce la latencia.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo:

| Modelo | Tipo | Idiomas | Licencia | Formato de despliegue |
|---|---|---|---|---|
| GigaAM-v4-c (este) | Runtime C11 sobre RNN-T | ru, en | MIT | C estático, WebAssembly, `.gigaam` |
| ai-sage/GigaAM-v4 | Modelo RNN-T original | ru, en | no disponible en esta ficha | PyTorch, ONNX |
| Whisper (OpenAI) | Transformer encoder-decoder | multilingüe | MIT | PyTorch, GGUF, ONNX, C++ (whisper.cpp) |
| Vosk | ASR offline sobre Kaldi | multilingüe | Apache 2.0 | C, API en varios lenguajes |

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no hay soporte de otros idiomas.
- La validación de precisión se basa en la equivalencia con el modelo PyTorch, no en una transcripción de referencia etiquetada: no hay cifras de WER sobre un corpus público.
- La variante int8 introduce un 2-5 % de palabras distintas respecto a f16, concentradas en tramos con ruido; la model card advierte que determinar si es peor o simplemente distinto requiere datos etiquetados.
- El binario x86 no tiene dispatch en tiempo de ejecución: requiere AVX2, FMA y F16C, y fallará en CPUs sin x86-64-v3.
- El fichero de modelo es un formato propio (`.gigaam`) que exige ejecutar el pipeline de conversión desde el checkpoint original; no es directamente interoperable con otras herramientas.
- El audio de entrada debe ser mono a 16 kHz; no se menciona remuestreo interno ni soporte multicanal.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, aunque son inherentes al modelo base ai-sage/GigaAM-v4.
- La licencia MIT del runtime no implica necesariamente las mismas condiciones para el modelo base; conviene verificar la licencia de ai-sage/GigaAM-v4 antes de un uso comercial.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschmidbauer/GigaAM-v4-c
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Demo en el navegador (Space): https://huggingface.co/spaces/eschmidbauer/GigaAM-v4-c
