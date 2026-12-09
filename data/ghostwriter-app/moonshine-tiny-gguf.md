# ghostwriter-app/moonshine-tiny-gguf

## Resumen

Moonshine Tiny es un modelo de reconocimiento automático del habla (ASR) desarrollado por Useful Sensors, empaquetado en formato GGUF por el usuario ghostwriter-app para su uso con la librería transcribe.cpp. Se trata de un transformer encoder-decoder de 27,09 millones de parámetros que consume audio PCM crudo a 16 kHz directamente, sin pasar por extracción de características STFT ni mel-espectrogramas, gracias a un stem de tres capas Conv1d. El modelo emite únicamente la transcripción en inglés, sin soporte de traducción, detección de idioma ni marcas de tiempo.

La relevancia de este modelo radica en su eficiencia extrema: con solo 27 millones de parámetros y un peso cuantizado Q8_0 de 35 MB, es capaz de ejecutarse en CPU y en hardware modesto con un rendimiento competitivo. En LibriSpeech test-clean alcanza un WER del 4,58% en F32, lo que lo sitúa en la liga de modelos mucho más grandes para la tarea de transcripción en inglés. Es una opción atractiva para despliegues en dispositivos edge, aplicaciones móviles o entornos sin GPU dedicada.

Este repositorio concreto es una conversión a GGUF del modelo original UsefulSensors/moonshine-tiny, validada contra la referencia de transformers y disponible en tres cuantizaciones (F32, F16, Q8_0). La licencia MIT heredada del modelo base facilita su uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con stem Conv1d de tres capas |
| Parametros totales | 27.092.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de texto) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (para transcribe.cpp); safetensors en el modelo base |
| Tamano del repo | 0,2 GB |
| Entrada de audio | PCM crudo a 16 kHz mono |
| Salida | Solo transcripcion (sin timestamps, sin traduccion) |
| Libreria | transcribe.cpp |

## Arquitectura y entrenamiento

Moonshine Tiny es un transformer encoder-decoder disenado especificamente para ASR. Su innovacion principal es el stem de tres capas Conv1d que procesa directamente audio PCM crudo a 16 kHz, eliminando la necesidad de calcular STFT o mel-espectrogramas, lo que reduce la latencia de preprocesamiento y el coste computacional en dispositivos con recursos limitados. El modelo base fue entrenado por Useful Sensors y publicado junto con un paper en arXiv (2410.15608).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo original esta disponible en Hugging Face Transformers mediante la clase `MoonshineForConditionalGeneration`. La conversion a GGUF fue validada contra la referencia de transformers en el commit 07a8a84 de transcribe.cpp, con un WER en LibriSpeech test-clean de 4,58% en F32, ligeramente por encima del 4,55% reportado por Useful Sensors en su model card, diferencia atribuible al redondeo y dentro del margen de aceptacion.

## Capacidades

- Transcripcion de voz a texto en ingles a partir de audio PCM crudo a 16 kHz mono.
- Procesamiento directo de audio sin extraccion de caracteristicas STFT ni mel.
- Generacion de transcripcion greedy con num_beams=1 y max_length=194 por defecto.
- No soporta traduccion (translate: false).
- No soporta deteccion de idioma (lang_detect: false).
- No genera marcas de tiempo (timestamps: none).
- No soporta streaming (streaming: false).
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- Capacidad multilingue limitada exclusivamente al ingles.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles: el modelo Q8_0 de 35 MB cabe en el almacenamiento de cualquier dispositivo y puede ejecutarse en CPU con un RTF de 41,32 en un Ryzen 4750U, lo que permite transcribir audio en tiempo real o casi real sin conexion a la nube.
- Subtitulado automatico de videos en ingles: integrado en un pipeline de postproduccion, el modelo puede transcribir pistas de audio de 16 kHz mono y generar subtitulos en formato SRT, aunque sin timestamps nativos habria que alinear los segmentos manualmente o con otra herramienta.
- Asistentes de voz para domotica: con un WER del 4,6% en Q8_0 sobre LibriSpeech test-clean, es adecuado para comandos de voz en ingles en dispositivos con recursos limitados como Raspberry Pi o microcontroladores con capacidad de inferencia.
- Transcripcion de reuniones y entrevistas: para grabaciones en ingles, el modelo puede procesar el audio completo y generar una transcripcion limpia; su reducido tamano permite desplegarlo en servidores modestos o incluso en portatiles sin GPU.
- Accesibilidad para personas con discapacidad auditiva: integrado en aplicaciones de escritorio o moviles, puede transcribir conversaciones en tiempo real en ingles, con la ventaja de que el modelo Q8_0 de 35 MB se puede distribuir junto con la aplicacion sin dependencias externas.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: con un RTF de 148,23 en CPU (M4 Max), el modelo puede transcribir grandes volumenes de audio en paralelo en CPU, lo que reduce costes frente a soluciones basadas en GPU o APIs en la nube.
- Investigacion y prototipado en ASR: al ser un modelo pequeno con licencia MIT y formato GGUF, es util para experimentar con arquitecturas encoder-decoder sin stem mel, validar pipelines de transcripcion o como baseline en estudios comparativos.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 |
|---|---|---|---|
| WER LibriSpeech test-clean (%) | 4,58 | 4,58 | 4,60 |
| WER FLEURS en (%) | no disponible | no disponible | 14,13 |

