# litetune/whisper-tiny-litert-lm

## Resumen
`litetune/whisper-tiny-litert-lm` es una conversion del modelo de reconocimiento automatico del habla `openai/whisper-tiny` a los formatos LiteRT y LiteRT-LM, publicada por litetune. El objetivo es ejecutar transcripcion de voz completamente en dispositivo (on-device) sobre CPU y GPU mediante las librerias de LiteRT de Google, sin depender de un runtime de aprendizaje profundo completo ni de conexion a red.

El modelo conserva los 39 millones de parametros del Whisper tiny original, entrenado por OpenAI sobre 680 000 horas de audio etiquetado, y process ventanas de audio de 30 segundos en una sola pasada. La relevancia de esta ficha reside en que demuestra como llevar un modelo ASR de referencia a un grafo TFLite/LiteRT-LM de 240 MB (fp16) o 306 MB (fp32) manteniendo, segun las mediciones del autor, tasas de error equivalentes a las del modelo original en ocho idiomas.

El repositorio incluye dos carpetas de precision (`fp32/` y `fp16/`), cada una con un fichero `model.litertlm`, el mismo grafo como `model.tflite` y los ficheros de tokenizador y extractor de caracteristicas. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (original `openai/whisper-tiny`) convertido a grafo LiteRT/TFLite |
| Parametros totales | 39 millones (segun la model card del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de contexto de texto; la ventana de audio es de hasta 30 segundos (80 x 3000 log-mel). Longitud maxima de decodificacion indicada: 128 posiciones de token |
| Tipos de cuantizacion | fp32 y fp16 (dos carpetas: `fp32/`, `fp16/`) |
| Idiomas soportados | No disponible en los metadatos del repositorio; la evaluacion del autor cubre ingles, espanol, aleman, frances, italiano, ruso, chino y japones, y la model card indica que se transcribe en el idioma que se especifica en el prompt |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) y `model.tflite` (LiteRT/TFLite); el mismo modelo tambien esta en ONNX en otro repositorio del autor |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Whisper tiny de OpenAI: un encoder-decoder de tipo transformer que recibe un espectrograma log-mel de 80 canales por 3000 marcos (30 segundos a 16 kHz) y genera tokens de transcripcion autorregresivamente. El modelo original fue entrenado por OpenAI sobre 680 000 horas de audio etiquetado debidamente, con datos supervisados de reconocimiento y traduccion de voz, e incluye tokens especiales para seleccion de idioma, tarea (transcribir o traducir) y marcas de tiempo.

La aportacion de litetune es la conversion y cuantizacion del modelo a formatos LiteRT: el grafo exportado expone dos firmas, `encode` (que toma la ventana log-mel de 80 x 3000) y `decode` (que toma los estados del encoder, 128 posiciones de token y una mascara aditiva). En los ficheros `.litertlm` el grafo se encapsula para runtimes LiteRT-LM, mientras que `model.tflite` contiene el mismo grafo para `CompiledModel` de `ai-edge-litert`. Los datos de entrenamiento y ajuste del modelo base no se detallan en la model card; solo se documenta el proceso de conversion y la comparativa de errores frente al original en FLEURS.

## Capacidades
- Reconocimiento automatico del habla (ASR) sobre clips de hasta 30 segundos a 16 kHz mono, en una sola pasada.
- Transcripcion en el idioma del prompt: la model card indica que se puede seleccionar el idioma con un token especial (`<|en|>`, `<|de|>`, etc.), y se ha evaluado en ocho idiomas.
- Decodificacion autorregresiva con greedy decoding en el ejemplo proporcionado; la model card muestra un bucle manual sobre las firmas `encode` y `decode`.
- Ejecucion en CPU y GPU mediante LiteRT, con ficheros separados para precision fp32 y fp16.
- Compatibilidad con dos rutas de despliegue: un runtime que cargue `.litertlm` o `CompiledModel` de `ai-edge-litert` con `model.tflite`.
- Filtrado de tokens especiales de marcas de tiempo y otros tokens especiales en el bucle de decodificacion, tal como se muestra en el ejemplo de la model card.
- No se documentan capacidades de tool calling, agentes, vision, audio-clasificacion ni traduccion explicita (aunque Whisper base las soporta, esta ficha no las confirma para esta conversion).

