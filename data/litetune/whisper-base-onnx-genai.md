# litetune/whisper-base-onnx-genai

## Resumen
`litetune/whisper-base-onnx-genai` es una conversión y cuantización de `openai/whisper-base` (74 millones de parámetros) empaquetada en formato ONNX para su ejecución con la librería `onnxruntime-genai`. La publica el proyecto litetune y su objetivo es llevar el reconocimiento automático de voz de Whisper a entornos de dispositivo (CPU y GPU vía WebGPU) sin depender del stack de PyTorch ni de Transformers, manteniendo una calidad de transcripción equivalente al modelo original.

El paquete ofrece seis variantes según el backend y la precisión: `cpu-fp32`, `cpu-fp16`, `cpu-int8`, `webgpu-fp32`, `webgpu-fp16` y `webgpu-int8`, que van desde los 294 MB hasta los 83 MB. Whisper base acepta clips de audio de hasta 30 segundos en formato 16 kHz mono y transcribe en el idioma que se indique en el prompt, mediante tokens especiales como `<|en|>` o `<|de|>`.

La relevancia práctica reside en el despliegue: la variante `webgpu-int8` ocupa 83 MB y puede ejecutarse en el navegador o en aplicaciones móviles y de escritorio a través de WebGPU, con errores de transcripción prácticamente idénticos a los del modelo original en las pruebas publicadas. La licencia Apache 2.0 y la integración con `onnxruntime-genai` 0.20.0 simplifican su incorporación a productos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base original, convertido a ONNX) |
| Parametros totales | 74 millones (modelo base `openai/whisper-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de contexto textual; ventana de audio de 30 segundos por clip (16 kHz mono) |
| Tipos de cuantizacion | fp32, fp16 e int8 (pesos int8 con activaciones cuantizadas en tiempo de ejecución) |
| Idiomas soportados | No disponibles en los metadatos del repositorio; el modelo base Whisper soporta multilingüe y la model card muestra resultados en inglés, español, alemán, francés, italiano, ruso, chino y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con archivos `.onnx.data` separados), empaquetado para `onnxruntime-genai` |

## Arquitectura y entrenamiento
El modelo subyacente es `openai/whisper-base`, un transformer encoder-decoder de 74 millones de parámetros entrenado por OpenAI sobre 680.000 horas de audio etiquetado. El encoder procesa la señal de audio de 30 segundos a 16 kHz y el decoder genera la transcripción token a token, guiado por un prompt que indica idioma y tarea (transcribir o traducir).

Esta versión concreta no añade entrenamiento propio: litetune realizó una conversión y cuantización (`litetune convert onnx`) verificada con `litetune verify` sobre la revisión `e37978b9` de `openai/whisper-base`. Se generan variantes fp32, fp16 (pesos float16) e int8 (pesos int8 con activaciones cuantizadas en ejecución) para dos backends: CPU y WebGPU. La model card indica explícitamente que la verificación comprueba si la conversión ha alterado las transcripciones, no si el modelo ha mejorado respecto al original.

## Capacidades
- Reconocimiento automático de voz (ASR): transcripción de clips de hasta 30 segundos en audio de 16 kHz mono.
- Transcripción en el idioma indicado mediante el prompt, p. ej. `<|en|>`, `<|de|>`, y con token de tarea `<|transcribe|>`.
- Generación de transcripciones sin marcas de tiempo cuando se usa el token `<|notimestamps|>`.
- Decodificación greedy determinista con `do_sample=False` en el ejemplo de la model card.
- Ejecución en CPU mediante `onnxruntime-genai` y en GPU mediante `onnxruntime-ep-webgpu` (WebGPU), lo que permite su uso en aplicaciones web, Android, iOS y Flutter.
- Índice de error de palabra o carácter equivalente al del modelo original en las pruebas publicadas.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso
- Dictado y transcripción en aplicaciones de escritorio: con `cpu-int8` (88 MB) el modelo puede integrarse como librería ONNX en apps de notas o editores de texto sin dependencias de Python, ejecutando la inferencia en CPU local.
- Transcripción en el navegador: la variante `webgpu-int8` (83 MB) permite transcribir audio directamente en el cliente vía WebGPU, evitando enviar grabaciones a un servidor y reduciendo latencia y coste.
- Apps móviles multiplataforma: en Android, iOS y Flutter (según la documentación de litetune) se puede usar la variante int8 para transcribir mensajes de voz de usuarios con recursos limitados.
- Subtitulado de clips cortos: integrado en un pipeline de vídeo corto (por ejemplo, redes sociales), transcribe segmentos de hasta 30 segundos por bloque con tokens de idioma configurables.
- Tareas de voz en dispositivos sin conexión: aplicaciones de campo, dispositivos industriales o asistentes offline que requieren ASR sin cloud y con licencia Apache 2.0 para redistribución.
- Preprocesado de audio para búsqueda y análisis: transcripción en lote de grabaciones en varios idiomas (inglés, español, alemán, francés, italiano, ruso, chino, japonés, según las pruebas) para generar metadatos indexables.
- Prototipado rápido de pipelines ASR: al usar `onnxruntime-genai` 0.20.0 con un ejemplo de ~20 líneas de Python, sirve para validar un flujo de transcripción antes de invertir en modelos mayores.

## Benchmarks y rendimiento

La model card reporta WER (y CER para chino y japonés) comparando cada variante con `openai/whisper-base` en float32 (Transformers), sobre clips del test de FLEURS, con decodificación greedy.

En CPU, 400 clips (50 por idioma):

| Carpeta | English (WER) | Spanish (WER) | German (WER) | French (WER) | Italian (WER) | Russian (WER) | Chinese (CER) | Japanese (CER) | All, WER | All, CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Modelo original | 13,4 % | 16,8 % | 20,5 % | 27,4 % | 20,6 % | 21,9 % | 36,3 % | 26,2 % | 20,3 % | 9,3 % |
| `cpu-fp32/` | 13,0 % | 16,7 % | 20,7 % | 27,4 % | 20,6 % | 21,9 % | 36,4 % | 26,0 % | 20,2 % | 9,3 % |
| `cpu-fp16/` | 13,0 % | 16,7 % | 20,7 % | 27,3 % | 20,6 % | 22,0 % | 36,4 % | 26,0 % | 20,2 % | 9,2 % |
| `cpu-int8/` | 13,4 % | 13,8 % | 20,4 % | 27,5 % | 20,7 % | 21,3 % | 36,5 % | 25,9 % | 19,7 % | 9,1 % |

En GPU vía WebGPU, 200 de los mismos clips (los primeros 25 de cada idioma):

| Carpeta | English (WER) | Spanish (WER) | German (WER) | French (WER) | Italian (WER) | Russian (WER) | Chinese (CER) | Japanese (CER) | All, WER | All, CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Modelo original | 13,9 % | 16,5 % | 20,9 % | 24,5 % | 19,2 % | 24,8 % | 37,1 % | 22,3 % | 20,0 % | 9,1 % |
| `webgpu-fp32/` | 13,3 % | 16,2 % | 21,2 % | 24,5 % | 19,2 % | 24,8 % | 37,1 % | 22,3 % | 19,9 % | 9,0 % |
| `webgpu-fp16/` | 13,3 % | 16,4 % | 21,4 % | 24,1 % | 19,2 % | 24,2 % | 38,6 % | 22,9 % | 19,8 % | 9,1 % |
| `webgpu-int8/` | 12,6 % | 16,2 % | 21,2 % | 23,8 % | 19,0 % | 25,2 % | 37,1 % | 22,4 % | 19,7 % | 8,9 % |

La model card indica que las celdas sin marca están dentro de la incertidumbre del test (el intervalo de confianza al 95 % de la diferencia emparejada incluye cero); no se marcan diferencias claramente superiores o inferiores en ninguna columna.

## Requisitos de hardware
- VRAM/RAM para inferencia: no se reportan cifras de memoria en ejecución, solo tamaños de descarga: `cpu-fp32` 294 MB, `cpu-fp16` 149 MB, `cpu-int8` 88 MB, `webgpu-fp32` 294 MB, `webgpu-fp16` 149 MB y `webgpu-int8` 83 MB.
- GPU recomendadas: no disponibles; las pruebas de la model card se hicieron en la GPU de un Mac con Apple M5 Pro mediante `onnxruntime-ep-webgpu` 0.6.0.
- Cabe en GPU de consumo: no se especifica; con 83–294 MB de pesos es esperable que quepa en GPUs muy modestas y, de hecho, está pensado para ejecución on-device.
- Opciones de despliegue: `onnxruntime-genai` 0.20.0 para CPU y `onnxruntime-ep-webgpu` 0.6.0 para GPU vía WebGPU; también en aplicaciones Android, iOS, web o Flutter según la documentación de litetune. No hay artefactos GGUF, llama.cpp ni vLLM documentados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de audio | Formato de despliegue | Licencia | Calidad reportada |
|---|---|---|---|---|---|
| `litetune/whisper-base-onnx-genai` (`webgpu-int8`) | 74 M | 30 s | ONNX (`onnxruntime-genai`) | Apache 2.0 | WER global 19,7 % (FLEURS, 200 clips, 8 idiomas) |
| `openai/whisper-base` (original) | 74 M | 30 s | PyTorch/Transformers | Apache 2.0 | WER global 20,0 % en el mismo subconjunto; 20,3 % en 400 clips |
| `litetune/whisper-base-litert-lm` | 74 M | 30 s | LiteRT | No especificada en la información disponible; el modelo base es Apache 2.0 | No disponible |
| `openai/whisper-small` | 244 M | 30 s | PyTorch/Transformers | Apache 2.0 | No disponible en la información proporcionada |

La comparativa directa que sí se puede hacer es con el propio `openai/whisper-base`: mismas capacidades, misma licencia y calidad estadísticamente equivalente en las pruebas de litetune, con la diferencia del formato de ejecución (ONNX + WebGPU/CPU frente a PyTorch).

## Limitaciones y advertencias
- Riesgo de alucinación: Whisper es conocido por generar texto plausible en silencios, música o audio muy ruidoso; la model card no reporta controles específicos para mitigarlo en esta conversión.
- Calidad dependiente del idioma: los datos de FLEURS muestran WER alto en francés (≈24–27 %) y CER alto en chino (≈36–39 %), por lo que no es recomendable para aplicaciones de precisión en esos idiomas.
- La ventana de audio está limitada a 30 segundos por clipl; audios más largos deben trocearse en un pipeline externo.
- Token de idioma manual: el prompt de ejemplo requiere indicar explícitamente el token de idioma (`<|en|>`, `<|de|>`, etc.); no se describe detección automática de idioma en la quick start.
- Sesgos: no se documentan análisis de sesgos por acento, género o variedad dialectal.
- Licencia: Apache 2.0 permite uso comercial y redistribución; no se observan restricciones adicionales en la información disponible, pero conviene verificar la licencia del modelo base (`openai/whisper-base` es Apache 2.0).
- Advertencia de producción: los resultados publicados provienen de dos pruebas pequeñas (400 y 200 clips) y con textos de referencia de FLEURS; deben validarse en el dominio real de despliegue, especialmente con ruido y acentos.
- Compatibilidad verificada solo en Apple M5 Pro (CPU y WebGPU), con `onnxruntime-genai` 0.20.0 y `onnxruntime-ep-webgpu` 0.6.0; no se documenta compatibilidad con GPUs NVIDIA/AMD ni con Windows o Linux.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción comunitaria ni soporte continuado.

## Enlaces
- Hugging Face: https://huggingface.co/litetune/whisper-base-onnx-genai
- Modelo base: https://huggingface.co/openai/whisper-base
- Variante LiteRT: https://huggingface.co/litetune/whisper-base-litert-lm
- Página del proyecto: https://litetune.dev/models/speech/whisper-base
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Documentación de formatos: https://github.com/DenisovAV/litetune/blob/main/docs/formats.md
- Guía para apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Sitio de litetune: https://litetune.dev
