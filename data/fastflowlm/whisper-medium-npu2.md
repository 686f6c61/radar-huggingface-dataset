# FastFlowLM/Whisper-Medium-NPU2

## Resumen

Whisper-Medium-NPU2 es una distribución del modelo Whisper medium de OpenAI, publicada por FastFlowLM, orientada a la ejecución de reconocimiento automático del habla (ASR) sobre unidades de procesamiento neuronal (NPU). Se trata de un checkpoint de 769 millones de parámetros que hereda la arquitectura y los pesos del Whisper medium original, empaquetado por FastFlowLM para su despliegue en aceleradores NPU en lugar de GPU convencionales.

Whisper es un modelo transformer encoder-decoder entrenado por OpenAI sobre 680 000 horas de audio etiquetado mediante supervisión débil a gran escala. Resuelve dos tareas: transcripción (el texto de salida está en el mismo idioma que el audio) y traducción de voz (el texto de salida está en otro idioma). Su principal valor es la generalización cero-shot a dominios y datasets no vistos durante el entrenamiento.

La relevancia de esta variante concreta reside en el sufijo NPU2 y en el publicador FastFlowLM: apunta a inferencia local en hardware con NPU, un nicho en crecimiento para asistentes de voz y transcripción en dispositivos. El repositorio ocupa 0,6 GB, lo que sugiere pesos en precisión reducida o un subconjunto de los ficheros del modelo original. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 769 M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (estándar Whisper); contexto textual no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 0,6 GB; no se especifica safetensors, GGUF ni otro) |

## Arquitectura y entrenamiento

Whisper medium es un transformer encoder-decoder. El encoder procesa espectrogramas log-Mel de 80 canales calculados sobre ventanas de audio de 30 segundos; el decoder genera tokens de texto de forma autorregresiva. La tarea y el idioma se controlan mediante tokens de contexto al inicio de la decodificación: token de inicio de transcripción, token de idioma, token de tarea (transcribir o traducir) y token de ausencia de marcas de tiempo.

El entrenamiento original de OpenAI utilizó 680 000 horas de audio etiquetado con supervisión débil a gran escala, combinando datos ingleses y multilingües. Los modelos multilingües se entrenaron conjuntamente para reconocimiento y traducción de voz. La model card no documenta fine-tuning adicional, RLHF ni DPO para esta distribución de FastFlowLM; el material disponible describe el modelo base Whisper sin detallar el proceso de empaquetado para NPU.

La innovación de esta variante es de despliegue, no de modelado: FastFlowLM distribuye el checkpoint para ejecución en NPU (sufijo NPU2), lo que permite inferencia de ASR en hardware de bajo consumo sin depender de una GPU dedicada. No se detalla en la información disponible qué optimizaciones concretas (cuantización, kernels específicos, particionado) aplica el empaquetado.

## Capacidades

- Reconocimiento automático del habla en 99 idiomas, con transcripción en el mismo idioma del audio.
- Traducción de voz: transcripción a un idioma distinto del audio, seleccionable mediante token de tarea.
- Predicción de marcas de tiempo a nivel de segmento, activable o desactivable con el token correspondiente.
- Generalización cero-shot a dominios y datasets no vistos, sin necesidad de fine-tuning.
- Procesamiento de audio en ventanas de 30 segundos, con segmentación para grabaciones más largas.
- Robustez frente a ruido y acentos variable según idioma; el rendimiento cae en idiomas de bajos recursos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo exclusivamente de voz a texto.
- No dispone de modo de pensamiento, visión ni audio de salida.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte grabaciones en texto con marcas de tiempo, adecuado para actas automáticas y subtitulado interno gracias a su soporte de timestamps por segmento.
- Subtitulado de vídeo multilingüe: combinando la tarea de transcripción con la de traducción, se generan subtítulos en el idioma original y en otro idioma de destino a partir del mismo audio.
- Asistentes de voz en dispositivos con NPU: al estar empaquetado para NPU, permite dictado y comandos por voz en portátiles y equipos de borde sin GPU dedicada, reduciendo consumo energético.
- Atención al cliente con análisis de llamadas: transcripción por lotes de grabaciones telefónicas para extraer texto indexable y alimentar análisis de calidad o búsqueda posterior.
- accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva, con la ventaja de cubrir 99 idiomas y funcionar en hardware de bajo coste.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de podcasts y archivos de audio para construir índices de búsqueda textual, aprovechando la robustez cero-shot del modelo.
- Investigación lingüística y de ASR: evaluación comparativa de WER en distintos idiomas y dominios, usando el checkpoint como línea base reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Idioma | Metrica | Valor |
|---|---|---|---|---|
| Automatic Speech Recognition | LibriSpeech clean (test) | en | Test WER | 2,9 |
| Automatic Speech Recognition | LibriSpeech other (test) | en | Test WER | 5,9 |
| Automatic Speech Recognition | Common Voice 11.0 (test) | hi | Test WER | 53,87 |

