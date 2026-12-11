# BuilderHelm/Cadence-Sae-EN

## Resumen

Cadence Sae EN es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por BuilderHelm, el equipo detrás de la aplicación de dictado ZenVoice. Se trata de una conversión a Core ML del modelo NVIDIA Parakeet TDT 0.6B v3, en la que las capas superiores del codificador, el predictor y el módulo joint se han reajustado (fine-tuning) sobre inglés con acento y habla de reuniones. El objetivo es ofrecer dictado totalmente offline en Apple Silicon, con ejecución sobre el Neural Engine y sin enviar audio a la nube.

La relevancia del modelo está en su perfil de despliegue: cuatro builds cuantizados (6 bits por defecto, mixto 4/6 bits, 4 bits y FP16) que van desde 395 MB hasta 1,27 GB, pensados para macOS 15+ e iOS 18+. Según el autor, el build de 6 bits iguala la precisión de la conversión FP16 de Parakeet V3 con un 43 % del tamaño de descarga, y mejora en reuniones y llamadas de resultados frente al modelo base.

Arquitectura Conformer con decodificación TDT (Token-and-Duration Transducer) de 0,6 mil millones de parámetros, vocabulario de 8.192 piezas y ventanas de 15 y 30 segundos. El paquete incluye además un checkpoint NeMo FP32 para reentrenamiento posterior con las herramientas de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer + TDT (Token-and-Duration Transducer), basada en NVIDIA Parakeet TDT 0.6B v3 |
| Parametros totales | 0,6 mil millones (aproximadamente 600M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 15 s y 30 s; audio largo mediante ventaneo offline del SDK |
| Tipos de cuantizacion | 6 bits palettized (grupo 16), mixto 4/6 bits (33 bloques sensibles a 6 bits), 4 bits palettized (grupo 8), FP16 sin cuantizar, FP32 NeMo |
| Idiomas soportados | inglés (incluye inglés con acento, con foco en acentos de India y Asia del Sur) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (.mlpackage) y checkpoint NeMo (.nemo) |

## Arquitectura y entrenamiento

El modelo parte de Parakeet TDT 0.6B v3 de NVIDIA, un transductor Conformer con decodificación TDT que predice tokens y duraciones de forma conjunta. La conversión conserva el vocabulario original de 8.192 piezas, el frontend log-mel y el ventaneo del modelo base; solo cambian los pesos. El paquete Core ML se divide en `Preprocessor`, dos etapas secuenciales de codificador (`Encoder` y `EncoderTail`, que comparten pesos entre las funciones de 15 s y 30 s), `Predictor` (LSTM TDT de dos capas y 640 unidades en FP16) y `Joint` (logits de 8.193 tokens y cinco duraciones, FP16).

El ajuste se aplicó a 220M parámetros: las 8 capas superiores de las 24 del codificador, el predictor y el joint. Las 16 capas inferiores y el pre-codificador mantienen los pesos de NVIDIA. Los datos de entrenamiento son Common Voice 17 en inglés (82,3 h, CC0), ponderado hacia hablantes con etiqueta de acento fuera del inglés estadounidense, incluida India y Asia del Sur, y el corpus AMI con auriculares individuales (68,1 h, CC BY 4.0), con transcripciones humanas y el estilo de mayúsculas y puntuación de V3 para AMI.

## Capacidades

- Transcripción de voz a texto en inglés, con especial atención a inglés con acento (India, Asia del Sur) y a habla de reuniones y llamadas de resultados.
- Ejecución totalmente on-device sobre Apple Neural Engine; el audio y las transcripciones no salen del dispositivo.
- Procesamiento de audio largo mediante ventaneo offline que prioriza cortes en pausas silenciosas y une ventanas donde los tokens solapados coinciden.
- Dos modos de ventana (15 s y 30 s) seleccionados automáticamente según la duración de la petición.
- Integración mediante SDK Swift (BuilderHelmAudio 0.4.0 o superior) con verificación de integridad SHA-256 al cargar.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado offline en macOS e iOS: integrado en ZenVoice, el modelo transcribe en local sin conexión, lo que resulta adecuado para entornos con requisitos de privacidad o sin red.
- Transcripción de reuniones y llamadas de resultados: el ajuste sobre AMI y el énfasis en habla de reuniones lo hacen más robusto en este dominio que el modelo base.
- Subtitulado y actas de conversaciones con acentos no estadounidenses: la ponderación hacia acentos de India y Asia del Sur reduce la tendencia a transcribir acento como otro idioma.
- Aplicaciones de accesibilidad: dictado por voz en tiempo real en iPhone y Mac con el build de 6 bits (542 MB), que cabe en dispositivos con almacenamiento limitado.
- Procesamiento por lotes de audio largo: el ventaneo offline del SDK permite transcribir grabaciones extensas uniendo ventanas con solapamiento verificado.
- Reentrenamiento y adaptación: el checkpoint NeMo FP32 (2,5 GB) permite ajustar el modelo a dominios o acentos específicos con las herramientas de NVIDIA.
- Integración en apps Swift nativas: el SDK expone una API de reconocimiento con caché de compilación por dispositivo, adecuada para productos de dictado propios.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (WER, menor es mejor):

| Build | Peso del codificador | Descarga | Speech Bench WER | Indian English grabado |
|---|---|---:|---:|---:|
| 6 bits | 6 bits palettized, grupo 16 | 542 MB | 7,54 % | 8,61 % |
| Mixto 4/6 bits | 4 bits, 33 bloques a 6 bits | 437 MB | 7,76 % | 9,09 % |
| 4 bits | 4 bits palettized, grupo 8 | 395 MB | 7,93 % | 9,12 % |
| FP16 | FP16 sin cuantizar | 1.268 MB | 7,49 % | 8,57 % |
| Parakeet V3 FP16 (referencia) | FP16 | 1.268 MB | 7,56 % | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR; los datos anteriores son los únicos de rendimiento disponibles.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta sobre Apple Neural Engine y memoria unificada de Apple Silicon. El build de 6 bits ocupa 542 MB de descarga más la caché compilada de Core ML.
- GPU recomendadas: no aplica (no usa GPU dedicada); requiere Apple Silicon.
- Cabe en consumer: sí, en Mac con Apple Silicon (macOS 15+) y en iPhone con iOS 18+. La validación física actual se hizo con un Mac M5 y un iPhone 13; el rendimiento en otros chips no está medido.
- Despliegue: Core ML a través del SDK Swift BuilderHelmAudio 0.4.0+; el checkpoint NeMo permite despliegue con NVIDIA NeMo.
- Latencia y throughput: no disponibles. El build FP16 se describe como lento en iPhone; el 6 bits es el recomendado para iPhone y Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (ventana) | WER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadence Sae EN (6 bits) | 0,6B | 15 s / 30 s | 7,54 % (Speech Bench) | CC BY 4.0 | Core ML, Hugging Face |
| Parakeet TDT 0.6B v3 (FP16) | 0,6B | 15 s / 30 s | 7,56 % (Speech Bench) | no disponible en la informacion | NeMo / Core ML (conversion BuilderHelm) |
| Whisper large-v3 | no disponible en la informacion | 30 s | no disponible en la informacion | no disponible en la informacion | múltiples formatos |

La comparación se limita al modelo base y a la conversión V3 de BuilderHelm, que son los únicos datos aportados; no hay cifras de benchmarks frente a otras familias ASR.

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas ni cambio de idioma en la misma transcripción.
- El ajuste se centra en acentos de India y Asia del Sur y en habla de reuniones; el rendimiento en otros acentos o dominios no está medido.
- Rendimiento validado únicamente en un Mac M5 y un iPhone 13; el comportamiento en el resto de chips Apple Silicon es desconocido.
- El build FP16 es lento en iPhone; para móvil se recomienda el de 6 bits.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos del modelo base NVIDIA y de los datasets (Common Voice CC0, AMI CC BY 4.0).
- Riesgo de alucinación y errores en audio ruidoso, solapamiento de hablantes o vocabulario técnico, inherente a los modelos ASR; no se documentan tasas específicas.
- La compilación Core ML es local y sincrónica; el inicializador debe llamarse fuera del hilo principal y la caché compilada ocupa almacenamiento adicional.
- No se distribuyen modelos compilados por dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Cadence-Sae-EN
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión V3 de referencia: https://huggingface.co/BuilderHelm/Parakeet-TDT-0.6B-V3-CoreML
- Repositorio del SDK: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil del autor: https://huggingface.co/BuilderHelm
- ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Common Voice 17: https://commonvoice.mozilla.org
- Corpus AMI: https://groups.inf.ed.ac.uk/ami/corpus/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
