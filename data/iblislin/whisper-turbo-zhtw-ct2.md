# iblislin/whisper-turbo-zhtw-ct2

## Resumen

whisper-turbo-zhtw es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán (zh-TW), desarrollado por el mantenedor iblislin como parte del proyecto WhisperNib, una aplicación de dictado por voz sin conexión para Windows y Linux. El modelo parte de `openai/whisper-large-v3-turbo` y se afina mediante LoRA (rango 32, alpha 64), tras lo cual se fusiona con el modelo base y se convierte a los formatos CTranslate2 float16 (para faster-whisper) y whisper.cpp ggml (f16 y q8_0).

La versión publicada en este repositorio es la ronda 4 (r4), que mantiene la misma receta y mezcla de datos públicos que la ronda anterior r3.2 y añade 312 grabaciones de dictado etiquetadas por el propio mantenedor (39,5 minutos, repetidas 4 veces en la mezcla, un 7,3 % de las 17.179 filas de entrenamiento). El objetivo es mejorar la transcripción de dictado en mandarín taiwanés, incluyendo habla con mezcla de inglés.

Es relevante porque ofrece una alternativa ligera y desplegable localmente (CTranslate2 y whisper.cpp) para un idioma y variante regional con poca cobertura específica, con licencia Apache-2.0 y sin dependencia de servicios en la nube. La ganancia de r4 se observa en el conjunto de evaluación privado del mantenedor (CER del 4,07 % frente al 5,98 % de r3.2), aunque en conjuntos públicos no supera a r3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con adaptadores LoRA fusionados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; valor exacto no indicado) |
| Tipos de cuantizacion | float16 (CTranslate2), f16 y q8_0 (ggml/whisper.cpp) |
| Idiomas soportados | zh (mandarín de Taiwán, zh-TW); admite mezcla con inglés |
| Licencia | Apache-2.0 (conserva el aviso MIT del modelo base, Copyright (c) 2022 OpenAI) |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `preprocessor_config.json`, `tokenizer.json`, `vocabulary.json`); ggml (`ggml-whisper-turbo-zhtw-r4-f16.bin`, `ggml-whisper-turbo-zhtw-r4-q8_0.bin`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer encoder-decoder de Whisper large-v3-turbo de OpenAI. El ajuste se realiza con LoRA de rango 32 y alpha 64 sobre el modelo base, y los pesos resultantes se fusionan de vuelta en el modelo completo antes de la conversión a CTranslate2 float16 y a ggml (f16 y q8_0). Cada ronda parte de cero desde `openai/whisper-large-v3-turbo`, sin continuar desde los pesos de la ronda anterior.

El entrenamiento de r4 emplea la misma mezcla de datos públicos que r3.2 (voz sintética, Common Voice 17.0 zh-TW y una muestra de NTUML2021) más 312 grabaciones propias del mantenedor (39,5 minutos), repetidas 4 veces en la mezcla. Se ejecutó en una NVIDIA V100 con un único proceso, batch 16 y acumulación de gradiente 2 (batch efectivo 32), durante 1.793 pasos y aproximadamente 4,5 horas, con pérdida final de entrenamiento de 0,0946 y de validación de 0,2679. Aproximadamente el 50 % de las filas de entrenamiento llevan un prompt de condicionamiento con la etiqueta `startofprev`, que incluye una lista de vocabulario técnico. Los scripts de entrenamiento están en el repositorio `iblislin/whisper-nib` (`tools/gpu-train/pipeline_r4.sh`, `build_train_mix_r4.py` y `tools/build_r4_user_set.py`).

## Capacidades

- Transcripción de voz a texto en mandarín de Taiwán (zh-TW) orientada a dictado.
- Reconocimiento de habla con mezcla de chino e inglés.
- Soporte de condicionamiento mediante prompt (`startofprev`) con listas de vocabulario técnico o palabras clave.
- Ejecución local sin conexión, apta para aplicaciones de escritorio.
- Formatos de inferencia compatibles con faster-whisper (CTranslate2) y whisper.cpp (ggml).
- Segmentación y marcas de tiempo estándar de Whisper (a través de faster-whisper).
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Dictado por voz en escritorio: integración en aplicaciones como WhisperNib para convertir voz en texto en mandarín taiwanés de forma local, sin enviar audio a la nube.
- Transcripción de reuniones en zh-TW: el modelo puede procesar audio de conversaciones y generar transcripciones con marcas de tiempo mediante faster-whisper.
- Subtitulado de contenido en mandarín de Taiwán: generación de subtítulos para vídeos o pódcasts con mezcla de términos en inglés.
- Asistentes de accesibilidad: entrada de texto por voz para usuarios que necesitan alternativas al teclado, con funcionamiento sin conexión.
- Procesamiento por lotes de archivos de audio: uso de CTranslate2 para transcribir grandes volúmenes en GPU con cuantización float16.
- Despliegue en entornos con restricciones de red o privacidad: al ejecutarse íntegramente en local, es adecuado para organismos o empresas que no pueden externalizar audio.
- Prototipado rápido con whisper.cpp: la variante q8_0 permite probar el modelo en equipos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de tasa de error de caracteres (CER) publicados en la model card:

| Conjunto | r4 | r3.2 |
|---|---|---|
| Evaluación privada del mantenedor (50 clips, un hablante) | 4,07 % | 5,98 % |
| formosaspeech, sin hotwords | 27,37 % | 26,71 % |
| formosaspeech, con hotwords | 47,40 % | 42,96 % |
| Common Voice zh-TW test | 6,75 % | 6,75 % |

El conjunto de evaluación privado es pequeño, de un solo hablante y no se distribuye, por lo que la mejora puede no generalizarse a otras voces. En formosaspeech con hotwords, r4 es 4,4 puntos peor que r3.2; la model card señala que los clips largos combinados con listas largas de hotwords son un punto débil conocido de todos los modelos turbo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,2 GB, lo que da una referencia del tamaño de los pesos en float16.
- GPU de entrenamiento utilizada: 1 × NVIDIA V100 (referencia del autor).
- GPU recomendadas para inferencia: no especificadas en la información disponible; CTranslate2 con `compute_type="float16"` requiere GPU compatible con FP16.
- Ejecución en GPU de consumo: no confirmada en la información disponible; la variante ggml q8_0 está pensada para whisper.cpp, lo que permite ejecución en CPU.
- Opciones de despliegue: faster-whisper (CTranslate2), whisper.cpp (ggml f16 y q8_0) y la aplicación WhisperNib.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Idiomas | Formatos | Licencia | Contexto |
|---|---|---|---|---|---|
| whisper-turbo-zhtw r4 | whisper-large-v3-turbo + LoRA | zh-TW (con mezcla de inglés) | CTranslate2 float16, ggml f16/q8_0 | Apache-2.0 | no disponible |
| openai/whisper-large-v3-turbo | OpenAI | Multilingüe | safetensors y conversiones | MIT | no disponible |
| MediaTek Breeze-ASR-25 | no derivado de este modelo | zh-TW | no disponible | no disponible | no disponible |

La model card aclara explícitamente que este modelo no es Breeze-ASR-25 de MediaTek ni deriva de él. No se dispone de datos de rendimiento comparativos con esos modelos en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación que respalda la mejora de r4 es privado, pequeño (50 clips) y de un único hablante; la ganancia puede no trasladarse a otras voces.
- En conjuntos públicos (formosaspeech, Common Voice zh-TW) r4 no mejora a r3.2 e incluso empeora con hotwords.
- Los pesos se entrenaron con grabaciones privadas del mantenedor, por lo que pueden reflejar su voz, vocabulario y forma de hablar.
- Las grabaciones y transcripciones de entrenamiento no se distribuyen.
- Punto débil conocido: clips largos combinados con listas largas de hotwords en modelos turbo.
- El idioma está limitado a zh-TW; no se documenta soporte para otras variantes del chino ni otros idiomas más allá de la mezcla con inglés.
- Riesgo de alucinación y errores de transcripción inherentes a los modelos ASR; no se documentan sesgos específicos.
- La licencia Apache-2.0 permite uso comercial, pero se conserva el aviso MIT del modelo base de OpenAI.
- La rama `main` cambia con cada ronda; es necesario fijar la revisión (`--revision r4` o `--revision r3.2`) para reproducibilidad.

## Enlaces

- Repositorio Hugging Face (CTranslate2): https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2
- Repositorio Hugging Face (ggml/whisper.cpp): https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Proyecto WhisperNib: https://github.com/iblislin/whisper-nib
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
