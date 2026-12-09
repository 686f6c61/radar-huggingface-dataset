# ghostwriter-app/moonshine-tiny-ko-gguf

## Resumen

moonshine-tiny-ko-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) UsefulSensors/moonshine-tiny-ko, una variante del modelo Moonshine Tiny especializada en coreano. Lo publica el usuario ghostwriter-app para su uso con transcribe.cpp, una implementación en C++ de inferencia para modelos de transcripción. El modelo original lo desarrolla Moonshine AI (anteriormente Useful Sensors) dentro de la suite "Flavors of Moonshine", orientada a lenguas infrarrepresentadas y a dispositivos con recursos limitados.

Se trata de un transformer encoder-decoder de apenas 27 millones de parámetros que consume PCM crudo a 16 kHz mediante un stem de tres capas Conv1d, sin STFT ni banco de filtros mel, y emite únicamente la transcripción. Es relevante porque demuestra que un modelo de este tamaño puede ofrecer ASR competitivo en coreano con un coste computacional mínimo, lo que lo hace apto para despliegue en CPU, móviles y hardware embebido. El repositorio GGUF pesa 0,2 GB e incluye cuantizaciones F32, F16 y Q8_0.

La licencia es la Moonshine AI Community License, que restringe el uso comercial a organizaciones con ingresos anuales inferiores a un millón de dólares y exige registro previo con Moonshine AI. El modelo es monolingüe (coreano) y no soporta traducción, detección de idioma ni marcas de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con stem Conv1d de tres capas (sin STFT ni mel filterbank) |
| Parametros totales | 27.092.736 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (max_length de generación 192 tokens) |
| Tipos de cuantizacion | F32 (110 MB), F16 (59 MB), Q8_0 (35 MB) |
| Idiomas soportados | coreano (ko) |
| Licencia | Moonshine AI Community License (uso no comercial libre; comercial con registro y límite de ingresos) |
| Formato de pesos | GGUF |
| Entrada de audio | PCM crudo a 16 kHz mono |
| Tarea | Automatic speech recognition (transcripción) |
| Libreria de inferencia | transcribe.cpp |
| Streaming | no |
| Traduccion | no |
| Deteccion de idioma | no |
| Marcas de tiempo | no |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine Tiny: un encoder-decoder transformer de 27 millones de parámetros que procesa audio PCM crudo a 16 kHz directamente mediante un stem convolucional de tres capas Conv1d. Esta elección elimina el preprocesado clásico de STFT y banco de filtros mel que usan otros modelos ASR como Whisper, reduciendo la latencia y el coste computacional en dispositivos de borde. La salida es exclusivamente texto transcrito, sin etiquetas especiales de idioma ni marcas temporales.

El modelo base es un fine-tuning de Moonshine Tiny sobre coreano, desarrollado por Moonshine AI dentro de la suite "Flavors of Moonshine" para lenguas infrarrepresentadas. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La decodificación por defecto es greedy con num_beams=1 y max_length=192, coincidiendo con la generation_config del modelo original.

## Capacidades

- Transcripción de voz a texto en coreano a partir de audio PCM crudo a 16 kHz mono.
- Procesamiento eficiente en CPU y hardware de borde gracias a sus 27 millones de parámetros y al stem Conv1d sin preprocesado espectral.
- Inferencia en C++ mediante transcribe.cpp, sin dependencia de frameworks de Python en tiempo de ejecución.
- Cuantización a Q8_0 con una degradación mínima de precisión (CER 9,00 % frente a 8,97 % en F32/F16).
- No soporta streaming, traducción, detección de idioma ni marcas de tiempo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en coreano: el modelo convierte grabaciones de 16 kHz mono en texto con un CER en torno al 9 % en FLEURS, adecuado para actas internas y resúmenes posteriores.
- Subtitulado offline de contenido en coreano: al ejecutarse en CPU con un factor de tiempo real (RTF) de 20,5 en un Ryzen 4750U, permite procesar lotes de vídeos sin GPU dedicada.
- Asistentes de voz embebidos en coreano: sus 27 millones de parámetros y su formato GGUF de 35 MB en Q8_0 lo hacen viable en dispositivos con memoria limitada, como Raspberry Pi o móviles.
- Dictado en aplicaciones de escritorio: integración vía transcribe.cpp en herramientas nativas en C++ para transcripción en tiempo casi real en equipos de sobremesa.
- Preprocesado de corpus de audio coreano: generación de transcripciones automáticas para datasets de investigación o entrenamiento de otros modelos, con la ventaja de ejecutarse en CPU.
- Transcripción en entornos sin conectividad: al no requerir servicios en la nube ni GPU, encaja en escenarios de campo, kioscos o sistemas air-gapped donde la privacidad del audio es crítica.