No se han publicado en la información disponible resultados para otros idiomas ni comparativas directas con modelos alternativos.

## Requisitos de hardware

- El repositorio ocupa 0,6 GB, lo que sugiere pesos en precisión reducida; la VRAM exacta no está disponible.
- Para el Whisper medium original en fp16 se requieren aproximadamente 1,5-2 GB de memoria; en cuantizaciones de 8 bits o menores, el consumo baja de forma proporcional.
- GPU recomendadas para el modelo base: RTX 3060/4060 o superiores, A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo con al menos 4 GB de VRAM en cuantización; en fp16, con 4-6 GB.
- Esta variante concreta está pensada para NPU; las opciones de despliegue en GPU incluyen vLLM (soporte limitado para encoder-decoder), llama.cpp, faster-whisper y TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER LibriSpeech clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Medium-NPU2 (esta ficha) | 769 M | 30 s por segmento | 2,9 (declarado) | Apache 2.0 | Hugging Face (FastFlowLM) |
| Whisper medium (OpenAI) | 769 M | 30 s por segmento | 2,9 (referencia del base) | Apache 2.0 | Hugging Face (openai/whisper-medium) |
| Whisper large-v2 | 1550 M | 30 s por segmento | inferior al medium (no disponible en esta información) | Apache 2.0 | Hugging Face (openai/whisper-large-v2) |
| Whisper small | 244 M | 30 s por segmento | superior al medium (no disponible en esta información) | Apache 2.0 | Hugging Face (openai/whisper-small) |

La diferencia de esta distribución frente a los checkpoints oficiales es el empaquetado para NPU; en precisión y arquitectura es equivalente al Whisper medium multilingüe.

## Limitaciones y advertencias

- El rendimiento cae notablemente en idiomas de bajos recursos: el WER declarado en hindi sobre Common Voice 11.0 es del 53,87 %, muy superior al inglés.
- Riesgo de alucinación en audio con ruido, silencios largos o música; Whisper puede generar texto inventado en segmentos sin habla.
- No es un modelo de instrucciones ni de razonamiento: no admite tool calling ni agentes.
- La ventana de audio es de 30 segundos por segmento; grabaciones largas requieren segmentación externa y pueden perder coherencia entre segmentos.
- Los resultados de benchmarks están marcados como no verificados en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación comunitaria del empaquetado NPU.
- No se documenta en la información disponible el proceso de cuantización ni la compatibilidad exacta con plataformas NPU concretas; conviene verificar el hardware objetivo antes de adoptarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir las condiciones de la licencia y atribuir correctamente el modelo base de OpenAI.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Whisper-Medium-NPU2
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
- Checkpoint base Whisper medium: https://huggingface.co/openai/whisper-medium
- Documentación de WhisperProcessor en Transformers: https://huggingface.co/docs/transformers/model_doc/whisper#transformers.WhisperProcessor
- Listado de checkpoints Whisper en el Hub: https://huggingface.co/models?search=openai/whisper
