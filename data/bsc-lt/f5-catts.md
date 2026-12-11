# BSC-LT/F5-CaTTS

## Resumen

F5-CaTTS es un modelo de síntesis de voz (text-to-speech) zero-shot desarrollado por el grupo BSC-LT (Barcelona Supercomputing Center). Se presenta como el primer modelo TTS público entrenado íntegramente con más de 10.000 horas de habla espontánea en catalán, lo que le permite generar voz natural con cualquier timbre de referencia sin necesidad de reentrenamiento. El modelo está pensado para cubrir una carencia clara: la escasez de sistemas TTS de calidad para el catalán, especialmente en registros espontáneos y no leídos.

Técnicamente se basa en la arquitectura F5-TTS, un modelo no autorregresivo que combina un Diffusion Transformer (DiT) con Conditional Flow Matching (CFM), y que formula el entrenamiento como una tarea de infilling de habla guiado por texto. Se publican dos variantes: Base-V1 (~337M parámetros) y Small (~158M parámetros). El modelo genera mel-espectrogramas a 24 kHz con 100 bins, que deben procesarse con un vocoder neuronal externo, como Vocos.

La relevancia actual del modelo radica en su enfoque zero-shot (clonación de voz a partir de una muestra corta), su entrenamiento sobre habla espontánea real de televisión y radio, y su licencia OpenRAIL, que facilita su adopción en investigación y productos. El repositorio ocupa 7,9 GB y el modelo se distribuye para su uso con la librería F5-TTS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con Conditional Flow Matching (CFM), no autorregresiva |
| Parámetros totales | ~337M (Base-V1) / ~158M (Small) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Catalán (ca) |
| Licencia | OpenRAIL |
| Formato de pesos | No disponible (repo de 7,9 GB; se usa con la librería F5-TTS) |

## Arquitectura y entrenamiento

F5-CaTTS sigue la arquitectura F5-TTS: un backbone DiT no autorregresivo entrenado con Conditional Flow Matching. Las representaciones de caracteres de entrada se procesan mediante bloques ConvNeXt V2 y se combinan con representaciones de habla ruidosas y enmascaradas, de modo que el modelo aprende la alineación texto-habla de forma implícita mediante in-context learning. Esto elimina la necesidad de un modelo de duración explícito, un codificador de texto separado o un alineador de fonemas. La variante Base-V1 emplea dimensión oculta 1024, profundidad 22 y 16 cabezas de atención; la Small usa dimensión 768, profundidad 18 y 12 cabezas. Ambas usan tokenizador a nivel de carácter y 4 capas ConvNeXt.

