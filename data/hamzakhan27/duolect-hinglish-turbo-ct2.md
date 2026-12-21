# Hamzakhan27/duolect-hinglish-turbo-ct2

## Resumen

Duolect es un modelo de reconocimiento automático del habla (ASR) especializado en *code-switching* hindi-inglés, conocido como Hinglish, desarrollado por Hamzakhan27. Se trata de un ajuste fino de `openai/whisper-large-v3-turbo` (809M de parámetros) que transcribe enunciados donde el hablante alterna entre hindi (escrito en devanagari) e inglés (escrito en alfabeto latino) sin traducir, preservando el idioma original de cada palabra.

El modelo se distribuye en formato CTranslate2 float16, optimizado para su uso con `faster-whisper`, lo que permite inferencia rápida en GPU y CPU. Su relevancia radica en que supera a las entradas del desafío MUCS 2021 de code-switching (13,81 WER frente al mejor resultado de 2021 con 16,43) y compite con modelos del doble de tamaño como `Trelis/whisper-hinglish-preview`, siendo 1,76 veces más rápido según la model card.

La arquitectura subyacente es la de Whisper large-v3-turbo: un transformer encoder-decoder con 809M de parámetros y ventana de audio de 30 segundos, adaptado específicamente al dominio del habla bilingüe hindi-inglés de la India.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) |
| Parámetros totales | 809M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por chunk (nativa de Whisper) |
| Tipos de cuantización | float16 (CTranslate2); int8_float16 e int8 disponibles en faster-whisper |
| Idiomas soportados | Hindi (hi) e inglés (en), con code-switching entre ambos |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | CTranslate2 (float16) |
| Modelo base | openai/whisper-large-v3-turbo |
| Librería | ctranslate2 / faster-whisper |
| Tamaño del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

Duolect parte de `openai/whisper-large-v3-turbo`, un modelo ASR de tipo transformer encoder-decoder con 809M de parámetros. Whisper procesa audio en ventanas de 30 segundos muestreadas a 16 kHz y genera transcripciones autoregresivas. El ajuste fino se orientó específicamente al reconocimiento de habla con alternancia de idiomas hindi-inglés, manteniendo el hindi en devanagari y el inglés en alfabeto latino dentro de una misma transcripción.

La model card no detalla el número de tokens de audio ni la composición exacta del dataset de entrenamiento. Sí menciona que los hablantes del conjunto de evaluación IndicVoices no aparecen en los datos de entrenamiento, lo que indica que se emplearon datasets independientes para entrenamiento y evaluación. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales. La innovación principal es el ajuste específico al dominio Hinglish, que reduce el WER de 31,96 (modelo base sin ajustar) a 13,85 en el conjunto ciego de MUCS 2021.

## Capacidades

- Transcripción de voz a texto en hindi, inglés y habla con code-switching hindi-inglés.
- Preservación de la escritura original: hindi en devanagari e inglés en alfabeto latino en una misma transcripción.
- Reconocimiento de habla conversacional casual y espontánea (evaluado en IndicVoices).
- Reconocimiento de habla con acento hindi-inglés (evaluado en HiACC).
- Procesamiento de audio por lotes mediante `BatchedInferencePipeline` de faster-whisper, con detección de actividad de voz (VAD) integrada.
- Segmentación temporal con marcas de inicio y fin por segmento.
- No soporta tool calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de reuniones y llamadas bilingües hindi-inglés: el modelo mantiene cada palabra en su idioma original, lo que permite generar actas fieles sin traducción ni pérdida de matices en conversaciones donde los participantes alternan entre ambos idiomas.
- Subtitulado de contenido audiovisual indio: series, pódcasts y vídeos de YouTube con habla Hinglish se pueden transcribir con marcas temporales por segmento usando `BatchedInferencePipeline` con VAD.
- Atención al cliente en centros de contacto indios: grabaciones de llamadas donde el cliente mezcla hindi e inglés se transcriben con WER de 13,81 en el conjunto ciego de MUCS, facilitando el análisis de calidad y el cumplimiento normativo.
- Generación de datos de entrenamiento para modelos de lenguaje: transcripciones de audio Hinglish sirven como corpus para ajustar modelos de texto bilingües o para construir datasets de ASR adicionales.
- Accesibilidad y documentación de clases grabadas: el conjunto de evaluación MUCS proviene de tutoriales hablados, por lo que el modelo es adecuado para transcribir material educativo en hindi-inglés.
- Búsqueda y recuperación sobre archivos de audio: al transcribir con marcas temporales, se puede indexar el contenido y permitir búsquedas textuales sobre grabaciones bilingües.
- Análisis de discurso y estudios sociolingüísticos: la preservación de la escritura original permite estudiar patrones de alternancia de código en corpus de habla real.

## Benchmarks y rendimiento

### MUCS 2021 Hindi-English blind test (scorer oficial)

Conjunto completo de 4.026 clips:

| Modelo | WER | T-WER |
|---|---|---|
| Duolect | 13,81 | 13,14 |
| Mejor entrada del desafío 2021 (JHU-CLSP / GoVivace) | 16,43 | 15,51 |
| Baseline del desafío | 25,53 | 23,80 |

Subconjunto de 1.000 clips ciegos (uno de cada cuatro):

