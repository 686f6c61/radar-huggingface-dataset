# jmtl/hk-cantonese-cc0-kitten-tts-2-qat

## Resumen

Kitten-TTS 2 para cantonés de Hong Kong es un ajuste fino del modelo de síntesis de voz KittenML/kitten-tts-2, publicado por el usuario jmtl. Su particularidad es que se ha entrenado con cuantización ternaria consciente (QAT, quantization-aware training): cada uno de los aproximadamente 1400 millones de pesos del transformer toma uno de tres valores (−1, 0, +1). El objetivo es ofrecer síntesis de voz en cantonés de Hong Kong que funcione íntegramente en local, sin servicios en la nube, a partir de un único fichero de 1,26 GB y sin necesidad de Python en el momento de la inferencia.

El problema que aborda es concreto: el modelo base lee el texto cantonés con pronunciación mandarina. Tras el ajuste fino, la tasa de caracteres mal reconocidos por dos sistemas ASR sobre líneas cantonesas retenidas bajó de aproximadamente uno de cada tres a uno de cada dieciocho (0,37 → 0,06 y 0,32 → 0,05). El modelo se mantuvo ternario durante todo el entrenamiento, aplicando el redondeo ternario en el propio bucle de entrenamiento en lugar de redondear a posteriori, una práctica que, según el autor, apenas conserva la mejora (0,34 y 0,31).

El modelo clona la voz a partir de unos segundos de audio de referencia, se ha entrenado únicamente con 47 horas de grabaciones de dominio público (CC0) de Mozilla Common Voice y está pensado para ejecutarse en CPU convencional o en GPU NVIDIA mediante el motor ggtts, escrito en Rust y con licencia MIT, disponible para Linux y Windows. Está publicado bajo la licencia comunitaria de Stellon Labs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer para text-to-speech (base Kitten-TTS 2), pesos ternarios (−1, 0, +1) |
| Parámetros totales | 1.4 mil millones (transformer) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria nativa (QAT); en GGUF: TQ1_0, TQ2_0, Q4_0 |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | stellon-labs-community-license |
| Formato de pesos | safetensors (repo principal); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo parte de Kitten-TTS 2, un sistema de síntesis de voz con clonación de voz basado en transformer, y conserva su arquitectura, pero sustituye los pesos por valores ternarios. La innovación principal es el entrenamiento con cuantización consciente: los pesos se entrenan atravesando el redondeo ternario, de modo que el modelo aprende directamente en el espacio de pesos discretos en lugar de cuantizar un ajuste fino convencional después. El autor compara explícitamente ambos enfoques y muestra que el atajo (redondear un ajuste fino bf16 a ternario) pierde casi toda la mejora.

El ajuste fino se realizó exclusivamente sobre 47 horas de Mozilla Common Voice en cantonés (dataset JackyHoCL/common_voice_22_yue), material de dominio público (CC0). No se menciona en la información disponible el uso de RLHF, DPO ni otras etapas de alineación. El modelo base se distribuye como safetensors; el autor publica además una versión GGUF con los formatos TQ1_0, TQ2_0 y Q4_0, junto con el decodificador y una guía de inicio rápido probada.

## Capacidades

- Síntesis de voz (text-to-speech) en cantonés de Hong Kong a partir de texto escrito, con pronunciación cantonesa en lugar de mandarina.
- Clonación de voz a partir de unos segundos de audio de referencia.
- Soporte de chino (zh) además de cantonés (yue), según los metadatos del modelo.
- Ejecución totalmente offline, sin servicios en la nube ni cuentas.
- Inferencia en CPU convencional y en GPU NVIDIA mediante el motor ggtts (Rust, MIT), en Linux y Windows.
- Renderizado sin necesidad de Python en el momento de la inferencia.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Accesibilidad y lectura en voz alta: convertir texto cantonés en audio para personas con discapacidad visual o dificultades de lectura, ejecutándose en local sin depender de conectividad.
- Locución de contenido editorial: generar narraciones en cantonés para artículos, boletines o materiales educativos, clonando una voz de referencia concreta a partir de unos segundos de audio.
- Prototipado de asistentes de voz: integrar el modelo en un pipeline de voz conversacional en cantonés para pruebas internas, aprovechando que no requiere Python ni servicios externos.
- Preservación lingüística: producir audio en cantonés de Hong Kong a partir de corpus escritos, con un modelo entrenado solo con datos CC0 y por tanto con menor fricción de licencia sobre el material de entrenamiento.
- Investigación en cuantización: servir como referencia reproducible de QAT ternaria en un modelo de 1,4 mil millones de parámetros, comparando el resultado con el modelo base y con un ajuste fino bf16.
- Despliegue en entornos con recursos limitados: ejecutar la síntesis en una CPU de escritorio o en una GPU modesta cuando no se dispone de hardware de gama alta, aceptando los tiempos de renderizado documentados.
- Generación de audiolibros o pódcasts en cantonés a partir de guiones, siempre que el volumen de texto permita asumir el coste por línea del runtime actual.