## Casos de uso
- Subtitulado en dispositivo de notas de voz y grabaciones cortas: el modelo procesa clips de hasta 30 segundos directamente en el CPU del telefono, sin enviar audio a un servidor, lo que encaja con requisitos de privacidad en aplicaciones moviles.
- Dictado por voz en aplicaciones de escritorio y moviles: la ventana de 30 segundos por pasada y el peso de 240 MB en fp16 permiten integrar transcripcion local en editores de texto o aplicaciones de notas sin infraestructura de serve.
- Transcripcion de reuniones en tiempo cuasi-real por fragmentos: encadenando clips de 30 segundos y seleccionando el idioma en el prompt se pueden transcribir sesiones largas en local, por ejemplo en portatiles con iGPU o en mini-PC.
- Pipelines de accesibilidad para personas con discapacidad auditiva: un runtime LiteRT que cargue el `.litertlm` puede ofrecer transcripcion continua en sistemas embebidos con requisitos estrictos de latencia y sin dependencia de la nube.
- Transcripcion de corpus de investigacion en entornos aislados: con la licencia Apache 2.0 y los ficheros TFLite, se puede desplegar en maquinas sin GPUs dedicadas para procesar lotes de grabaciones en ocho idiomas.
- Integracion en aplicaciones Android o Linux embebido: la build de `ai-edge-litert` y el grafo `encode`/`decode` permiten incrustar el modelo en un ejecutable Python o C++ que no requiera PyTorch ni ONNX Runtime.
- Comparacion y validacion de conversiones: investigadores interesados en cuantizacion y portabilidad pueden usar los datos de FLEURS del autor como referencia para validar sus propias conversiones a LiteRT.

## Benchmarks y rendimiento
La model card reporta comparativas sobre el conjunto de test FLEURS (`google/fleurs`) en ocho idiomas, con WER para idiomas separados por espacios y CER para chino y japones.

CPU, 400 clips, 50 por idioma:

| Carpeta | Ingles (WER) | Espanol (WER) | Aleman (WER) | Frances (WER) | Italiano (WER) | Ruso (WER) | Chino (CER) | Japones (CER) | Global, WER | Global, CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Modelo original | 18.4% | 23.6% | 30.5% | 42.4% | 32.6% | 34.0% | 46.7% | 43.8% | 30.6% | 14.0% |
| `fp32/` | 18.4% | 23.6% | 30.5% | 42.4% | 32.6% | 34.0% | 46.7% | 43.8% | 30.6% | 14.0% |
| `fp16/` | 18.4% | 23.5% | 30.5% | 42.0% | 32.6% | 34.0% | 46.7% | 41.7% | 30.5% | 13.9% |

GPU (LiteRT), 200 clips (25 por idioma):

| Carpeta | Ingles (WER) | Espanol (WER) | Aleman (WER) | Frances (WER) | Italiano (WER) | Ruso (WER) | Chino (CER) | Japones (CER) | Global, WER | Global, CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Modelo original | 21.3% | 21.7% | 32.1% | 41.1% | 31.7% | 37.7% | 49.9% | 46.0% | 31.1% | 14.3% |
| `fp32/` | 21.3% | 21.7% | 32.1% | 41.1% | 31.7% | 37.7% | 49.9% | 46.0% | 31.1% | 14.3% |
| `fp16/` | 21.3% | 21.5% | 32.1% | 40.3% | 31.7% | 37.7% | 49.9% | 41.6% | 30.9% | 13.9% |

