# ghostwriter-app/moonshine-tiny-ja-gguf

## Resumen

moonshine-tiny-ja-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) UsefulSensors/moonshine-tiny-ja, publicada por el usuario ghostwriter-app para su uso con la librería transcribe.cpp. Se trata de un modelo encoder-decoder de tipo transformer con 27.092.736 parámetros, especializado en transcripción de audio en japonés, que hereda la arquitectura Moonshine tiny desarrollada por Moonshine AI (anteriormente Useful Sensors).

El modelo resuelve el problema de la transcripción de voz a texto en dispositivos de borde (edge devices) para el idioma japonés, consumiendo PCM crudo a 16 kHz sin necesidad de STFT ni banco de filtros mel, gracias a un stem Conv1d de tres capas. Su reducido tamaño (entre 35 MB en Q8_0 y 110 MB en F32) lo hace especialmente adecuado para despliegues con recursos limitados, incluyendo CPU y GPUs de consumo.

La relevancia de esta ficha radica en que cuantiza y empaqueta un modelo ASR multilingüe de la familia Moonshine en un formato portable (GGUF) compatible con transcribe.cpp, facilitando su integración en aplicaciones locales. El modelo es mono-idioma (japonés), sin traducción, sin detección de idioma y sin marcas de tiempo, y su licencia comunitaria restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Moonshine tiny), stem Conv1d de 3 capas, sin STFT ni mel filterbank |
| Parametros totales | 27.092.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_length de generación: 192 tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0 (GGUF) |
| Idiomas soportados | Japonés (ja) únicamente |
| Licencia | Moonshine AI Community License (other) |
| Formato de pesos | GGUF (transcribe.cpp); modelo base en safetensors |
| Entrada de audio | PCM crudo 16 kHz mono |
| Salida | Solo transcripción (sin timestamps, sin traducción, sin detección de idioma) |
| Streaming | No |
| Tamaño del repo | 0.2 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Moonshine tiny, un transformer encoder-decoder de 27M de parámetros que procesa audio PCM crudo a 16 kHz mediante un stem Conv1d de tres capas, prescindiendo de la transformada de Fourier de corto tiempo (STFT) y del banco de filtros mel que usan otros modelos ASR como Whisper. Esta decisión reduce la latencia y el coste computacional en dispositivos de borde. El decoder genera únicamente la transcripción, con una longitud máxima de 192 tokens y decodificación greedy (num_beams=1) por defecto, coincidiendo con la generation_config del modelo original.

Esta variante concreta es un fine-tuning del Moonshine tiny original sobre japonés, realizado por UsefulSensors y portado desde el commit 02ca41b (fijado el 2026-05-12). La conversión a GGUF fue validada contra la referencia de Transformers en el commit 90bf720 de transcribe.cpp el 2026-05-12. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base se distribuye en safetensors y esta conversión añade las cuantizaciones F32, F16 y Q8_0.

## Capacidades

- Transcripción de voz a texto en japonés a partir de audio PCM crudo de 16 kHz mono.
- Procesamiento encoder-decoder con stem Conv1d, sin preprocesado STFT ni mel.
- Salida de solo transcripción, sin marcas de tiempo.
- No soporta traducción.
- No soporta detección de idioma.
- No soporta streaming (streaming: false).
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de visión ni audio más allá de la transcripción.
- No dispone de modo thinking.

## Casos de uso

- Transcripción local de reuniones en japonés: el modelo puede procesar grabaciones de audio convertidas a WAV 16 kHz mono y generar la transcripción en local, sin enviar datos a la nube, gracias a su tamaño reducido (35 MB en Q8_0) y a su ejecución en CPU.
- Subtitulado offline de contenido audiovisual japonés: se usaría para generar el texto de subtítulos a partir de la pista de audio, aceptando la ausencia de timestamps y añadiendo la sincronización en una etapa posterior.
- Aplicaciones de accesibilidad para hablantes de japonés: integración en herramientas de dictado o lectura de voz que requieran reconocimiento en tiempo casi real en dispositivos de consumo, aprovechando el bajo coste computacional del modelo.
- Procesamiento por lotes de archivos de audio: al ser un modelo pequeño y con formato GGUF, puede ejecutarse en pipelines que transcriban grandes volúmenes de grabaciones japonesas en servidores sin GPU dedicada.
- Integración en aplicaciones de escritorio o móviles: el formato GGUF y la librería transcribe.cpp permiten embeber el modelo en aplicaciones nativas con requisitos de memoria muy bajos (menos de 110 MB en F32).
- Investigación en ASR de bajo recurso: sirve como punto de partida para experimentos de fine-tuning o comparación de técnicas de cuantización en japonés, dado su tamaño manejable y su licencia para investigación.
- Prototipado rápido de interfaces de voz: permite validar flujos de captura de audio y transcripción en japonés antes de escalar a modelos mayores, con una latencia medida en CPU y Metal.

