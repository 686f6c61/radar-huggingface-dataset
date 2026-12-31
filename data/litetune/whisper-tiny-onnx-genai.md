# litetune/whisper-tiny-onnx-genai

## Resumen

`litetune/whisper-tiny-onnx-genai` es una conversión y cuantización de `openai/whisper-tiny` (39 M de parámetros, encoder-decoder de tipo transformer para reconocimiento automático del habla) preparada por litetune para ejecutarse con `onnxruntime-genai` en CPU y en GPU mediante WebGPU. El objetivo es ofrecer Whisper tiny en formato ONNX ejecutable en el propio dispositivo, con carpetas separadas para fp32, fp16 e int8, y sin pérdida medible de calidad frente al modelo original en una evaluación sobre el conjunto de test FLEURS.

El repositorio incluye seis carpetas de descarga (`cpu-fp32`, `cpu-fp16`, `cpu-int8`, `webgpu-fp32`, `webgpu-fp16`, `webgpu-int8`) con tamaños que van de 45 MB a 155 MB, dentro de un repo de 0,3 GB. Cada variante se verificó con `litetune verify` comparando la tasa de error de palabras (WER) o de caracteres (CER) contra el modelo original en ocho idiomas.

Su relevancia ahora es práctica: permite transcripción local de clips de hasta 30 segundos en navegador o aplicaciones móviles sin depender de servicios en la nube, con licencia Apache 2.0 y un flujo de API mínimo en Python.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | 39 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio de hasta 30 s) |
| Tipos de cuantización | fp32, fp16, int8 (pesos int8, activaciones cuantizadas en tiempo de ejecución) |
| Idiomas soportados | No disponibles en metadatos; la model card documenta pruebas en inglés, español, alemán, francés, italiano, ruso, chino y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (paquetes `onnxruntime-genai`) |

## Arquitectura y entrenamiento

El modelo base es `openai/whisper-tiny`, un transformer encoder-decoder con 39 M de parámetros entrenado por OpenAI sobre 680 000 horas de audio etiquetado según indica la model card. La entrada es audio mono a 16 kHz de hasta 30 segundos y la salida es texto, condicionada por un prompt con tokens especiales que fijan idioma y tarea (`<|startoftranscript|><|en|><|transcribe|><|notimestamps|>`).

La conversión se realizó desde la revisión `169d4a43` de `openai/whisper-tiny` con `litetune convert onnx` y se validó con `litetune verify`. Las variantes fp16 almacenan pesos en float16; las int8 almacenan pesos en int8 con activaciones cuantizadas en ejecución. La model card no detalla datos de entrenamiento propios, RLHF/DPO ni innovaciones de decodificación adicionales: la conversión no introduce cambios arquitectónicos apreciables en la calidad medida.

## Capacidades

- Reconocimiento automático del habla (ASR) de clips de hasta 30 segundos, en audio mono a 16 kHz.
- Transcripción en el idioma indicado en el prompt mediante tokens de idioma (por ejemplo `<|en|>`, `<|de|>`).
- Decodificación voraz determinista (`do_sample=False`) apta para transcripción reproducible.
- Ejecución en CPU o en GPU a través de WebGPU con `onnxruntime-genai`.
- Integración en aplicaciones Android, iOS, web o Flutter según la documentación de litetune.
- No se documentan capacidades de tool calling, agentes, visión, audio aside de ASR ni razonamiento multi-paso.

## Casos de uso

- Transcripción local en aplicaciones web: cargar `webgpu-int8` (45 MB) en el navegador vía WebGPU para dictado o subtitulado de clips cortos sin enviar audio a servidores externos.
- Aplicaciones móviles sin conexión: empaquetar `cpu-int8` (48 MB) en una app Android o iOS para transcribir notas de voz offline, aprovechando el tamaño reducido y la licencia Apache 2.0.
- Subtitulado inicial de contenido corto: procesar cortes de hasta 30 segundos con `cpu-fp16` para generar borradores de subtítulos que después se revisan manualmente.
- Automatización de actas y dictados: integrar el modelo en un pipeline Python con `onnxruntime-genai` para transcribir fragmentos de reuniones ya troceados.
- Preprocesado de datasets de voz: convertir grandes colecciones de audio en texto borrador, dado que la cuantización int8 no empeora de forma medible el WER global según la evaluación incluida.
- Sistemas de accesibilidad en tiempo casi real en equipos sin GPU: usar `cpu-int8` en portátiles para transcribir comandos de voz o mensajes cortos con poca huella de memoria.
- Segmentación y clasificación de audio: transcripción preliminar de llamadas o grabaciones para etiquetado y búsqueda por palabras clave antes de pasar por un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K). La model card sí publica una comparación de WER/CER entre el modelo original y las variantes convertidas sobre FLEURS (`google/fleurs`), en decodificación greedy.

CPU, 400 clips (50 por idioma):

