# litetune/whisper-base-litert-lm

## Resumen

`litetune/whisper-base-litert-lm` es una conversion cuantizada de `openai/whisper-base`, el modelo de reconocimiento automatico del habla de OpenAI, preparada por litetune para su ejecucion en dispositivo mediante LiteRT (el runtime de Google antes conocido como TensorFlow Lite). El modelo resuelve transcripcion de audio a texto sobre ventanas de hasta 30 segundos, con 74 millones de parametros y licencia Apache 2.0.

El repositorio distribuye tres precisiones (fp32, fp16 e int8), cada una con un archivo `model.litertlm` y el mismo grafo en formato `model.tflite`, ejecutables tanto en CPU como en GPU. La variante int8 ocupa 159 MB, lo que permite desplegar reconocimiento de voz en terminales sin acelerador dedicado. Es relevante ahora porque demuestra un flujo de cuantizacion que, segun los datos del autor, no degrada de forma clara el error de palabra ni de caracter frente al modelo original en ocho idiomas.

El modelo base se entreno con 680.000 horas de audio etiquetado y conserva exactamente la misma interfaz de inferencia que Whisper base: log-mel de 80 x 3000 y decodificacion autorregresiva con prompt de idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper base (74 M de parametros), grafo exportado a LiteRT/TFLite |
| Parametros totales | 74 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 30 s (log-mel 80 x 3000); maximo de 128 posiciones de token en el decodificador |
| Tipos de cuantizacion | fp32, fp16, int8 |
| Idiomas soportados | No declarados en la model card; la evaluacion cubre ingles, espanol, aleman, frances, italiano, ruso, chino y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.litertlm`, `model.tflite` (LiteRT/TFLite) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `openai/whisper-base`: un transformer encoder-decoder con 74 M de parametros que recibe una ventana de espectrograma log-mel de 80 canales y 3000 frames (30 segundos a 16 kHz) y genera tokens de texto de forma autorregresiva. El grafo exportado expone dos firmas: `encode`, que toma el espectrograma, y `decode`, que toma los estados del encoder, 128 posiciones de token y una mascara aditiva causal. No hay innovaciones arquitectonicas propias de litetune: el trabajo consiste en conversion de formato y cuantizacion por precision.

El autor indica que el modelo base se entreno con 680.000 horas de audio etiquetado. No se documenta en la informacion disponible que litetune haya realizado reentrenamiento, fine-tuning, RLHF o DPO; todos los pesos derivan de la cuantizacion del checkpoint original de OpenAI. La cuantizacion int8 se valido contra el modelo original en float32 ejecutado en Transformers, sin que se apreciara un aumento claro del WER o CER en el conjunto de prueba.

## Capacidades

- Transcripcion de audio a texto en ventanas de hasta 30 segundos, con muestreo a 16 kHz en mono.
- Decodificacion autoregresiva controlada por prompt: el idioma se selecciona colocando el token correspondiente (por ejemplo `<|de|>`) junto a los tokens de inicio de transcripcion, tarea y sin marcas de tiempo.
- Ejecucion en dispositivo en CPU y GPU mediante LiteRT, con grafo TFLite autonomo o con el paquete `model.litertlm`.
- Interfaz de dos firmas (`encode` y `decode`) adecuada para integracion directa en aplicaciones moviles y de escritorio.
- No se documentan tool calling, function calling, modo agente ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- Capacidades multilingues derivadas de Whisper base; la model card no publica la lista completa de idiomas, aunque la evaluacion acredita ocho.

## Casos de uso

- Transcripcion on-device en aplicaciones moviles: con 159 MB del paquete int8 y ejecucion en CPU via LiteRT, la app puede transcribir notas de voz sin enviar audio a la nube, lo que reduce latencia y problemas de privacidad.
- Subtitulado de clips cortos en escritorio: el limite de 30 segundos por ventana encaja con fragmentos de audio divididos secuencialmente, con el prompt fijando el idioma de destino de la transcripcion.
- Dictado en herramientas de productividad offline: enganchando un bucle de captura de microfono con ventanas de 30 segundos y el token de idioma adecuado, se obtiene un dictado sin conexion en equipos sin GPU.
- Verificacion de calidad de audio en pipelines industriales o de medios: transcripcion por lotes en CPU para detectar silencios, locucion ausente o contenido esperado en archivos grabados.
- Investigacion sobre cuantizacion y despliegue: el repositorio ofrece tres precisiones con resultados de WER/CER comparados contra el original, util como referencia reproducible para estudios de compresion de modelos ASR.
- Prototipos en dispositivos embebidos con LiteRT: la firma `encode`/`decode` aislada permite integrar el modelo en runtimes propios sin depender de la libreria de Transformers en tiempo de inferencia.
- Transcripcion multilingue bajo demanda: seleccionando el token de idioma en el prompt se transcribe en ingles, espanol, aleman, frances, italiano, ruso, chino o japones con la misma instalacion.
- Generacion de datos etiquetados en entornos sin conectividad: el modelo puede usarse para autoetiquetar audio en campo antes de sincronizar con un servidor.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test de FLEURS (`google/fleurs`), transcripcion en el idioma de cada clip con decodificacion voraz. WER para idiomas con separacion por espacios y CER para chino y japones; menor es mejor.

CPU, 400 clips (50 por idioma):

| Carpeta | Ingles (WER) | Espanol (WER) | Aleman (WER) | Frances (WER) | Italiano (WER) | Ruso (WER) | Chino (CER) | Japones (CER) | Global WER | Global CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Modelo original | 13.4% | 16.8% | 20.5% | 27.4% | 20.6% | 21.9% | 36.3% | 26.2% | 20.3% | 9.3% |
| `fp32/` | 13.4% | 16.8% | 20.7% | 27.4% | 20.6% | 21.9% | 36.3% | 26.2% | 20.3% | 9.3% |
| `fp16/` | 13.4% | 16.8% | 20.7% | 27.4% | 20.6% | 21.9% | 36.3% | 26.1% | 20.3% | 9.3% |
| `int8/` | 12.4% | 16.3% | 21.7% | 26.7% | 21.2% | 20.9% | 36.6% | 26.0% | 20.1% | 9.2% |

GPU (LiteRT, grafo en `model.litertlm`), 200 clips (los primeros 25 de cada idioma):

| Carpeta | Ingles (WER) | Espanol (WER) | Aleman (WER) | Frances (WER) | Italiano (WER) | Ruso (WER) | Chino (CER) | Japones (CER) | Global WER | Global CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Modelo original | 13.9% | 16.5% | 20.9% | 24.5% | 19.2% | 24.8% | 37.1% | 22.3% | 20.0% | 9.1% |
| `fp32/` | 13.9% | 16.5% | 21.2% | 24.5% | 19.2% | 24.8% | 37.1% | 22.3% | 20.0% | 9.1% |
| `fp16/` | 13.9% | 16.5% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo publica las filas de `fp32/` y el inicio de `fp16/` en GPU; el resto de resultados GPU no esta disponible en la informacion proporcionada. No se publican cifras de latencia ni throughput.

## Requisitos de hardware

- Memoria requerida segun el paquete descargado: 585 MB en fp32, 409 MB en fp16 y 159 MB en int8. El repositorio completo ocupa 1,1 GB.
- Ejemplo oficial de ejecucion en Python: `ai-edge-litert==2.4.1` junto a `transformers`, `soundfile` y `huggingface_hub`, sobre CPU.
- GPU: el autor indica que las tres precisiones corren en CPU y GPU de LiteRT; no se especifican modelos concretos de GPU (A100, H100, RTX 4090 u otros).
- Cabe en cualquier GPU de consumo por tamano, incluso en int8 sobre CPU sin acelerador; no se publican requisitos minimos de VRAM ni de memoria RAM.
- Opciones de despliegue: LiteRT (`CompiledModel` de `ai-edge-litert`) con `model.tflite`, o aplicaciones que carguen `model.litertlm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `litetune/whisper-base-litert-lm` | 74 M | 30 s de audio, 128 tokens de decodificador | Apache 2.0 | LiteRT / TFLite | Tres precisiones, validado en FLEURS con 8 idiomas |
| `openai/whisper-base` | 74 M | 30 s de audio | Apache 2.0 | PyTorch / Transformers | Modelo original; WER global 20,3% en CPU en la comparativa del autor |
| `litetune/whisper-base-onnx-genai` | 74 M | 30 s de audio | Apache 2.0 | ONNX | Misma conversion de litetune en formato ONNX para GenAI |
| Whisper large-v3 | 1.550 M | 30 s de audio | Apache 2.0 | PyTorch / multiples | Alternativa de mayor tamano y precision; no incluida en la evaluacion proporcionada |

