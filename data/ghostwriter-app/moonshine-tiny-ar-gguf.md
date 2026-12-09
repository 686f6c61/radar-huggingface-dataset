# ghostwriter-app/moonshine-tiny-ar-gguf

## Resumen

moonshine-tiny-ar-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) UsefulSensors/moonshine-tiny-ar, publicada por el usuario ghostwriter-app para su uso con el motor de inferencia transcribe.cpp. Se trata de la variante en árabe de la familia Moonshine, un conjunto de modelos ASR minúsculos y especializados por idioma diseñados por Moonshine AI (anteriormente Useful Sensors) para ejecutarse en dispositivos de borde (edge devices). El modelo resuelve el problema de la transcripción de voz a texto en árabe con un consumo de recursos muy reducido.

La arquitectura es un transformer encoder-decoder de 27.092.736 parámetros (aproximadamente 27M), que consume PCM crudo a 16 kHz mediante un stem de tres capas Conv1d, sin STFT ni banco de filtros mel, y emite únicamente la transcripción. Es un modelo monolingüe (árabe) sin traducción, sin detección de idioma y sin marcas de tiempo. El repositorio ocupa 0,2 GB e incluye tres cuantizaciones: F32 (110 MB), F16 (59 MB) y Q8_0 (35 MB).

Su relevancia radica en que permite transcripción en árabe en hardware muy modesto, incluyendo CPUs y GPUs integradas, con un WER de referencia del 26,70 % en el split completo de FLEURS árabe (428 enunciados) para la cuantización Q8_0. Es una pieza útil para aplicaciones de dictado, subtitulado en local o asistentes de voz que deban funcionar sin conexión y con presupuesto de memoria mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con stem Conv1d de 3 capas (sin STFT ni mel) |
| Parametros totales | 27.092.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, sin ventana de contexto de texto declarada) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | Árabe (ar) únicamente |
| Licencia | Moonshine AI Community License (moonshine-community-license) |
| Formato de pesos | GGUF |
| Entrada de audio | PCM crudo a 16 kHz, mono |
| Salida | Solo transcripción (sin timestamps, sin traducción, sin detección de idioma) |
| Streaming | No |
| Librería | transcribe.cpp |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine: un transformer encoder-decoder de 27M de parámetros que procesa audio PCM crudo a 16 kHz a través de un stem de tres capas Conv1d, prescindiendo de la transformada de Fourier de corto plazo (STFT) y del banco de filtros mel que usan otros sistemas ASR como Whisper. Esta elección reduce el coste computacional y la latencia, y permite que el modelo funcione en dispositivos de borde. La decodificación se realiza con ajustes voraces (greedy, num_beams=1, max_length=192), coincidiendo con la generation_config original.

Los detalles concretos del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card remite al paper "Flavors of Moonshine: Tiny Specialized ASR Models for Edge Devices" (arXiv:2509.02523) para más información sobre el proceso de entrenamiento y evaluación. Esta conversión GGUF se portó desde el commit upstream 99e7fee (fijado el 2026-05-12) y se validó contra la referencia de Transformers en el commit 90bf720 de transcribe.cpp.

## Capacidades

- Transcripción de voz a texto en árabe a partir de audio PCM de 16 kHz mono.
- Procesamiento de audio sin STFT ni banco de filtros mel, lo que simplifica el preprocesado.
- Inferencia en CPU y en GPU integrada (Metal en Apple Silicon, Vulkan en AMD).
- Ejecución en dispositivos de borde gracias a su tamaño reducido (35 MB en Q8_0).
- No soporta traducción, detección de idioma ni marcas de tiempo.
- No soporta streaming (streaming: false).
- No dispone de tool calling, function calling ni capacidades de agente.
- No es un modelo multimodal más allá del audio de entrada; no procesa visión ni texto como entrada.

## Casos de uso

- Dictado por voz en árabe en aplicaciones de escritorio o móviles: el modelo transcribe audio PCM de 16 kHz en local con un consumo de memoria mínimo (35 MB en Q8_0), lo que permite integrarlo en apps sin depender de servicios en la nube.
- Subtitulado offline de grabaciones en árabe: dado que no genera timestamps, se usaría para producir el texto completo de un archivo de audio y sincronizarlo posteriormente con herramientas externas de alineación.
- Asistentes de voz embebidos en dispositivos con recursos limitados: su arquitectura de 27M de parámetros y su soporte de CPU y GPU integrada lo hacen adecuado para Raspberry Pi, portátiles modestos o sistemas empotrados.
- Transcripción de reuniones o notas de voz en árabe para su posterior procesamiento: el texto generado puede alimentar pipelines de resumen o búsqueda, siempre que se acepte el WER de referencia del 26,70 % en FLEURS.
- Herramientas de accesibilidad para hablantes de árabe: conversión de voz a texto en tiempo no real para personas con dificultades de escritura, ejecutándose íntegramente en el dispositivo.
- Investigación en ASR de bajo coste: sirve como referencia ligera para comparar técnicas de cuantización (F32, F16, Q8_0) y su impacto en el WER en árabe.
- Procesamiento por lotes de archivos de audio en árabe en servidores sin GPU: con el backend CPU de transcribe.cpp se pueden transcribir lotes de WAV de 16 kHz sin necesidad de acelerador hardware.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 | Referencia Transformers F32 |
|---|---|---|---|---|
| WER FLEURS árabe (428 enunciados) | 27,11 % | 27,11 % | 26,70 % | 27,13 % |

