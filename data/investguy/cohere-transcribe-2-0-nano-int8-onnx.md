# investguy/cohere-transcribe-2.0-nano-int8-onnx

## Resumen

Cohere Transcribe 2.0 Nano INT8 ONNX es una conversión comunitaria del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario investguy. Se trata de un export a formato ONNX con cuantización INT8 mixta, pensado específicamente para inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU. El modelo base, desarrollado por Cohere Labs, cuenta con aproximadamente 450 millones de parámetros y soporta 14 idiomas.

El problema que resuelve es el despliegue eficiente de un modelo ASR multilingüe en entornos sin acelerador gráfico: el export reduce el peso total del repositorio a unos 0,5 GB (374 MB el encoder y 143 MB el decoder) y mantiene una precisión prácticamente idéntica a la del export FP32 de referencia. La transcripción se realiza offline, por lotes de audio, con detección de idioma explícita o automática y dos modos de salida: `verbatim` (conserva muletillas y repeticiones) y `clean` (texto editado).

Es relevante ahora porque demuestra que un modelo ASR de tamaño medio puede ejecutarse a velocidades del orden de 11 a 17 veces tiempo real en CPUs x86 convencionales con AVX2, lo que lo hace viable para transcripción local, privacidad de datos y pipelines sin infraestructura GPU. No obstante, es una conversión de la comunidad y no una versión oficial de Cohere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (modelo ASR Cohere ASR v2); encoder con cross-attention y decoder autorregresivo con caché de self-attention |
| Parametros totales | ~450 M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 35 s por llamada; audio más largo debe dividirse en puntos silenciosos |
| Tipos de cuantizacion | INT8 dinámico (MatMulInteger, pesos uint8) en la mayoría de MatMuls; MatMulNBits de 8 bits con block size 128 y accuracy_level=4 en las down_proj; FP32 en convoluciones y embedding de tokens |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, tokenizer.json) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de tipo transformer. El encoder transforma características log-mel en claves y valores de cross-attention, y el decoder genera tokens de forma autorregresiva con una caché de self-attention. El export ONNX refleja esta estructura: el grafo del encoder recibe `input_features` de forma `[1, mel_frames, 128]` y produce las claves y valores de cross-attention para 4 capas de decoder; el grafo del decoder recibe `input_ids`, las cachés `past.*` y las `cross.*`, y devuelve `logits` de tamaño `[1, 16384]` junto con las `present.*`.

La cuantización se realizó con el exportador dynamo de PyTorch (opset 23), reescribiendo las convoluciones 1x1 como MatMuls para poder cuantizarlas. La mezcla de esquemas es deliberada: cuantizar dinámicamente todos los MatMuls provocaba que cambiara aproximadamente el 7 % de los tokens en los clips de prueba, y usar pesos int8 con signo producía salidas inutilizables en CPUs sin VNNI. No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla offline sobre audio de 16 kHz mono.
- Transcripción multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `<|unklang|>` o selección explícita del idioma.
- Dos modos de transcripción: `verbatim` (conserva muletillas, repeticiones y disfluencias) y `clean` (texto editado).
- Puntuación y capitalización controladas mediante el token `<|pnc|>`.
- Inferencia en CPU con ONNX Runtime, sin requerir GPU.
- No incluye marcas de tiempo por palabra ni alineación forzada, presentes en el modelo original.

## Casos de uso

- Transcripción local de reuniones: el modelo procesa grabaciones de audio divididas en segmentos de hasta 35 s y transcribe en CPU a unas 11 veces tiempo real, lo que permite obtener actas sin enviar audio a servicios en la nube.
- Subtitulado de contenido audiovisual: con el modo `clean` se obtiene texto legible y puntuado, adecuado para generar subtítulos en 14 idiomas a partir de la pista de audio.
- Cumplimiento y privacidad de datos: al ejecutarse íntegramente en infraestructura propia sin GPU, encaja en entornos con requisitos de residencia de datos o sectores regulados.
- Atención al cliente y análisis de llamadas: la transcripción `verbatim` preserva las disfluencias del hablante, útil para análisis de calidad y detección de patrones en grabaciones de contact center.
- Investigación lingüística y corpus multilingües: el soporte de 14 idiomas y la detección automática permiten transcribir muestras heterogéneas con un único modelo.
- Prototipado y edge computing: el tamaño reducido (0,5 GB) y el formato ONNX permiten integrarlo en aplicaciones de escritorio o servidores modestos mediante ONNX Runtime.
- Pipelines de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos con hardware limitado.

