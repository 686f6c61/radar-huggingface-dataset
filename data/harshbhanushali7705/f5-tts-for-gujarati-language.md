# HarshBhanushali7705/F5-TTS-for-Gujarati-Language

## Resumen

F5-TTS for Gujarati es un modelo de síntesis de voz (text-to-speech) especializado en guyaratí, desarrollado por HarshBhanushali7705 como ajuste fino del modelo base F5-TTS de SWivid. Resuelve un problema concreto: la escasez de voces sintéticas de calidad para guyaratí, una lengua india con más de 55 millones de hablantes y muy poca cobertura en los sistemas TTS comerciales. El modelo lee texto en escritura nativa guyaratí y permite además clonar la voz de cualquier hablante a partir de una referencia de audio de 5 a 10 segundos.

La arquitectura es F5-TTS: flow matching no autorregresivo con un Diffusion Transformer de 22 capas y anchura 1024, unos 336 millones de parámetros, bloques ConvNeXt para el texto y vocoder Vocos a 24 kHz. El ajuste se realizó sobre apenas 3,9 horas de habla de estudio en guyaratí de un único hablante masculino procedente del corpus Indic TTS de IIT Madras.

Es relevante ahora porque demuestra que un modelo TTS moderno puede adaptarse a una lengua de bajos recursos con un presupuesto de datos mínimo, y porque el repositorio incluye scripts de inferencia, un demo Gradio y pesos en fp16 de solo 0,7 GB que caben con holgura en GPU de consumo e incluso en Mac con Apple Silicon. Su principal restricción es la licencia CC-BY-NC-4.0, que impide el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | F5-TTS: flow matching no autorregresivo, Diffusion Transformer (22 capas, anchura 1024), bloques ConvNeXt de texto, vocoder Vocos a 24 kHz |
| Parámetros totales | ~336 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS; admite texto largo troceado automáticamente por frases) |
| Tipos de cuantización | fp16 (pesos de inferencia), fp32; no se documentan cuantizaciones GGUF o int8 |
| Idiomas soportados | Guyaratí (gu) y referencia en inglés (en) en los metadatos |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors (model_24000_fp16.safetensors, ~0,7 GB) y checkpoint PyTorch completo (model_24000.pt, 5,39 GB) |
| Frecuencia de muestreo | 24 kHz |
| Vocabulario | Caracteres de F5-TTS base más 67 símbolos guyaratí (vocab.txt, 12 KB) |
| Tamaño del repositorio | 6,1 GB |
| Librería | f5-tts |
| Modelo base | SWivid/F5-TTS |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura F5-TTS, un esquema de generación de audio no autorregresivo basado en flow matching. En lugar de predecir tokens de audio uno a uno, el Diffusion Transformer transforma ruido en espectrogramas mel condicionados por el texto de entrada; el texto se codifica con bloques ConvNeXt y el vocoder Vocos convierte el mel a audio a 24 kHz. Se carga con la configuración `F5TTS_Base` original (no la v1). El pipeline permite además condicionar la generación con una referencia de audio y su transcripción exacta, lo que habilita la clonación de voz zero-shot.

El ajuste fino se hizo desde el checkpoint base de F5-TTS sobre 3,9 horas de habla de estudio en guyaratí de un único hablante masculino (Samarth, del corpus Indic TTS de IIT Madras). No se documentan en la información disponible el número de tokens de entrenamiento adicionales, la composición del dataset más allá de esa fuente ni si se aplicaron fases de RLHF o DPO (poco habituales en TTS). El repositorio incluye un checkpoint completo de entrenamiento (pesos, EMA y estado del optimizador) para reanudar el ajuste. Se añadieron 67 símbolos guyaratí al vocabulario de caracteres del modelo base. La inferencia permite controlar el número de pasos de flujo (NFE), la velocidad del habla y la semilla, y trocea automáticamente textos largos en frases.

## Capacidades

