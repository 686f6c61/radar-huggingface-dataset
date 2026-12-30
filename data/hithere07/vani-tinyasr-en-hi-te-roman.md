# Hithere07/vani-tinyasr-en-hi-te-roman

## Resumen

Vani TinyASR `en-hi-te-roman` es un modelo de reconocimiento automático del habla (ASR) en streaming, desarrollado por el usuario de Hugging Face Hithere07, que parte del checkpoint `en-es-it-pt` de `TelegramMessenger/TinyASR`. Su objetivo es transcribir de forma unificada inglés, hinglish (hindi romanizado) y tenglish (telugu romanizado), incluyendo cambios de idioma a mitad de frase, siempre en alfabeto latino, sin necesidad de cambiar de modelo ni de realizar detección de idioma.

La arquitectura es `zipformer_v9a` con decodificación TDT (Transducer TDT) y 68.295.420 parámetros totales. El artefacto publicado ocupa aproximadamente 33 MB en formato `TZF3` comprimido con gzip y cuantización INT4 (pesos en grupos de 64, con joiner, decoder y embeddings en INT8), lo que permite inferencia local y offline en CPU ARM64 de dispositivos Android.

El modelo está pensado para Vani, una aplicación Android de dictado local. Su relevancia actual radica en que resuelve el cambio de código (code-switching) entre inglés, hindi y telugu con un único archivo pequeño, con fragmentos de streaming de 320 ms y una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer v9a + TDT (transducer), `num_encoder_layers=2,2,3,3,3,2`, `context_size=2`, `lstm_hidden=512`, `tdt_durations=0,1,2,3,4` |
| Parametros totales | 68.295.420 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como ventana de texto; streaming con fragmentos de 16 tramas (320 ms a 50 Hz) |
| Tipos de cuantizacion | INT4 en grupos de 64 (`all=4g64`) mas INT8 en joiner, decoder y embeddings (`join=8,dec=8,embed=8`) |
| Idiomas soportados | Inglés, hindi (romanizado o hinglish) y telugu (romanizado o tenglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | `TZF3` (TinyASR v3) comprimido con gzip; el archivo publicado se llama `vani-en-hi-te-roman.tzf.gz` |

Datos adicionales del artefacto: tamaño comprimido de 34.493.989 bytes (unos 33 MB); 805 tensores (`f32`: 0,7 MiB, `codes`: 34,9 MiB, `scales`: 1,8 MiB sin comprimir); tokenizador BPE en alfabeto latino con `vocab_size=4128`, `lang_size=1024`, `shared=32` y `n_langs=4` (`en,es,it,pt`); cabeza EOU convertida desde `en-es-it-pt/eou_head.dequantized.safetensors` (11 tensores); SHA-256 `4e1426d42349c026c77f07845575eb2d2e801f1d6735bdfccb69ed923e5c0ab6`.

## Arquitectura y entrenamiento

El modelo es un ASR en streaming basado en Zipformer v9a con decodificación TDT, con 68,29 millones de parámetros. Se parte del checkpoint `checkpoints/float32/en-es-it-pt/` de `TelegramMessenger/TinyASR` con los pesos originales en float32 (no dequantizados). El tokenizador contiene únicamente subpalabras en alfabeto latino, lo que impide generar texto en devanagari o telugu y garantiza salida romanizada. Los cuatro slots de idioma del checkpoint base (`en,es,it,pt`) se conservan por compatibilidad con el formato `TZF3`, pero todas las muestras se etiquetan con `--lang en` para la inferencia.

Los datos de entrenamiento suman 70.901 clips y 138,63 horas de audio a 16 kHz mono PCM16 WAV, filtrados a duraciones de entre 0,7 y 22,0 segundos. Las fuentes son `dianavdavidson/MUCS-Hinglish` (35.000 clips, 62,84 h, peso 0,36), `google/fleurs hi_in` (2.075 clips, 6,33 h, peso 0,07), `parambharat/telugu_asr_corpus` (22.000 clips, 40,52 h, peso 0,21), `eswardivi/Telugu_ASR_corpus` (7.004 clips, 14,12 h, peso 0,15), `google/fleurs te_in` (2.247 clips, 7,53 h, peso 0,07) y `google/fleurs en_us` (2.575 clips, 7,29 h, peso 0,14). La distribución por grupos queda en un 43 % de hinglish/hindi, un 43 % de tenglish/telugu y un 14 % de inglés. Las palabras inglesas existentes se mantienen literalmente y los textos en devanagari y telugu se convierten a romanización de estilo chat mediante un romanizador con diccionario de préstamos, heurísticas de eliminación de schwa en hindi y fonética del telugu. Se excluyó `ai4bharat/IndicCMix` porque su audio es TTS en inglés en lugar de habla real en hindi o telugu. La validación consta de 800 clips (1,95 h) disjuntos de las seis fuentes.

El ajuste fino se realizó en una NVIDIA A100-SXM4-40GB (Verda Cloud, coste aproximado de 4,52 USD) con una prueba piloto sobre 3,96 h (pérdida de 0,356 a 0,143 en `checkpoint-1500.pt`) seguida de un entrenamiento completo en float32 de 1.000 a 8.000 pasos (7.000 lotes), con cooldown de 2.000 pasos entre 6.000 y 8.000, `lr_scale=0.30`, `max_duration=700`, `bfloat16`, `save_every=500`, `use_transducer=1` y `tdt_sigma` (el valor de este último no aparece en la información disponible). La receta incluye QAT y exportación.

## Capacidades

- Reconocimiento automático del habla en streaming con fragmentos de 320 ms (`chunk=16` a 50 Hz).
- Transcripción unificada de inglés, hinglish y tenglish en un único modelo, sin cambio de modelo ni detección de idioma previa.
- Manejo de cambios de idioma a mitad de frase (code-switching), con ejemplos como "Bhai kal meeting 5 PM confirm kar dena" o "Nenu office ki veltunna, 10 mins lo call chesta".
- Salida garantizada en alfabeto latino: el tokenizador no puede emitir devanagari ni telugu.
- Conservación literal de palabras inglesas dentro de habla mixta.
- Ejecución completamente offline y local, orientada a dispositivos móviles con CPU ARM64.
- Cabeza EOU (detección de fin de enunciado) incluida en el artefacto.
- Sin soporte de tool calling, agentes, visión ni audio más allá de la transcripción ASR; no disponible su indicación como capacidad en la model card.

## Casos de uso

- Dictado en Android: la aplicación Vani puede transcribir notas de voz y mensajes en tiempo real con un archivo de 33 MB, sin conexión y sin enviar audio a la nube, gracias al formato INT4 y a la ejecución en CPU ARM64.
- Transcripción de reuniones bilingües en India: un modelo único captura intervenciones que alternan inglés, hindi romanizado y telugu romanizado, como "kal meeting 5 PM confirm kar dena", sin segmentar por idioma ni perder palabras en el cambio.
- Subtitulado o actas de soporte técnico: el modelo permite generar texto directamente en alfabeto latino, listo para pegar en sistemas de tickets o correos, sin postprocesado de transliteración.
- Aplicaciones de accesibilidad: reconocimiento de voz para personas con limitaciones motoras o de escritura que hablan en un registro mixto hindi-inglés o telugu-inglés.
- Búsqueda por voz en aplicaciones locales: transcripción de consultas habladas en modo offline para aplicaciones de catálogo o navegación sin conectividad.
- Pipelines de análisis de llamadas: transcripción de grabaciones breve (hasta 22 s por clip) con cambios de idioma, orientada a clasificación o resumen posterior en backend.
- Prototipado de sistemas de voz para mercados indios: el tamaño reducido y la licencia Apache-2.0 permiten evaluar y desplegar en entornos con recursos limitados sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos de transcripciones de referencia por fuente, pero no métricas como WER, MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM o memoria para inferencia: el artefacto ocupa unos 33 MB comprimidos; los tensores ocupan aproximadamente 37,4 MiB sin comprimir (34,9 MiB de códigos, 1,8 MiB de escalas y 0,7 MiB en float32). La ejecución en CPU puede requerir algo más de memoria de trabajo, pero no hay cifras de VRAM publicadas.
- GPU recomendadas: no hay recomendaciones específicas publicadas; el entrenamiento se hizo en 1× NVIDIA A100-SXM4-40GB. Para inferencia, el tamaño permite GPUs de consumo ampliamente, aunque la model card no da modelos concretos.
- GPU de consumo: no disponible como dato explícito; por el tamaño de 33 MB es previsible que quepa en cualquier GPU de consumo, pero no se confirma en la información disponible.
- Opciones de despliegue: librería `tinyasr` (formato `TZF3`), con ejecución offline en Android y CPU ARM64. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; se menciona streaming con fragmentos de 320 ms y "fast on-device INT4 inference on mobile ARM64 CPUs", sin valores medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto o streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hithere07/vani-tinyasr-en-hi-te-roman | 68.295.420 | Ventana no aplicable; fragmentos de 320 ms | Inglés, hinglish, tenglish en alfabeto latino | Apache-2.0 | Hugging Face, 0 descargas y 1 like en la información disponible |
| TelegramMessenger/TinyASR (`en-es-it-pt`) | No disponible en la información proporcionada | No disponible | Inglés, español, italiano y portugués (checkpoint base) | No disponible en la información proporcionada | Hugging Face |
| Alternativas de ASR multilingüe (Whisper, MMS, IndicWhisper) | No disponible en la información proporcionada | No disponible | No disponible para comparación directa | No disponible en la información proporcionada | No aplica para esta ficha |

La comparativa se limita al modelo base declarado; no se dispone de datos verificados de rendimiento ni de parámetros de otros modelos de la misma categoría en el material proporcionado.

## Limitaciones y advertencias

- No puede generar texto en devanagari ni en telugu: el tokenizador solo contiene subpalabras en alfabeto latino, lo que puede ser una limitación si se requiere salida en escritura nativa.
- El modelo tiene una única intensidad de cuantización publicada (INT4 en pesos y INT8 en joiner, decoder y embeddings); el modelo base es float32 y el artefacto publicado es cuantizado, por lo que la calidad se ve afectada por la cuantización.
- El audio de entrenamiento tiene una longitud entre 0,7 y 22,0 s por clip; los audios muy cortos o muy largos quedan fuera del rango observado.
- El ajuste fino fue corto (7.000 lotes, 138,63 h de datos) y el coste total de entrenamiento fue de aproximadamente 4,52 USD; la cubierta de dominios (solo seis fuentes) puede ser limitada para habla con acento, ruido o terminología no representada.
- La romanización se basa en heurísticas (eliminación de schwa, diccionario de préstamos y fonética del telugu); la ortografía romanizada puede variar respecto a convenciones personales y es un posible origen de errores.
- Los cuatro slots de idioma (`en,es,it,pt`) se conservan por compatibilidad; usar un slot distinto de `en` no está validado.
- No hay métricas WER publicadas en la información disponible, por lo que no se puede validar la calidad objetiva en producción.
- La licencia Apache-2.0 permite uso comercial, pero las fuentes incluyen `google/fleurs` y corpus con condiciones propias (algunos CC-BY-4.0); conviene revisar la licencia de cada fuente antes de redistribuir derivados.
- Riesgo de alucinación y sesgos no cuantificados en la información disponible; la model card no incluye evaluaciones de sesgo ni de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hithere07/vani-tinyasr-en-hi-te-roman
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio TinyASR: https://github.com/dkaraush/tinyasr
- Script de romanización citado en la model card: `./scripts/romanizer.py` (relativo al repositorio del modelo)
- Datasets citados: `dianavdavidson/MUCS-Hinglish`, `parambharat/telugu_asr_corpus`, `eswardivi/Telugu_ASR_corpus`, `google/fleurs` (en Hugging Face; no se han incluido URLs directas en la información proporcionada)