| Modelo | Tamaño | WER | T-WER |
|---|---|---|---|
| Duolect | 809M | 13,85 | 13,27 |
| Trelis/whisper-hinglish-preview | 1,55B (large-v3) | 14,04 | 13,90 |
| DKube-asr-hinglish-v1-0.8B | 809M | 22,63 | 20,99 |
| Srota (Qwen3-ASR 0.6B Hinglish) | 0,6B | 24,91 | 23,48 |
| Whisper large-v3-turbo sin ajustar | 809M | 31,96 | 26,48 |

### Habla conversacional casual (IndicVoices Hindi test, 450 clips, 256 hablantes)

| Modelo | WER | Script-ignored WER |
|---|---|---|
| Duolect | 19,6 | 18,7 |
| Trelis (large-v3) | 19,8 | 17,3 |
| Srota | 44,8 | 41,2 |
| DKube | 49,5 | 45,3 |
| Whisper large-v3-turbo sin ajustar | 46,9 | 40,7 |

La model card indica que Duolect y Trelis están estadísticamente empatados en WER (diferencia de 0,2; intervalo de confianza del 95% de −0,8 a 1,2), mientras que Trelis es 1,4 puntos mejor en script-ignored WER (intervalo de 0,5 a 2,4).

### HiACC (hindi-inglés con acento, 800 clips)

La model card incluye una tabla de HiACC que compara Duolect con Trelis, pero el contenido de esa tabla aparece truncado en la información proporcionada. No se dispone de los valores numéricos completos para este conjunto. La model card menciona que Duolect supera a DKube en 7 puntos de WER en HiACC.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB en float16 para los pesos; con `int8_float16` se reduce a menos de 1 GB, y con `int8` en CPU el consumo es aún menor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4090, A100 y H100. El modelo cabe holgadamente en GPU de consumo.
- CPU: funciona con `device="cpu"` y `compute_type="int8"`, adecuado para despliegues sin GPU.
- Opciones de despliegue: `faster-whisper` (recomendado, con `BatchedInferencePipeline` para audio largo), CTranslate2 directamente. La versión en formato transformers (`Hamzakhan27/duolect-hinglish-turbo`) permite su uso con la librería `transformers`.
- Latencia y throughput: la model card afirma que es 1,76 veces más rápido que Trelis (large-v3) en habla casual, pero no proporciona cifras absolutas de latencia o throughput. No se dispone de datos de rendimiento medidos en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | WER MUCS blind (1.000 clips) | WER IndicVoices casual | Licencia | Formato |
|---|---|---|---|---|---|
| Duolect | 809M | 13,85 | 19,6 | CC-BY-SA-4.0 | CTranslate2, transformers |
| Trelis/whisper-hinglish-preview | 1,55B | 14,04 | 19,8 | no disponible | transformers |
| DKube-asr-hinglish-v1-0.8B | 809M | 22,63 | 49,5 | no disponible | no disponible |
| Srota (Qwen3-ASR 0.6B Hinglish) | 0,6B | 24,91 | 44,8 | no disponible | transformers |
| Whisper large-v3-turbo sin ajustar | 809M | 31,96 | 46,9 | MIT (modelo base) | múltiples |

Duolect ofrece el mejor WER en el conjunto ciego de MUCS y empata con Trelis en habla casual, con la mitad de parámetros y siendo 1,76 veces más rápido. Frente a DKube y Srota, la ventaja es de 9 a 11 puntos de WER en MUCS y de más de 20 puntos en habla casual.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo Whisper, puede generar texto inventado en segmentos con silencio, ruido o audio ininteligible. La model card recomienda usar `condition_on_previous_text=False` y VAD para mitigarlo.
- Detección automática de idioma: la model card advierte que con detección automática las frases con mucho inglés pueden traducirse o escribirse íntegramente en alfabeto latino. Es obligatorio fijar `language="hi"`.
- Script-ignored WER: en habla casual, Trelis es 1,4 puntos mejor en script-ignored WER, lo que indica que Duolect puede elegir la escritura incorrecta con más frecuencia aunque el WER estricto sea similar.
- Sesgos: no se documentan sesgos específicos, pero el modelo está entrenado para el dominio hindi-inglés de la India y puede degradarse en otros dialectos o acentos.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y compartir derivados bajo la misma licencia (copyleft). Esto puede ser restrictivo para productos propietarios que no quieran liberar sus adaptaciones.
- Contexto de audio: la ventana nativa es de 30 segundos; para audio largo se recomienda segmentar en trozos de 15 segundos o menos con VAD.
- Repositorio con pocas descargas (59) y sin likes: el modelo es reciente y tiene poca validación comunitaria fuera de los benchmarks de la model card.
- La model card recomienda añadir 0,2 segundos de silencio inicial al audio para mejorar la transcripción.

## Enlaces

- Repositorio CTranslate2: https://huggingface.co/Hamzakhan27/duolect-hinglish-turbo-ct2
- Repositorio transformers: https://huggingface.co/Hamzakhan27/duolect-hinglish-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- MUCS 2021 (OpenSLR): https://www.openslr.org/104/
- IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- HiACC: https://zenodo.org/records/15551669
- Trelis/whisper-hinglish-preview: https://huggingface.co/Trelis/whisper-hinglish-preview
- DKube-asr-hinglish-v1-0.8B: https://huggingface.co/dkubeio/DKube-asr-hinglish-v1-0.8B
- Srota (Qwen3-ASR 0.6B Hinglish): https://huggingface.co/moorlee/qwen3-asr-0.6b-hinglish
