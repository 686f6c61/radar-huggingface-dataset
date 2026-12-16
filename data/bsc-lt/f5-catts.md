# BSC-LT/F5-CaTTS

## Resumen

F5-CaTTS es un modelo de síntesis de voz (text-to-speech) zero-shot desarrollado por BSC-LT (Barcelona Supercomputing Center) y entrenado íntegramente con más de 10.600 horas de habla espontánea en catalán. Se basa en la arquitectura F5-TTS, un modelo no autorregresivo que combina un Diffusion Transformer (DiT) con entrenamiento mediante Conditional Flow Matching (CFM), y se ofrece en dos variantes: Base-V1 (~337M parámetros) y Small (~158M parámetros). El modelo genera espectrogramas mel de alta resolución a 24 kHz con 100 bins mel, que deben ser procesados por un vocoder neuronal externo como Vocos.

La relevancia de F5-CaTTS radica en que es el primer modelo TTS zero-shot público entrenado exclusivamente con habla espontánea en catalán, un idioma con recursos limitados en tecnologías de voz. Al ser zero-shot, permite clonar cualquier voz a partir de una muestra de referencia sin necesidad de reentrenamiento, lo que lo hace útil para aplicaciones de locución, doblaje y accesibilidad en catalán. El modelo está publicado bajo licencia OpenRAIL y su tamaño de repositorio es de 7,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) no autorregresivo con Conditional Flow Matching (CFM) |
| Parametros totales | ~337M (Base-V1) / ~158M (Small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Catalán (ca) |
| Licencia | OpenRAIL |
| Formato de pesos | No disponible (repositorio de 7,9 GB; probablemente safetensors/checkpoints PyTorch) |

## Arquitectura y entrenamiento

F5-CaTTS se basa en F5-TTS, una arquitectura TTS no autorregresiva que emplea un Diffusion Transformer (DiT) entrenado mediante Conditional Flow Matching (CFM). El procedimiento de entrenamiento se formula como una tarea de speech infilling guiada por texto: el modelo procesa representaciones de caracteres mediante bloques ConvNeXt V2, que se combinan con representaciones de voz ruidosas y enmascaradas. Este enfoque permite aprender implícitamente la alineación texto-voz mediante in-context learning, sin necesidad de un modelo de duración explícito, un codificador de texto separado ni un alineador de fonemas. La variante Base-V1 tiene una dimensión oculta de 1024, profundidad de 22 capas, 16 cabezas de atención y 4 capas ConvNeXt; la variante Small tiene dimensión 768, profundidad de 18 capas, 12 cabezas y 4 capas ConvNeXt. Ambas usan tokenizador a nivel de carácter (126 símbolos) y generan espectrogramas mel a 24 kHz con 100 canales mel, hop length de 256, ventana de 1024 y FFT de 1024.

El entrenamiento se realizó sobre el dataset CAT-TRAIN, compuesto por 3.645.217 clips de audio a 48 kHz que suman 10.612 horas de audio, extraídos de más de 23.000 horas de emisiones de televisión y radio de 3Cat-CCMA y Radiostar Terrassa. Las transcripciones se generaron automáticamente con Whisper Large v3 en catalán con puntuación, sin supervisión humana. Se filtraron muestras con música sin voz, solapamiento de habla, transcripciones corruptas y repeticiones excesivas. El conjunto de test (CAT-TEST) consta de aproximadamente 8 horas de audio de programas cuyos hablantes no aparecen en el resto del corpus. El entrenamiento se llevó a cabo en GPUs NVIDIA H100 (12 GPUs para Base-V1 y 8 para Small), con 80 épocas, learning rate máximo de 7,5e-5 tras 20.000 actualizaciones de warm-up y decaimiento lineal posterior, grad accumulation de 1 y max_grad_norm de 1,0.

## Capacidades

- Síntesis de voz zero-shot en catalán: genera habla natural a partir de texto y una muestra de voz de referencia, sin reentrenamiento.
- Generación de espectrogramas mel de alta resolución a 24 kHz con 100 bins mel, procesables por vocoders neuronales como Vocos.
- Habla espontánea: entrenado con habla espontánea real (no solo lectura), lo que captura prosodia y entonación naturales.
- Alineación texto-voz implícita mediante in-context learning, sin modelo de duración ni alineador de fonemas.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio de entrada más allá de la referencia de voz).
- Capacidad multilingüe limitada al catalán.

## Casos de uso

