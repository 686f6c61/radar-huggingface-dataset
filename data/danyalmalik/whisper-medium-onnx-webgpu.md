# danyalmalik/Whisper-Medium-ONNX-WebGPU

## Resumen

Whisper-Medium-ONNX-WebGPU es una exportación a formato ONNX del modelo de reconocimiento automático del habla Whisper Medium de OpenAI, adaptada para ejecutarse directamente en el navegador mediante el backend WebGPU de ONNX Runtime Web. El autor, danyalmalik, lo publica como parte del ecosistema Quick Inference, una herramienta de inferencia en cliente que permite transcribir audio sin enviar datos a un servidor. El modelo base, Whisper Medium, es un transformer encoder-decoder con aproximadamente 769 millones de parámetros entrenado por OpenAI para transcripción multilingüe.

La modificación principal consiste en reestructurar el grafo: el encoder calcula también las claves y valores de atención cruzada de todas las capas del decoder una sola vez por cada ventana de 30 segundos de audio, y el decoder se ejecuta paso a paso con caché de clave-valor. Esto reduce el coste computacional por token generado, algo crítico en un entorno de navegador donde los recursos son limitados. Además, los pesos se han cuantizado sin calibración (redondeo al más cercano, simétrico, en bloques de 32): 4 bits para capas lineales y embedding de tokens, 8 bits para las dos convoluciones de entrada del encoder.

El resultado es un paquete de 0,5 GB que mantiene una tasa de error de palabra del 4,7 % en 73 clips de validación de LibriSpeech, idéntica a la del modelo original en float32 con transformers. Es relevante porque demuestra que es posible ejecutar un modelo de reconocimiento de voz de tamaño medio íntegramente en el navegador con calidad prácticamente equivalente a la inferencia en servidor, lo que habilita aplicaciones de transcripción privadas y de baja latencia sin infraestructura backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX con encoder y decoder separados y caché KV |
| Parametros totales | Aproximadamente 769 millones (modelo base Whisper Medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (3000 frames de log-mel); el decoder genera hasta 448 tokens por ventana |
| Tipos de cuantizacion | 4 bits en capas lineales y embedding de tokens; 8 bits en las dos convoluciones de entrada del encoder (sin calibración, simétrico, bloques de 32) |
| Idiomas soportados | 99 idiomas según la model card (heredados de Whisper Medium); la ficha de Hugging Face no lista idiomas explícitamente |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx); tokenizer y configuración en JSON |

## Arquitectura y entrenamiento

El modelo base es Whisper Medium de OpenAI, un transformer encoder-decoder entrenado con aprendizaje supervisado sobre pares audio-texto a gran escala y con datos multilingües. La arquitectura procesa audio convertido a espectrogramas log-mel de 80 canales (3000 frames para 30 segundos a 16 kHz) y genera texto de forma autorregresiva con tokens especiales de idioma, tarea y marcas de tiempo. El entrenamiento original de Whisper incluyó una mezcla de datos de reconocimiento y traducción de voz, con un componente de predicción de marcas de tiempo y detección de actividad de voz.

La exportación de danyalmalik introduce dos cambios técnicos. Primero, el encoder produce, además de las representaciones ocultas, las claves y valores de atención cruzada de cada capa del decoder, calculadas una vez por ventana de audio. Segundo, el decoder se implementa como un paso con caché de clave-valor explícito (past_key/past_value y present_key/present_value), sin usar las clases de caché de transformers dentro del grafo. En float32 las transcripciones coinciden exactamente con las de transformers. La cuantización se aplica sin calibración, con redondeo al más cercano y simétrico en bloques de 32, lo que simplifica el proceso pero puede introducir pequeñas desviaciones respecto al original. No se dispone de información sobre el dataset de entrenamiento original más allá de lo publicado por OpenAI para Whisper Medium.

## Capacidades

- Reconocimiento automático del habla: transcripción de audio de 16 kHz en ventanas de 30 segundos.
- Multilingüismo: soporte de 99 idiomas según la model card, con detección automática del idioma a partir de los logits del token de inicio.
- Traducción de voz a texto: el modelo base Whisper soporta la tarea de traducción al inglés, aunque la model card no detalla su uso en esta exportación.
- Detección de actividad de voz: el token de inicio proporciona una probabilidad de no-habla que permite filtrar segmentos silenciosos.
- Decodificación greedy con supresión de tokens: se aplican suppress_tokens y begin_suppress_tokens desde generation_config.json.
- Ejecución en navegador: inferencia en cliente con ONNX Runtime Web y backend WebGPU, sin necesidad de servidor.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio de entrada más allá del audio, ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones en el navegador: una aplicación web puede capturar audio del micrófono, trocearlo en ventanas de 30 segundos y transcribirlo localmente con WebGPU, evitando enviar conversaciones confidenciales a un servidor. El tamaño de 0,5 GB es asumible como descarga inicial.
- Subtitulado de vídeos en tiempo casi real: el encoder calcula las claves y valores una vez por ventana y el decoder genera tokens con caché, lo que reduce la latencia por token y permite generar subtítulos en directo en el cliente.
- Herramienta de accesibilidad para personas con discapacidad auditiva: transcripción de audio ambiente o de llamadas directamente en el navegador, sin dependencia de servicios externos y con la privacidad que ello implica.
- Dictado por voz en editores web: integración en aplicaciones de escritura o toma de notas que necesitan transcripción multilingüe sin backend, aprovechando los 99 idiomas del modelo base.
- Transcripción de archivos de audio subidos por el usuario: procesamiento por lotes en el cliente de grabaciones de hasta 30 segundos por ventana, útil en herramientas de periodismo o investigación que manejan material sensible.
- Filtrado y moderación de audio en el navegador: uso de la probabilidad de no-habla y de la transcripción para detectar contenido o clasificar segmentos antes de enviarlos a un servicio de moderación.
- Prototipado y demos educativas: ejemplo de despliegue de un modelo ASR de tamaño medio en WebGPU, útil para investigadores que quieran experimentar con inferencia en cliente sin montar infraestructura.

