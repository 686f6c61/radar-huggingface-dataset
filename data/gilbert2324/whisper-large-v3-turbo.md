# gilbert2324/whisper-large-v3-turbo

## Resumen

Whisper large-v3-turbo es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado originalmente por OpenAI y redistribuido en este repositorio por el usuario gilbert2324. Se trata de una versión podada y afinada de Whisper large-v3 en la que el número de capas del decodificador se reduce de 32 a 4, lo que disminuye drásticamente el coste computacional de la generación a cambio de una degradación menor de la calidad. El repositorio contiene los pesos en formato safetensors con 808.878.080 parámetros (aproximadamente 809 millones) y un tamaño de 1,6 GB.

El modelo resuelve dos tareas principales: transcripción de audio a texto en el mismo idioma de origen y traducción de voz a texto en inglés. Su relevancia actual radica en que ofrece un equilibrio muy favorable entre latencia y precisión para despliegues en producción, con soporte para más de 90 idiomas y una licencia MIT que permite uso comercial sin restricciones adicionales. La arquitectura es un transformer encoder-decoder de tipo seq2seq con extractor de características mel y tokenizador BPE multilingüe.

Este repositorio concreto es una finetune del checkpoint oficial `openai/whisper-large-v3-turbo` sobre `openai/whisper-large-v3`, empaquetado para su uso con la librería Transformers. No incluye una model card propia más allá de la heredada del modelo original, por lo que los detalles de entrenamiento y evaluación deben consultarse en las fuentes de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (Whisper), decodificador podado a 4 capas |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento; sin límite explícito de tokens de texto (depende del audio) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (soporta fp16, fp32 y cuantizaciones estándar vía Transformers/bitsandbytes) |
| Idiomas soportados | más de 90 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con Transformers) |

## Arquitectura y entrenamiento

Whisper es un transformer encoder-decoder entrenado con supervisión débil a gran escala. El encoder procesa espectrogramas mel de 80 canales extraídos de ventanas de audio de 30 segundos, y el decoder genera tokens de texto de forma autorregresiva. En la variante large-v3-turbo, el decoder conserva solo 4 capas en lugar de las 32 del large-v3 original, mientras que el encoder mantiene su profundidad completa. Esta poda reduce el coste de decodificación de forma sustancial y es la causa directa de la mejora de velocidad.

Según la model card heredada, el modelo se entrenó sobre más de 5 millones de horas de datos etiquetados, lo que le confiere una fuerte capacidad de generalización zero-shot a dominios y datasets no vistos. El modelo base large-v3 incorpora mejoras respecto a versiones anteriores, como un mayor número de idiomas y mejor rendimiento en audio con ruido. No se especifican en la información disponible detalles sobre el dataset exacto de la finetune realizada por gilbert2324, ni sobre si se aplicaron técnicas de RLHF o DPO (Whisper es un modelo ASR, no un modelo de lenguaje conversacional, por lo que estas técnicas no aplican de forma estándar).

Entre las innovaciones técnicas destacables están el uso de decodificación con temperature fallback, condition on previous tokens, umbrales de compresión y de no-speech, y la capacidad de predecir timestamps a nivel de frase y de palabra. El modelo también predice automáticamente el idioma del audio, aunque permite forzarlo como argumento.

## Capacidades