El entrenamiento se realizó sobre CAT-TRAIN, un conjunto de 3.645.217 clips de audio (10.612 horas) derivado de más de 23.000 horas de habla espontánea de programas de televisión y radio de 3Cat-CCMA y Radiostar Terrassa, con transcripciones automáticas generadas por Whisper Large v3 en catalán. Se descartaron muestras con música, solapamiento de habla, transcripciones corruptas o repeticiones excesivas. El vocabulario consta de 126 símbolos. Ambas variantes se entrenaron durante 80 épocas con learning rate máximo de 7,5e-5, warm-up de 20.000 actualizaciones y decaimiento lineal, usando GPUs NVIDIA H100 (12 GPUs para Base-V1, 8 para Small). No se menciona uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz zero-shot en catalán: genera habla con cualquier timbre a partir de una muestra de referencia corta.
- Generación de habla espontánea y natural, entrenada sobre registros reales de televisión y radio.
- Producción de mel-espectrogramas a 24 kHz con 100 bins, listos para un vocoder neuronal (por ejemplo, Vocos).
- Modelado implícito de la alineación texto-habla sin alineador de fonemas ni modelo de duración.
- Dos tamaños de modelo (Base-V1 y Small) para distintos compromisos de calidad y recursos.
- Soporte de puntuación en las transcripciones de entrenamiento, lo que favorece la prosodia.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- **Locución para medios de comunicación en catalán**: el modelo puede generar voces sintéticas naturales para televisiones, radios o podcasts en catalán, aprovechando su entrenamiento sobre habla espontánea de medios reales y su capacidad zero-shot para adaptarse a distintos timbres sin reentrenar.
- **Clonación de voz para doblaje y audiodescripción**: a partir de una muestra corta de un locutor, se puede generar audio con su timbre para doblar contenidos o producir audiodescripciones en catalán, reduciendo el coste frente a grabaciones humanas.
- **Accesibilidad y lectores de pantalla**: integración en aplicaciones de lectura de textos en catalán para personas con discapacidad visual, con una prosodia más natural que la de sistemas concatenativos tradicionales gracias al modelado implícito de alineación.
- **Asistentes de voz y atención al cliente**: generación de respuestas habladas en catalán en asistentes telefónicos o chatbots de voz, usando una voz de referencia corporativa y el vocoder Vocos para la síntesis final a 24 kHz.
- **Investigación en TTS y habla espontánea**: el modelo sirve como base para estudiar clonación de voz zero-shot, flow matching y alineación implícita en una lengua de recursos limitados como el catalán, con dos variantes de tamaño para experimentación.
- **Generación de contenido educativo y audioguías**: producción de narraciones en catalán para cursos, museos o audioguías, personalizando la voz según el público y manteniendo un registro natural y espontáneo.
- **Prototipado de productos de voz en catalán**: gracias a la licencia OpenRAIL y a la disponibilidad de una variante Small (~158M parámetros), se puede desplegar en entornos con recursos moderados para validar productos antes de escalar a la variante Base-V1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación sobre 350 frases extraídas de *La creació d'Eva i altres contes* de Josep Carner, con métricas como Word Error Rate, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~337M parámetros (Base-V1) y ~158M (Small), el peso en precisión de 16 bits rondaría los 0,7 GB y 0,3 GB respectivamente, a lo que hay que sumar el vocoder externo (Vocos) y los buffers de mel-espectrograma.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H100; para inferencia no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: por el tamaño de los pesos, es plausible que ambas variantes quepan en GPU de consumo (por ejemplo, RTX 4090 o superiores), pero no se confirma en la información disponible.
- Opciones de despliegue: la model card remite a la librería F5-TTS y al vocoder Vocos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| F5-CaTTS (Base-V1) | ~337M | No disponible | Catalán | OpenRAIL | Hugging Face (BSC-LT) |
| F5-CaTTS (Small) | ~158M | No disponible | Catalán | OpenRAIL | Hugging Face (BSC-LT) |
| F5-TTS (original) | No disponible en la información | No disponible | Multilingüe (según versión) | No disponible en la información | Repositorio SWivid/F5-TTS |
| Vocos (vocoder) | No disponible | No disponible | No aplica | No disponible en la información | Hugging Face (charactr/vocos-mel-24khz) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta catalán; no se documentan otros idiomas.
- Al estar entrenado con habla espontánea de medios, puede heredar sesgos de los locutores y programas originales (registro, acento, género, temática).
- Las transcripciones de entrenamiento son automáticas y sin corrección humana, lo que puede introducir errores que afecten a la pronunciación o prosodia.
- Riesgo de alucinación o artefactos en la síntesis, especialmente con textos fuera de dominio o referencias de voz atípicas.
- La model card no garantiza que los segmentos de CAT-TRAIN no se solapen, lo que podría afectar a la calidad en algunos casos.
- Requiere un vocoder externo (Vocos) para obtener audio final; el modelo por sí solo produce mel-espectrogramas.
- Licencia OpenRAIL: permite uso comercial con restricciones de uso responsable; conviene revisar los términos completos antes de desplegar en producción.
- No se documentan limitaciones de contexto ni latencia, por lo que la planificación de producción debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BSC-LT/F5-CaTTS
- Repositorio F5-TTS: https://github.com/SWivid/F5-TTS
- Paper F5-TTS: https://arxiv.org/pdf/2410.06885
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Whisper Large v3 catalán puntuado: https://huggingface.co/BSC-LT/whisper-large-v3-ca-punctuated-3370h
- Texto de evaluación en Project Gutenberg: https://www.gutenberg.org/cache/epub/17219/pg17219.txt