| Plataforma | RTF CPU | RTF Metal | RTF Vulkan |
|---|---|---|---|
| Apple M4 Max | 148,23 | 140,50 | no disponible |
| AMD Ryzen 4750U | 41,32 | no disponible | 60,43 |

Notas: el WER en LibriSpeech test-clean se midio sobre las 2.620 utterances completas, batch size 1, sin timestamps. El RTF (real-time factor) indica veces mas rapido que tiempo real; valores mas altos son mejores. La deriva de Q8_0 respecto a F32 es de +0,02 pp, dentro del ruido de bootstrap. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el modelo Q8_0 ocupa 35 MB en disco y requiere menos de 100 MB de RAM/VRAM en ejecucion.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con mas de 1 GB de VRAM es suficiente (GTX 1050, RTX 3050, etc.).
- Cabe en cualquier GPU consumer, incluida las integradas, y en dispositivos edge como Raspberry Pi 4/5.
- Opciones de despliegue: transcribe.cpp (libreria nativa con soporte CPU, Metal y Vulkan), y el modelo base es compatible con Hugging Face Transformers (MoonshineForConditionalGeneration). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: RTF de 148,23 en CPU M4 Max y 41,32 en CPU Ryzen 4750U; con Metal en M4 Max el RTF es 140,50; con Vulkan en Ryzen 4750U es 60,43. Esto implica que puede transcribir audio entre 40 y 148 veces mas rapido que tiempo real segun la plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Tiny (este) | 27,09 M | PCM 16 kHz | 4,58% (F32) | MIT | GGUF, transformers |
| Whisper Tiny | 39 M | Mel-espectrograma | ~7,5% (segun paper) | MIT | Multiples formatos |
| Whisper Base | 74 M | Mel-espectrograma | ~5,0% (segun paper) | MIT | Multiples formatos |
| Moonshine Base | no disponible | PCM 16 kHz | no disponible | MIT | GGUF, transformers |

No se dispone de datos de WER para Whisper Tiny y Whisper Base en la informacion proporcionada; los valores indicados son aproximaciones de referencia publica y no deben tomarse como mediciones directas de esta ficha. Moonshine Tiny ofrece un WER competitivo con un tamano significativamente menor que Whisper Base y sin necesidad de preprocesamiento mel, lo que reduce la latencia en dispositivos edge.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no puede transcribir otros idiomas ni detectar el idioma del audio.
- No genera marcas de tiempo, lo que limita su uso directo en subtitulado sincronizado sin postprocesamiento.
- No soporta streaming; debe procesar el audio completo o en segmentos predefinidos.
- No soporta traduccion; la salida es unicamente la transcripcion en el idioma original (ingles).
- Riesgo de alucinacion: como todo modelo ASR, puede generar texto plausible pero incorrecto en presencia de ruido, acentos marcados o audio de baja calidad.
- Sesgos conocidos: el modelo fue entrenado principalmente con datos en ingles; puede tener un rendimiento inferior con acentos no nativos, dialectos o audio con ruido de fondo.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda revisar la model card original de Useful Sensors para terminos adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversion reciente y poco validada por la comunidad.
- La validacion se realizo contra un commit especifico de transcribe.cpp (07a8a84) y del modelo base (390624e); cambios futuros en la libreria podrian afectar la compatibilidad.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre posibles sesgos demograficos o geograficos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-tiny-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Paper: https://arxiv.org/abs/2410.15608
- Blog de Useful Sensors: https://petewarden.com/2024/10/21/introducing-moonshine-the-new-state-of-the-art-for-speech-to-text/
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentacion de transcribe.cpp para Moonshine Tiny: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine-tiny.md
- Repositorio oficial de Moonshine: https://github.com/usefulsensors/moonshine
- Referencia de Model Cards for Model Reporting: https://arxiv.org/abs/1810.03993
- Descarga F32: https://huggingface.co/handy-computer/moonshine-tiny-gguf/resolve/main/moonshine-tiny-F32.gguf
- Descarga F16: https://huggingface.co/handy-computer/moonshine-tiny-gguf/resolve/main/moonshine-tiny-F16.gguf
- Descarga Q8_0: https://huggingface.co/handy-computer/moonshine-tiny-gguf/resolve/main/moonshine-tiny-Q8_0.gguf
