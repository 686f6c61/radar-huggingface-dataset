# folabs/Qwen3-TTS-12Hz-1.7B-Base-Odia

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-Odia es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario folabs como fine-tuning del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base. Su objetivo es añadir el idioma odia (oriya) al conjunto de lenguas soportadas por el modelo original, que ya cubría diez idiomas. El modelo incorpora una nueva entrada en el mapa de idiomas denominada `odia`, asociada a la fila 2158 de control del codec, y cuenta con 1.928.677.440 parámetros en pesos safetensors.

La relevancia de este modelo radica en que el odia es una lengua con escasos recursos en el ecosistema de TTS open source, y esta adaptación demuestra que es posible extender un modelo multilingüe existente mediante fine-tuning con datos de un corpus específico (IndicVoices-R Odia). El modelo se distribuye bajo licencia Apache 2.0 y está pensado para ser usado con la librería `qwen-tts` (versión 0.1.1 probada), con soporte de clonación de voz mediante audio de referencia.

Según la model card, el modelo está en estado de primera versión: mejora sustancialmente la inteligibilidad del odia respecto al modelo base (98,7% de clips reconocidos como odia frente al 2,0% del base), pero degrada el rendimiento en hindi e inglés, por lo que se recomienda seguir usando el modelo base para esos idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS basado en codec de 12 Hz, arquitectura interna del modelo base Qwen3-TTS) |
| Parámetros totales | 1.928.677.440 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; se usa dtype bfloat16 en el ejemplo de la model card) |
| Idiomas soportados | Odia (or), hindi (hi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint Qwen/Qwen3-TTS-12Hz-1.7B-Base, un modelo de text-to-speech que opera con un codec de 12 Hz. La arquitectura interna concreta (transformer, componentes de talker, predictor de codec, etc.) no se detalla en la información disponible, aunque la model card menciona componentes específicos entrenados: el talker, la proyección de texto, la cabeza del codec y el predictor de codec se entrenaron en su totalidad, mientras que la tabla de embeddings de texto y el encoder de hablante permanecieron congelados. La fila `odia` del mapa de idiomas se inicializó como la media de las filas de idiomas liberadas, escalada a su norma media.

El entrenamiento utilizó IndicVoices-R Odia (48,1 horas de 399 hablantes, procedentes de siete distritos: Khordha, Nayagarh, Kandhamal, Dhenkanal, Jajpur, Boudh y Bhadrak) tras un filtrado de transcripciones mediante reconocimiento automático de voz. Un 15% de los ejemplos fueron repeticiones de idiomas anteriores (mitad IndicVoices-R Hindi, mitad LibriTTS-R inglés). Se usó AdamW (betas 0,9 y 0,98, weight decay 0,01), learning rate pico de 1e-5 tras 200 pasos de warm-up, decaimiento coseno hasta el 10% y clipping de gradientes en 1,0. La función de pérdida combinó la entropía cruzada del talker sobre el codebook 0 y la fila de parada, más 0,3 veces la entropía cruzada del predictor de codec sobre los codebooks 1 a 15. Se realizaron 2.200 pasos (unas seis pasadas sobre los datos), seleccionándose el checkpoint del paso 500 por mejor error de carácter (26,9% frente al 31,1% de las grabaciones originales de los mismos hablantes).

## Capacidades

- Generación de voz (text-to-speech) en odia, hindi e inglés.
- Clonación de voz mediante audio de referencia y su transcripción (método `generate_voice_clone`).
- Control de idioma explícito mediante el parámetro `language="odia"`.
- Soporte de múltiples voces: speaker embedding, clonación desde clip de referencia, o sin voz de referencia.
- Conversión de texto odia en escritura odia a devanagari mediante el script `odia_text.py` incluido en el repositorio (biblioteca estándar únicamente).
- Modo no streaming obligatorio para odia (`non_streaming_mode=True`).
- No soporta streaming de texto de entrada en odia.
- No se mencionan capacidades de tool calling, agentes ni razonamiento multi-paso (es un modelo TTS).

## Casos de uso

- Síntesis de voz en odia para aplicaciones de accesibilidad: el modelo permite generar audiolibros, lecturas de noticias o contenido educativo en odia con voces naturales, algo poco cubierto por los TTS comerciales y open source actuales.
- Atención al cliente en odia: integración en sistemas de respuesta de voz interactiva (IVR) para servicios públicos o bancarios dirigidos a hablantes de odia, usando clonación de voz para mantener una identidad de marca consistente.
- Generación de contenido multimedia multilingüe: producción de doblaje o locuciones en odia a partir de guiones de texto, convirtiendo previamente el texto odia a devanagari con `odia_text.py`.
- Investigación en lingüística computacional: evaluación de modelos TTS en lenguas de bajos recursos, comparando el rendimiento del modelo base frente al fine-tuned con métricas como el error de carácter y el reconocimiento de idioma.
- Educación y aprendizaje de idiomas: generación de material auditivo en odia para cursos de lengua, con control de la voz mediante speaker embeddings.
- Prototipado de asistentes de voz locales: despliegue en entornos con GPU consumer (el modelo de 1,7B parámetros en bfloat16 ocupa aproximadamente 4 GB de VRAM) para asistentes de voz en odia sin depender de APIs en la nube.
- Evaluación de pipelines de TTS: uso como referencia para medir el impacto de fine-tunings en lenguas adicionales sobre el rendimiento en los idiomas originales del modelo base.

## Benchmarks y rendimiento

La model card incluye resultados de evaluación sobre 100 frases de test de FLEURS Odia (no usadas en entrenamiento), en tres voces (speaker embedding femenino, clonación de la misma mujer desde un clip de 10 segundos, y speaker embedding masculino), con 300 clips por fila. Las palabras se puntuaron con Omnilingual ASR 7B (decoder LLM, con idioma indicado) y la detección de idioma con un clasificador VoxLingua107 ECAPA con clase odia añadida.

| Voz / condición | Reconocido como odia | Error de carácter | Error de palabra | Nunca paró |
|---|---|---|---|---|
| Grabaciones de personas | 91,0% | 6,0% | 23,7% | — |
| Grabaciones de personas, tras códec del modelo | 82,0% | 10,7% | 33,0% | — |
| Modelo base, letras devanagari | 2,0% | 10,4% | 43,2% | 0,3% |
| **Este modelo, `odia`** | **98,7%** | **14,4%** | **56,1%** | **0,0%** |
| Este modelo, sin idioma indicado | 51,7% | 16,6% | 62,2% | 0,0% |

Evaluación de los idiomas del modelo base (50 frases FLEURS cada uno, en dos de las voces odia):

| Medida | Modelo base | Este modelo | Grabaciones de personas |
|---|---|---|---|
| Inglés reconocido como inglés (`english`) | 73,7% | 36,0% | 100% |
| Error de carácter en inglés | 0,9% | 1,7% | 2,5% |
| Hindi reconocido como hindi (sin idioma indicado) | 100% | 98,0% | 94,0% |
| Error de carácter en hindi | 1,0% | 6,6% | 4,1% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en bfloat16 para los 1,93 mil millones de parámetros del modelo, más memoria adicional para el códec y buffers de audio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el ejemplo de la model card usa `device_map="cuda:0"` con `dtype=torch.bfloat16`.
- Cabe en GPU consumer: sí, en GPUs como RTX 3060 (12 GB), RTX 4070, RTX 4090, entre otras con 8 GB o más.
- Opciones de despliegue: librería `qwen-tts` (versión 0.1.1 probada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7B (aprox.) | 10 idiomas (incluye hi, en) | No indicada en la información | Hugging Face | Modelo base; no soporta odia de forma nativa |
| folabs/Qwen3-TTS-12Hz-1.7B-Base-Odia | 1.928.677.440 | or, hi, en | Apache 2.0 | Hugging Face | Fine-tuning del anterior; mejora odia, degrada hi/en |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Hindi e inglés degradados: el odia llega al modelo en las mismas letras devanagari que usa el hindi, y el 85% de los ejemplos de entrenamiento fueron odia, por lo que el modelo aprendió parte del sonido odia a partir de las propias letras y no solo de la etiqueta `odia`. El hindi sigue reconociéndose como hindi pero con más errores de palabra y menor naturalidad; el inglés suena menos inglés. Para hindi e inglés se recomienda seguir usando el modelo base.
- Errores de palabra: el modelo misread más palabras que el modelo base en frases leídas de estilo noticioso, que contienen nombres propios y préstamos ausentes en el habla conversacional de entrenamiento.
- Sin streaming de texto de entrada: el odia necesita más tokens de texto por segundo de habla de los que proporciona el flujo de streaming; es obligatorio usar `non_streaming_mode=True`.
- Escritura obligatoria en devanagari: el texto odia debe convertirse letra a letra a devanagari antes de llegar al modelo (usando `odia_text.py`); con escritura odia el modelo habla como el base, de forma no inteligible.
- Idioma explícito obligatorio: sin indicar `language="odia"`, el mismo texto sale en odia solo aproximadamente la mitad de las veces (51,7%).
- Voces: el habla de entrenamiento proviene de contribuyentes de crowdsourcing; sus voces no deben ofrecerse como voces de producto. Clonar una voz solo con el consentimiento de su propietario.
- Techo del códec: las propias grabaciones de personas, codificadas y decodificadas por el códec del modelo, ya puntúan 10,7% de error de carácter bajo el juez utilizado.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las restricciones sobre voces y consentimiento indicadas.
- Estado del modelo: primera versión; el checkpoint seleccionado fue el del paso 500, y pasos posteriores empeoraron mientras la pérdida de entrenamiento seguía bajando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/folabs/Qwen3-TTS-12Hz-1.7B-Base-Odia
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Dataset IndicVoices-R: https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Dataset LibriTTS-R: https://huggingface.co/datasets/mythicinfinity/libritts_r
