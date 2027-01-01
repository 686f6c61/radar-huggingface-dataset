# alekshandru/whisper-small

## Resumen

`alekshandru/whisper-small` es una conversión a ONNX del modelo `openai/whisper-small` de OpenAI, publicada por el usuario alekshandru para su uso con Transformers.js. Se trata, por tanto, de un artefacto de despliegue más que de un modelo nuevo: reproduce la arquitectura y los pesos del Whisper Small original, pero con los pesos exportados al formato ONNX para poder ejecutarse en el navegador o en entornos JavaScript/Node.js sin depender de PyTorch.

Whisper Small es un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder transformer, entrenado por OpenAI sobre una gran cantidad de audio multilingüe. El modelo base tiene unos 244 millones de parámetros y está pensado para transcripción de audio en múltiples idiomas, con detección de idioma y soporte de timestamps a nivel de segmento.

Su relevancia práctica radica en que permite integrar transcripción de voz directamente en aplicaciones web (client-side) mediante Transformers.js, sin enviar el audio a un servidor. La model card es mínima y no aporta detalles adicionales de entrenamiento, licencia o idiomas; toda la información técnica procede del modelo base `openai/whisper-small`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper, seq2seq de audio a texto) |
| Parametros totales | 244 millones (heredados de openai/whisper-small) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 30 segundos de audio por ventana en la entradadel encoder; 448 tokens de contexto en el decoder |
| Tipos de cuantizacion | No disponible en la model card; los ficheros ONNX del repo pueden cuantizarse a int8 mediante herramientas de Optimum |
| Idiomas soportados | No disponibles en la model card; el modelo base Whisper Small soporta transcripcion multilingue (99 idiomas segun la documentacion original de OpenAI) |
| Licencia | No disponible en la model card; el modelo base de OpenAI se distribuye bajo licencia MIT |
| Formato de pesos | ONNX (subcarpeta `onnx` del repositorio); tamano total del repo: 5.8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Whisper Small de OpenAI: un transformer encoder-decoder que procesa espectrogramas mel de audio de 30 segundos en el encoder y genera texto token a token en el decoder, con tokens especiales para deteccion de idioma, transcripcion, traduccion y marcas de tiempo. El encoder tiene 12 capas y el decoder 12 capas, con dimensión de modelo 768 y 12 cabezas de atención.

No se dispone en la model card de datos sobre el entrenamiento (número de horas de audio, composición del dataset, uso de RLHF o supervisión débil). La información disponible se limita a que es una conversión a ONNX del modelo original de OpenAI, realizada con las herramientas de Optimum y estructurada según la convención de repositorios de Transformers.js (pesos ONNX en la subcarpeta `onnx`). No hay innovaciones técnicas añadidas respecto al modelo base.

## Capacidades

- Transcripcion automatica del habla (speech-to-text) en múltiples idiomas, heredada del modelo Whisper Small.
- Deteccion automatica del idioma del audio.
- Traduccion de audio en otros idiomas al ingles (tarea `translate` de Whisper).
- Generacion de marcas de tiempo a nivel de segmento.
- Ejecucion en navegador y en entornos JavaScript mediante Transformers.js y ONNX Runtime Web.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento extendido ni capacidades de visión o audio generativo.

## Casos de uso

- Transcripcion en el navegador sin servidor: integrar el modelo en una aplicación web con Transformers.js para transcribir grabaciones de voz del usuario directamente en el cliente, evitando enviar audio a servidores externos y reduciendo costes de infraestructura.
- Subtitulado de vídeo en aplicaciones web: generar transcripciones con marcas de tiempo para vídeos cortos (hasta 30 segundos por ventana) procesados localmente en el navegador.
- Dictado por voz en editores web: incorporar entrada de voz en editores de texto o formularios web que funcionan offline tras la carga inicial del modelo.
- Prototipado de aplicaciones de accesibilidad: crear interfaces de voz para usuarios con discapacidad motriz en entornos web sin backend de ASR.
- Procesamiento de audio en entornos sin conectividad: aplicaciones PWA que transcriben notas de voz almacenadas localmente en el dispositivo.
- Evaluacion y experimentacion académica: servir como referencia ONNX para comparar el rendimiento de Whisper Small en navegador frente a despliegues en servidor (Python/PyTorch).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en FP32 ocupa aproximadamente 1 GB de pesos (244M parámetros); en ONNX int8 puede reducirse a unos 250-300 MB. El pico de memoria adicional por buffers de activación es moderado para ventanas de 30 segundos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050) es suficiente para inferencia en FP32; en CPU moderna la inferencia es viable aunque más lenta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con 2 GB o más de VRAM, y también en modo CPU.
- Opciones de despliegue: Transformers.js (navegador y Node.js) con ONNX Runtime Web; también puede ejecutarse con ONNX Runtime en Python o C++; no está pensado para vLLM, llama.cpp u Ollama, que no soportan este formato de ASR.
- Latencia y throughput estimados: no disponibles; dependen del backend (WASM, WebGPU) y del hardware del cliente, y no se han publicado mediciones en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| alekshandru/whisper-small | 244M | 30 s de audio (encoder), 448 tokens (decoder) | No disponible (base MIT) | ONNX | Hugging Face, 0 descargas |
| openai/whisper-small | 244M | 30 s de audio, 448 tokens | MIT | Safetensors / PyTorch | Hugging Face, ampliamente usado |
| openai/whisper-base | 74M | 30 s de audio | MIT | Safetensors / PyTorch | Hugging Face |
| openai/whisper-medium | 769M | 30 s de audio | MIT | Safetensors / PyTorch | Hugging Face |
| Xenova/whisper-small (ONNX oficial para Transformers.js) | 244M | 30 s de audio | MIT | ONNX | Hugging Face, referencia para Transformers.js |

El repo `alekshandru/whisper-small` es funcionalmente idéntico al `Xenova/whisper-small` (ambos son conversiones ONNX del mismo modelo base), salvo que este último está mantenido por el equipo de Transformers.js y cuenta con mayor adopción y validación.

## Limitaciones y advertencias

- La model card no especifica licencia; aunque el modelo base de OpenAI es MIT, conviene verificar los términos antes de uso comercial.
- Es una conversión no oficial: no hay evidencia de que los pesos ONNX hayan sido validados frente a los originales en tareas de evaluación.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido utilizado ni revisado por la comunidad.
- Whisper Small tiene limitaciones conocidas del modelo base: alucinaciones en audio con ruido o silencios, menor precisión en idiomas de bajos recursos y errores en nombres propios y terminología técnica.
- La ventana de audio es de 30 segundos; audios más largos requieren segmentación manual o pipelines adicionales de chunking.
- No apto para tareas de tool calling, agentes ni razonamiento multimodal; es exclusivamente un modelo de ASR.
- El tamaño del repositorio (5.8 GB) es elevado para un modelo de 244M parámetros, probablemente por incluir múltiples variantes ONNX; revisar la subcarpeta `onnx` antes de descargar todo el repositorio en el navegador.

## Enlaces

- Hugging Face: https://huggingface.co/alekshandru/whisper-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Documentación de Optimum (conversión a ONNX): https://huggingface.co/docs/optimum/index
- Transformers.js: https://github.com/huggingface/transformers.js
- Conversión ONNX de referencia para Transformers.js: https://huggingface.co/Xenova/whisper-small