## Benchmarks y rendimiento

Los datos disponibles proceden de las comprobaciones del autor sobre 28 clips de FLEURS (dos por idioma) y una grabación de reunión de 10 minutos; no son benchmarks públicos estandarizados.

| Prueba | FP32 | INT8 (este export) |
|---|---|---|
| Error con idioma explícito (FLEURS, 28 clips) | 12,03 % | 12,03 % |
| Error con detección automática (FLEURS, 28 clips) | 11,76 % | 11,67 % |
| Coincidencia de transcripción con transformers | 28/28 clips | 24/28 clips (frente a FP32) |

Rendimiento en una reunión en inglés de 10 minutos (CPU x86 con AVX2, sin VNNI, 4 hilos, cargador Rust):

| Modo | WER | Velocidad (x tiempo real) |
|---|---|---|
| `clean` | 4,8 % | 11 |
| `verbatim` | 10,7 % | 11 |

En un clip de 24 s con 8 hilos se alcanzaron aproximadamente 17 veces tiempo real.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia está pensada para CPU con ONNX Runtime.
- Memoria RAM estimada: el repositorio ocupa unos 0,5 GB, por lo que la huella en memoria es del orden de 1 GB o menos en ejecución.
- GPU recomendadas: no aplica para este export; el modelo base podría ejecutarse en GPU, pero esta conversión está orientada a CPU.
- CPU: se recomienda x86 con AVX2; el autor advierte que las CPUs sin VNNI requieren la mezcla de cuantización empleada para evitar salidas inutilizables.
- Despliegue: ONNX Runtime (Python o Rust mediante el cargador `CohereASR` de iguy0/parakeet-rs); requiere un `transformers` que incluya `cohere_asr_v2` para el procesador y el prompt.
- Latencia y throughput: aproximadamente 11 veces tiempo real con 4 hilos y 17 veces tiempo real con 8 hilos en un clip corto, según las pruebas del autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada. Como referencia estructural, el modelo base Cohere Transcribe 2.0 Nano (450 M parámetros, 14 idiomas, Apache 2.0) puede compararse con otros sistemas ASR multilingües de tamaño similar, pero no se han facilitado cifras que permitan una comparación rigurosa.

| Modelo | Parametros | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano INT8 ONNX (este) | ~450 M | 14 | Apache 2.0 | ONNX INT8 |
| Cohere Transcribe 2.0 Nano (base) | ~450 M | 14 | Apache 2.0 | no disponible |
| Otros ASR multilingües | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversión comunitaria, no una versión oficial de Cohere; el soporte y el mantenimiento dependen del autor.
- No incluye marcas de tiempo por palabra ni alineación forzada, presentes en el modelo original.
- El audio debe ser de 16 kHz mono y cada llamada admite como máximo 35 s; el audio más largo debe dividirse manualmente en puntos silenciosos.
- La cuantización INT8 produce transcripciones idénticas al export FP32 en 24 de 28 clips de prueba, por lo que puede haber diferencias puntuales de texto.
- El WER en modo `verbatim` (10,7 %) es superior al de `clean` (4,8 %) en la prueba del autor, en parte porque la referencia era texto editado.
- El rendimiento depende de la CPU: sin AVX2 o VNNI el comportamiento puede degradarse; el autor documenta problemas con pesos int8 con signo en CPUs sin VNNI.
- No se dispone de información sobre sesgos del modelo base ni sobre su robustez ante acentos, ruido o audio de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y citar adecuadamente la conversión.
- El soporte en Rust y el script de exportación pueden no estar aún publicados en el repositorio en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/investguy/cohere-transcribe-2.0-nano-int8-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio del cargador Rust: https://github.com/iguy0/parakeet-rs
- Repositorio de transformers (rama con cohere_asr_v2): https://github.com/huggingface/transformers
