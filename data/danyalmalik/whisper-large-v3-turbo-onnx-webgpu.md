# danyalmalik/Whisper-Large-v3-Turbo-ONNX-WebGPU

## Resumen

Whisper-Large-v3-Turbo-ONNX-WebGPU es una exportación a ONNX del modelo de reconocimiento automático del habla Whisper Large v3 Turbo de OpenAI, preparada por el desarrollador danyalmalik para su ejecución en navegador web mediante el backend WebGPU de ONNX Runtime Web. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos y grafo computacional orientada a inferencia ligera en el cliente, con cuantización agresiva (4 bits en capas lineales y embeddings, 8 bits en las convoluciones de entrada del encoder).

El modelo base, Whisper Large v3 Turbo, es un transformer encoder-decoder especializado en transcripción de audio de 16 kHz en 99 idiomas, con una arquitectura reducida respecto a Whisper Large v3 (menos capas en el decoder) para acelerar la inferencia manteniendo calidad. Esta versión ONNX divide el grafo en un encoder que precalcula las claves y valores de cross-attention de todas las capas del decoder (una vez por cada 30 segundos de audio) y un decoder por pasos con caché key-value, lo que permite decodificación incremental eficiente.

La relevancia de esta ficha radica en su orientación a despliegue web sin servidor: el paquete completo ocupa 0,6 GB y está pensado para ejecutarse íntegramente en el navegador del usuario a través de WebGPU, lo que habilita transcripción privada y de baja latencia sin enviar audio a un backend. El autor declara una tasa de error de palabras (WER) del 3,2 % en 73 clips de validación de LibriSpeech, idéntica al modelo original en float32 con transformers, aunque con salidas no idénticas bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo), exportado a grafos ONNX separados (encoder + decoder con caché KV) |
| Parametros totales | no disponible (el modelo base Whisper Large v3 Turbo tiene 809 M parámetros; el repo pesa 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s (3000 frames log-mel); sin contexto de texto adicional |
| Tipos de cuantizacion | 4 bits (round-to-nearest, simétrico, bloques de 32) en capas lineales y embedding de tokens; 8 bits en las dos convoluciones de entrada del encoder; sin calibración |
| Idiomas soportados | 99 idiomas (heredados de Whisper Large v3 Turbo) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`), más `tokenizer.json`, `tokenizer_config.json`, `generation_config.json`, `config.json`, `preprocessor_config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Large v3 Turbo de OpenAI: un transformer encoder-decoder con atención estándar, entrenado por OpenAI sobre audio débilmente supervisado y datos de transcripción multilingües. Esta exportación no reentrena el modelo; únicamente reestructura el grafo. El encoder procesa el log-mel de 30 segundos (`[1, mels, 3000]`) y emite, además del estado oculto, las claves y valores de cross-attention (`cross_key.{i}`, `cross_value.{i}` con forma `[1, heads, 1500, 64]`) para cada capa del decoder, calculadas una sola vez por ventana de audio.

El decoder opera paso a paso con caché key-value explícito (`past_key.{i}` / `past_value.{i}` → `present_key.{i}` / `present_value.{i}`), sin usar las clases de caché de transformers dentro del grafo. La decodificación es greedy, replicando el comportamiento de `generate` de transformers: token `<|startoftranscript|>`, selección de idioma, `<|transcribe|>`, `<|notimestamps|>`, y generación token a token hasta `<|endoftext|>`, aplicando `suppress_tokens` y `begin_suppress_tokens` definidos en `generation_config.json`. La cuantización se aplicó sin calibración (round-to-nearest simétrico en bloques de 32), lo que simplifica el proceso pero introduce desviaciones respecto al modelo original. En float32 los transcripts coinciden exactamente con transformers; en la versión cuantizada son cercanos pero no idénticos.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio de 16 kHz, en ventanas de 30 segundos.
- Transcripción en 99 idiomas, con detección automática de idioma a partir de los logits del token `<|startoftranscript|>`.
- Detección de ausencia de habla (probabilidad de no-speech) para filtrar segmentos silenciosos.
- Decodificación greedy sin timestamps (`<|notimestamps|>`), orientada a transcripción de texto plano.
- Inferencia en navegador mediante ONNX Runtime Web y WebGPU, o en CPU con ONNX Runtime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo; solo entrada de audio y salida de texto.

## Casos de uso

- Transcripción en el navegador con privacidad por diseño: el audio nunca sale del dispositivo del usuario, ya que el modelo se ejecuta vía WebGPU en el cliente. Adecuado para aplicaciones de dictado o notas de voz en webs públicas.
- Subtitulado de reuniones o clases en vivo: procesando ventanas de 30 segundos de forma incremental, el modelo puede generar transcripciones en tiempo casi real sin infraestructura de servidor.
- Herramientas de accesibilidad web: integrar transcripción de audio en páginas para usuarios con discapacidad auditiva, aprovechando que el paquete de 0,6 GB puede servirse desde CDN y ejecutarse localmente.
- Procesamiento por lotes en el edge: despliegue en dispositivos con GPU integrada o navegadores modernos para transcribir archivos de audio sin coste de API ni dependencia de la nube.
- Aplicaciones de investigación en ASR multilingüe: evaluación de Whisper Turbo cuantizado en entornos web, comparando WER frente a la versión float32 en distintos idiomas.
- Transcripción offline en aplicaciones de escritorio basadas en Electron o Tauri: el grafo ONNX puede ejecutarse con ONNX Runtime nativo sin necesidad de GPU dedicada, usando el mismo paquete de pesos.

## Benchmarks y rendimiento

| Benchmark | Modelo original (transformers, float32) | Esta exportación (ONNX Runtime, CPU / WebGPU) |
|---|---|---|
| WER en 73 clips de validación de LibriSpeech (greedy, normalizador inglés de Whisper) | 3,2 % | 3,2 % |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 0,6 GB, por lo que la memoria de trabajo en GPU debería situarse en el entorno de 1-2 GB según el backend y el tamaño de lote.
- GPU recomendadas: cualquier GPU compatible con WebGPU en navegador (Chrome con soporte WebGPU); en servidor, GPU con soporte de ONNX Runtime (por ejemplo, A100, H100, RTX 4090) aunque el modelo está optimizado para inferencia ligera.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (navegador), ONNX Runtime nativo (CPU/GPU), y el runtime de Quick Inference (`qi-runtime`) del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo reporta paridad de WER entre CPU y Chrome con WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Whisper-Large-v3-Turbo-ONNX-WebGPU (este) | no disponible (base 809 M) | 30 s por ventana | 99 | MIT | ONNX, WebGPU / CPU |
| openai/whisper-large-v3-turbo | 809 M | 30 s por ventana | 99 | MIT | safetensors / PyTorch |
| openai/whisper-large-v3 | 1,55 B | 30 s por ventana | 99 | MIT | safetensors / PyTorch |
| openai/whisper-small | 244 M | 30 s por ventana | 99 | MIT | safetensors / PyTorch |

La comparativa se limita a la familia Whisper, ya que la información disponible no incluye otros modelos ASR comparables. La ventaja de esta exportación es el despliegue en navegador y el tamaño reducido (0,6 GB) frente a los pesos originales en float32; la desventaja es la pérdida de fidelidad bit a bit por la cuantización sin calibración.

## Limitaciones y advertencias

- La cuantización sin calibración (4 bits en capas lineales y embeddings, 8 bits en convoluciones) produce salidas cercanas pero no idénticas al modelo original; puede degradar la calidad en idiomas o acentos poco representados.
- El WER reportado (3,2 %) se midió solo en 73 clips de LibriSpeech en inglés; no hay evidencia publicada sobre el rendimiento en otros idiomas ni en audio con ruido, acentos o dominios específicos.
- Ventana de audio fija de 30 segundos: audios más largos requieren segmentación manual y gestión de solapamientos, lo que puede introducir errores en las fronteras.
- Decodificación greedy sin timestamps: no apta para aplicaciones que requieran alineación temporal precisa palabra a palabra.
- No soporta tool calling, agentes ni razonamiento; es exclusivamente un modelo ASR.
- Licencia MIT heredada del modelo base, lo que permite uso comercial, pero el autor advierte que los archivos son modificados y sus salidas difieren de las originales.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrado; conviene auditar los grafos antes de usarlos en producción.
- Dependencia de WebGPU: el soporte varía entre navegadores y versiones; en entornos sin WebGPU se recurre a CPU, con latencia potencialmente mayor (no cuantificada en la información disponible).

## Enlaces

- Hugging Face: https://huggingface.co/danyalmalik/Whisper-Large-v3-Turbo-ONNX-WebGPU
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio del runtime: https://github.com/mdanyalmalik/qi-runtime
- Repositorio de Quick Inference: https://github.com/mdanyalmalik/quick-inf
