# danyalmalik/Cohere-Transcribe-2-ONNX-WebGPU

## Resumen

Cohere-Transcribe-2-ONNX-WebGPU es una exportación a formato ONNX del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 de CohereLabs, preparada por el desarrollador danyalmalik para ejecutarse directamente en el navegador mediante el backend WebGPU de ONNX Runtime Web. El modelo original combina un codificador FastConformer con un decodificador Transformer y transcribe audio de 16 kHz a texto en 14 idiomas, con detección automática de idioma opcional y dos modos de salida (verbatim o clean).

La aportación principal de esta ficha no es un modelo nuevo, sino una reingeniería del grafo computacional: el codificador se separa en una parte que procesa la ventana de audio y calcula de antemano las claves y valores de atención cruzada de todas las capas del decodificador, mientras que el decodificador se ejecuta paso a paso con caché key-value. Esta división permite inferencia incremental eficiente en WebGPU sin reejecutar el codificador en cada token.

El resultado es un paquete de 1,5 GB con pesos cuantizados (4 bits en capas lineales, 8 bits en convoluciones) que mantiene una precisión muy cercana al original: 6,73 % de tasa de error de caracteres frente a 6,53 % con transformers en el conjunto FLEURS, y 2,6 % de tasa de error de palabras frente a 2,7 % en LibriSpeech. Es relevante para aplicaciones que necesitan ASR local en el navegador sin depender de servidores ni de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer + decodificador Transformer (seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de hasta 35 s; salida de hasta 512 tokens |
| Tipos de cuantizacion | 4 bits (capas lineales y embedding de tokens), 8 bits (convoluciones del codificador); sin calibracion, simetrica, bloques de 32 |
| Idiomas soportados | 14 idiomas (lista concreta no disponible en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, encoder.onnx.data) + tokenizer.json y configuracion JSON |

## Arquitectura y entrenamiento

El modelo original es un sistema seq2seq de reconocimiento del habla: un codificador FastConformer procesa características log-mel de NeMo (128 bandas, normalizadas por banda) y un decodificador Transformer autorregresivo genera la transcripción. La exportación divide el codificador en seis partes que se cuantizan por separado y luego se unen en un único grafo; el codificador calcula también las claves y valores de atención cruzada (tras su RMSNorm) para cada capa del decodificador, de modo que el decodificador solo necesita ejecutar pasos incrementales con caché key-value y posiciones rotatorias que arrancan en la longitud del prefijo.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos detalles pertenecen a la model card del modelo base CohereLabs/cohere-transcribe-2.0, que no se ha proporcionado. La innovación técnica destacable de esta exportación es la separación encoder/decoder con precálculo de atención cruzada, que hace viable la inferencia en WebGPU, y la cuantización sin calibración por bloques de 32 que reduce el peso a 1,5 GB manteniendo la fidelidad numérica: las partes del codificador coinciden con PyTorch dentro del 0,03 % de su salida máxima y los logits del decodificador dentro de 1e-5.

## Capacidades

- Transcripción de voz a texto en 14 idiomas, con idioma especificado por el usuario o detectado automáticamente mediante el token de idioma desconocido.
- Dos modos de transcripción: verbatim (literal, incluyendo muletillas) y clean (texto limpio).
- Procesamiento de audio de hasta 35 s por ventana; audio más largo se corta en puntos silenciosos y los textos se concatenan.
- Decodificación greedy con prompt de contexto (etiquetas de inicio de contexto, inicio de transcripción, puntuación y modo).
- Ejecución en navegador con ONNX Runtime Web y backend WebGPU, o en CPU con ONNX Runtime.
- No incluye cabeceras de marcas de tiempo por palabra (no exportadas).
- No dispone de tool calling, capacidades de agente ni multimodalidad más allá del audio.

## Casos de uso

- Transcripción en el navegador sin servidor: una aplicación web puede cargar los grafos ONNX y transcribir audio del micrófono o de archivos localmente, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de reuniones y notas de voz: el modelo procesa ventanas de 35 s con solapamiento en puntos silenciosos y concatena la salida, lo que permite transcribir grabaciones largas por tramos.
- Dictado por voz en editores web: el modo verbatim preserva el habla literal y el modo clean elimina muletillas, útil para insertar texto en campos de edición.
- Accesibilidad en aplicaciones web: transcripción en tiempo real de audio para personas con discapacidad auditiva, ejecutada en el propio dispositivo del usuario.
- Procesamiento por lotes en CPU: dado que los grafos funcionan también con ONNX Runtime en CPU, se pueden transcribir archivos en pipelines de servidor sin GPU.
- Aplicaciones multilingües con detección automática: al soportar 14 idiomas y detección de idioma en una sola pasada, sirve para herramientas de transcripción que reciben audio de origen desconocido.
- Prototipado e investigación en ASR: la separación encoder/decoder con caché facilita experimentar con decodificación incremental y medir latencia en WebGPU.

## Benchmarks y rendimiento

| Benchmark | Modelo original (transformers, float32) | Esta exportacion ONNX |
|---|---|---|
| FLEURS, 28 clips, 14 idiomas (CER) | 6,53 % | 6,73 % |
| LibriSpeech validation, 73 clips (WER, normalizador ingles de Whisper) | 2,7 % | 2,6 % (ONNX Runtime CPU y Chrome WebGPU) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- Tamaño del repositorio: 1,5 GB, que incluye los pesos cuantizados; en float32 el modelo original ocupa unos 8 GB.
- VRAM estimada: no disponible de forma explícita; los pesos cuantizados sugieren un consumo en el orden de 1,5-2 GB, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (Chrome); en servidor, GPU con ONNX Runtime. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño cuantizado, aunque no se confirma.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (navegador) y ONNX Runtime en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; solo se indica que la ejecución en Chrome con WebGPU da los mismos resultados que en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere-Transcribe-2-ONNX-WebGPU | no disponible | 35 s por ventana | 14 | Apache 2.0 | ONNX |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible | 35 s por ventana | 14 | Apache 2.0 | safetensors (transformers) |
| Whisper (variantes de OpenAI) | no disponible en esta informacion | no disponible | no disponible | no disponible | no disponible |

La comparación con otras alternativas ASR (Whisper, NeMo, Wav2Vec) no puede completarse con rigor porque la informacion proporcionada no incluye sus especificaciones; se indica como no disponible.

## Limitaciones y advertencias

- Los archivos son modificados: las salidas son cercanas pero no idénticas a las del modelo original.
- No se exportaron las cabeceras de marcas de tiempo por palabra, por lo que no se pueden obtener timestamps a nivel de palabra.
- La ventana máxima es de 35 s; audios más largos requieren segmentación externa en puntos silenciosos.
- La salida está limitada a 512 posiciones por ventana.
- La cuantización se realizó sin calibración (redondeo al más cercano, simétrica, bloques de 32), lo que introduce una degradación pequeña pero medible (CER 6,73 % frente a 6,53 %).
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en idiomas o acentos concretos.
- Riesgo de alucinación y errores en audio ruidoso no cuantificado en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base y sus condiciones deben verificarse en CohereLabs/cohere-transcribe-2.0.
- La lista concreta de los 14 idiomas no está disponible en la informacion proporcionada.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danyalmalik/Cohere-Transcribe-2-ONNX-WebGPU
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio qi-runtime (exportación): https://github.com/mdanyalmalik/qi-runtime
- Repositorio Quick Inference: https://github.com/mdanyalmalik/quick-inf
