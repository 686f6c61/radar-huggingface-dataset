# debdut/cohere-transcribe-2.0-nano-gguf-mixed_4_8_tight

## Resumen

`debdut/cohere-transcribe-2.0-nano-gguf-mixed_4_8_tight` es una conversión al formato GGUF del modelo de reconocimiento automático de voz (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario debdut. El modelo original pertenece a la familia de modelos de transcripción de Cohere Labs y su arquitectura interna se identifica en el GGUF como `cohere_v2`. El artefacto está pensado para su uso con el runtime `transcribe.cpp` (basado en GGML), lo que permite ejecutar transcripción de audio en local sin depender de frameworks de deep learning pesados.

El modelo cuenta con 442.533.392 parámetros en sus pesos completos según los metadatos del Hub, y la conversión GGUF ocupa 311,6 MB en disco (repo de 0,3 GB). Soporta 14 idiomas más detección automática de idioma, e incorpora el frontend de extracción de características (log-mel de 128 bins a 16 kHz) y el tokenizador BPE de 16.384 tokens dentro del propio fichero GGUF, lo que simplifica el despliegue.

Su relevancia radica en que permite ejecutar un modelo ASR multilingüe de ~443 M de parámetros en hardware modesto mediante cuantización mixta (Q4_K, Q8_0 y F32), con control de modo de transcripción (verbatim, clean, con o sin puntuación) a través de tokens especiales. No obstante, la información pública disponible es muy limitada: no hay licencia declarada, ni pipeline, ni datos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (según metadatos GGUF); transformer ASR (detalles internos no disponibles) |
| Parametros totales | 442.533.392 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla de F32 (499 tensores), Q8_0 (179 tensores) y Q4_K (156 tensores); esquema `mixed_4_8_tight` |
| Idiomas soportados | 14 + auto: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (más `unklang` para detección automática) |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `cohere-transcribe-2.0-nano-mixed_4_8_tight.gguf`, 311,6 MB) |

## Arquitectura y entrenamiento

La arquitectura declarada en el GGUF es `cohere_v2`, correspondiente a un modelo de transcripción de audio de Cohere Labs. El fichero contiene 834 tensores distribuidos en tres tipos de precisión: 499 en F32, 179 en Q8_0 y 156 en Q4_K, lo que indica una cuantización mixta selectiva (`mixed_4_8_tight`) en la que determinadas capas se mantienen en alta precisión y otras se comprimen a 4 u 8 bits. El modelo integra un frontend de características log-mel de 128 bins a 16 kHz (`n_fft=512`, ventana de 400 muestras, hop de 160, preénfasis de 0,97) y un tokenizador BPE de 16.384 tokens con tokens especiales de control: `verbatim`, `clean`, `pnc` (puntuación y mayúsculas) y `unklang` (detección automática de idioma).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de las inherentes al modelo original de Cohere Labs, cuyos detalles no están incluidos en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token especial `unklang`.
- Control del estilo de transcripción mediante tokens especiales: modo literal (`verbatim`), modo limpio (`clean`) y modo con puntuación y mayúsculas (`pnc`).
- Extracción de características de audio integrada en el propio fichero GGUF (log-mel de 128 bins a 16 kHz), sin necesidad de preprocesado externo.
- Tokenizador BPE de 16.384 tokens embebido en el GGUF.
- Ejecución local mediante runtime `transcribe.cpp` / GGML.
- No se documentan capacidades de tool calling, agentes, visión, razonamiento multi-paso ni generación de texto general; el modelo es específicamente de transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo puede procesar audio en 14 idiomas con detección automática de idioma (`unklang`), lo que resulta adecuado para entornos donde no se puede enviar audio a servicios en la nube por requisitos de privacidad.
- Subtitulado de vídeo multilingüe: usando el modo `pnc` se obtienen transcripciones con puntuación y mayúsculas, útiles para generar subtítulos en pipelines de postproducción.
- Generación de actas y notas de voz: el modo `clean` elimina muletillas y disfluencias, produciendo texto más legible para resúmenes posteriores.
- Análisis forense o transcripción literal: el modo `verbatim` conserva exactamente lo dicho, relevante en contextos legales o de verificación donde la fidelidad literal es crítica.
- Integración en aplicaciones de escritorio o móviles con `transcribe.cpp`: al pesar 311,6 MB y usar cuantización mixta, el modelo puede embeberse en aplicaciones locales sin GPU dedicada.
- Procesado por lotes de archivos de audio en servidores modestos: el tamaño reducido del GGUF permite transcodificar grandes volúmenes de audio con requisitos de memoria bajos.
- Asistentes de voz y dictado por voz: la latencia potencialmente baja de un modelo de 443 M de parámetros cuantizado lo hace apto para dictado en tiempo casi real, aunque no se han publicado mediciones de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 311,6 MB; con overhead de runtime y buffers de audio, se estima un consumo de memoria en torno a 0,5-1 GB, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: previsiblemente sí (tarjetas con 2 GB o más de VRAM), aunque no está verificado en la documentación.
- Opciones de despliegue: runtime `transcribe.cpp` (GGML) compatible con la arquitectura `cohere_v2`; también es posible inspeccionar los tensores con la librería Python `gguf`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa: no hay benchmarks publicados ni especificaciones detalladas del modelo original más allá del número de parámetros y los idiomas. Como referencia estructural, se puede comparar con otros modelos ASR de tamaño similar:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (GGUF, este) | 442,5 M | no disponible | 14 + auto | no disponible | GGUF |
| Whisper small (OpenAI) | ~244 M | 30 s de audio | ~99 | MIT | safetensors, GGUF |
| Whisper medium (OpenAI) | ~769 M | 30 s de audio | ~99 | MIT | safetensors, GGUF |

La comparativa con Whisper es meramente orientativa por tamaño y categoría (ASR); no se dispone de datos de rendimiento del modelo de Cohere que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo ni de la conversión GGUF, lo que impide confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo original `CohereLabs/cohere-transcribe-2.0-nano` antes de usarlo en producción.
- Sin benchmarks publicados: no hay datos de WER (word error rate) ni comparativas que permitan evaluar su calidad frente a alternativas.
- Información de entrenamiento ausente: se desconocen los datos de entrenamiento, posibles sesgos y el rendimiento por idioma.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto plausible en segmentos de silencio o ruido; no se documentan mecanismos de mitigación.
- Cobertura limitada de idiomas: 14 idiomas frente a los ~99 de Whisper; no cubre, por ejemplo, catalán, gallego, euskera ni la mayoría de lenguas europeas regionales.
- Longitud de contexto no documentada: se desconoce la duración máxima de audio procesable por ventana.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación independiente de la conversión.
- Dependencia de un runtime específico: requiere `transcribe.cpp` o un runtime GGML compatible con la arquitectura `cohere_v2`, lo que limita las opciones de despliegue frente a formatos más extendidos.

## Enlaces

- Hugging Face (conversión GGUF): https://huggingface.co/debdut/cohere-transcribe-2.0-nano-gguf-mixed_4_8_tight
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Librería Python `gguf`: no se proporciona enlace en la información disponible
- Runtime `transcribe.cpp`: no se proporciona enlace en la información disponible
