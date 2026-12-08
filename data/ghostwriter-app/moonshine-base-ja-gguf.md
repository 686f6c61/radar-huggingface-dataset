# ghostwriter-app/moonshine-base-ja-gguf

## Resumen

moonshine-base-ja-gguf es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) UsefulSensors/moonshine-base-ja, publicada por ghostwriter-app para su uso con el runtime transcribe.cpp. El modelo base es un ajuste fino sobre moonshine-base, el encoder-decoder transformer de 62 millones de parámetros desarrollado por Moonshine AI, especializado en transcripción de audio en japonés. Esta conversión concreta no entrena nada nuevo: empaqueta los pesos originales en tres cuantizaciones (F32, F16 y Q8_0) y los valida numéricamente contra la implementación de referencia en Transformers.

La relevancia de esta ficha está en su perfil de despliegue: con 61,5 millones de parámetros y un peso de entre 77 MB (Q8_0) y 248 MB (F32), el modelo cabe holgadamente en cualquier dispositivo, incluidos móviles y sistemas embebidos, y funciona en CPU sin GPU dedicada. La arquitectura consume PCM crudo a 16 kHz mediante un stem de tres capas Conv1d, sin STFT ni banco de filtros mel, lo que simplifica el preprocesado y reduce la latencia.

Se trata de un modelo monolingüe (solo japonés), sin detección de idioma, sin traducción y sin marcas de tiempo, orientado a transcripción de utterances completas. Su licencia Moonshine AI Community License restringe el uso comercial a organizaciones con ingresos anuales inferiores a un millón de dólares y requiere registro previo con Moonshine AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Moonshine base), stem Conv1d de 3 capas sobre PCM crudo |
| Parametros totales | 61.513.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (max_length de generacion: 192 tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | Japones (ja) unicamente |
| Licencia | Moonshine AI Community License (uso no comercial libre; comercial restringido) |
| Formato de pesos | GGUF (para transcribe.cpp); modelo base en safetensors |
| Entrada de audio | PCM crudo a 16 kHz, mono WAV |
| Tamano de pesos | F32: 248 MB; F16: 132 MB; Q8_0: 77 MB |
| Libreria de inferencia | transcribe.cpp |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine original: un encoder-decoder transformer de 62 millones de parámetros que procesa audio a 16 kHz directamente como PCM crudo. El stem de entrada es una pila de tres capas Conv1d que sustituye al habitual frontend de STFT y banco de filtros mel, de modo que el modelo aprende sus propias representaciones temporales a partir de la forma de onda. El decoder emite únicamente la transcripción, sin etiquetas de idioma ni marcas de tiempo, y la decodificación por defecto es greedy con num_beams=1 y max_length=192, coincidiendo con la generation_config del modelo original.

Los detalles concretos de entrenamiento del ajuste fino japonés no están publicados: la model card upstream de UsefulSensors es una plantilla autogenerada sin información sobre volumen de datos, composición del corpus ni si hubo RLHF o DPO. Lo que sí documenta esta conversión es la procedencia: los pesos derivan del commit f9d4e6a del modelo base (fijado el 2026-05-12) y se validaron contra la referencia de Transformers en el commit 90bf720 de transcribe.cpp en la misma fecha. La conversión no introduce cambios arquitectónicos; solo cambia el formato y la precisión numérica.

## Capacidades

- Transcripción de voz a texto en japonés sobre audio de 16 kHz mono.
- Procesamiento de utterances completas (no streaming: la model card indica streaming: false).
- Inferencia en CPU y en GPU (Metal en Apple Silicon, Vulkan en AMD/Intel) mediante transcribe.cpp.
- Ejecución en hardware de gama baja gracias a su huella de memoria reducida (77 MB en Q8_0).
- Sin detección de idioma (lang_detect: false): asume entrada en japonés.
- Sin traducción (translate: false): solo transcribe, no traduce.
- Sin marcas de tiempo (timestamps: none): devuelve texto plano sin alineación temporal.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.

## Casos de uso

- Subtitulado offline de contenido audiovisual en japonés: dado que no genera marcas de tiempo, se usaría sobre segmentos previamente cortados por un VAD externo, transcribiendo cada utterance y recomponiendo el subtítulo con los tiempos del segmentador.
- Transcripción de reuniones y notas de voz en aplicaciones móviles: con 77 MB en Q8_0 y ejecución en CPU, el modelo puede embeberse en una app iOS o Android sin depender de la nube, procesando grabaciones locales en japonés.
- Indexación y búsqueda de archivos de audio: transcribir un archivo de podcasts o grabaciones de archivo para generar un índice de texto buscable, aceptando el coste de un CER en torno al 11 % en FLEURS ja.
- Asistentes de voz embebidos en dispositivos domésticos: el bajo consumo y la ausencia de dependencias de GPU permiten integrarlo en Raspberry Pi o hardware similar para comandos y dictado en japonés.
- Pipeline de accesibilidad para sordos y personas con dificultades auditivas: transcripción por lotes de material formativo en japonés con ffmpeg para la conversión a 16 kHz mono y transcribe-cli para la inferencia.
- Prototipado e investigación en ASR japonés: al ser un modelo pequeño y con licencia no comercial libre, sirve como baseline reproducible para experimentos académicos o comparaciones de cuantización (F32 frente a Q8_0 con una deriva de CER inferior a 0,1 puntos porcentuales).
- Transcripción en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, el audio no sale del dispositivo, lo que encaja en contextos sanitarios o legales donde no se permite enviar grabaciones a servicios externos.

## Benchmarks y rendimiento

Resultados publicados en la model card de esta conversión, medidos sobre el split completo de FLEURS ja (650 utterances), con decodificación greedy, num_beams=1 y max_length=192:

| Cuantizacion | Tamano | CER FLEURS ja |
|---|---:|---:|
| F32 | 248 MB | 10,84 % |
| F16 | 132 MB | 10,81 % |
| Q8_0 | 77 MB | 11,11 % |
| Referencia Transformers F32 (MPS) | - | 10,69 % |

Rendimiento de velocidad medido como factor de tiempo real (RTF; menor es mejor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 62,21 |
| Apple M4 Max | Metal | 57,33 |
| AMD Ryzen 7 4750U | CPU | 14,88 |
| AMD Ryzen 7 4750U | Vulkan | 23,41 |

Los valores de F32 y F16 en C++ coinciden con la referencia de Transformers dentro del ruido del intervalo de confianza bootstrap; Q8_0 introduce una deriva adicional típicamente inferior a 0,1 puntos porcentuales respecto a F16. UsefulSensors no publica un CER por idioma para esta variante.

## Requisitos de hardware

- VRAM/RAM estimada: 77 MB (Q8_0), 132 MB (F16) y 248 MB (F32) solo para los pesos; el consumo total en ejecución es ligeramente superior por buffers de activación y audio.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Acelera con Metal en Apple Silicon y con Vulkan en GPUs AMD/Intel integradas o discretas.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU, y también en dispositivos sin GPU.
- Opciones de despliegue: transcribe.cpp (compilación con CMake y binario transcribe-cli). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo ASR y no un LLM.
- Latencia y throughput: los RTF publicados son elevados (57-62 en M4 Max, 15-23 en Ryzen 7 4750U), lo que indica que el modelo procesa audio mucho más rápido que tiempo real en ambas plataformas; conviene validar la métrica concreta en el repositorio de transcribe.cpp antes de planificar capacidad.
- Preprocesado obligatorio: el audio debe convertirse a WAV mono a 16 kHz con ffmpeg (`ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | CER FLEURS ja | Licencia | Formato |
|---|---|---:|---:|---|---|
| moonshine-base-ja-gguf (este) | 61,5 M | PCM 16 kHz, max 192 tokens de salida | 10,84-11,11 % | Moonshine AI Community (comercial restringido) | GGUF |
| moonshine-base (original, ingles) | 62 M | PCM 16 kHz | No disponible para ja | MIT | safetensors |
| UsefulSensors/moonshine-base-ja (base) | 61,5 M | PCM 16 kHz | No publicado por el autor | Moonshine AI Community | safetensors |

No se dispone en la información proporcionada de datos comparativos de otros modelos ASR japoneses (por ejemplo, Whisper small o variantes de faster-whisper), por lo que la comparación cuantitativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe japonés; no detecta idioma ni traduce, por lo que audio en otros idiomas producirá salidas incorrectas o degeneradas.
- Sin marcas de tiempo: no sirve para alineación temporal directa; requiere un segmentador externo (VAD) para subtitulado.
- Sin streaming: la model card indica streaming: false, así que no está pensado para transcripción en tiempo real continua.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o vocabulario especializado; el CER del 10,8-11,1 % en FLEURS ja implica un margen de error apreciable en producción.
- Licencia restrictiva: uso comercial solo tras registro con Moonshine AI y limitado a organizaciones con ingresos anuales inferiores a 1 millón de dólares; revisar el texto completo antes de desplegar.
- La model card upstream de UsefulSensors no documenta datos de entrenamiento ni sesgos conocidos, lo que dificulta evaluar su comportamiento en dominios específicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08; se trata de una conversión reciente sin validación comunitaria independiente.
- Dependencia de la librería transcribe.cpp: no hay soporte documentado en los runtimes ASR más extendidos, lo que limita la portabilidad.
- El modelo base se fijó en el commit f9d4e6a; futuras actualizaciones del upstream no se reflejarán automáticamente en esta conversión.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/ghostwriter-app/moonshine-base-ja-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ja
- Commit del modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ja/commit/f9d4e6a
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Documentación del modelo Moonshine en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Licencia Moonshine AI Community License: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- Pesos F32: https://huggingface.co/handy-computer/moonshine-base-ja-gguf/resolve/main/moonshine-base-ja-F32.gguf
- Pesos F16: https://huggingface.co/handy-computer/moonshine-base-ja-gguf/resolve/main/moonshine-base-ja-F16.gguf
- Pesos Q8_0: https://huggingface.co/handy-computer/moonshine-base-ja-gguf/resolve/main/moonshine-base-ja-Q8_0.gguf
- Texto de licencia en el repositorio: https://huggingface.co/handy-computer/moonshine-base-ja-gguf/blob/main/LICENSE
- Aviso de derivación: https://huggingface.co/handy-computer/moonshine-base-ja-gguf/blob/main/NOTICE
