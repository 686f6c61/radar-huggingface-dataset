# Abdelkareem/cohere-transcribe-2.0-nano-gguf

## Resumen

Cohere Transcribe 2.0 Nano en formato GGUF es una compilación de precisión mixta del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario Abdelkareem para su uso con el runtime transcribe.cpp (v0.6.0 o superior). El modelo base lo desarrolla Cohere Labs y se distribuye con licencia Apache 2.0. Esta versión GGUF no es un checkpoint oficial de Cohere, sino una reconstrucción optimizada a partir del modelo original, diseñada tras analizar los valores atípicos de activación del codificador y los cuellos de botella de hardware.

La arquitectura combina un codificador Conformer de 24 capas, intensivo en cálculo (GEMM densos), con un decodificador GQA de 4 capas y cabeza LM atada, limitado por ancho de banda de memoria. El modelo totaliza 456.018.823 parámetros (unos 456 millones) y ocupa 1,2 GB en el repositorio. Soporta 14 idiomas y tareas de transcripción con marcas de tiempo a nivel de palabra y alineación forzada.

La relevancia de esta ficha reside en que el autor demuestra empíricamente que una cuantización uniforme penaliza el rendimiento: identificó 14 tensores del codificador con picos de escala de activación de hasta 2.954 veces la mediana, y propone dos variantes asimétricas que superan a los GGUF oficiales tanto en GPU CUDA como en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer de 24 capas + decodificador GQA de 4 capas con cabeza LM atada |
| Parametros totales | 456.018.823 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (codificador completo) + Q4_K_M (decodificador); Q4_K_M con tensores atípicos en BF16; referencia a F32, F16, Q8_0, BF16 y Q4_K en el ecosistema |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos variantes: BF16enc-Q4Kdec y OutlierSafe-Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla con codificador Conformer de 24 capas que procesa el audio mediante GEMM densos, optimizados para Tensor Cores en BF16/FP16, y un decodificador autorregresivo GQA de 4 capas con cabeza LM atada que opera con multiplicaciones vector-matriz de M = 1, limitadas por ancho de banda de memoria. Esta asimetría estructural es la que motiva las compilaciones GGUF asimétricas: el codificador se beneficia de BF16 por su sensibilidad al recorte de valores atípicos, mientras que el decodificador rinde mejor en 4 bits por su naturaleza intensiva en memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica documentada en esta ficha es la detección, mediante el archivo fp8_scales.safetensors del checkpoint oficial, de 14 tensores del codificador (enc.blocks.{12,13,19,20,21,22,23}.ff{1,2}.down_proj.weight) con picos de escala de activación de hasta 2.954 veces la mediana (4,35), lo que justifica protegerlos en BF16. Las compilaciones se generaron con transcribe.cpp 0.6.0, con soporte CUDA y CPU.

## Capacidades

- Transcripción de audio a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Generación de marcas de tiempo a nivel de palabra (word-timestamps).
- Alineación forzada (forced-alignment) entre audio y transcripción.
- Reconocimiento automático del habla (pipeline automatic-speech-recognition).
- Decodificación greedy con paridad exacta de transcripción verificada en árabe (64/64) e inglés (42/42).
- Ejecución en GPU CUDA y en CPU mediante transcribe.cpp.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado automático con marcas de tiempo: el modelo genera timestamps a nivel de palabra, lo que permite construir subtítulos sincronizados para vídeo sin post-procesado de alineación adicional.
- Transcripción multilingüe de reuniones: con 14 idiomas soportados, se puede desplegar un único modelo para actas de reuniones en equipos internacionales, eligiendo el idioma con el parámetro -l.
- Alineación forzada de corpus: la capacidad de forced-alignment permite alinear transcripciones existentes con audio para crear datasets de entrenamiento o verificar calidad de grabaciones.
- Despliegue en portátiles y CPU: la variante OutlierSafe-Q4_K_M (367 MB) alcanza 39,6× de velocidad en tiempo real en un Ryzen 9 9950X, adecuada para aplicaciones de escritorio sin GPU.
- Transcripción de baja latencia en GPU: la variante BF16enc-Q4Kdec (830 MB) logra 714× de velocidad en tiempo real en inglés sobre una RTX 5090, apta para dictado en vivo o atención en tiempo real.
- Procesamiento por lotes en servidores: el rendimiento medido (18,32 ms para clips de 10,02 s en árabe) permite procesar grandes volúmenes de audio en pipelines de datos.
- Integración en herramientas de accesibilidad: transcripción local en CPU o GPU para generar subtítulos en directo en aplicaciones de videoconferencia.

## Benchmarks y rendimiento

Mediciones del autor con transcribe.cpp 0.6.0 sobre clips FLEURS de 10,02 s, con paridad exacta de transcripción greedy en árabe (64/64) e inglés (42/42):

