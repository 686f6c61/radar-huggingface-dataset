# mouthfool/wav2vec2-lv-60-espeak-cv-ft-coreml

## Resumen

`wav2vec2-lv-60-espeak-cv-ft-coreml` es una conversión a Core ML del reconocedor de fonemas `facebook/wav2vec2-lv-60-espeak-cv-ft`, un modelo wav2vec2 afinado para reconocimiento de fonemas (phone recognition) basado en el vocabulario eSpeak. Lo publica el usuario `mouthfool` para integrarlo en el juego de pronunciación Mouthfool en iPhone, y no introduce ningún cambio respecto al modelo original más allá del formato de exportación.

El modelo se distribuye como un ML Program en precisión fp16, ya compilado (`model.mlmodelc`), con un tamaño de repositorio de 0,6 GB. La entrada es un tensor de audio a 16 kHz con una máscara de padding, y la salida son logits por frame (un frame cada 20 ms) que se decodifican habitualmente con CTC.

Su relevancia es de nicho: permite ejecutar localmente en dispositivos Apple un reconocedor de fonemas sin depender de la nube, lo que resulta útil para aplicaciones de aprendizaje de pronunciación, evaluación de acento o herramientas de accesibilidad en iOS y macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre extractor convolucional de características) |
| Parametros totales | no disponible (el repo ocupa 0,6 GB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de audio de 2, 4, 6, 8 o 12 s: 32.000, 64.000, 96.000, 128.000 o 192.000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (ML Program); no se ofrecen otras variantes |
| Idiomas soportados | no disponible (el modelo base está entrenado con inventario de fonemas eSpeak, independiente del idioma; el autor reporta pruebas con clips en italiano, portugués, griego, español y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`model.mlmodelc` compilado), más `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

Se trata de la arquitectura wav2vec2 estándar: un extractor convolucional que transforma la señal de audio en una secuencia de representaciones latentes a 20 ms por frame, seguido de un encoder transformer con atención. La cabeza de clasificación emite logits sobre un vocabulario de fonemas eSpeak, y la decodificación se realiza con CTC (el `pad_token_id` del `config.json` corresponde al blank de CTC).

El modelo base `facebook/wav2vec2-lv-60-espeak-cv-ft` fue entrenado por Facebook/Meta sobre audio multilingüe con etiquetas de fonemas derivadas de eSpeak, lo que le permite reconocer fonemas de forma agnóstica al idioma. Esta versión concreta no añade entrenamiento: es una conversión directa con `coremltools` a ML Program en fp16, sin cambios en los pesos. El autor indica que las decisiones por frame coinciden con el modelo PyTorch original en 6 clips de voz en italiano y portugués (626 frames, 100 % de coincidencia), y que la misma conversión produjo veredictos idénticos en los modelos griego, español y alemán de la misma arquitectura.

## Capacidades

- Reconocimiento de fonemas (phone recognition) a partir de audio mono a 16 kHz normalizado a media cero y varianza unitaria.
- Salida de logits por frame con resolución temporal de 20 ms, apta para decodificación CTC.
- Entrada con máscara de padding explícita (canal 1 del tensor de entrada), lo que permite procesar clips de distinta duración hasta 12 s sin recalcular el modelo.
- Ejecución local en dispositivos Apple mediante Core ML, con cómputo en GPU (`MLComputeUnitsCPUAndGPU`).
- Independencia del idioma a nivel de inventario de fonemas eSpeak, aunque no se documenta una lista cerrada de idiomas evaluados.
- No es un modelo de generación de texto ni un asistente conversacional: no tiene tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Evaluación de pronunciación en apps de idiomas: el modelo compara la secuencia de fonemas reconocida con la esperada y permite dar retroalimentación por fonema, con resolución de 20 ms por frame, suficiente para señalar sílabas o fonemas concretos.
- Juegos de pronunciación en iOS: es exactamente el uso para el que se creó (Mouthfool), ejecutando la inferencia en el dispositivo sin latencia de red ni costes de servidor.
- Herramientas de accesibilidad y logopedia: detección de fonemas mal articulados en grabaciones cortas de 2 a 12 s, con procesamiento completamente local que evita enviar audio sensible a la nube.
- Transcripción fonética para corpus lingüísticos: generación de alineamientos fonéticos automáticos sobre grabaciones de campo, útil en fonética experimental y documentación de lenguas.
- Sistemas de búsqueda por pronunciación: indexar audio por su representación fonética para recuperar fragmentos que suenan de forma parecida, independientemente de la ortografía.
- Control por voz en entornos sin conectividad: aplicaciones de campo o dispositivos sin red que necesitan reconocer un conjunto reducido de comandos fonéticos.
- Prototipado de pipelines ASR híbridos: usar los logits de fonemas como entrada para un modelo de lenguaje o un decodificador léxico en lugar de un modelo acústico específico de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación aportado por el autor es la equivalencia funcional con el modelo PyTorch original: 100 % de coincidencia en las decisiones por frame sobre 626 frames de 6 clips de voz en italiano y portugués, además de veredictos idénticos en los modelos griego, español y alemán de la misma arquitectura.

## Requisitos de hardware

- Tamaño del artefacto: aproximadamente 603 MB en fp16 (`model.mlmodelc`), con un repositorio de 0,6 GB.
- VRAM/unified memory estimada para inferencia: del orden de 1 GB o algo más, considerando pesos y activaciones para entradas de hasta 12 s (192.000 muestras).
- GPU recomendadas: cualquier dispositivo Apple con GPU compatible con Core ML (iPhone y iPad recientes, Apple Silicon en Mac). El autor indica explícitamente ejecutar en GPU (`MLComputeUnitsCPUAndGPU`) y no en Neural Engine.
- No está pensado para GPU NVIDIA; para ese caso debe usarse el modelo original `facebook/wav2vec2-lv-60-espeak-cv-ft` en PyTorch.
- Opciones de despliegue: Core ML en iOS/macOS (`.mlmodelc`), o el modelo base en PyTorch con Hugging Face Transformers, ONNX o servidores de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mouthfool/wav2vec2-lv-60-espeak-cv-ft-coreml` | no disponible (~0,6 GB fp16) | audio de 2 a 12 s a 16 kHz | Core ML (fp16) | Apache 2.0 | Hugging Face, 29 descargas |
| `facebook/wav2vec2-lv-60-espeak-cv-ft` | no disponible | audio a 16 kHz | PyTorch (safetensors/bin) | Apache 2.0 | Hugging Face, modelo base oficial |
| Otros reconocedores de fonemas wav2vec2 (p. ej. variantes `wav2vec2-lv-60-espeak-cv-ft` convertidas a ONNX) | no disponible | audio a 16 kHz | ONNX | Apache 2.0 (heredada) | Hugging Face / repos comunitarios |

La diferencia principal frente al modelo base es exclusivamente el formato: esta versión está optimizada para ejecución local en Apple, mientras que el original requiere PyTorch. No se dispone de datos comparativos de precisión con otros reconocedores de fonemas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de voz a texto: emite fonemas eSpeak, no palabras ni texto ortográfico; requiere un decodificador léxico o un mapeo posterior para obtener transcripciones.
- La entrada está restringida a duraciones concretas (2, 4, 6, 8 y 12 s) y a audio mono a 16 kHz normalizado; hay que recortar o rellenar manualmente.
- El modelo solo funciona en el ecosistema Apple con Core ML; no es portable a Linux, Android o servidores NVIDIA sin volver al modelo original.
- No se documenta el conjunto de idiomas evaluados ni métricas de error por fonema (PER); la única validación reportada es de equivalencia numérica con el original.
- Riesgo de degradación con audio ruidoso, solapamiento de hablantes o acentos no representados en el entrenamiento del modelo base; no hay datos publicados al respecto.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución y revisar las condiciones del modelo base de Meta.
- El repositorio tiene muy poca tracción (29 descargas, 0 likes) y una única versión; no hay garantía de mantenimiento ni de soporte del autor.
- Al ser una conversión fp16, existe una pérdida numérica mínima frente a fp32; el autor reporta coincidencia total en su conjunto de prueba, pero no se han publicado evaluaciones a mayor escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthfool/wav2vec2-lv-60-espeak-cv-ft-coreml
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Documentación de Core ML y `coremltools`: https://apple.github.io/coremltools/
- Papel de wav2vec 2.0 (arquitectura subyacente): https://arxiv.org/abs/2006.11477
