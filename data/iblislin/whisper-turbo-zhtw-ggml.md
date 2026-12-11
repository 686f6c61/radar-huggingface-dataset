# iblislin/whisper-turbo-zhtw-ggml

## Resumen

whisper-turbo-zhtw es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán (zh-TW), desarrollado por el usuario iblislin. Se construye a partir de `openai/whisper-large-v3-turbo` mediante un ajuste fino con LoRA (rango 32, alpha 64) que posteriormente se fusiona con el modelo base y se convierte a los formatos CTranslate2 (float16) y whisper.cpp ggml (f16 y q8_0). El objetivo es ofrecer dictado preciso en mandarín taiwanés, un dialecto con vocabulario y pronunciación propios que el Whisper original no cubre con exactitud.

La versión actual del repositorio es la ronda 4 (r4), que mantiene la misma receta que la r3.2 (mismos datos públicos, semilla, normalización de etiquetas, condicionamiento por prompt y 1.793 pasos de entrenamiento) pero añade 312 grabaciones de dictado propias del mantenedor (39,5 minutos, repetidas cuatro veces en la mezcla). El modelo se distribuye únicamente en formato ggml para whisper.cpp, con cuantizaciones f16 y q8_0, y también existe una versión CTranslate2 en un repositorio separado.

Es relevante para quienes necesitan transcripción local de audio en mandarín taiwanés con despliegue ligero (whisper.cpp), sin depender de servicios en la nube. El modelo no es Breeze-ASR-25 de MediaTek ni deriva de él, y conserva la licencia Apache-2.0 junto con el aviso MIT del modelo base de OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), ajuste fino con LoRA fusionado |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16 y q8_0 (ggml); float16 en CTranslate2 |
| Idiomas soportados | zh (mandarín de Taiwán, zh-TW) |
| Licencia | Apache-2.0 (conserva aviso MIT de OpenAI, Copyright (c) 2022) |
| Formato de pesos | ggml (.bin) para whisper.cpp; CTranslate2 en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con decodificación autoregresiva para ASR. Sobre él se aplica un ajuste fino con LoRA de rango 32 y alpha 64, que después se fusiona en los pesos base. El entrenamiento se ejecuta en una única NVIDIA V100, con batch 16 y acumulación de gradiente 2 (batch efectivo 32), durante 1.793 pasos y aproximadamente 4,5 horas. La pérdida final de entrenamiento es 0,0946 y la de validación 0,2679. Cada ronda parte de cero desde el modelo base, no continúa desde la ronda anterior.

La mezcla de entrenamiento combina datos públicos (voz sintética, Common Voice 17.0 zh-TW y una muestra de NTUML2021) con 312 grabaciones privadas del mantenedor (39,5 minutos), repetidas cuatro veces hasta sumar 1.248 de las 17.179 filas (7,3 %). Las etiquetas de esas grabaciones fueron revisadas y corregidas manualmente, sin usar las salidas del modelo como borrador, y se verificó que no se solapan con el conjunto de evaluación mediante nombre de archivo y sha256 del audio. Aproximadamente el 50 % de las filas de entrenamiento llevan un prompt de condicionamiento con etiquetas startofprev, que incluye listas de vocabulario técnico del mantenedor.

## Capacidades

- Transcripción de voz a texto en mandarín de Taiwán (zh-TW), incluyendo dictado libre, corrección sobre borrador y lectura en voz alta.
- Reconocimiento con condicionamiento por prompt (hotwords y vocabulario técnico) mediante etiquetas startofprev.
- Ejecución local en CPU y GPU a través de whisper.cpp con los binarios ggml, y en faster-whisper mediante la versión CTranslate2.
- Soporte de cuantización q8_0 para reducir requisitos de memoria con pérdida mínima de precisión.
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni razonamiento multi-paso; el modelo es exclusivamente ASR.

## Casos de uso

