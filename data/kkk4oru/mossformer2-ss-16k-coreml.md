# kkk4oru/mossformer2-ss-16k-coreml

## Resumen

MossFormer2-ss-16k-coreml es una conversión a Core ML del modelo MossFormer2_SS_16K de Alibaba, orientada a la separación de dos hablantes que se solapan en grabaciones de 16 kHz. El autor, kkk4oru, no ha reentrenado los pesos: ha tomado el checkpoint `last_best_checkpoint.pt` del repositorio original y lo ha reescrito como un programa multifunción de Core ML para su ejecución en Apple Silicon. El paquete contiene seis funciones (`s3` a `s8`), cada una de las cuales acepta exactamente entre 3 y 8 segundos de audio y devuelve dos pistas, una por hablante, compartiendo todas un único archivo de pesos.

La relevancia de esta ficha es práctica: permite ejecutar un separador de habla de calidad en hardware de consumo de Apple (macOS 15 o superior) sin depender de PyTorch en tiempo de inferencia, algo útil para pipelines de transcripción o de generación de subtítulos que necesitan aislar voces antes de pasarlas a un ASR. La conversión mantiene la licencia Apache-2.0 del modelo original y reduce el tamaño en disco a 198,4 MB.

No se trata de un modelo de lenguaje: es un modelo de audio-a-audio especializado, sin capacidades de generación de texto, razonamiento ni tool calling. Su función es exclusivamente la separación de fuentes vocales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MossFormer2 (red de separación de habla, derivada de SpeechBrain) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventanas de audio de 3 a 8 segundos (N × 16.000 muestras) |
| Tipos de cuantizacion | pesos en float16; entrada y salida en float32 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML ML Program multifunción (`.mlpackage`), 198,4 MB en disco |

## Arquitectura y entrenamiento

La arquitectura subyacente es MossFormer2, una red neuronal para separación de habla implementada en el repositorio ClearerVoice-Studio de ModelScope (commit `6b3774dc79c46ae8bed2a4fa5f706f0ac8c75c61`, módulo `mossformer2_ss`). El código de red procede de SpeechBrain (Apache-2.0), según indica la cabecera de su código fuente. El modelo original fue entrenado por Alibaba con conjuntos de datos grandes, que incluyen datos de código abierto y privados, para separar el habla de hablantes mezclados en pistas individuales.

La conversión a Core ML no reentrena nada: los pesos son los del checkpoint upstream `last_best_checkpoint.pt` (SHA-256 `00a3a48bda492db1e829b85dd443f8f43a43039a3e90f1a24962ea9caf14a11a`), almacenados como float16. Para que coremltools 9.0 aceptase el grafo se hicieron cambios puramente estructurales: los anchos negativos en `pad` se convierten en slices, el padding de una máscara booleana pasa a ser una concatenación, las formas `einsum` (también en `rotary-embedding-torch`) se reescriben como productos con `@` y `*`, los tamaños trazados de un elemento se leen como escalares y las dos salidas se apilan en un único tensor. El único cambio que altera los números es la precisión de cómputo en float16, que reduce el uso de memoria en la GPU; la entrada y la salida permanecen en float32.

## Capacidades

- Separación de dos hablantes solapados en audio mono a 16 kHz, devolviendo dos pistas (una por hablante) de la misma longitud que la entrada.
- Procesamiento por ventanas de duración exacta: seis funciones (`s3` a `s8`) para clips de 3, 4, 5, 6, 7 y 8 segundos.
- Ejecución nativa en Apple Silicon mediante Core ML, con `MLComputeUnits.cpuAndGPU`.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No incorpora modo de pensamiento ni etiquetas think; es un modelo puramente de audio-a-audio.

## Casos de uso

- Transcripción de reuniones con hablantes solapados: se envían al modelo únicamente los tramos donde dos voces se pisan, se separan las pistas y se transcriben por separado con un ASR, mejorando la atribución de hablante.
- Generación de subtítulos automáticos en vídeo: el modelo aísla las voces antes de pasarlas a un motor de reconocimiento, reduciendo errores en pasajes con conversación cruzada.
- Limpieza de grabaciones de entrevistas: separar al entrevistador y al entrevistado en pistas independientes para facilitar la edición y la diarización posterior.
- Preprocesado en aplicaciones macOS nativas: al ser un paquete Core ML, puede integrarse en apps Swift sin cargar PyTorch, usando `MLModel.compileModel` y `MLModelConfiguration` con `functionName`.
- Análisis forense o de calidad de audio: separar fuentes para inspeccionar cada voz por separado en grabaciones de vigilancia o llamadas.
- Investigación en separación de habla: servir de referencia ejecutable en hardware de consumo para comparar resultados frente al modelo upstream en fp32.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor se hicieron en un Mac Apple Silicon con 48 GB de memoria unificada, compartiendo la GPU con otro trabajo, y sin prueba de escucha humana.