Segun el autor, ningun fichero presento una tasa de error claramente superior a la del modelo original en ninguno de los ocho idiomas evaluados. No se han publicado resultados de MMLU, HumanEval o GSM8K porque el modelo no es de texto generativo sino de ASR.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el fichero fp16 pesa 240 MB y el fp32 306 MB; en CPU basta con el espacio del modelo mas el buffer de activaciones del encoder (log-mel de 80 x 3000 mas estados intermedios), por lo que un dispositivo con 1 GB de RAM libre es suficiente en principio (estimacion, no dato publicado por el autor).
- GPU recomendadas: no disponible un listado de GPUs validas; la model card indica que el modelo funciona en CPU y GPU con LiteRT, sin especificar familias de GPU (Adreno, Mali, NVIDIA, etc.).
- Cabe en GPU de consumo: si, por tamano (240-306 MB); la model card no enumera modelos concretos ni confirma drivers.
- Opciones de despliegue: runtime .litertlm, `ai-edge-litert` (probado con la version 2.4.1) para `CompiledModel` con `model.tflite`, y descarga via `huggingface_hub`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card no publica tiempos por clip ni throughput.

## Comparativa con modelos similares
| Modelo | Parametros | Ventana de audio | Contexto de decodificacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `litetune/whisper-tiny-litert-lm` | 39 M (Whisper tiny) | 30 s | 128 posiciones de token en el ejemplo | LiteRT-LM, TFLite, FP32/FP16 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `openai/whisper-tiny` | 39 M | 30 s | No disponible en esta busqueda | Transformers (PyTorch, safetensors) | MIT | Hugging Face, ampliamente usado |
| `litetune/whisper-tiny-onnx-genai` | 39 M | 30 s | No disponible | ONNX | No disponible | Hugging Face (repositorio del mismo autor citado en la model card) |
| whisper-tiny en otros runtimes (whisper.cpp, etc.) | 39 M | 30 s | No disponible | GGUF/ggml | MIT | No verificado en esta busqueda |

La comparativa de calidad frente al original se encuentra en la tabla de benchmarks anterior: el modelo convertido iguala al original en FLEURS, con mejoras marginales en fp16. No se dispone de datos de benchmarks comparativos frente a modelos de mayor tamano (whisper-small, medium) en esta informacion.

## Limitaciones y advertencias
- El modelo base Whisper tiny tiene tasas de error elevadas en idiomas distintos del ingles: en el propio benchmark del autor, WER en frances llega al 42,4% y CER en chino al 46,7% (CPU), por lo que no es adecuado para transcripcion de alta precision sin revision humana.
- Ventana fija de 30 segundos: los clips mas largos deben segmentarse y concatenarse; el modelo no gestiona audio de duracion arbitraria de forma nativa.
- Contexto de decodificacion limitado en el ejemplo (128 posiciones de token): no se documenta el comportamiento del grafo `model.tflite` para secuencias mas largas en esta conversion.
- No se proporciona informacion sobre sesgos del modelo ni sobre el sesgo demografico o de acentos, aunque el Whisper original es conocido por este tipo de sesgos; debe validarse en el dominio concreto antes de produccion.
- Riesgo de alucinacion en audio con ruido o silencio: Whisper puede generar transcripciones inventadas en segmentos sin voz; no se documentan mecanismos de mitigacion en esta conversion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de OpenAI (Whisper con licencia MIT); conviene revisar las condiciones del modelo base y mantener los avisos de atribucion.
- El repositorio no tiene descargas ni likes y fue creado el 2026-12-31, por lo que la comunidad de usuarios y el soporte son minimos.
- La guia de inicio rapido usa `ai-edge-litert==2.4.1` y depende de `transformers` para el tokenizador y el extractor de caracteristicas; no se documenta compatibilidad con otras versiones.
- No se publican datos de latencia, memoria pico ni rendimiento en GPU de consumo especifica.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litetune/whisper-tiny-litert-lm
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Conversion ONNX del mismo modelo: https://huggingface.co/litetune/whisper-tiny-onnx-genai
- Pagina del modelo en litetune.dev: https://litetune.dev/models/speech/whisper-tiny
- Repositorio del kit de conversion litetune: https://github.com/DenisovAV/litetune
- Sitio de litetune: https://litetune.dev
