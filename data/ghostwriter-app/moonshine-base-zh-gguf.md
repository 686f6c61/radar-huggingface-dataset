# ghostwriter-app/moonshine-base-zh-gguf

## Resumen

moonshine-base-zh-gguf es una conversión al formato GGUF del modelo de reconocimiento automático de voz (ASR) UsefulSensors/moonshine-base-zh, publicada por el usuario ghostwriter-app para su uso con la librería transcribe.cpp. Se trata de un modelo encoder-decoder transformer de 61.513.920 parámetros (aproximadamente 62 millones) especializado en transcripción de mandarín (zh), derivado de la familia Moonshine de Moonshine AI y ajustado por UsefulSensors. Esta conversión concreta no aporta pesos nuevos: reproduce fielmente el modelo base en tres cuantizaciones (F32, F16 y Q8_0) validadas numéricamente contra la referencia de Transformers.

El interés de esta ficha reside en su perfil de despliegue: es un modelo de voz extremadamente ligero (77 MB en Q8_0) que consume PCM crudo a 16 kHz sin STFT ni banco de filtros mel, gracias a un stem de tres capas Conv1d. Esto permite ejecutar transcripción de mandarín en CPU, Metal o Vulkan con latencias muy bajas, algo poco habitual en modelos ASR de calidad razonable. El modelo solo emite transcripción: no traduce, no detecta idioma y no genera marcas de tiempo.

