# ireumgo/ireumgo-whisper-small-litert

## Resumen

ireumgo-whisper-small-litert es una conversion del modelo de reconocimiento automatico del habla openai/whisper-small de OpenAI al formato LiteRT (`.tflite`) de Google, realizada con la herramienta litert-torch 0.11.1 y cuantizada a pesos INT8 de rango dinamico. El autor, ireumgo, lo publica como el modelo de transcripcion que usa su aplicacion Android de subtitulos (여행일음), disenado para procesar audio exclusivamente en el dispositivo, sin enviar datos a servidores.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un fine-tuning, sino un artefacto de despliegue derivado de Whisper Small. Su interes practico reside en que ejemplifica el flujo de exportacion de un transformer de audio a un grafo LiteRT con firmas de codificador y decodificador con estado (KV-cache), util para quien quiera integrar ASR en Android con ejecucion local. El repositorio ocupa 0,3 GB y contiene un unico archivo `.tflite`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) exportado a LiteRT |
| Parametros totales | 244 M (heredados de Whisper Small; no se indica recuento tras cuantizacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (80 x 3000 log-mel); decodificador con posicion int32 y KV-cache |
| Tipos de cuantizacion | INT8 de rango dinamico (pesos); activaciones en float32 |
| Idiomas soportados | no disponible (el repositorio no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tflite` (LiteRT); archivo `whisper_small_30s_i8.tflite`, 250.322.720 bytes |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Small, un transformer encoder-decoder de OpenAI descrito en "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al.), entrenado sobre supervision debil a gran escala. La conversion no implica reentrenamiento ni fine-tuning: los pesos de PyTorch se pasaron a un grafo `.tflite` mediante `litert-torch` 0.11.1 con la orden `python -m litert_torch.generative.export_hf openai/whisper-small --stateful_after=0`, aplicando la cuantizacion INT8 de rango dinamico por defecto, y el grafo se extrajo del paquete `.litertlm` resultante.

Las firmas expuestas son dos. La firma `encode` recibe `float32[1,80,3000]` de log-mel y devuelve `float32[1,1500,768]`. La firma `decode` es con estado y procesa un token por llamada: toma los estados del codificador, un token `int32[1,1]`, una posicion `int32[1]` y 24 tensores de KV-cache `float32[1,12,256,64]`, y devuelve logits `float32[1,1,51865]`, la posicion y los 24 tensores de KV-cache actualizados. La cuantizacion introduce pequenas diferencias numericas respecto al modelo original.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) sobre ventanas de hasta 30 segundos.
- Ejecucion completamente en dispositivo (`on-device`), con el audio procesado solo en el telefono.
- Integracion en Android mediante LiteRT, con decodificacion autoregresiva token a token sobre KV-cache.
- Generacion de subtitulos, segun el caso de uso declarado por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el repositorio no declara idiomas).
- Capacidades especiales (vision, audio adicional, modo de razonamiento): no disponibles.

## Casos de uso

- Subtitulacion en tiempo real en aplicaciones Android: el modelo se invoca con el log-mel de los ultimos 30 s de audio y el decodificador con estado genera los tokens de subtitulo localmente, sin conexion ni coste de servidor.
- Transcripcion de notas de voz en el dispositivo: permite convertir grabaciones cortas en texto manteniendo el audio en el telefono, lo que simplifica el cumplimiento de requisitos de privacidad.
- Dictado offline en entornos sin conectividad: al no depender de una API remota, es adecuado para uso en avion, zonas rurales o dispositivos sin red.
- Prototipado de pipelines ASR en Android: sirve como referencia para integrar las firmas `encode` y `decode` con LiteRT y gestionar manualmente el KV-cache en una app nativa.
- Evaluacion de cuantizacion INT8 en ASR: permite medir la perdida de precision de la transcripcion frente a Whisper Small en float32 en un dispositivo concreto.
- Procesamiento por lotes de audios de menos de 30 s en movil: la ventana fija de 30 s encaja con clips cortos y evita gestionar segmentacion en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo advierte de que la cuantizacion INT8 "cambia ligeramente los resultados numericos" respecto al modelo original, sin cuantificar la diferencia en WER.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo de pesos ocupa 250.322.720 bytes (unos 239 MiB); con activaciones y KV-cache en float32, la huella total sera mayor, aunque no se publican cifras.
- GPU recomendadas: no disponible; el artefacto esta orientado a ejecucion en dispositivo movil con LiteRT.
- Cabe en GPU de consumo: no disponible; el destino declarado es Android, no escritorio.
- Opciones de despliegue: LiteRT (`.tflite`) en Android; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ireumgo-whisper-small-litert | 244 M (Whisper Small) | 30 s de audio | `.tflite` (LiteRT) | Apache 2.0 | Conversion INT8 sin fine-tuning; 0 descargas, 0 likes |
| openai/whisper-small | 244 M | 30 s de audio | PyTorch / safetensors | Apache 2.0 | Modelo base original en float32 |
| whisper.cpp (ggml) | 244 M (variante small) | 30 s de audio | GGUF/ggml | MIT (herramienta) | Alternativa madura para inferencia local en CPU y movil |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de conversion, no un modelo entrenado o ajustado: cualquier limitacion de Whisper Small (sesgos, alucinaciones en audio ambiguo o con ruido, ventana fija de 30 s) se hereda.
- La cuantizacion INT8 de rango dinamico altera los resultados numericos; no hay medicion publicada de su impacto en WER.
- El repositorio no declara idiomas soportados, aunque el caso de uso del autor es en coreano (여행일음).
- El modelo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia de OpenAI (Whisper) y de Google (LiteRT y litert-torch).
- Solo se publica el grafo `.tflite`; no se incluyen tokenizador, procesador de audio ni scripts de decodificacion, por lo que la integracion completa depende de reconstruir ese pipeline.
- El decodificador es con estado y procesa un token por llamada: el bucle de generacion y la gestion del KV-cache corren a cargo del integrador.

## Enlaces

- Hugging Face: https://huggingface.co/ireumgo/ireumgo-whisper-small-litert
- Modelo base: https://huggingface.co/openai/whisper-small
- Herramienta de conversion litert-torch: https://github.com/google-ai-edge/litert-torch
- Paper de Whisper (Radford et al.): no disponible como enlace en la informacion proporcionada