| Metrica | Valor |
|---|---|
| Distancia frente al PyTorch upstream (fp32) a la longitud propia del clip, 55 clips reales solapados de 3 a 8 s, mediana SI-SDR | 21,2 dB (frente a 9,5 dB del programa anterior con padding a 8 s; mejor en todos los clips, Wilcoxon p = 5e-10) |
| Tiempo por segundo de audio, 40 clips reales, solo predicciones | 0,172 s (frente a 0,38-0,42 s del programa anterior en la misma sesión) |
| Compilación y carga de las seis funciones | 22-25 s por proceso |
| Pico de memoria del proceso | 1,5-2,1 GB con las seis funciones cargadas |
| Tamano en disco | 198,4 MB |
| Mejora SI-SDR en 30 mezclas sintéticas con fuentes conocidas (no publicadas) | 0,23 dB superior al programa de 8 s, sin diferencia significativa (p = 0,25) |

No se han publicado resultados de benchmarks estándar (SI-SDRi sobre WSJ0-2mix, etc.) en la información disponible.

## Requisitos de hardware

- Ejecución en Apple Silicon (macOS 15 o superior, necesario para paquetes multifunción).
- Memoria: pico de proceso de 1,5-2,1 GB con las seis funciones cargadas; el paquete ocupa 198,4 MB en disco.
- GPU: se recomienda `MLComputeUnits.cpuAndGPU`; no se especifican modelos concretos de chip.
- No está pensado para GPU de consumo NVIDIA ni para despliegue con vLLM, llama.cpp, Ollama o TGI; el runtime es Core ML.
- Latencia: 0,172 s por segundo de audio en las condiciones medidas; la compilación y carga inicial de las seis funciones tarda 22-25 s por proceso.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| kkk4oru/mossformer2-ss-16k-coreml | Core ML, separación 2 hablantes | 3-8 s por función | Apache-2.0 | Hugging Face, Core ML |
| alibabasglab/MossFormer2_SS_16K | PyTorch, separación 2 hablantes | longitud del clip | Apache-2.0 | Hugging Face, PyTorch |
| Versión anterior del mismo autor (revisión `00ad477c...`) | Core ML, programa único de 8 s, macOS 13 | 8 s fijos | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros separadores (por ejemplo, SepFormer o ConvTasNet) en la información proporcionada.

## Limitaciones y advertencias

- Solo separa dos hablantes; no está diseñado para mezclas de tres o más voces.
- El orden de las dos pistas de salida es arbitrario; para unir audio largo hay que solapar ventanas de 8 s y emparejar el orden en el solape.
- El modelo normaliza sobre toda su entrada, por lo que el padding altera la salida: conviene usar la función más corta que contenga el clip y rellenar con ceros al final, recortando después las pistas a la longitud original.
- El decodificador upstream escala cada pista al nivel RMS de la entrada; este programa no lo hace, así que hay que aplicarlo después midiendo solo las muestras del clip y no el padding.
- La precisión de cómputo en float16 introduce diferencias numéricas frente al PyTorch fp32 (mediana SI-SDR de 21,2 dB de distancia).
- No se realizó prueba de escucha humana; las métricas son automáticas y las mezclas sintéticas de validación no están publicadas.
- Requiere macOS 15 o superior; no funciona en versiones anteriores con paquetes multifunción.
- Licencia Apache-2.0, igual que el modelo original; el upstream no incluye archivo NOTICE.
- Riesgo de alucinación no aplica (no genera texto), pero sí puede producir artefactos o separaciones imperfectas en grabaciones con ruido, reverberación o hablantes con voces muy similares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkk4oru/mossformer2-ss-16k-coreml
- Modelo base: https://huggingface.co/alibabasglab/MossFormer2_SS_16K
- Código de red (ClearerVoice-Studio): https://github.com/modelscope/ClearerVoice-Studio
- SpeechBrain: https://github.com/speechbrain/speechbrain