- Síntesis de texto a voz en guyaratí a partir de escritura nativa.
- Clonación de voz zero-shot: imita al hablante y el estilo a partir de un clip de referencia de 5 a 10 segundos con su transcripción.
- Voces con nombre predefinidas: Samarth (masculina, tono calmado, hablante de entrenamiento) y Priya (femenina, conversacional, zero-shot en estado beta).
- Generación de texto largo: división automática por frases y unión sin cortes.
- Control de ajustes de generación: pasos de flujo (NFE 32 por defecto, 16 para aproximadamente 2 veces más de velocidad), factor de velocidad y semilla para variación.
- Inferencia en CPU, GPU CUDA y GPU de Apple Silicon (MPS) con conmutación automática a fp16 en Mac.
- Demo web con Gradio incluido en el repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada más allá de la referencia de voz ni razonamiento multi-paso.

## Casos de uso

- Locución de contenidos en guyaratí: narración de artículos, audiolibros o boletines informativos con la voz Samarth, ya que el modelo lee escritura nativa y soporta textos largos troceados automáticamente.
- Asistentes de voz y IVR en guyaratí: integración del modelo en pipelines de atención telefónica o asistentes domésticos para dar respuesta hablada a usuarios que se comunican en esta lengua, usando la voz Samarth o una voz propia clonada.
- Clonación de voz personal para accesibilidad: un usuario con discapacidad del habla puede grabar 5 a 10 segundos de su voz y generar mensajes en su propio timbre con `--ref-audio` y `--ref-text`.
- Prototipado de producto TTS multi-idioma: equipos que quieran evaluar la viabilidad de un servicio de voz para India pueden desplegar este modelo en GPU de consumo gracias a sus 0,7 GB en fp16 y medir calidad antes de invertir en una autorización comercial o en datos propios.
- Doblaje y vídeo en redes: generación rápida de pistas de voz para vídeos cortos en guyaratí con control de velocidad (`--speed`) y semilla para variar la locución.
- Investigación en TTS de bajos recursos: el repositorio incluye el checkpoint completo de entrenamiento y el script de inferencia, lo que lo convierte en una base para experimentos de ajuste fino en otras lenguas indic con pocas horas de audio.
- Educación y lectura de material formativo: lectura automática de lecciones y materiales escolares en guyaratí, aprovechando el procesamiento de párrafos largos (un párrafo de 6 frases, unos 32 segundos de audio, se genera en aproximadamente 48 segundos en un MacBook Air M5).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos publicados son de rendimiento de inferencia y tasa de error de una voz:

| Medición | Valor | Contexto |
|---|---|---|
| Tasa de error de la voz Samarth | 0,0 % | Voz de entrenamiento |
| Tasa de error de la voz Priya | 5,5 % | Zero-shot (beta), de AI4Bharat Rasa |
| MacBook Air M5 (24 GB), GPU, fp16, 32 pasos | 15 s para frase de 9,5 s (RTF 1,6) | Modelo ya cargado |
| MacBook Air M5 (24 GB), GPU, fp32, 32 pasos | 51 s para frase de 9,5 s (RTF 5,4) | Modelo ya cargado |
| CPU, fp32 | ~150 s para 3,8 s (RTF ~39) | Modelo ya cargado |
| Párrafo de 6 frases (32 s de audio) | ~48 s | Mac GPU |
| `--nfe 16` | Aproximadamente 2 veces más rápido | Frente a 32 pasos |

## Requisitos de hardware