## Benchmarks y rendimiento

Los datos disponibles corresponden al CER sobre el split completo de FLEURS ja (650 enunciados) y a la velocidad de inferencia (RTF) medida en dos plataformas.

| Metrica | F32 | F16 | Q8_0 |
|---|---:|---:|---:|
| CER FLEURS ja | 13.20% | 13.20% | 13.44% |
| Tamaño | 110 MB | 59 MB | 35 MB |

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 114.73 |
| Apple M4 Max | Metal | 94.47 |
| AMD Ryzen 4750U | CPU | 27.02 |
| AMD Ryzen 4750U | Vulkan | 41.17 |

Como referencia comparable, la ejecución del modelo original en Transformers (MoonshineForConditionalGeneration, fp32 sobre MPS) sobre el mismo manifiesto arroja un CER del 13.23%. Los valores F32/F16 en C++ coinciden con la referencia dentro del ruido del intervalo de confianza bootstrap, y Q8_0 introduce una deriva adicional típicamente inferior a 0.1 puntos porcentuales respecto a F16.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en todas las cuantizaciones (35 MB Q8_0, 59 MB F16, 110 MB F32 de pesos).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Se ha validado en Apple M4 Max (Metal) y AMD Ryzen 4750U (Vulkan).
- Cabe en cualquier GPU de consumo e incluso en CPU sin aceleración.
- Opciones de despliegue: transcribe.cpp (librería nativa con CLI transcribe-cli); el modelo base es compatible con Transformers mediante MoonshineForConditionalGeneration.
- Latencia y throughput: RTF de 114.73 en CPU M4 Max, 94.47 en Metal M4 Max, 27.02 en CPU Ryzen 4750U y 41.17 en Vulkan Ryzen 4750U (valores mayores indican mayor velocidad relativa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---:|---|---|---|
| moonshine-tiny-ja-gguf | 27M | no disponible (max 192 tokens de salida) | ja | Moonshine AI Community License | GGUF |
| Whisper tiny | 39M | 30 s de audio | multilingüe | MIT | safetensors, GGUF |
| Whisper base | 74M | 30 s de audio | multilingüe | MIT | safetensors, GGUF |

La comparación con Whisper tiny y Whisper base se ofrece como referencia de categoría (ASR de pequeño tamaño); no se dispone en la información proporcionada de resultados de CER comparables entre estos modelos y moonshine-tiny-ja-gguf sobre FLEURS ja. El modelo aquí descrito destaca por su menor número de parámetros y su licencia restrictiva, frente a la licencia MIT de Whisper.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al ser un fine-tuning sobre japonés, puede presentar sesgos derivados de la composición del dataset de entrenamiento, que no se detalla.
- Riesgo de alucinación: como todo modelo ASR generativo, puede producir transcripciones plausibles pero incorrectas, especialmente con audio ruidoso o acentos no representados.
- Limitaciones de contexto: la generación está limitada a 192 tokens; no admite streaming ni marcas de tiempo, lo que dificulta su uso en aplicaciones que requieran sincronización.
- Limitaciones de idioma: solo japonés; no traduce ni detecta idioma.
- Restricciones de licencia: la Moonshine AI Community License permite uso gratuito para investigación y uso no comercial; el uso comercial requiere registro con Moonshine AI y está limitado a organizaciones con ingresos anuales inferiores a 1 millón de dólares.
- Caveat para producción: el modelo base es una variante legacy con licencia restrictiva; los modelos de Moonshine AI en inglés y streaming se publican bajo MIT, por lo que conviene revisar la licencia antes de desplegar en producción.
- El CER del 13.2-13.4% en FLEURS ja indica un margen de error apreciable; no es adecuado para transcripción de alta precisión sin revisión humana.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/moonshine-tiny-ja-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ja
- Commit del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ja/commit/02ca41b
- Paper: https://huggingface.co/papers/2509.02523
- Paper arXiv: https://arxiv.org/abs/2509.02523
- Paper Model Cards for Model Reporting: https://arxiv.org/abs/1810.03993
- Código Moonshine: https://github.com/moonshine-ai/moonshine
- Instalación UsefulSensors: https://github.com/usefulsensors/moonshine/blob/main/README.md
- Licencia: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Documentación de modelos Moonshine en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Descarga F32: https://huggingface.co/handy-computer/moonshine-tiny-ja-gguf/resolve/main/moonshine-tiny-ja-F32.gguf
- Descarga F16: https://huggingface.co/handy-computer/moonshine-tiny-ja-gguf/resolve/main/moonshine-tiny-ja-F16.gguf
- Descarga Q8_0: https://huggingface.co/handy-computer/moonshine-tiny-ja-gguf/resolve/main/moonshine-tiny-ja-Q8_0.gguf
- Licencia en el repo: https://huggingface.co/handy-computer/moonshine-tiny-ja-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/moonshine-tiny-ja-gguf/blob/main/NOTICE
