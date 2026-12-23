# BSC-LT/F5-CaTTS

## Resumen

F5-CaTTS es un modelo de síntesis de voz (text-to-speech) zero-shot desarrollado por el grupo BSC-LT (Barcelona Supercomputing Center). Se trata del primer modelo TTS público entrenado íntegramente con más de 10.000 horas de habla espontánea en catalán, lo que le permite generar voz natural con cualquier timbre deseado a partir de una muestra de referencia. El modelo se basa en la arquitectura F5-TTS, un transformer de difusión no autorregresivo (DiT) entrenado mediante Conditional Flow Matching (CFM) con una formulación de infilling de voz guiada por texto.

La relevancia de este modelo radica en su enfoque zero-shot: no requiere un modelo de duración explícito, ni un codificador de texto separado, ni un alineador de fonemas, ya que aprende el alineamiento texto-voz de forma implícita mediante in-context learning. Se publican dos variantes: Base-V1 (~337M parámetros) y Small (~158M parámetros), ambas con tokenizador a nivel de carácter y salida en espectrogramas mel de 24 kHz con 100 bins, que deben procesarse con un vocoder neuronal como Vocos. El modelo está orientado a la generación de habla espontánea en catalán, un idioma con recursos limitados en el ámbito TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) no autorregresivo con Conditional Flow Matching y bloques ConvNeXt V2 |
| Parametros totales | ~337M (Base-V1) / ~158M (Small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Catalan (ca) |
| Licencia | openrail |
| Formato de pesos | No disponible (tamano del repo: 7,9 GB; incluye checkpoints de ambas variantes) |

## Arquitectura y entrenamiento

F5-CaTTS emplea la arquitectura F5-TTS, un modelo de difusión no autorregresivo basado en un Diffusion Transformer (DiT) entrenado con Conditional Flow Matching. El procedimiento de entrenamiento se formula como una tarea de infilling de voz guiada por texto: las representaciones de caracteres se procesan mediante bloques ConvNeXt V2 y se combinan con representaciones de voz ruidosas y enmascaradas. Este diseño permite aprender el alineamiento texto-voz de forma implícita mediante in-context learning, sin necesidad de un modelo de duración, un codificador de texto separado ni un alineador de fonemas.

La variante Base-V1 tiene una dimensión oculta de 1024, 22 capas de transformer, 16 cabezas de atención y 4 capas ConvNeXt. La variante Small tiene dimensión oculta de 768, 18 capas, 12 cabezas y 4 capas ConvNeXt. Ambas usan tokenizador de caracteres con un vocabulario de 126 símbolos y producen espectrogramas mel de 24.000 Hz, 100 canales mel, hop length de 256, ventana de 1.024 y FFT de 1.024, con tipo de espectrograma `vocos`.

El entrenamiento se realizó sobre el dataset CAT-TRAIN, compuesto por 3.645.217 clips de audio a 48 kHz que suman 10.612 horas de audio. Los datos provienen de más de 23.000 horas de habla espontánea de programas de televisión y radio cedidos por 3Cat-CCMA y Radiostar Terrassa, procesados con un pipeline interno de segmentación, limpieza, filtrado, mejora y transcripción automática mediante Whisper Large v3 en catalán. Se filtraron muestras con música sin voz, solapamiento de habla, transcripciones corruptas o repeticiones excesivas. El conjunto de test (CAT-TEST) contiene aproximadamente 8 horas de audio de programas cuyos hablantes no aparecen en el resto del corpus.

El entrenamiento siguió de cerca la configuración del paper original de F5-TTS: learning rate máximo de 7,5e-5 tras warm-up de 20.000 actualizaciones, con decaimiento lineal posterior, 80 épocas, grad accumulation de 1 y max_grad_norm de 1,0. Base-V1 se entrenó con 12 GPUs NVIDIA H100 (batch size por GPU de 25.600 frames, max_samples 56) y Small con 8 GPUs H100 (batch size por GPU de 38.400 frames, max_samples 32).

## Capacidades

- Síntesis de voz zero-shot en catalán: genera voz con cualquier timbre a partir de una muestra de referencia, sin reentrenamiento.
- Generación de habla espontánea y natural, entrenada específicamente con habla espontánea (no solo lectura).
- Salida en espectrogramas mel de alta resolución (24 kHz, 100 bins) que requieren un vocoder neuronal externo (por ejemplo, Vocos) para obtener audio.
- Tokenización a nivel de carácter, lo que simplifica el procesamiento de texto de entrada.
- No requiere modelo de duración, codificador de texto separado ni alineador de fonemas.
- Capacidad de alineamiento texto-voz implícito mediante in-context learning.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del catalán.

## Casos de uso

- Audiolibros y narración en catalán: el modelo puede generar voz natural para textos largos en catalán con el timbre deseado a partir de una muestra de referencia, aprovechando su entrenamiento con habla espontánea para evitar una entonación artificial.
- Asistentes de voz y sistemas de atención al cliente en catalán: permite construir interfaces conversacionales con voces personalizadas sin necesidad de entrenar un modelo por cada locutor, gracias a la capacidad zero-shot.
- Doblaje y locución para medios audiovisuales: los datos de entrenamiento provienen de televisión y radio, por lo que el modelo está adaptado al registro de medios y puede usarse para generar locuciones con distintos perfiles de voz.
- Accesibilidad y lectura de contenido para personas con discapacidad visual: conversión de texto a voz en catalán con calidad natural para aplicaciones de lectura de pantalla o dispositivos de asistencia.
- Generación de contenidos educativos y materiales didácticos en catalán: producción de audio para cursos, podcasts o recursos formativos con voces variadas sin coste de grabación por locutor.
- Prototipado de productos de voz en catalán: evaluación rápida de experiencias de usuario basadas en voz con diferentes timbres antes de contratar locuciones profesionales.
- Investigación en TTS para lenguas de recursos limitados: el modelo sirve como base para experimentos de adaptación, evaluación de métricas y desarrollo de técnicas de síntesis en catalán.

## Benchmarks y rendimiento

La model card menciona una evaluación sobre un conjunto de test de 350 frases extraídas de *La creació d'Eva i altres contes* de Josep Carner i Puig-Oriol (Project Gutenberg), con métricas que incluyen Word Error Rate (WER), pero los resultados numéricos no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, los tamaños de los checkpoints (~337M y ~158M parámetros) sugieren que la inferencia en precisión completa o media precisión puede caber en GPUs de consumo, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. El entrenamiento se realizó con NVIDIA H100 (12 GPUs para Base-V1, 8 para Small), pero no se especifican requisitos de inferencia.
- Cabe en consumer GPU: no confirmado en la información disponible.
- Opciones de despliegue: no disponible. El modelo requiere un vocoder neuronal externo (se menciona Vocos como ejemplo) para convertir los espectrogramas mel en audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el modelo se basa en F5-TTS (arquitectura original), pero no se incluyen datos comparativos de rendimiento, parámetros o licencias frente a alternativas.

## Limitaciones y advertencias

- El modelo solo soporta catalán; no se dispone de información sobre otros idiomas.
- La calidad de la síntesis depende de la muestra de referencia proporcionada para el modo zero-shot; no se detallan requisitos mínimos de la muestra.
- El modelo genera espectrogramas mel, no audio directamente: es necesario un vocoder externo (como Vocos), lo que añade una dependencia y un paso adicional en el pipeline.
- Las transcripciones del dataset de entrenamiento se generaron automáticamente con Whisper sin supervisión humana, lo que puede introducir errores en los datos de entrenamiento.
- No se garantiza que los segmentos del conjunto CAT-TRAIN no se solapen, según indica la propia model card.
- Riesgo de alucinación y sesgos: no se dispone de información específica en la documentación proporcionada.
- Restricciones de licencia: la licencia es openrail; no se detallan en la información disponible las condiciones específicas para uso comercial.
- El número de descargas (25) y likes (4) es bajo, lo que sugiere un modelo reciente o poco adoptado; no se dispone de información sobre mantenimiento o soporte.
- La evaluación se realizó sobre un conjunto de test limitado (350 frases), lo que puede no reflejar el rendimiento en dominios muy distintos.

## Enlaces

- Hugging Face: https://huggingface.co/BSC-LT/F5-CaTTS
- Repositorio F5-TTS: https://github.com/SWivid/F5-TTS
- Paper F5-TTS (arXiv:2410.06885): https://arxiv.org/pdf/2410.06885
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Whisper Large v3 en catalán: https://huggingface.co/BSC-LT/whisper-large-v3-ca-punctuated-3370h
- Texto de evaluación (Project Gutenberg): https://www.gutenberg.org/cache/epub/17219/pg17219.txt