La relevancia actual es doble. Por un lado, demuestra que la inferencia ASR de calidad media puede caber en dispositivos de gama baja. Por otro, su licencia (Moonshine AI Community License) es restrictiva para uso comercial, lo que conviene evaluar antes de integrarlo en producto. La conversión está anclada al commit 1df4f95 del modelo base (fijado el 2026-05-12) y validada contra transcribe.cpp en el commit 90bf720.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con stem Conv1d de 3 capas (sin STFT ni mel filterbank) |
| Parametros totales | 61.513.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_length de generación: 192 tokens) |
| Tipos de cuantizacion | F32 (248 MB), F16 (132 MB), Q8_0 (77 MB) |
| Idiomas soportados | chino mandarín (zh) únicamente |
| Licencia | Moonshine AI Community License (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Entrada de audio | PCM crudo mono a 16 kHz |
| Salida | solo transcripción (sin timestamps, sin traducción, sin detección de idioma) |
| Streaming | no |
| Librería | transcribe.cpp |
| Tamaño del repo | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder de 62 millones de parámetros, la misma que moonshine-base. La particularidad técnica es que el encoder consume directamente PCM crudo a 16 kHz a través de un stem de tres capas Conv1d, prescindiendo del cálculo de STFT y del banco de filtros mel que emplean la mayoría de modelos ASR (Whisper incluido). Esto reduce el preprocesado y el coste computacional asociado, y explica en parte los reducidos requisitos de hardware.

El modelo base fue ajustado por UsefulSensors sobre moonshine-base para mandarín, con salida limitada a transcripción. La model card original de UsefulSensors está mayoritariamente sin rellenar (campos "More Information Needed"), por lo que no se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La decodificación se realiza con ajustes voraces (greedy, num_beams=1, max_length=192), coherentes con el generation_config del modelo base. La conversión a GGUF fue validada numéricamente contra MoonshineForConditionalGeneration en fp32 sobre MPS, con una CER de referencia del 16,61 % en FLEURS zh.

## Capacidades

- Transcripción de voz en mandarín (zh) a texto, con salida únicamente de transcripción.
- Procesamiento de audio PCM crudo mono a 16 kHz, sin necesidad de calcular características espectrales previas.
- Inferencia en CPU, Metal (Apple Silicon) y Vulkan, según los datos de rendimiento publicados.
- Cuantización agresiva hasta Q8_0 (77 MB) con degradación mínima de precisión (CER 17,79 % frente a 16,65 % en F16).
- No soporta traducción, detección de idioma, marcas de tiempo ni streaming.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es un modelo ASR puro.
- No soporta visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo en Q8_0 ocupa 77 MB y puede ejecutarse en CPU o Metal, lo que permite transcribir grabaciones de mandarín en el propio dispositivo sin enviar audio a la nube.
- Subtitulado offline de contenido en mandarín: dado que no genera timestamps, se usaría para producir el texto completo de un archivo y segmentarlo a posteriori con herramientas externas de alineación; adecuado para archivos ya convertidos a WAV 16 kHz mono.
- Preprocesado de corpus de audio para pipelines de NLP: transcripción masiva de grabaciones en mandarín con bajo coste computacional, aprovechando el throughput medido (RTF de 18,29 en CPU Ryzen 4750U y 68,72 en CPU M4 Max).
- Asistentes de voz embebidos en dispositivos con recursos limitados: el reducido tamaño y la ausencia de preprocesado espectral simplifican la integración en firmware o aplicaciones de escritorio.
- Investigación en ASR de bajos recursos: sirve como línea base ligera para comparar técnicas de cuantización o de adaptación al mandarín, con métricas CER reproducibles sobre FLEURS zh.
- Transcripción en entornos sin conectividad: al ser un modelo local de pequeño tamaño, encaja en escenarios de privacidad o redes aisladas donde no se puede depender de APIs externas.
- Evaluación de la librería transcribe.cpp: la conversión incluye validación numérica contra Transformers, por lo que es útil como caso de prueba de la implementación C++ en distintas plataformas.

## Benchmarks y rendimiento

CER sobre el split completo de FLEURS zh (945 enunciados), con decodificación voraz y max_length=192:

| Cuantizacion | Tamano | CER FLEURS zh |
|---|---:|---:|
| F32 | 248 MB | 16,65 % |
| F16 | 132 MB | 16,65 % |
| Q8_0 | 77 MB | 17,79 % |
| Referencia Transformers F32 (MPS) | no aplica | 16,61 % |

Rendimiento en tiempo real (RTF, menor es mejor), según la model card:

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 68,72 |
| Apple M4 Max | Metal | 66,93 |
| AMD Ryzen 4750U | CPU | 18,29 |
| AMD Ryzen 4750U | Vulkan | 28,02 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones; F32 requiere unos 248 MB de pesos más overhead de activaciones, F16 unos 132 MB y Q8_0 unos 77 MB.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan; no requiere A100 ni H100. El modelo está pensado para ejecución en CPU y aceleradores integrados.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en dispositivos de gama baja; el cuello de botella es más la CPU que la memoria.
- Opciones de despliegue: transcribe.cpp (librería nativa con CLI transcribe-cli); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato ASR.
- Latencia y throughput: RTF de 18,29 (CPU Ryzen 4750U), 28,02 (Vulkan en Ryzen 4750U), 68,72 (CPU M4 Max) y 66,93 (Metal en M4 Max). Un RTF mayor indica mayor velocidad relativa; conviene interpretar estos valores según la metodología de la model card.
- Preprocesado: el audio debe convertirse previamente a WAV mono 16 kHz (por ejemplo, con `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Formato |
|---|---:|---|---|---|---|
| moonshine-base-zh-gguf | 61,5 M | zh | PCM 16 kHz, max_length 192 | Moonshine AI Community License | GGUF |
| moonshine-base (original) | ~62 M | en | PCM 16 kHz | MIT (modelos en inglés y streaming) | safetensors |
| Whisper small | ~244 M | multilingüe | audio 16 kHz con mel | MIT | safetensors, GGUF, etc. |
| Whisper base | ~74 M | multilingüe | audio 16 kHz con mel | MIT | safetensors, GGUF, etc. |

La comparación con Whisper base y small es la más directa por tamaño: moonshine-base-zh es más pequeño que Whisper small y similar a Whisper base, pero está especializado en mandarín y carece de detección de idioma y timestamps. La licencia es el principal diferencial negativo frente a Whisper, que es MIT. No se dispone de datos de CER comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Moonshine AI Community License permite uso gratuito solo para investigación y uso no comercial; el uso comercial requiere registro con Moonshine AI y está limitado a organizaciones con ingresos anuales inferiores a 1 millón de dólares.
- Modelo monolingüe: solo transcribe mandarín; no detecta idioma ni traduce, por lo que audio en otros idiomas producirá salidas incorrectas o vacías.
- Sin marcas de tiempo ni streaming: no apto para subtitulado en tiempo real ni para alineación temporal directa.
- Riesgo de errores de transcripción: la CER publicada en FLEURS zh es de 16,65 % en F16 y 17,79 % en Q8_0, lo que implica una tasa de error considerable para producción sensible (dominio legal, médico o financiero).
- Cuantización Q8_0: introduce una deriva adicional de aproximadamente 0,1 puntos porcentuales respecto a F16, aceptable en la mayoría de casos pero a tener en cuenta en evaluaciones estrictas.
- Documentación upstream incompleta: la model card de UsefulSensors no detalla datos de entrenamiento, composición del dataset ni sesgos conocidos, lo que dificulta evaluar su comportamiento en dominios específicos.
- Sin datos sobre sesgos: no se han publicado análisis de sesgo demográfico, acento o dialecto para esta variante.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: la conversión es reciente y no cuenta con validación de la comunidad.
- Dependencia de transcribe.cpp: el formato GGUF está pensado para esa librería; no es directamente compatible con llama.cpp ni con otras herramientas de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-base-zh-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-zh
- Commit del modelo base: https://huggingface.co/UsefulSensors/moonshine-base-zh/commit/1df4f95
- Librería transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Documentación de modelos Moonshine en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Licencia Moonshine AI: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- Descarga F32: https://huggingface.co/handy-computer/moonshine-base-zh-gguf/resolve/main/moonshine-base-zh-F32.gguf
- Descarga F16: https://huggingface.co/handy-computer/moonshine-base-zh-gguf/resolve/main/moonshine-base-zh-F16.gguf
- Descarga Q8_0: https://huggingface.co/handy-computer/moonshine-base-zh-gguf/resolve/main/moonshine-base-zh-Q8_0.gguf
- Aviso de licencia en el repo: https://huggingface.co/handy-computer/moonshine-base-zh-gguf/blob/main/LICENSE
- NOTICE del repo: https://huggingface.co/handy-computer/moonshine-base-zh-gguf/blob/main/NOTICE
