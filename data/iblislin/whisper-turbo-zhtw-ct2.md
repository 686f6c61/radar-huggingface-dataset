# iblislin/whisper-turbo-zhtw-ct2

## Resumen

whisper-turbo-zhtw es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán (zh-TW) para dictado, desarrollado por el usuario iblislin. Se construye a partir de `openai/whisper-large-v3-turbo` mediante ajuste fino con LoRA (rango 32, alpha 64), fusionando después los adaptadores en el modelo base y convirtiendo el resultado a CTranslate2 en precisión float16. La revisión actual es r6, y cada ronda se entrena desde el modelo base, no de forma incremental.

El modelo está diseñado para herramientas de dictado por voz como WhisperNib (aplicación de entrada de voz sin conexión para Windows y Linux): pulsar un atajo, hablar y pegar el texto en la ventana activa. Su rasgo diferencial es el soporte de code-switching entre mandarín de Taiwán e inglés, incluyendo vocabulario técnico, y la compatibilidad con listas de palabras clave (hotwords) que mejoran la precisión en dominios específicos.

Con 4 capas de decodificador (herencia de la arquitectura turbo de Whisper) y un repositorio de 4,9 GB en formato CTranslate2, el modelo reporta un CER del 5,08 % en Common Voice 17.0 zh-TW (muestra de 300 clips con hotwords activados), frente al 9,87 % del large-v3-turbo original en la misma prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer, 4 capas de decoder) con LoRA fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | float16 (CTranslate2); existe variante GGML en otro repositorio |
| Idiomas soportados | zh (mandarín de Taiwán), en (code-switching) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (float16); variante GGML disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 4 capas de decodificador. Sobre él se aplicó un ajuste fino con LoRA de rango 32 y alpha 64, cuyos adaptadores se fusionaron en los pesos base antes de la conversión a CTranslate2 float16. No se trata de una arquitectura nueva, sino de una especialización del modelo turbo de OpenAI.

La ronda r6 se entrenó exclusivamente con voz humana real: Common Voice zh-TW, NTUML2021 y 846 grabaciones del mantenedor, sumando 76.065 filas (69,9 horas de audio único). Se añadieron 28.601 segmentos de Common Voice 25 cuyas etiquetas son el texto coincidente de dos modelos. La receta incluyó pérdida auxiliar CTC, SpecAugment, dropout 0,1, weight decay 0,05, tasa de aprendizaje coseno y selección del mejor checkpoint por conjunto de desarrollo, durante 3.566 pasos. Se verificó que no hubiera solapamiento entre evaluación y entrenamiento (audio, frases y hablantes). La ronda r4 usaba 17.179 filas e incluía voz sintética de BreezyVoice; r6 elimina la voz sintética.

## Capacidades

- Reconocimiento automático del habla en mandarín de Taiwán (zh-TW) orientado a dictado.
- Code-switching zh-en: reconoce palabras y términos técnicos en inglés dentro de frases en mandarín.
- Soporte de hotwords (listas de vocabulario personalizado) para mejorar la precisión en términos de dominio.
- Decodificación con marcas de tiempo mediante faster-whisper.
- Segmentación de audio de hasta 30 s por ventana (comportamiento estándar de Whisper); para grabaciones largas, la model card recomienda el flujo con hotwords y contexto previo limitado a 223 tokens.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio más allá del ASR.

## Casos de uso

- Dictado de escritorio sin conexión: integración en aplicaciones como WhisperNib para pulsar un atajo, dictar y pegar texto en la ventana activa; el modelo está entrenado específicamente para este flujo y soporta hotwords para nombres propios y jerga.
- Transcripción de reuniones y notas de voz en mandarín de Taiwán: con marcas de tiempo y buen rendimiento en Common Voice zh-TW (CER 5,08 % con hotwords), adecuado para actas y resúmenes posteriores.
- Subtitulado de contenido audiovisual taiwanés con términos técnicos en inglés: el code-switching permite transcribir charlas de ingeniería o producto sin perder préstamos lingüísticos.
- Atención al cliente en centros de contacto de Taiwán: transcripción de llamadas grabadas para análisis de calidad y búsqueda, con listas de hotwords para nombres de producto.
- Documentación clínica o legal dictada: el CER del 3,34 % en el conjunto de dictado del mantenedor (50 clips, con hotwords) lo hace viable para borradores que luego revisa un profesional.
- Pipeline de accesibilidad: generación de subtítulos en tiempo real para vídeos y streaming en mandarín de Taiwán, con despliegue en CTranslate2 o whisper.cpp según el entorno.
- Procesamiento por lotes de archivos de audio largos: la variante GGML y CTranslate2 permiten ejecución en CPU o GPU; para clips de más de 30 s conviene aplicar la estrategia de hotwords y contexto acotado documentada por el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER %, intervalo de confianza del 95 %; decodificación con faster-whisper, beam 5, idioma zh, sin VAD, GPU Tesla V100):

