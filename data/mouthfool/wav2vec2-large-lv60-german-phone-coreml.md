# mouthfool/wav2vec2-large-lv60-german-phone-coreml

## Resumen

`mouthfool/wav2vec2-large-lv60-german-phone-coreml` es una conversion a Core ML (formato ML Program, precision fp16) del reconocedor de fonemas alemanes `mouthful/wav2vec2-large-lv60-german-phone`, un modelo wav2vec2-large de 300 millones de parametros afinado para reconocimiento de fonemas (phone recognition) en aleman. Lo publica el usuario `mouthfool` y su proposito declarado es ejecutar la inferencia en iPhone dentro del juego de pronunciacion Mouthful.

El modelo no es un ASR de texto completo, sino un modelo acustico que emite logits por frame sobre un vocabulario de fonemas (CTC), con una salida de un frame cada 20 ms. La relevancia practica es que permite llevar un reconocedor de fonemas de tamano grande a dispositivos Apple con aceleracion GPU, manteniendo una precision equivalente al modelo ONNX fp16 de referencia (0 discrepancias en las decisiones de aprobado/suspenso sobre 594 clips de prueba).

El repositorio ocupa 0,6 GB e incluye el paquete compilado `model.mlmodelc`, el `vocab.json` con los identificadores de token y un `config.json` donde `pad_token_id` corresponde al blank de CTC. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer encoder sobre features convolucionales), cabeza CTC |
| Parametros totales | no disponible (repo de 0,6 GB en fp16; wav2vec2-large base ronda 300 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 2, 4, 6, 8 o 12 s (n = 32000, 64000, 96000, 128000, 192000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (Core ML ML Program); el modelo base tiene variante ONNX fp16 de referencia |
| Idiomas soportados | aleman (modelo base `wav2vec2-large-lv60-german-phone`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`model.mlmodelc` compilado, ML Program fp16), `vocab.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo base es un wav2vec2-large (arquitectura de encoder transformer auto-supervisado sobre representaciones de audio) afinado para reconocimiento de fonemas en aleman, con salida CTC. La conversion a Core ML se realizo directamente con `coremltools` en formato ML Program y precision fp16, y se distribuye ya compilada como `model.mlmodelc`.

La entrada es un tensor `xm` de tipo float32 con forma (1, 2, n): el canal 0 contiene la forma de onda a 16 kHz normalizada a media cero y varianza unitaria, rellenada con ceros hasta n; el canal 1 vale 1 para muestras reales y 0 para el relleno. La salida son logits con forma (1, n_frames, vocab), de los que deben conservarse los primeros `(len - 400) // 320 + 1` frames, con un frame cada 20 ms. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (en un modelo acustico CTC no seria lo habitual).

## Capacidades

- Reconocimiento de fonemas en aleman a partir de audio de 16 kHz.
- Salida CTC por frame (un frame cada 20 ms) con logits sobre el vocabulario definido en `vocab.json`.
- Procesamiento de audio de duracion fija entre 2 y 12 s mediante relleno con mascara de padding en el canal 1.
- Inferencia en dispositivo Apple via Core ML, con ejecucion en GPU (`MLComputeUnitsCPUAndGPU`).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.
- No se documenta soporte multilingue: el modelo base es especifico de aleman.

## Casos de uso

- Juego de pronunciacion en iPhone (Mouthful): el modelo evalua la pronunciacion del usuario comparando la secuencia de fonemas reconocida con la esperada; la salida CTC por frame y la latencia de decenas de milisegundos lo hacen adecuado para feedback en tiempo real.
- Evaluacion de pronunciacion en apps de aprendizaje de aleman: al puntuar fonemas concretos en lugar de texto, permite detectar errores de articulacion y dar correcciones especificas.
- Inferencia offline en dispositivos Apple: al estar en Core ML y ejecutarse en GPU, no requiere conexion ni servidor, lo que encaja en apps con requisitos de privacidad.
- Prototipado de sistemas de reconocimiento fonetico en aleman: util como bloque acustico para pipelines de investigacion en fonetica o analisis de habla.
- Clasificacion de clips cortos de 2 a 12 s: la API de entrada con duraciones fijas y mascara de padding simplifica el procesamiento por lotes en apps moviles.
- Comparacion de precision entre backends: sirve como referencia para validar conversiones Core ML frente al modelo ONNX fp16 original en tareas de aprobado/suspenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER) en la informacion disponible. Los unicos datos de rendimiento son los del autor:

| Metrica | Valor |
|---|---|
| Coincidencia de veredictos aprobado/suspenso frente a ONNX fp16 | 594/594 clips, 0 discrepancias |
| Diferencia de puntuacion | 0,1 o menos en la mayoria; mediana 0 |
| Latencia en iPhone 17 (GPU, modelo coreano de igual tamano) | ~22 / 42 / 54 / 75 / 101 ms para 2 / 4 / 6 / 8 / 12 s de audio |
| Diferencia de logits usando Neural Engine | ~9 veces mayor que en GPU |

## Requisitos de hardware

- VRAM/RAM: el paquete compilado ocupa 602 MB en fp16; en un iPhone se ejecuta en memoria unificada.
- GPU recomendadas: GPU de iPhone (el autor indica `MLComputeUnitsCPUAndGPU`); no se recomienda Neural Engine por la perdida de precision en aritmetica de media precision.
- No cabe en el ecosistema CUDA: es un modelo Core ML, orientado a dispositivos Apple.
- Opciones de despliegue: Core ML en iOS/macOS con `model.mlmodelc`; para servidores habria que usar el modelo base `mouthful/wav2vec2-large-lv60-german-phone` (por ejemplo via ONNX fp16).
- Latencia estimada: 22 a 101 ms segun duracion del audio en iPhone 17 con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| mouthfool/wav2vec2-large-lv60-german-phone-coreml | ~300 M (no disponible exacto) | audio de 2 a 12 s | Apache 2.0 | Core ML, iOS/macOS |
| mouthful/wav2vec2-large-lv60-german-phone | ~300 M (no disponible exacto) | audio variable | no disponible | Hugging Face, modelo base |
| Variante ONNX fp16 del mismo modelo | ~300 M | audio variable | no disponible | referenciada por el autor |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de aleman: no se documenta soporte para otros idiomas.
- Salida CTC por frame: requiere decodificacion posterior (greedy o beam search) y gestion del blank (`pad_token_id`).
- Ventana de audio limitada a 2, 4, 6, 8 o 12 s; audios mas largos deben trocearse.
- Riesgo de alucinacion en el sentido de fonemas espurios en audio ruidoso o silencioso, propio de modelos CTC; no se documentan tasas de error.
- No usar el Neural Engine: la aritmetica de media precision degrada los logits aproximadamente 9 veces mas que en GPU.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y procedencia del modelo base `mouthful/wav2vec2-large-lv60-german-phone`.
- El repositorio tiene muy poca traccion (11 descargas, 0 likes) y no se documenta validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-lv60-german-phone-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-german-phone