- VRAM estimada: el checkpoint de inferencia en fp16 ocupa 0,7 GB; con overhead del Diffusion Transformer y el vocoder, el consumo real será de unos pocos GB, aunque no se publica la cifra exacta.
- GPU recomendadas: cualquier GPU CUDA con fp16; también funciona en GPU de Apple Silicon vía MPS. No se publican cifras para A100, H100 o RTX 4090, pero por tamaño del modelo debería ejecutarse con holgura en cualquier GPU de consumo moderna.
- Cabe en GPU de consumo: sí, dado el tamaño de 0,7 GB en fp16; además hay mediciones medidas en un MacBook Air M5 de 24 GB.
- Opciones de despliegue: script `inference.py` propio del repositorio, demo Gradio (`app.py`), librería Python `f5_tts.api.F5TTS` y `huggingface_hub` para descarga. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama (no aplicables a un modelo TTS).
- Latencia y throughput: en Mac GPU fp16, RTF 1,6 a 32 pasos; RTF 5,4 en fp32; ~39 en CPU fp32. Con `--nfe 16` el tiempo se reduce aproximadamente a la mitad. El modelo divide y une textos largos automáticamente.
- Requisitos de entorno: Python 3.10 a 3.12 recomendado; en conexiones lentas se pueden descargar manualmente los archivos del vocoder Vocos (`config.yaml`, `pytorch_model.bin` de `charactr/vocos-mel-24khz`) y pasarlos con `--vocoder-dir`.
- Alternativa sin GPU: ejecución en CPU funcional pero lenta (RTF ~39).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| F5-TTS for Gujarati (este modelo) | ~336 M | Referencia de 5-10 s; texto largo troceado | Guyaratí, referencia en inglés | CC-BY-NC-4.0 | Ajuste fino sobre 3,9 h de un solo hablante; voces Samarth y Priya |
| SWivid/F5-TTS (base) | ~336 M | Igual (arquitectura base) | Inglés y chino principalmente | No disponible en la información proporcionada | Modelo original; no incluye vocabulario guyaratí |
| Modelos Indic TTS de IIT Madras | No disponible | No disponible | Lenguas indic, incluido guyaratí | No disponible | Fuente del audio de entrenamiento de este modelo |
| AI4Bharat Rasa | No disponible | No disponible | Lenguas indic | CC-BY-4.0 (según la model card) | Fuente de la voz zero-shot Priya |

No se dispone en la información proporcionada de cifras comparativas de benchmarks con otros modelos TTS de guyaratí como Coqui XTTS o Bark, por lo que la comparación cuantitativa de calidad no está disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial. Cualquier despliegue en producto o servicio con ánimo de lucro requiere otra autorización o un modelo con licencia permisiva.
- Entrenado con 3,9 horas de audio de un único hablante masculino: la voz nativa Samarth tiene 0,0 % de tasa de error, pero otras voces son zero-shot y menos fiables. La voz Priya (beta) tiene una tasa de error del 5,5 % y puede pronunciar alguna palabra de forma poco clara.
- La clonación de voz exige una transcripción exacta del audio de referencia; errores en `--ref-text` degradan el resultado.
- Riesgo de alucinación auditiva y pronunciación incorrecta en palabras poco frecuentes, nombres propios o extranjerismos, al tratarse de un vocabulario de caracteres y un ajuste con datos limitados.
- No se documentan sesgos específicos, pero al derivar de un único hablante y de un corpus de dominio limitado (habla de estudio), la naturalidad fuera de ese registro puede ser inferior.
- La model card se marca como beta en la voz zero-shot y el contenido de la model card está truncado en la información disponible, por lo que pueden existir notas adicionales del autor no recogidas aquí.
- El checkpoint de entrenamiento completo (5,39 GB) no es necesario para inferencia; usar solo `model_24000_fp16.safetensors` y `vocab.txt`.
- Requiere cargar con la configuración `F5TTS_Base` original, no la v1; usar la configuración incorrecta impide la carga.
- Compatibilidad de Python: se recomienda 3.10 a 3.12 porque PyTorch puede no soportar versiones más recientes.

## Enlaces

- Hugging Face: https://huggingface.co/HarshBhanushali7705/F5-TTS-for-Gujarati-Language
- Repositorio F5-TTS (modelo base): https://github.com/SWivid/F5-TTS
- Modelo base en Hugging Face: https://huggingface.co/SWivid/F5-TTS
- Dataset AI4Bharat Rasa (fuente de la voz Priya): https://huggingface.co/datasets/ai4bharat/Rasa
- Vocoder Vocos mel 24 kHz: https://huggingface.co/charactr/vocos-mel-24khz
- Muestras de audio: https://huggingface.co/HarshBhanushali7705/F5-TTS-for-Gujarati-Language/resolve/main/samples/
