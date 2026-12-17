# cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit

## Resumen

Nemotron 3.5 ASR streaming 0.6B en formato MLX 5-bit es una cuantización del modelo de reconocimiento automático del habla (ASR) de NVIDIA, realizada por el usuario cagataydev para el ecosistema MLX de Apple. El modelo base es `nvidia/nemotron-3.5-asr-streaming-0.6b`, un sistema de transcripción de voz a texto con capacidad de streaming que emite texto mientras el hablante sigue hablando. La versión cuantizada ocupa 547 MB en disco, frente a los 756 MB de la variante de 8 bits y los 478 MB de la de 4 bits.

El modelo está pensado para despliegue en dispositivos Apple (iOS, macOS) gracias al backend MLX y a la librería `mlx-audio`. Cubre 33 idiomas, incluyendo español, inglés, alemán, francés, árabe, japonés, coreano, chino, hindi y la mayoría de lenguas europeas. Su tamaño reducido (0,6B parámetros) y su modo streaming lo hacen adecuado para aplicaciones de dictado, subtitulado en tiempo real y asistentes de voz en local, sin depender de la nube. La licencia OpenMDW-1.1 del modelo original se mantiene en esta versión derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA, familia Nemotron; detalles internos no especificados en la información proporcionada) |
| Parametros totales | 0,6B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (esta versión); existen variantes de 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | 33: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW-1.1 (hereda la del modelo base de NVIDIA) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx / mlx-audio |
| Tamano del repo | 0,5 GB (547 MB según la model card) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base de NVIDIA (transformer, conformer, híbrido u otra), ni los datos de entrenamiento, número de tokens, composición del dataset o si se aplicaron técnicas de ajuste como RLHF o DPO. Lo que sí se documenta es que el modelo está diseñado para transcripción en streaming: el texto aparece mientras el hablante aún está hablando, lo que implica un mecanismo de procesamiento incremental por bloques de audio.

Esta versión concreta es una conversión a MLX y una cuantización a 5 bits del modelo original, realizada por cagataydev. La model card no especifica qué método de cuantización se aplicó (por ejemplo, cuantización de pesos con escalas por grupo) ni qué capas se cuantizaron. Tampoco se detalla el proceso de calibración, si lo hubo. El autor indica que esta variante de 5 bits todavía no se ha evaluado con el método de precisión que sí aplicó a las versiones original y de 8 bits.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en 33 idiomas.
- Transcripción en streaming: el texto se genera de forma incremental mientras el audio llega, sin esperar a que termine la locución.
- Detección automática del idioma: según la model card, en las pruebas de precisión el idioma fue detectado por el propio modelo.
- Procesamiento de audio limpio y frases leídas (las pruebas de precisión se hicieron sobre FLEURS, con audio limpio).
- Ejecución local en dispositivos Apple mediante MLX y `mlx-audio`.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática ni marcas de tiempo a nivel de palabra.

## Casos de uso

- Dictado en aplicaciones iOS y macOS: el modelo puede integrarse en apps nativas mediante MLX para transcribir voz a texto en local, sin enviar audio a servidores. Su tamaño de 547 MB y su modo streaming encajan con el dictado continuo en dispositivos con memoria unificada.
- Subtitulado en tiempo real de reuniones o vídeos: la capacidad de streaming permite generar subtítulos mientras se habla, con latencia baja y soporte para los 33 idiomas listados, útil en videollamadas o retransmisiones.
- Asistentes de voz offline: al ejecutarse en local, el modelo sirve para asistentes que deben funcionar sin conexión, como en vehículos, entornos industriales o aplicaciones de privacidad estricta.
- Transcripción de notas de voz en apps de productividad: conversión de grabaciones cortas a texto para indexación o búsqueda, aprovechando el soporte multilingüe para usuarios que alternan idiomas.
- Accesibilidad: generación de subtítulos automáticos para personas con discapacidad auditiva en contenidos grabados o en directo, ejecutándose en el propio dispositivo.
- Procesamiento de audio en el borde (edge computing): en dispositivos Apple con recursos limitados, el modelo de 5 bits reduce el consumo de memoria frente a la versión de 8 bits, permitiendo transcripción en segundo plano en iPhone, iPad o Mac.

## Benchmarks y rendimiento

La model card incluye una tabla de precisión medida como porcentaje de palabras erróneas (menor es mejor), sobre los primeros 100 clips de cada conjunto de test de FLEURS (frases leídas, audio limpio), con el idioma detectado por el modelo, ignorando mayúsculas y puntuación:

| Version | Turco | Ingles |
|---|---|---|
| Original, sin cuantizar | 11,9 % | 8,2 % |
| 8 bits | 11,8 % | 8,3 % |

La versión de 5 bits **no ha sido evaluada** con este método según la propia model card. El autor advierte que, con 100 clips, diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks en la información disponible para esta variante de 5 bits.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 547 MB en disco; en ejecución, el consumo de memoria unificada en Apple Silicon será del orden de ese tamaño más el overhead de MLX y del búfer de audio, aunque no se proporciona una cifra exacta.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; también dispositivos iOS compatibles con MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip Apple Silicon y en iPhone/iPad recientes; no está pensado para GPU NVIDIA (para eso habría que usar el modelo base en otro formato).
- Opciones de despliegue: `mlx-audio` (librería oficial para cargar el modelo), integración en apps iOS/macOS mediante MLX. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles. La model card solo indica que el modelo hace streaming y que en sus pruebas a menudo falló frases cortas en turco de una a tres segundos, mientras que frases turcas más largas y frases cortas en inglés funcionaron bien.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit | 0,6B | no disponible | 33 | OpenMDW-1.1 | MLX safetensors (5 bits) | Esta ficha; sin evaluación propia |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B | no disponible | 33 | OpenMDW-1.1 | safetensors (original) | Modelo base; 11,9 % WER turco, 8,2 % inglés en FLEURS (100 clips) |
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit | 0,6B | no disponible | 33 | OpenMDW-1.1 | MLX safetensors (8 bits) | 756 MB; 11,8 % turco, 8,3 % inglés en FLEURS (100 clips) |
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit | 0,6B | no disponible | 33 | OpenMDW-1.1 | MLX safetensors (4 bits) | 478 MB; sin datos de precisión en la información disponible |

No se dispone de comparativas con otros modelos ASR (por ejemplo, Whisper) en la información proporcionada.

## Limitaciones y advertencias

- Esta variante de 5 bits no ha sido evaluada con el método de precisión de la model card; se desconoce su tasa de error real frente al modelo original.
- En pruebas del autor, el modelo a menudo falló frases cortas en turco de una a tres segundos; el comportamiento en frases cortas de otros idiomas no está documentado.
- Las pruebas de precisión se hicieron con audio limpio y frases leídas (FLEURS); el rendimiento con audio ruidoso, acentos marcados o habla espontánea no está documentado.
- Riesgo de alucinación en ASR: no se documenta el comportamiento ante silencios, ruido o audio no verbal.
- No se documentan capacidades de puntuación, diarización ni marcas de tiempo; si la aplicación las requiere, habrá que añadirlas externamente.
- La licencia OpenMDW-1.1 es una licencia de modelo abierta con términos específicos; conviene revisar sus condiciones antes de uso comercial.
- El modelo está orientado a MLX/Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin recurrir al modelo base en otro formato.
- El autor advierte que con solo 100 clips por idioma, diferencias de aproximadamente un punto en WER pueden ser ruido estadístico.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Versión 8-bit: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit
- Versión 6-bit: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit
- Versión 4-bit: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