## Benchmarks y rendimiento

| Modelo | Conjunto de evaluación | Métrica | Resultado |
|---|---|---|---|
| Whisper Medium original (transformers, float32) | 73 clips de validación de LibriSpeech | Word error rate (greedy, normalizador inglés de Whisper) | 4,7 % |
| Whisper-Medium-ONNX-WebGPU (ONNX Runtime, CPU) | 73 clips de validación de LibriSpeech | Word error rate (greedy, normalizador inglés de Whisper) | 4,7 % |
| Whisper-Medium-ONNX-WebGPU (Chrome, WebGPU) | 73 clips de validación de LibriSpeech | Word error rate (greedy, normalizador inglés de Whisper) | 4,7 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es de reconocimiento de voz y no de generación de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,5 GB en disco con la cuantización aplicada; en ejecución, el consumo de memoria gráfica depende del backend y del navegador, pero se sitúa en el rango de 1 a 2 GB incluyendo buffers intermedios y caché KV.
- GPU recomendadas: cualquier GPU con soporte de WebGPU en el navegador (Chrome, Edge). En servidor, se puede ejecutar con ONNX Runtime en CPU o GPU; no se especifican modelos concretos como A100 o H100.
- Cabe en GPU de consumo: sí, siempre que el navegador exponga WebGPU. Funciona en CPU mediante ONNX Runtime, según los resultados reportados.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (principal), ONNX Runtime en CPU, y el runtime qi-runtime del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles de forma numérica. La model card indica que la decodificación es greedy y que el encoder calcula las claves y valores una vez por ventana de 30 segundos, lo que reduce el coste por token, pero no se aportan cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Medium-ONNX-WebGPU | ~769 M | Ventanas de 30 s de audio | ONNX cuantizado (4/8 bits) | Apache 2.0 | Hugging Face |
| openai/whisper-medium | ~769 M | Ventanas de 30 s de audio | PyTorch (safetensors/bin) | Apache 2.0 | Hugging Face |
| Whisper Small (referencia de menor tamaño) | ~244 M | Ventanas de 30 s de audio | PyTorch | Apache 2.0 | Hugging Face |
| Whisper Large-v3 (referencia de mayor tamaño) | ~1550 M | Ventanas de 30 s de audio | PyTorch | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la familia Whisper porque no se dispone de datos de otros modelos ASR en la información proporcionada. La ventaja diferencial de esta exportación es el formato ONNX cuantizado y la ejecución en navegador con WebGPU, manteniendo el mismo WER que el original en la evaluación reportada.

## Limitaciones y advertencias

- La cuantización sin calibración puede introducir desviaciones respecto al modelo original en dominios distintos de LibriSpeech; la model card solo reporta una evaluación en inglés.
- El modelo base Whisper Medium tiene sesgos conocidos hacia determinados acentos, variedades dialectales y condiciones acústicas, que se heredan en esta exportación.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos con ruido, silencio o audio no verbal; la probabilidad de no-habla ayuda a mitigarlo, pero no lo elimina.
- Limitación de contexto: cada ventana cubre 30 segundos de audio; audios más largos requieren troceado y gestión manual de solapamientos.
- La ficha de Hugging Face no lista idiomas explícitamente; los 99 idiomas provienen de la model card del autor y del modelo base, pero no se han validado en esta exportación.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo original de OpenAI.
- Dependencia de WebGPU: la ejecución en navegador requiere un navegador compatible; en entornos sin WebGPU se degrada a CPU con mayor latencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se proporcionan métricas de latencia ni throughput, lo que dificulta estimar el rendimiento en despliegues reales.

## Enlaces

- Hugging Face: https://huggingface.co/danyalmalik/Whisper-Medium-ONNX-WebGPU
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio qi-runtime: https://github.com/mdanyalmalik/qi-runtime
- Repositorio Quick Inference: https://github.com/mdanyalmalik/quick-inf