| Carpeta | Inglés (WER) | Español (WER) | Alemán (WER) | Francés (WER) | Italiano (WER) | Ruso (WER) | Chino (CER) | Japonés (CER) | Global WER | Global CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Original | 18,4 % | 23,6 % | 30,5 % | 42,4 % | 32,6 % | 34,0 % | 46,7 % | 43,8 % | 30,6 % | 14,0 % |
| `cpu-fp32` | 18,2 % | 23,5 % | 30,7 % | 42,0 % | 32,6 % | 34,0 % | 46,8 % | 41,6 % | 30,4 % | 13,9 % |
| `cpu-fp16` | 18,1 % | 23,5 % | 30,7 % | 42,1 % | 33,1 % | 34,0 % | 47,0 % | 41,9 % | 30,5 % | 13,9 % |
| `cpu-int8` | 18,0 % | 23,1 % | 30,0 % | 40,7 % | 33,0 % | 34,1 % | 44,8 % | 41,4 % | 30,1 % | 13,7 % |

GPU vía WebGPU, 400 clips:

| Carpeta | Inglés (WER) | Español (WER) | Alemán (WER) | Francés (WER) | Italiano (WER) | Ruso (WER) | Chino (CER) | Japonés (CER) | Global WER | Global CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Original | 18,4 % | 23,6 % | 30,5 % | 42,4 % | 32,6 % | 34,0 % | 46,7 % | 43,8 % | 30,6 % | 14,0 % |
| `webgpu-int8` | 18,0 % | 23,5 % | 30,3 % | 40,8 % | 33,7 % | 33,7 % | 46,4 % | 44,7 % | 30,3 % | 14,1 % |

Además se publica una comparativa GPU con 200 clips para `webgpu-fp32` y `webgpu-fp16`, y valores por idioma de la ejecución de 200 clips. Las diferencias marcadas en la model card como significativas se limitan al francés (mejor en `cpu-int8`) y al italiano (peor en `webgpu-int8` a 400 clips).

## Requisitos de hardware

- VRAM/RAM estimada: 155 MB para fp32, 80 MB para fp16 y 45-48 MB para int8 (tamaños de descarga de las carpetas); cabe en cualquier CPU moderna y en GPUs integradas.
- GPU: no requiere GPU; con WebGPU funciona en GPUs con soporte WebGPU (`onnxruntime-ep-webgpu` 0.6.0).
- Cabe en GPU consumer: sí, cualquier GPU con WebGPU, incluidas integradas.
- Opciones de despliegue: `onnxruntime-genai` 0.20.0 (flujo documentado), con integración en aplicaciones Android, iOS, web y Flutter según litetune. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las pruebas se hicieron en un Apple M5 Pro Mac con ONNX Runtime GenAI 0.20.0, sin métricas de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Formato | Calidad de referencia |
|---|---|---|---|---|---|
| `litetune/whisper-tiny-onnx-genai` (`cpu-int8`) | 39 M | Audio hasta 30 s | Apache 2.0 | ONNX GenAI | WER 30,1 % / CER 13,7 % en FLEURS (8 idiomas, 400 clips) |
| `openai/whisper-tiny` (original) | 39 M | Audio hasta 30 s | Apache 2.0 | PyTorch/safetensors | WER 30,6 % / CER 14,0 % en la misma prueba |
| `litetune/whisper-tiny-litert-lm` | 39 M | Audio hasta 30 s | No disponible en la información proporcionada | LiteRT | No disponible |
| Whisper tiny en tamaños alternativos (whisper-small) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

Las decisiones entre variantes de este repositorio dependen del hardware: `cpu-int8` para CPU con menor memoria, `webgpu-int8` para GPU vía WebGPU; el modelo original es el punto de referencia de calidad.

## Limitaciones y advertencias

- La entrada está limitada a 30 segundos de audio a 16 kHz; audios más largos requieren segmentación previa.
- Errores altos en idiomas como chino (CER cercano al 45 %) y japonés (CER en torno al 42 %), y WER del 30-42 % en alemán, francés, ruso y español con el modelo tiny: no es adecuado para transcripción de alta precisión sin revisión.
- La cuantización int8 en WebGPU empeoró de forma significativa el WER en italiano según la model card.
- La model card no documenta sesgos específicos ni análisis de alucinación; al ser un modelo ASR, las salidas pueden contener transcripciones plausibles pero incorrectas en audio ruidoso o con acento.
- Los idiomas exactamente soportados no figuran en los metadatos del repositorio; la lista de la model card se limita a los ocho idiomas evaluados.
- Requiere `onnxruntime-genai==0.20.0` y `onnxruntime-ep-webgpu` 0.6.0 para WebGPU; versiones distintas no están validadas según la model card.
- Licencia Apache 2.0, compatible con uso comercial; verificar el cumplimiento de la licencia del modelo base si se redistribuye.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta; su adopción y mantenimiento no están contrastados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litetune/whisper-tiny-onnx-genai
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Variante LiteRT: https://huggingface.co/litetune/whisper-tiny-litert-lm
- Página del modelo en litetune: https://litetune.dev/models/speech/whisper-tiny
- Repositorio litetune en GitHub: https://github.com/DenisovAV/litetune
- Documentación de uso en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Documentación de formatos (fp16 e int8): https://github.com/DenisovAV/litetune/blob/main/docs/formats.md
- Conjunto de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
