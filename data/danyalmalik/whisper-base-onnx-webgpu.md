# danyalmalik/Whisper-Base-ONNX-WebGPU

## Resumen

Whisper-Base-ONNX-WebGPU es una exportación a ONNX del modelo de reconocimiento automático del habla Whisper Base de OpenAI, empaquetada específicamente para su ejecución en navegador web mediante el backend WebGPU de ONNX Runtime Web. El autor, danyalmalik, lo publica como parte de su proyecto Quick Inference, una herramienta de inferencia que corre modelos directamente en el cliente. El repositorio contiene únicamente los grafos ONNX y los ficheros de configuración y tokenizador, sin pesos en formato transformers.

El modelo resuelve el problema de ejecutar ASR de calidad en el navegador sin depender de servidores: recibe audio de 16 kHz y devuelve texto en 99 idiomas. Para ello, el autor ha reestructurado el grafo original en dos piezas: un encoder que calcula de una vez las claves y valores de cross-attention de todas las capas del decoder (una vez por cada 30 segundos de audio) y un decoder con caché de clave-valor que genera token a token. Esta separación reduce el coste computacional por paso de decodificación.

La relevancia es práctica: permite transcripción local en el cliente con una ventana de 30 segundos por bloque, cuantización de 8 bits en las capas lineales y un tamaño de repositorio de 0,2 GB, lo que lo hace viable para aplicaciones web que necesitan privacidad o funcionamiento sin conectividad. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base) exportado a ONNX; encoder con cross-attention precalculada y decoder con caché KV |
| Parametros totales | no disponible (Whisper Base tiene aproximadamente 74 millones, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por bloque (3000 frames de log-mel), sin contexto de texto adicional |
| Tipos de cuantizacion | 8 bits simetrica por bloques de 32 sin calibracion (capas lineales y las dos convoluciones de entrada del encoder); embedding de tokens en float32 |
| Idiomas soportados | 99 idiomas (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx), tokenizer.json, config.json, generation_config.json, preprocessor_config.json |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Base de OpenAI, un transformer encoder-decoder entrenado para ASR multilingüe. La exportación divide el modelo en dos grafos ONNX: `encoder.onnx` procesa el log-mel de 30 segundos y produce las claves y valores de cross-attention de cada capa del decoder (`cross_key.{i}`, `cross_value.{i}` con forma `[1, heads, 1500, 64]`); `decoder.onnx` recibe los `input_ids`, las claves y valores de cross-attention y el caché de clave-valor propio (`past_key.{i}`, `past_value.{i}`) y devuelve logits y el caché actualizado. El decoder arranca en la posición P del caché, lo que permite decodificación incremental eficiente.

No se ha realizado un entrenamiento nuevo: el autor reescribe los módulos de transformers en PyTorch para eliminar las clases de caché de la librería y exporta a ONNX. La cuantización es de 8 bits simétrica por bloques de 32, sin calibración, aplicada a las capas lineales y a las dos convoluciones de entrada del encoder, mientras que el embedding de tokens se mantiene en float32. En float32 los transcripts coinciden exactamente con los de transformers; la model card reporta que en 73 clips de validación de LibriSpeech con decodificación greedy y el normalizador de texto inglés de Whisper, tanto el original en float32 como estos ficheros ONNX obtienen una tasa de error de palabra del 8,2 %, también en Chrome con WebGPU.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 99 idiomas, con detección automática del idioma a partir de los logits del token de inicio.
- Entrada de audio de 16 kHz en bloques de 30 segundos, salida de texto plano.
- Decodificación greedy con supresión de tokens configurada (`suppress_tokens` y `begin_suppress_tokens` desde generation_config.json).
- Detección de ausencia de habla mediante la probabilidad del token de no-speech.
- Ejecución en navegador con ONNX Runtime Web y backend WebGPU (también funciona en CPU).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo multimodal: no procesa visión ni audio más allá del ASR.
- No dispone de modo de razonamiento (thinking).

## Casos de uso

- Transcripción local en aplicaciones web: el modelo se ejecuta en el navegador del usuario con WebGPU, de modo que el audio no sale del dispositivo. Adecuado para herramientas de dictado o subtitulado donde la privacidad es un requisito.
- Subtitulado de reuniones y notas de voz: con bloques de 30 segundos y decodificación incremental, se puede transcribir audio grabado en el cliente y mostrar el texto progresivamente.
- Accesibilidad en formularios y chats: dictado por voz en campos de texto de una aplicación web sin backend de inferencia, usando el modelo cargado una vez y reutilizado.
- Herramientas educativas offline: transcripción de clases o material audiovisual en entornos con conectividad limitada, aprovechando que el modelo corre en el cliente.
- Prototipado rápido de ASR: el repositorio de 0,2 GB y la API de dos grafos permiten integrar ASR en demos web con ONNX Runtime Web sin montar infraestructura de servidor.
- Preprocesado de audio en pipelines del navegador: generar transcripciones antes de enviar texto a un servicio remoto, reduciendo el ancho de banda y el coste de subida de audio.
- Evaluación de WebGPU para inferencia: sirve como banco de pruebas para medir latencia y viabilidad de modelos transformer en el navegador con cuantización de 8 bits.

## Benchmarks y rendimiento

| Metrica | Original (transformers, float32) | Whisper-Base-ONNX-WebGPU |
|---|---|---|
| Tasa de error de palabra (WER) en 73 clips de validacion de LibriSpeech, greedy, normalizador ingles de Whisper | 8,2 % | 8,2 % (ONNX Runtime en CPU y en Chrome con WebGPU) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,2 GB y la cuantizacion de 8 bits reduce el peso de las capas lineales, por lo que la huella en memoria es del orden de cientos de megabytes.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (por ejemplo, integradas modernas o dedicadas de gama media y alta); en servidor, se puede ejecutar con ONNX Runtime en CPU o GPU, aunque la model card solo reporta pruebas en CPU y en Chrome con WebGPU.
- Cabe en GPU de consumo: si, al tratarse de un modelo de aproximadamente 74 millones de parametros cuantizado a 8 bits; no se especifican modelos concretos en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (objetivo principal), ONNX Runtime en CPU, y el runtime Quick Inference del autor (qi-runtime).
- Latencia y throughput: no disponibles; la model card solo confirma paridad de transcripcion entre CPU y WebGPU en Chrome.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper-Base-ONNX-WebGPU | no disponible (base: Whisper Base) | 30 s por bloque | 99 | Apache 2.0 | ONNX |
| openai/whisper-base | aproximadamente 74 M (no confirmado en la informacion) | 30 s por bloque | 99 | Apache 2.0 | safetensors / PyTorch |
| Whisper Small / Medium / Large | no disponible en la informacion | 30 s por bloque | 99 | Apache 2.0 | safetensors / PyTorch |

La comparativa se limita al modelo original y a variantes de mayor tamano de la familia Whisper; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros son modificados: sus salidas son cercanas pero no identicas a las del modelo original, segun advierte la propia model card.
- La cuantizacion se aplica sin calibracion, lo que puede degradar la precision en dominios alejados de los datos de validacion reportados (LibriSpeech en ingles).
- Ventana fija de 30 segundos por bloque: audios mas largos requieren segmentacion manual y no hay contexto entre bloques.
- Solo decodificacion greedy; no se ofrece beam search ni otras estrategias en los grafos exportados.
- El rendimiento WebGPU depende del navegador y del soporte del dispositivo; la model card solo verifica Chrome.
- No se documentan sesgos especificos, pero al heredar el comportamiento de Whisper Base son aplicables los sesgos conocidos del modelo original en acentos, dialectos y calidad de audio.
- Riesgo de alucinacion en pasajes con silencio o ruido, comun en modelos ASR de este tipo.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales indicadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danyalmalik/Whisper-Base-ONNX-WebGPU
- Modelo base: https://huggingface.co/openai/whisper-base
- Runtime Quick Inference (qi-runtime): https://github.com/mdanyalmalik/qi-runtime
- Proyecto Quick Inference: https://github.com/mdanyalmalik/quick-inf