| Evaluacion | r6 | large-v3-turbo original | Breeze-ASR-25 |
|---|---|---|---|
| Common Voice 17.0 zh-TW test (300 clips, hotwords on) | 5,08 [3,88–6,33] | 9,87 [7,90–11,93] (sin hotwords) | 7,75 [5,81–9,85] (sin hotwords) |
| formosaspeech, clips <= 30 s (99, hotwords on) | 12,28 [10,37–14,31] | 9,47 [7,78–11,35] (sin hotwords) | 8,73 [7,14–10,43] (sin hotwords) |
| Dictado del mantenedor (50 clips, privado, hotwords on) | 3,34 [2,28–4,74] | 4,90 [3,62–6,48] (sin hotwords) | 3,82 [2,38–5,56] (sin hotwords) |

Comparación r6 frente a r4 (mismo autor, ronda anterior):

| Evaluacion | r4 | r6 | Diferencia (IC emparejado) |
|---|---|---|---|
| Dictado del mantenedor, hotwords on | 4,48 | 3,34 | −1,15 [−1,98; −0,36] |
| Common Voice zh-TW test, hotwords on | 6,91 | 5,08 | −1,83 [−2,78; −0,95] |
| Common Voice zh-TW test, 183 clips sin solapamiento, hotwords on | 6,20 | 5,00 | −1,20 [−2,22; −0,20] |
| formosaspeech <= 30 s, hotwords on | 11,69 | 12,28 | +0,58 [−0,59; +1,86] (sin diferencia significativa) |
| formosaspeech completo (300), sin hotwords | 27,91 | 25,00 | −2,91 [−4,26; −1,67] |

Notas del autor: en formosaspeech <= 30 s, r6 es peor que el large-v3-turbo original (diferencia emparejada +2,79 [1,61; 4,02] sin hotwords), y ya ocurría en r4; en el dictado del mantenedor sin hotwords, la mejora frente a r4 no es significativa (−0,45 [−1,38; +0,66]). Los resultados son de una sola semilla y no se midió la variabilidad entre semillas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,9 GB en float16; la inferencia en CTranslate2 float16 requiere aproximadamente 5–6 GB de VRAM, según el tamaño de lote y la longitud del audio.
- GPU recomendadas: Tesla V100 (medida por el autor), A100, H100, RTX 3090/4090 para despliegue de baja latencia.
- GPU de consumo: cabe en GPUs con 8 GB o más de VRAM (RTX 3060 Ti, 3070, 4060 Ti, 4070 y superiores).
- Despliegue: faster-whisper (CTranslate2), whisper.cpp con la variante GGML, y servidores compatibles con CTranslate2; el autor no documenta integración con vLLM ni TGI (no aplican a ASR).
- Latencia y throughput: RTF de 0,0171 en el conjunto de dictado del mantenedor (V100, batch 1, una muestra cada vez), prácticamente idéntico a r4. No se publican cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER Common Voice zh-TW | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-turbo-zhtw r6 | no disponible (base turbo, 4 capas decoder) | 30 s por ventana | 5,08 % (hotwords on) / 5,12 % (sin) | Apache 2.0 | Hugging Face (CTranslate2 y GGML) |
| openai/whisper-large-v3-turbo | no disponible | 30 s por ventana | 9,87 % (sin hotwords) | MIT (modelo base) | Hugging Face |
| Breeze-ASR-25 (MediaTek) | no disponible | 30 s por ventana | 7,75 % (sin hotwords) | no disponible en la información | Hugging Face |

En formosaspeech <= 30 s, r6 queda por detrás del large-v3-turbo original (12,28 frente a 9,47) y de Breeze-ASR-25 (8,73), aunque la comparación con este último no se hizo con prueba emparejada. En Common Voice zh-TW, r6 supera a ambos.

## Limitaciones y advertencias

- El modelo está especializado en mandarín de Taiwán; no se han evaluado otros dialectos del chino ni otros idiomas distintos de zh y en.
- En formosaspeech (clips <= 30 s) rinde peor que el large-v3-turbo original; no es adecuado si el dominio principal es ese corpus.
- La mejora del dictado frente a r4 solo se ha medido con hotwords activados; sin hotwords no hay diferencia significativa.
- Los resultados provienen de una única semilla de entrenamiento; no se ha cuantificado la varianza entre semillas.
- En grabaciones largas (> 30 s), el uso directo de faster-whisper sin la estrategia de hotwords y contexto acotado produjo texto corrupto en 26 de 80 clips según el autor.
- Riesgo de alucinación típico de Whisper en segmentos de silencio o audio ruidoso; no se documentan mitigaciones específicas.
- El conjunto de dictado del mantenedor es privado y no reproducible; sus cifras no son verificables de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de OpenAI.

## Enlaces

- Hugging Face (CTranslate2): https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2
- Hugging Face (GGML): https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml
- Repositorio WhisperNib: https://github.com/iblislin/whisper-nib
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset formosaspeech: https://huggingface.co/datasets/MediaTek-Research/formosaspeech