- Locución y doblaje en catalán: el modelo puede generar voces sintéticas naturales a partir de una muestra de referencia, adecuado para doblaje de vídeo, audiolibros y contenido audiovisual en catalán gracias a su entrenamiento con habla espontánea.
- Accesibilidad y lectores de pantalla: integración en aplicaciones de lectura de texto a voz para personas con discapacidad visual, aprovechando la naturalidad del habla espontánea y la capacidad zero-shot para adaptar la voz del usuario.
- Asistentes de voz en catalán: despliegue en sistemas de atención al cliente o asistentes virtuales que requieran respuestas habladas naturales en catalán, con la posibilidad de elegir la voz mediante una muestra de referencia.
- Generación de contenido educativo: creación de materiales didácticos narrados en catalán con voces naturales, útil para plataformas educativas y editoriales.
- Prototipado de interfaces conversacionales: evaluación rápida de experiencias de voz en catalán sin necesidad de grabar locuciones profesionales, gracias a la clonación zero-shot.
- Investigación en TTS para lenguas de bajos recursos: base para experimentos de adaptación y mejora de síntesis de voz en catalán, dado que el modelo y el pipeline de datos están documentados.
- Producción de pódcasts y audiolibros: generación de narraciones en catalán con voces personalizadas a partir de muestras cortas, reduciendo costes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación sobre 350 frases extraídas de *La creació d'Eva i altres contes* de Josep Carner i Puig-Oriol (Project Gutenberg), con métricas como Word Error Rate, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~337M parámetros en precisión FP32 requiere aproximadamente 1,3 GB solo para pesos, más memoria para activaciones y el vocoder; en FP16/BF16 rondaría 0,7 GB de pesos. La variante Small (~158M) requeriría aproximadamente la mitad.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H100, pero para inferencia no se especifican GPUs recomendadas. Por el tamaño del modelo, es probable que funcione en GPUs consumer como RTX 3090 o RTX 4090, aunque no hay datos confirmados.
- ¿Cabe en consumer GPU? No disponible de forma explícita; por el número de parámetros es plausible en GPUs con 8-16 GB de VRAM, pero no confirmado.
- Opciones de despliegue: no se especifican en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo requiere un vocoder externo como Vocos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia contextual, F5-CaTTS se basa en F5-TTS (modelo original en inglés/multilingüe de SWivid), pero no se han proporcionado datos comparativos de rendimiento, parámetros o licencia de alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| F5-CaTTS (Base-V1) | ~337M | No disponible | No disponible | OpenRAIL | Hugging Face (BSC-LT) |
| F5-CaTTS (Small) | ~158M | No disponible | No disponible | OpenRAIL | Hugging Face (BSC-LT) |
| F5-TTS (original) | No disponible | No disponible | No disponible | No disponible | GitHub (SWivid) |

## Limitaciones y advertencias

- Entrenado exclusivamente en catalán: no soporta otros idiomas.
- Las transcripciones del dataset se generaron automáticamente con Whisper sin corrección humana, lo que puede introducir errores en el texto de entrenamiento.
- El dataset CAT-TRAIN proviene de emisiones de televisión y radio; no se garantiza que los segmentos no se solapen.
- El modelo genera espectrogramas mel, no audio directamente: requiere un vocoder neuronal externo (por ejemplo, Vocos) para producir audio final, lo que añade una dependencia y posible fuente de artefactos.
- Riesgo de alucinación y artefactos en la síntesis de voz: no se documentan métricas de evaluación numéricas en la información disponible.
- Licencia OpenRAIL: incluye restricciones de uso responsable; es necesario revisar los términos completos antes de uso comercial.
- No se especifican sesgos conocidos ni limitaciones de contexto en la documentación proporcionada.
- El número de descargas (11) y likes (4) es bajo, lo que sugiere un modelo reciente o poco adoptado; la madurez en producción no está contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/BSC-LT/F5-CaTTS
- Paper F5-TTS (arXiv): https://arxiv.org/pdf/2410.06885
- Repositorio F5-TTS (GitHub): https://github.com/SWivid/F5-TTS
- Vocos (vocoder mel 24 kHz): https://huggingface.co/charactr/vocos-mel-24khz
- Whisper Large v3 catalán con puntuación: https://huggingface.co/BSC-LT/whisper-large-v3-ca-punctuated-3370h
- Texto de evaluación (Project Gutenberg): https://www.gutenberg.org/cache/epub/17219/pg17219.txt
