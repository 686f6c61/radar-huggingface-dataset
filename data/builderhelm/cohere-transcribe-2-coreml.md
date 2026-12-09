# BuilderHelm/Cohere-Transcribe-2-CoreML

## Resumen

Cohere Transcribe 2 Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 (2.150 millones de parámetros) desarrollado por Cohere Labs, empaquetada por BuilderHelm AI para su ejecución offline sobre Apple Silicon. El objetivo es claro: llevar un sistema de transcripción multilingüe de 14 idiomas a Macs con macOS 15 o superior, aprovechando el Apple Neural Engine (ANE) y la GPU integrada sin depender de servicios en la nube.

La conversión incluye dos builds con precisión distinta que comparten el mismo decodificador FP16 y el tokenizador original sin modificaciones. El build INT8 cuantiza el codificador de 48 capas a INT8 simétrico por canal (1,98 GB) y reduce el peso total de 4,25 GB a 2,28 GB, lo que permite encajar el codificador bajo el límite de ~2 GB por modelo del ANE. Según el autor, esto se traduce en una velocidad 3,5 veces mayor bajo `CPU_AND_NE` con una precisión equivalente a FP16 (4,09 % frente a 4,13 % de WER/CER agregado en FLEURS).

El modelo es relevante para desarrolladores que necesitan transcripción local, privada y multilingüe en hardware de consumo Apple, sin cuotas de API ni latencia de red. No se realizó reentrenamiento ni ajuste fino: la conversión preserva vocabulario y plantillas de prompt del checkpoint original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (codificador de 48 capas, decodificador autorregresivo de 8 capas) |
| Parámetros totales | 2.150 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 35 segundos (`WINDOW_FRAMES = 3501`, 128 bins mel); caché KV de 512 posiciones en el decodificador |
| Tipos de cuantización | INT8 simétrico por canal (codificador, build por defecto) y FP16 sin cuantizar (build de referencia); decodificador siempre FP16 |
| Idiomas soportados | 14: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlpackage` (Core ML); tokenizador y configuración en JSON/Jinja |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder-decoder orientado a ASR. El codificador procesa ventanas fijas de 35 segundos con 128 bins mel y máscara explícita de longitud (`feature_length`); el decodificador es autorregresivo, de 8 capas, y genera un token por paso con una caché KV gestionada por el host de 512 posiciones, que coincide con el límite de generación de 512 tokens de Cohere. La conversión a Core ML introduce dos modificaciones numéricas para estabilidad en el ANE: `ScaledRMSNorm` (sustituye `pow` y `reduce_mean` por operaciones de suma de cuadrados) y `ScaledFeedForward` (reescalado 1/32 del SwiGLU para evitar desbordamiento FP16 en capas profundas).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card de esta conversión solo indica que no se realizó reentrenamiento ni ajuste fino y que el vocabulario y los tokens de prompt son idénticos al checkpoint fijado. La evaluación de precisión se realizó sobre el split de test de `google/fleurs` (revisión `70bb2e84b976b7e960aa89f1c648e09c59f894dd`), con 20 clips por idioma (280 en total, 0,89 horas), modo `verbatim`, idioma especificado y decodificación greedy.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas, con detección del idioma proporcionada externamente (el idioma se indica como entrada).
- Transcripción en modo `verbatim` (sin normalización de puntuación ni mayúsculas forzadas).
- Procesamiento de audio a 16 kHz con frontend mel de 128 bins.
- Ejecución totalmente offline sobre Apple Silicon, sin llamadas a red.
- Aprovechamiento del Apple Neural Engine mediante el build INT8.
- Soporte de audio de hasta 35 segundos por ventana de codificación.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa ventanas de 35 segundos sobre el ANE de un Mac con macOS 15, permitiendo dictados y actas sin enviar audio a terceros; el límite de 512 tokens del decodificador obliga a segmentar audios largos.
- Subtitulado de vídeo multilingüe: con 14 idiomas y métricas de WER/CER bajas en FLEURS (0,63 % en italiano, 2,21 % en español), es adecuado para generar subtítulos en pipelines de posproducción sobre hardware Apple.
- Aplicaciones de accesibilidad: dictado por voz en tiempo real en macOS con el build INT8 de 2,28 GB, que cabe en el límite del ANE y ofrece 3,5 veces más velocidad que FP16 bajo `CPU_AND_NE`.
- Investigación en ASR: el build FP16 de 4,25 GB sirve como referencia de paridad para estudiar el impacto de la cuantización INT8 en precisión (4,09 % frente a 4,13 % agregado).
- Herramientas de privacidad para sectores regulados: transcripción de consultas o entrevistas en equipos Mac sin salida de datos, gracias a la licencia Apache 2.0 y a la ejecución local.
- Integración en apps macOS nativas: los `.mlpackage` se compilan localmente y se integran en Xcode, lo que facilita embeber transcripción en aplicaciones de escritorio distribuidas fuera de la App Store.
- Evaluación comparativa de cuantización: el par INT8/FP16 con el mismo decodificador y tokenizador permite aislar el efecto de la cuantización del codificador en un mismo hardware.

## Benchmarks y rendimiento

Resultados de precisión del build INT8 sobre FLEURS (280 clips, 20 por idioma, M5 con `CPU_AND_NE`, modo `verbatim`, idioma dado, greedy):

| Idioma | Config | Métrica | BuilderHelm INT8 | CER |
|---|---|---|---:|---:|
| Italiano | `it_it` | WER | 0,63 % | 0,12 % |
| Vietnamita | `vi_vn` | WER | 0,94 % | 0,78 % |
| Portugués | `pt_br` | WER | 2,00 % | 0,92 % |
| Japonés | `ja_jp` | CER | 2,19 % | 2,19 % |
| Español | `es_419` | WER | 2,21 % | 0,71 % |
| Francés | `fr_fr` | WER | 2,42 % | 1,11 % |
| Polaco | `pl_pl` | WER | 3,66 % | 0,84 % |
| Neerlandés | `nl_nl` | WER | no disponible (dato truncado en la información) | no disponible |

Comparativa agregada INT8 frente a FP16: 4,09 % frente a 4,13 % en el conjunto de 14 idiomas. Rendimiento de ejecución: el build INT8 es 3,5 veces más rápido que FP16 bajo `CPU_AND_NE` según el autor; no se publican cifras de latencia absoluta ni de throughput (RTF) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: build INT8 de 2,28 GB (codificador 1,98 GB + decodificador 302,8 MB); build FP16 de 4,25 GB (codificador 3,95 GB + decodificador 302,8 MB). Hay que reservar espacio adicional para la caché compilada de Core ML.
- Hardware objetivo: Macs con Apple Silicon y macOS 15 o superior. La validación se realizó en un M5 físico con `CPU_AND_NE` y `ALL`.
- Cabe en GPU de consumo: sí, en cualquier Mac Apple Silicon; no está pensado para GPUs NVIDIA ni AMD.
- Opciones de despliegue: Core ML nativo (compilación local de los `.mlpackage`), integración en apps macOS vía Xcode; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: solo se reporta la mejora relativa de 3,5× del build INT8 frente a FP16 bajo `CPU_AND_NE`; no hay cifras absolutas disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Core ML (este) | 2,15 B | 35 s de audio, 512 tokens de decodificación | 14 | Apache 2.0 | Core ML (INT8/FP16) |
| CohereLabs/cohere-transcribe-2.0 (base) | 2,15 B | no disponible | 14 | Apache 2.0 | safetensors (presumiblemente) |
| Whisper large-v3 | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de benchmarks comparativos con alternativas en la información proporcionada; la comparación con Whisper u otros sistemas ASR requeriría evaluación propia.

## Limitaciones y advertencias

- Ventana de audio fija de 35 segundos por codificación y límite de 512 tokens en el decodificador: los audios largos deben segmentarse manualmente.
- El idioma debe indicarse como entrada; no se documenta detección automática de idioma.
- Evaluación de precisión limitada a 280 clips (0,89 horas) de FLEURS; puede no reflejar el rendimiento en audio real con ruido, acentos o dominios específicos.
- Solo validado en un M5 físico con macOS 15; el comportamiento en otros chips Apple Silicon (M1-M4) no está documentado.
- Los paquetes se compilan localmente; no se distribuye un modelo compilado específico por dispositivo, lo que añade un paso de build.
- Riesgo de alucinación y errores en segmentos con silencio, música o habla solapada, inherente a los sistemas ASR; no se documentan mitigaciones.
- No se dispone de información sobre sesgos demográficos o lingüísticos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Cohere Transcribe 2.0 y de los datos FLEURS empleados en la evaluación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una conversión reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-CoreML
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Perfil del autor: https://huggingface.co/BuilderHelm
- Repositorio GitHub: https://github.com/BuilderHelm/BuilderHelmAudio
- ZenVoice (homepage): https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