| GGUF | Tamano | Carga | Codificador | Decodificador (AR) | Total arabe | Total ingles |
|---|---:|---:|---:|---:|---:|---:|
| Oficial BF16.gguf | 942 MB | 201 ms | 4,34 ms | 14,70 ms | 20,65 ms (485×) | 15,93 ms (629×) |
| Oficial Q4_K_M.gguf | 335 MB | 128 ms | 7,60 ms | 12,78 ms | 22,09 ms (454×) | 17,39 ms (576×) |
| BF16enc-Q4Kdec.gguf | 830 MB | 153 ms | 4,24 ms | 12,44 ms | 18,32 ms (547×) | 14,04 ms (714×) |
| OutlierSafe-Q4_K_M.gguf | 367 MB | 133 ms | 7,58 ms | 12,55 ms | 21,79 ms (460×) | 17,57 ms (570×) |

En CPU (AMD Ryzen 9 9950X, 16 núcleos físicos Zen 5, taskset -c 0-15), total en árabe para clips de 10,02 s:

| GGUF | Tamano | Total arabe | Aceleracion vs BF16 oficial |
|---|---:|---:|---:|
| Oficial BF16.gguf | 942 MB | 823,7 ms (12,2×) | 1,0× |
| Oficial Q4_K_M.gguf | 335 MB | 295,2 ms (33,9×) | 2,8× |
| BF16enc-Q4Kdec.gguf | 830 MB | 281,6 ms (35,6×) | 2,9× |
| OutlierSafe-Q4_K_M.gguf | 367 MB | 253,3 ms (39,6×) | 3,3× |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de archivo, la variante BF16enc-Q4Kdec requiere al menos 830 MB y la OutlierSafe-Q4_K_M al menos 367 MB, más overhead del runtime.
- GPU recomendadas: NVIDIA RTX 5090 (CUDA 13.4, sm_120) es la GPU medida; se espera funcionamiento en cualquier GPU NVIDIA compatible con CUDA y Tensor Cores BF16/FP16.
- CPU: AMD Ryzen 9 9950X (16 núcleos físicos Zen 5) medido con taskset -c 0-15; el autor advierte de contención SMT de 2,5× si no se fijan núcleos físicos.
- Cabe en GPU consumer: sí, ambas variantes caben en GPUs consumer por su reducido tamaño (367-830 MB).
- Opciones de despliegue: transcribe.cpp v0.6.0+ (CUDA y CPU); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Hex 3.7.0 restringe modelos personalizados a tensores F32, F16 y Q8_0 (rechaza BF16 y Q4_K en Metal/Vulkan), por lo que estas variantes no son compatibles con Hex 3.7.0.
- Latencia y throughput: ver tabla de benchmarks; en RTX 5090 la variante BF16enc-Q4Kdec alcanza 14,04 ms para 10,02 s de audio en inglés (714× tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (BF16enc-Q4Kdec, esta ficha) | 456 M | no disponible | 714× tiempo real (EN, RTX 5090) | Apache 2.0 | GGUF en HF |
| Cohere Transcribe 2.0 Nano (OutlierSafe-Q4_K_M, esta ficha) | 456 M | no disponible | 39,6× tiempo real (AR, CPU) | Apache 2.0 | GGUF en HF |
| Cohere Transcribe 2.0 Nano oficial BF16 | 456 M | no disponible | 629× tiempo real (EN, RTX 5090) | Apache 2.0 | GGUF oficial |
| Cohere Transcribe 2.0 Nano oficial Q4_K_M | 456 M | no disponible | 576× tiempo real (EN, RTX 5090) | Apache 2.0 | GGUF oficial |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Esta publicación no es un checkpoint oficial de Cohere; es una reconstrucción de terceros a partir de handy-computer/cohere-transcribe-2.0-nano-gguf, por lo que la reproducibilidad depende de transcribe.cpp 0.6.0.
- Incompatibilidad con Hex 3.7.0 en Metal/Vulkan: el importador rechaza tensores BF16 y Q4_K, por lo que estas variantes solo funcionan con transcribe.cpp (CUDA y CPU).
- Riesgo de alucinación en pasajes de audio con ruido o silencio; no se documentan métricas de WER en la información disponible.
- El rendimiento medido se limita a clips FLEURS de 10,02 s y a dos idiomas verificados (árabe e inglés); el comportamiento en el resto de los 14 idiomas no está cuantificado.
- En CPU, no fijar núcleos físicos provoca contención SMT de hasta 2,5×, degradando el rendimiento.
- La cuantización Q4_K_M uniforme del codificador ralentiza la inferencia en CUDA (7,60 ms frente a 4,34 ms en BF16), por lo que no se recomienda su uso en GPU.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución al modelo base y a los créditos indicados por el autor.
- No se documentan sesgos específicos ni limitaciones de contexto en la información disponible.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Abdelkareem/cohere-transcribe-2.0-nano-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de origen de los GGUF: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Artículo técnico del autor: https://kareemai.com/blog/snapdragon-x2-cohere-transcribe-2-lossless.html
- Receta de hardware Snapdragon X2 Elite: https://kareemai.com/en/lab/cohere-transcribe-2-nano.html
- Receta de hardware RTX 5090 + Ryzen 9 9950X: https://kareemai.com/en/lab/cohere-transcribe-2-rtx5090.html
- Inspiración del enfoque asimétrico: https://github.com/BradleyFarquharson/cohere-metal