- Transcripción automática de voz a texto en el mismo idioma del audio, con soporte para más de 90 idiomas.
- Traducción de voz a texto en inglés (task="translate") desde cualquiera de los idiomas soportados.
- Detección automática del idioma de origen, con opción de forzarlo manualmente.
- Predicción de timestamps a nivel de frase y a nivel de palabra.
- Procesamiento de audios de longitud arbitraria mediante segmentación interna en ventanas de 30 segundos.
- Procesamiento por lotes de múltiples audios en paralelo (batch_size).
- Control fino de la generación mediante parámetros como num_beams, temperature fallback, compression_ratio_threshold, logprob_threshold y no_speech_threshold.
- No soporta tool calling ni function calling (no es un modelo de lenguaje conversacional).
- No soporta razonamiento multi-step ni modo thinking.
- No soporta visión ni audio más allá de la transcripción/traducción de voz.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo puede procesar audios de duración arbitraria segmentándolos internamente y devolver timestamps por frase, lo que facilita la generación de actas y la búsqueda dentro del texto transcrito.
- Subtitulado automático de vídeo: gracias a la predicción de timestamps a nivel de palabra y de frase, se pueden generar ficheros de subtítulos sincronizados para plataformas de contenido, con la ventaja de la licencia MIT para uso comercial.
- Atención al cliente basada en voz: integrado en un pipeline de ASR previo a un LLM, permite transcribir llamadas en más de 90 idiomas y alimentar sistemas de análisis de sentimiento o resumen automático.
- Traducción de contenido audiovisual: la tarea de traducción a inglés permite generar subtítulos en inglés a partir de audio en cualquier idioma soportado, útil para distribución internacional de pódcasts o cursos.
- Documentación clínica y legal: transcripción de dictados y grabaciones con timestamps para auditoría, aprovechando la velocidad del decoder podado para procesar grandes volúmenes en lotes.
- Indexación y búsqueda de archivos de audio: transcripción masiva de archivos históricos para hacerlos searchables, con un coste computacional bajo gracias a los ~809 M de parámetros y la reducción de capas del decoder.
- Asistentes de voz en dispositivos: al caber en GPUs de consumo y ser eficiente en inferencia, puede desplegarse en entornos con recursos limitados para transcripción en tiempo real o cuasi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card heredada no incluye tablas de WER (word error rate) ni comparativas numéricas con otros modelos; solo menciona cualitativamente que la poda del decoder supone una "degradación menor de la calidad" a cambio de una mayor velocidad. Para datos cuantitativos debe consultarse la discusión en GitHub enlazada en la model card y el paper original de Whisper.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,6-2 GB de pesos más overhead de activaciones y caché; en fp32, en torno a 3,2-4 GB. Con cuantización de 8 bits o 4 bits puede reducirse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16. Funciona bien en NVIDIA T4, RTX 3060, RTX 4060, RTX 4090, A100 y H100; en estas últimas el throughput por lote es muy alto.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (RTX 3060 en adelante) e incluso en algunas integradas con suficiente memoria compartida, aunque con mayor latencia.
- Opciones de despliegue: Transformers (pipeline de automatic-speech-recognition), vLLM no aplica de forma estándar para ASR seq2seq, llama.cpp no soporta Whisper de forma nativa, Ollama no lo soporta, TGI no está orientado a ASR. Alternativas específicas: faster-whisper (CTranslate2), whisper.cpp, WhisperX y el pipeline de Transformers con Accelerate.
- Latencia y throughput estimados: no disponibles de forma numérica en la información proporcionada; la reducción del decoder de 32 a 4 capas implica una mejora significativa frente a large-v3, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo (este repo) | ~809 M | 30 s por segmento | >90 | MIT | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s por segmento | >90 | MIT | Hugging Face |
| openai/whisper-large-v2 | ~1.550 M | 30 s por segmento | ~99 | MIT | Hugging Face |
| openai/whisper-medium | ~769 M | 30 s por segmento | ~99 | MIT | Hugging Face |

La comparación con whisper-medium es la más directa por tamaño de parámetros, aunque large-v3-turbo incorpora las mejoras de la familia v3 (mayor cobertura idiomática y mejor robustez). Frente a large-v3, turbo sacrifica algo de calidad a cambio de una decodificación mucho más rápida. No se dispone de datos de benchmarks en la información proporcionada para cuantificar estas diferencias.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo ASR, puede generar texto plausible que no corresponde al audio, especialmente en segmentos con silencio, ruido o música. Los umbrales no_speech_threshold y logprob_threshold ayudan a mitigarlo.
- Sesgos conocidos: el modelo puede tener peor rendimiento en variedades dialectales, acentos no representados en el entrenamiento y audio con ruido de fondo intenso.
- Limitaciones de idioma: aunque soporta más de 90 idiomas, el rendimiento es desigual; los idiomas con menos datos de entrenamiento presentan mayores tasas de error. La traducción solo se realiza hacia inglés.
- Limitaciones de contexto: la ventana de audio es de 30 segundos por segmento; audios más largos requieren segmentación, lo que puede introducir errores en las fronteras.
- Restricciones de licencia: la licencia MIT permite uso comercial sin restricciones adicionales, pero el repositorio es una redistribución de terceros; conviene verificar la procedencia de los pesos y la model card original de OpenAI.
- Caveats para producción: este repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no es un canal oficial; para producción se recomienda usar el checkpoint oficial `openai/whisper-large-v3-turbo`. No se especifican los datos de la finetune realizada por el autor, lo que añade incertidumbre sobre posibles desviaciones respecto al modelo base.
- El repositorio no incluye una model card propia con detalles de evaluación, por lo que no hay garantías documentadas sobre el rendimiento de esta finetune concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gilbert2324/whisper-large-v3-turbo
- Modelo base oficial: https://huggingface.co/openai/whisper-large-v3
- Modelo oficial turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper: https://huggingface.co/papers/2212.04356
- Discusión sobre large-v3-turbo en GitHub: https://github.com/openai/whisper/discussions/2363
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