| Métrica de velocidad (RTF) | CPU | Metal | Vulkan |
|---|---|---|---|
| Apple M4 Max | 88,15 | 67,38 | no disponible |
| AMD Ryzen 4750U | 19,72 | no disponible | 29,57 |

Los valores de RTF (real-time factor) indican la relación entre tiempo de proceso y tiempo de audio; los datos disponibles no permiten interpretar la dirección de la métrica con certeza, por lo que se presentan tal cual los publica el autor. Las cifras de WER de F32 y F16 coinciden con la referencia de Transformers dentro del ruido de los intervalos de confianza bootstrap; Q8_0 introduce una deriva adicional pequeña respecto a F16 (típicamente dentro de 0,1 puntos porcentuales).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones; Q8_0 ocupa 35 MB de pesos, F16 59 MB y F32 110 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU integrada. Se ha validado en Apple M4 Max (Metal) y AMD Ryzen 4750U (Vulkan).
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU Intel/AMD, y también en dispositivos de borde.
- Opciones de despliegue: transcribe.cpp (compilación con CMake y binario transcribe-cli). No se mencionan otros motores como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: los valores RTF publicados son 88,15 (CPU) y 67,38 (Metal) en M4 Max, y 19,72 (CPU) y 29,57 (Vulkan) en Ryzen 4750U; la interpretación exacta de estas cifras no está detallada en la información disponible.
- El audio de entrada debe convertirse previamente a WAV mono de 16 kHz (por ejemplo, con ffmpeg).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER FLEURS ar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-tiny-ar-gguf | 27M | no aplica (ASR) | 26,70 % (Q8_0) | Moonshine AI Community License | GGUF para transcribe.cpp |
| Whisper tiny (OpenAI) | 39M | no aplica (ASR) | no disponible en la información | MIT | Múltiples formatos (Transformers, whisper.cpp, GGML) |
| Whisper base (OpenAI) | 74M | no aplica (ASR) | no disponible en la información | MIT | Múltiples formatos |

La información proporcionada no incluye resultados de WER en árabe para Whisper tiny o base, por lo que la comparación cuantitativa no está disponible. La diferencia principal frente a Whisper es la licencia: Moonshine AI Community License restringe el uso comercial, mientras que Whisper es MIT. Moonshine prescinde de STFT y banco mel, lo que simplifica el pipeline, y su tamaño es menor.

## Limitaciones y advertencias

- El WER en árabe es elevado (26,70 % en FLEURS), lo que limita su uso en producción donde se requiera alta precisión.
- Modelo monolingüe: solo transcribe árabe; no detecta idioma ni traduce.
- No genera marcas de tiempo, lo que complica el subtitulado sincronizado.
- No soporta streaming; solo procesa audio completo.
- Licencia restrictiva: uso gratuito solo para investigación y fines no comerciales. El uso comercial requiere registro con Moonshine AI y está limitado a organizaciones con ingresos anuales inferiores a 1 millón de dólares estadounidenses.
- Riesgo de alucinación y errores en audio con ruido, acentos no estándar o vocabulario técnico, inherente a los modelos ASR.
- Sesgos potenciales derivados de los datos de entrenamiento, cuya composición no está disponible.
- Requiere audio de entrada en PCM de 16 kHz mono; no acepta otros formatos directamente.
- Solo disponible para transcribe.cpp; no hay soporte documentado en otros motores de inferencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-tiny-ar-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ar
- Paper "Flavors of Moonshine: Tiny Specialized ASR Models for Edge Devices": https://huggingface.co/papers/2509.02523
- Código de Moonshine AI: https://github.com/moonshine-ai/moonshine
- Licencia Moonshine AI: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentación de modelos en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Commit upstream del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ar/commit/99e7fee
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Paper "Model Cards for Model Reporting": https://arxiv.org/abs/1810.03993