## Limitaciones y advertencias

- Ventana fija de 30 segundos: los audios mas largos deben segmentarse; no hay soporte de contexto de audio largo dentro de una sola pasada.
- Decodificador limitado a 128 posiciones de token, por lo que transcripciones densas en una ventana pueden truncarse.
- El ejemplo de la model card desactiva los tokens de marca de tiempo (`logits[end + 1:] = -np.inf`), de modo que la salida no incluye timestamps salvo que se modifique el bucle de decodificacion.
- La lista completa de idiomas no esta publicada en la model card; la evidencia se limita a los ocho idiomas evaluados.
- En int8 el WER de aleman sube de 20,5% a 21,7% y el de italiano de 20,6% a 21,2%, aunque globalmente el error no empeora; conviene validar por idioma antes de produccion.
- Los resultados de GPU solo estan publicados parcialmente: no hay datos completos por idioma para `fp16/` ni para `int8/` en GPU.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios o habla no estandar; el modelo no incorpora filtros ni deteccion de voz.
- No se publican sesgos especificos ni evaluaciones de robustez mas alla del conjunto FLEURS.
- Licencia Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; no se declaran restricciones adicionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/whisper-base-litert-lm
- Modelo base: https://huggingface.co/openai/whisper-base
- Version ONNX: https://huggingface.co/litetune/whisper-base-onnx-genai
- Ficha en litetune.dev: https://litetune.dev/models/speech/whisper-base
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Sitio de litetune: https://litetune.dev
- Conjunto de evaluacion FLEURS: https://huggingface.co/google/fleurs