## Benchmarks y rendimiento

| Metrica | F32 | F16 | Q8_0 |
|---|---:|---:|---:|
| CER FLEURS ko (%) | 8,97 | 8,97 | 9,00 |
| Referencia Transformers F32 (MPS) | 8,99 | — | — |

| Metrica de velocidad | CPU | Metal | Vulkan |
|---|---:|---:|---:|
| RTF en Apple M4 Max | 89,48 | 68,36 | — |
| RTF en Ryzen 4750U | 20,5 | — | 30,35 |

El CER se midió sobre el split completo de FLEURS coreano (382 enunciados), con tamaños de lote 1 y 8 y sin marcas de tiempo. Los valores en C++ F32/F16 coinciden con la referencia de Transformers dentro del ruido del intervalo de confianza bootstrap; Q8_0 introduce una deriva adicional típicamente inferior a 0,1 puntos porcentuales. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones (35 MB en Q8_0, 59 MB en F16, 110 MB en F32); puede ejecutarse íntegramente en RAM.
- GPU recomendadas: no requiere GPU; funciona en CPU. Se ha validado en Apple M4 Max (Metal y CPU) y en AMD Ryzen 4750U (CPU y Vulkan).
- Cabe en cualquier GPU de consumo, e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: transcribe.cpp (compilación desde fuente con CMake); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de 89,48 en CPU de M4 Max y 20,5 en CPU de Ryzen 4750U; con Metal en M4 Max el RTF es 68,36 y con Vulkan en Ryzen 4750U es 30,35. Un RTF superior a 1 indica procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | CER FLEURS ko | Licencia | Formato |
|---|---|---:|---|---:|---|---|
| moonshine-tiny-ko-gguf | 27 M | ko | no disponible | 8,97 % (F32) | Moonshine Community | GGUF |
| Whisper Tiny | 39 M | multilingüe | 30 s de audio | no disponible | MIT | safetensors, GGUF |
| Moonshine Tiny (original, inglés) | 27 M | en | no disponible | no aplica | MIT | safetensors |

La comparación con Whisper Tiny es la más directa por tamaño y propósito; la model card original afirma que los modelos Moonshine superan a Whisper Tiny de tamaño comparable, aunque no se proporcionan cifras concretas de CER para coreano en la información disponible. Frente a Moonshine Tiny original en inglés, esta variante comparte arquitectura y tamaño pero cambia el idioma y la licencia (MIT en el original frente a Community License en esta variante).

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe coreano; no detecta idioma ni traduce.
- Sin marcas de tiempo ni streaming: no apto para subtitulado en vivo ni para alineación temporal.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o vocabulario técnico; el CER del 9 % en FLEURS implica que aproximadamente una de cada once palabras puede contener errores.
- Licencia restrictiva: el uso comercial exige registro con Moonshine AI y está limitado a organizaciones con ingresos anuales inferiores a un millón de dólares; revisar los términos antes de producción.
- Sin datos publicados sobre sesgos demográficos o dialectales específicos del coreano.
- Requiere audio de entrada a 16 kHz mono; es necesario remuestrear con herramientas como ffmpeg.
- No soporta tool calling, agentes ni razonamiento multi-paso; su único cometido es la transcripción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/moonshine-tiny-ko-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ko
- Commit del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ko/commit/80995f0
- Paper (Flavors of Moonshine): https://huggingface.co/papers/2509.02523
- Paper (Model Cards for Model Reporting): https://arxiv.org/abs/1810.03993
- Codigo Moonshine AI: https://github.com/moonshine-ai/moonshine
- Instalacion Useful Sensors: https://github.com/usefulsensors/moonshine/blob/main/README.md
- Licencia: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentacion de transcribe.cpp para Moonshine: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Commit de validacion transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