## Benchmarks y rendimiento

El autor publica métricas de tasa de error de caracteres (CER) medidas con dos reconocedores de voz sobre líneas cantonesas retenidas, comparando el modelo base sin entrenar, un ajuste fino bf16 con LoRA (no publicado) y este modelo ternario.

| Modelo | CER ASR 1 | CER ASR 2 |
|---|---|---|
| Kitten-TTS 2 sin entrenar | 0,37 | 0,32 |
| Ajuste fino bf16 (LoRA, no publicado) | no disponible | no disponible |
| Redondeo a ternario tras ajuste convencional | 0,34 | 0,31 |
| Este modelo (QAT ternaria) | 0,06 | 0,05 |

Además, en escucha a ciegas con un único oyente, este modelo fue preferido frente al ajuste fino bf16 entrenado con los mismos datos en 3 de 3 pasajes largos. El autor advierte de que la evaluación se hizo con una sola voz de referencia y un solo oyente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero publicado ocupa 1,26 GB y el repo completo 4,5 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en GPU NVIDIA y en CPU convencional.
- Cabe en GPU de consumo: sí, dado el tamaño del fichero (1,26 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: motor ggtts (Rust, MIT) para Linux y Windows con los ficheros GGUF (TQ1_0, TQ2_0, Q4_0); el repo principal en safetensors.
- Latencia: aproximadamente 27 s por línea corta en CPU de escritorio y unos 31 s en GPU; en un teléfono, entre 12 y 16 veces más lento que tiempo real. El runtime de línea de comandos arranca en frío para cada línea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hk-cantonese-cc0-kitten-tts-2-qat (este) | 1,4 mil millones (ternario) | no disponible | yue, zh | stellon-labs-community-license | safetensors y GGUF |
| KittenML/kitten-tts-2 (base) | 1,4 mil millones | no disponible | no disponible en la información | no disponible en la información | Hugging Face |
| hk-cantonese-cc0-qwen3-tts (mismo autor) | no disponible | no disponible | yue, zh | no disponible en la información | Hugging Face y GGUF |

El autor señala que su propia versión basada en Qwen3-TTS suena más natural y que los reconocedores leen su prosa larga con algo más de precisión, aunque este modelo ternario fue preferido en la prueba de escucha a ciegas frente al ajuste fino bf16. No se dispone de datos de benchmarks comparativos con otros sistemas TTS en la información proporcionada.

## Limitaciones y advertencias

- No es rápido: unos 27 s por línea corta en CPU de escritorio, unos 31 s en GPU y entre 12 y 16 veces más lento que tiempo real en un teléfono, con arranque en frío por línea.
- No es la voz cantonesa más natural del autor; su release basada en Qwen3-TTS suena más fluida y obtiene una precisión ligeramente mayor en prosa larga según los reconocedores.
- Evaluación limitada: una sola voz de referencia y un solo oyente, por lo que los resultados de preferencia subjetiva no son concluyentes.
- Riesgo de alucinación o de pronunciación incorrecta no cuantificado más allá de las métricas CER publicadas; no se documentan sesgos específicos.
- La licencia stellon-labs-community-license no es una licencia de código abierto estándar; es necesario revisar el fichero LICENSE.md antes de un uso comercial.
- El modelo solo cubre cantonés (yue) y chino (zh); no se documenta soporte de otros idiomas.
- Los ejemplos de audio publicados incluyen una frase coloquial con lenguaje soez, tal como la escribieron los contribuyentes de Common Voice.
- El ajuste fino bf16 de comparación no se ha publicado, por lo que no es posible reproducir directamente esa parte de la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat
- Versión GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat-GGUF
- Qwen3-TTS Cantonese (mismo autor): https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Qwen3-TTS Cantonese GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2
- Motor de inferencia ggtts: https://github.com/dandelion-love/ggtts
- Dataset de entrenamiento: https://huggingface.co/datasets/JackyHoCL/common_voice_22_yue
- ToJyutping (romanización): https://pypi.org/project/ToJyutping/