- Dictado personal en mandarín taiwanés: el modelo transcribe audio del usuario en local con whisper.cpp, usando el binario q8_0 para equipos con poca memoria y el f16 cuando se busca máxima fidelidad.
- Transcripción de reuniones y notas de voz: al ejecutarse en CPU mediante la ruta CTranslate2, permite procesar grabaciones sin enviar audio a servicios externos.
- Subtitulado de contenido en zh-TW: integrado en un pipeline que convierte audio a texto y luego genera subtítulos, aprovechando el ajuste específico al dialecto taiwanés.
- Corrección de borradores de transcripción: el modelo está entrenado también con pares de borrador y corrección, por lo que puede emplearse para revisar y mejorar transcripciones preliminares de otros sistemas.
- Procesamiento por lotes en servidores modestos: la cuantización q8_0 y el formato ggml permiten desplegar el modelo en máquinas sin GPU dedicada para tareas de transcripción masiva.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo casi real para personas con dificultades auditivas, ejecutándose en el dispositivo sin conexión.
- Investigación en ASR dialectal: sirve como punto de partida para estudiar el ajuste fino con LoRA sobre Whisper en variedades lingüísticas poco representadas, dado que los scripts de entrenamiento son públicos.

## Benchmarks y rendimiento

Los resultados publicados se limitan a la evaluación del mantenedor y a conjuntos públicos, expresados como tasa de error de caracteres (CER) tras eliminar muletillas y sin contar puntuación.

| Conjunto | r3.2 CER | r4 CER | Diferencia (puntos porcentuales) |
|---|---|---|---|
| Evaluación privada del mantenedor (50 clips) | 5,98 % | 4,07 % | −1,91 |
| FormosaSpeech sin hotwords | 26,71 % | 27,37 % | +0,66 |
| FormosaSpeech con hotwords | 42,96 % | 47,40 % | +4,44 |
| Common Voice zh-TW test | 6,75 % | 6,75 % | 0,00 |

El conjunto privado de 50 clips es pequeño, de un solo hablante y no se distribuye, por lo que la mejora puede no generalizarse a otras voces. En los conjuntos públicos r4 no supera a r3.2, y el rendimiento con hotwords en clips largos es un punto débil conocido de los modelos turbo.

## Requisitos de hardware

- El repositorio ocupa 5,0 GB, correspondiente a los archivos f16 y q8_0 de las rondas r4 y r3.2.
- VRAM estimada: no disponible de forma explícita; para whisper-large-v3-turbo en f16 se requiere del orden de varios GB, y la variante q8_0 reduce esa cifra aproximadamente a la mitad.
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento se realizó en una NVIDIA V100.
- Cabe en GPU de consumo: no confirmado en la documentación; la existencia de cuantización q8_0 y de la ruta CTranslate2 en CPU sugiere que puede ejecutarse en equipos modestos, pero no se aportan cifras.
- Opciones de despliegue: whisper.cpp (binario `whisper-cli`) y faster-whisper mediante CTranslate2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Idiomas | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-turbo-zhtw r4 | whisper-large-v3-turbo + LoRA | zh-TW | ggml (f16, q8_0), CTranslate2 | Apache-2.0 | Hugging Face (iblislin) |
| openai/whisper-large-v3-turbo | Original de OpenAI | Multilingüe | safetensors, CTranslate2, ggml | MIT | Hugging Face (openai) |
| MediaTek Breeze-ASR-25 | No especificado | zh-TW | no disponible | no disponible | no disponible |

El modelo se distingue del Whisper original por su especialización en zh-TW y por los formatos ggml listos para whisper.cpp; frente a Breeze-ASR-25, el autor indica explícitamente que no deriva de él ni tiene relación con MediaTek Research. No se dispone de datos de benchmarks comparativos con esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino incluye grabaciones privadas del mantenedor, por lo que los pesos pueden reflejar su voz, vocabulario y forma de hablar, con posible sesgo hacia ese hablante.
- En los conjuntos públicos r4 no mejora a r3.2 e incluso empeora en FormosaSpeech, especialmente con hotwords y clips largos.
- El conjunto de evaluación privado es pequeño (50 clips), de un solo hablante y no distribuido, lo que limita la validez de la mejora reportada.
- Riesgo de alucinación y errores en audio con ruido, acentos distintos o vocabulario fuera del dominio de entrenamiento; no se documentan métricas al respecto.
- El soporte lingüístico se limita a zh-TW; no se garantiza un comportamiento correcto en otros idiomas o variantes del chino.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso MIT del modelo base de OpenAI.
- Las grabaciones y transcripciones privadas no se distribuyen, lo que impide reproducir exactamente el entrenamiento de r4.
- La rama `main` cambia con cada ronda; es necesario fijar la revisión (`--revision r4` o `--revision r3.2`) al descargar para evitar inconsistencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml
- Versión CTranslate2: https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2
- Repositorio de scripts de entrenamiento: https://github.com/iblislin/whisper-nib
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
