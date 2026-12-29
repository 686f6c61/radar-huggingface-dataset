# litetune/lfm2.5-350m-onnx-genai

## Resumen

`litetune/lfm2.5-350m-onnx-genai` es una conversión a ONNX Runtime GenAI del modelo `LiquidAI/LFM2.5-350M`, un modelo de generación de texto instruido de la familia LFM2.5 de Liquid AI, disenada para despliegue en dispositivo (on-device). El repositorio lo mantiene el usuario `litetune`, que aplica su propia herramienta de conversión y cuantización (`litetune convert onnx`) para generar cinco carpetas de pesos adaptadas a distintos backends: CPU (int4, int8) y WebGPU (fp16, int4, int8).

El modelo original tiene 350 millones de parámetros y una ventana de contexto de 32.768 tokens. Esta versión no añade capacidades nuevas: su propuesta es ofrecer el mismo modelo base en un formato ligero y portable, verificable en tamaño y huella de cuantización, utilizable desde Python con `onnxruntime-genai 0.20.0` o en aplicaciones Flutter, Android, iOS y web.

Es relevante ahora para desarrolladores que necesitan ejecutar generación de texto de forma local en hardware modesto (portátiles, móviles, navegador) sin depender de GPUs de datacenter, y para quienes quieren medir el efecto real de la cuantización con una metodología publicada (prueba sobre el conjunto `dair-ai/emotion` con 1.000 frases y verificación estadística de McNemar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM2.5 de Liquid AI; el repository solo indica modelo de texto híbrido de la familia LFM2.5) |
| Parametros totales | 350 millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | int4, int8, fp16 (según carpeta) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | ONNX (carpetas con `model.onnx` y `model.onnx.data`) para ONNX Runtime GenAI 0.20.0 |
| Tamaño del repositorio | 2,2 GB |
| Backends soportados | CPU y GPU vía WebGPU (`onnxruntime-ep-webgpu 0.6.0`) |
| Librería | onnxruntime-genai |
| Modelo base | LiquidAI/LFM2.5-350M (revisión `9921cd4d`) |
| Pipeline | text-generation |
| Descargas | 124 |
| Likes | 0 |
| Creado / actualizado | 2026-12-26 / 2026-12-28 |

## Arquitectura y entrenamiento

El repositorio no contiene documentación sobre la arquitectura interna del modelo original más allá de describirlo como un modelo de texto de propósito general, instruido, perteneciente a la familia híbrida LFM2.5 de Liquid AI y orientado al despliegue en dispositivo. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas concretas (atención lineal, decodificación especulativa, mezcla de expertos, etc.). El dato arquitectónico verificable es la ventana de contexto de 32.768 tokens y el tamaño de 350 millones de parámetros.

Lo que sí documenta la model card es el proceso de conversión y cuantización: los pesos se derivan de `LiquidAI/LFM2.5-350M` en la revisión `9921cd4d` y se transforman con `litetune 0.13.1` (`litetune convert onnx`), verificándose con `litetune verify` sobre ONNX Runtime GenAI 0.20.0. Antes de medir, la verificación comprueba que cada variante responde (sin respuestas vacías, repetidas ni de tokens especiales) y que el runtime y el modelo original tokenizan el mismo prompt. La comparativa de precisión usa 1.000 frases de `dair-ai/emotion` con instrucción de etiquetar con una de seis emociones (sadness, joy, love, anger, fear, surprise), contando solo aciertos exactos, y un contraste de McNemar con intervalo de confianza del 95 % sobre respuestas emparejadas.

## Capacidades

- Generación de texto en modalidad chat, con plantilla de conversación (`apply_chat_template`) y prompt de generación.
- Instrucciones en un turno (modelo instruction-tuned), según la descripción del modelo base.
- Despliegue en dispositivo: ejecución en CPU y en GPU vía WebGPU con ONNX Runtime GenAI.
- Integración en aplicaciones Flutter mediante `flutter_edge_ai_onnx` (lee las carpetas `cpu-*`), y en Android, iOS y web siguiendo la guía de litetune.
- Generación en streaming de tokens (`tokenizer.create_stream()` y bucle `generate_next_token()`).
- Control del límite total de generación mediante `max_length` (cuenta prompt y respuesta conjuntamente).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de texto ligera en dispositivo: la propia model card emplea el modelo para etiquetar emociones en frases; puede integrarse en una app móvil u ordenador portátil para tareas de etiquetado simple sin conexión, con la ventaja de una huella de 300 MB en int4.
- Generación de texto offline en aplicaciones de escritorio: con la carpeta `cpu-int4/` (300 MB) se puede ofrecer asistencia de redacción básica en un portátil sin GPU, usando ONNX Runtime GenAI desde Python.
- Aplicaciones web o PWA con inferencia en cliente: la carpeta `webgpu-int4/` (261 MB) se carga con `onnxruntime-ep-webgpu 0.6.0` y permite generar texto en el navegador con GPU del usuario, sin enviar datos a un servidor.
- Integración en apps Flutter multiplataforma: `flutter_edge_ai_onnx` lee directamente las carpetas `cpu-*`, lo que facilita incrustar un generador de texto en una app móvil Android o iOS.
- Prototipado y experimentación con cuantizaciones: el repositorio publica cinco variantes con hashes `sha256` y métricas de precisión emparejadas, lo que resulta útil para comparar fp16 frente a int8 e int4 en el propio hardware del desarrollador.
- Evaluación previa de modelos en dispositivo para pipelines de IA embebida: antes de adoptar un modelo mayor de la familia LFM2.5, se puede validar el formato ONNX, la latencia cualitativa y el flujo de integración con un modelo de 350 M y 32.768 tokens de contexto.
- Aplicaciones móviles con requisitos de privacidad: al ejecutarse en local con WebGPU o CPU, el texto del usuario no abandona el dispositivo, lo que encaja en escenarios de procesamiento de notas o mensajes sensibles con modelos pequeños.

## Benchmarks y rendimiento

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única metricación publicada es la prueba de cambio de precisión por cuantización sobre `dair-ai/emotion` (1.000 frases):

| Modelo | Precisión | Cambio respecto al original |
|---|---|---|
| Original (`LiquidAI/LFM2.5-350M`, float32) | 9,0 % | — |
| `cpu-int4/` | 9,0 % | sin diferencia clara |
| `cpu-int8/` | 9,2 % | sin diferencia clara (+0,2 puntos) |
| `webgpu-fp16/` | 9,0 % | sin diferencia clara |
| `webgpu-int4/` | 9,4 % | sin diferencia clara (+0,4 puntos) |
| `webgpu-int8/` | 9,5 % | sin diferencia clara (+0,5 puntos) |

Contraste estadístico publicado (original − archivo, intervalo 95 % de McNemar, 1.000 filas):

| Carpeta | Receta | Bytes | sha256 (`model.onnx.data`) | Original − archivo, 95 % | Diferencia clara |
|---|---|---|---|---|---|
| `cpu-int4/` | int4 | 299.602.971 | `c9b2d73a` | +0,0000 ±0,0147 | no |
| `cpu-int8/` | int8 | 512.152.838 | `f4978097` | −0,0020 ±0,0048 | no |
| `webgpu-fp16/` | fp16 | 730.220.572 | `d61a248e` | +0,0000 ±0,0055 | no |
| `webgpu-int4/` | int4 | 260.924.897 | `5ea71885` | −0,0040 ±0,0149 | no |
| `webgpu-int8/` | int8 | 469.280.435 | `8619c390` | −0,0050 ±0,0065 | no |

La precisión absoluta del 9 % en la tarea de emociones es muy baja (basa la probabilidad aleatoria, 16,7 %, a un modelo aún más débil que el azar), por lo que el experimento debe interpretarse como una verificación de que la conversión no altera las respuestas, no como una medida de calidad del modelo.

## Requisitos de hardware

- Tamaño de pesos por variante: `webgpu-int4/` 260.924.897 bytes (261 MB), `cpu-int4/` 299.602.971 bytes (300 MB), `webgpu-int8/` 469.280.435 bytes (469 MB), `cpu-int8/` 512.152.838 bytes (512 MB), `webgpu-fp16/` 730.220.572 bytes (730 MB). Este tamaño cubre los pesos; la VRAM efectiva depende del runtime, del contexto activo y de la implementación de atención.
- Con 350 M de parámetros y estas huellas, el modelo cabe en cualquier GPU de consumo, en CPU de portátiles modernos e incluso en dispositivos móviles; no requiere GPU de datacenter (A100, H100 o similares) por tamaño.
- Compatibilidad verificada por el autor: CPU en Apple M5 Pro (ONNX Runtime GenAI 0.20.0) y GPU del mismo Mac con `onnxruntime-ep-webgpu 0.6.0`. No se publican pruebas en RTX 4090, otras GPUs de consumo, ni en Android, iOS o navegador, aunque sí se enlazan instrucciones para esas plataformas.
- Opciones de despliegue: `onnxruntime-genai==0.20.0` desde Python; `onnxruntime-ep-webgpu==0.6.0` para WebGPU; `flutter_edge_ai_onnx` para Flutter; y la guía de litetune para integrar los archivos en apps Android, iOS, web o Flutter. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles; la model card no publica medidas de velocidad ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de tamaño equivalente en la información proporcionada. Los datos de referencia disponibles son únicamente la relación entre esta conversión y su modelo base:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LiquidAI/LFM2.5-350M` (original) | 350 M | 32.768 tokens | pesos Transformers del repositorio original | lfm1.0 | Hugging Face (`LiquidAI/LFM2.5-350M`, revisión `9921cd4d`) |
| `litetune/lfm2.5-350m-onnx-genai` (esta versión) | 350 M | 32.768 tokens | ONNX + ONNX Runtime GenAI | lfm1.0 | Hugging Face (este repositorio) |
| Otros modelos de 350 M de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La precisión del modelo original en la prueba de emociones es del 9,0 % en una tarea de seis clases, por debajo del 16,7 % de una elección aleatoria: la prueba sirve para verificar la conversión, pero sugiere una calidad débil en clasificación de texto con etiqueta exacta. No hay otros benchmarks para valorar el rendimiento real en otras tareas.
- No hay idiomas declarados en la model card ni en las etiquetas de Hugging Face; no se puede asegurar el rendimiento multilingüe.
- Licencia `lfm1.0` (campo `license: other` a nivel de repositorio): es necesario revisar el archivo `LICENSE` del modelo base antes de cualquier uso comercial o redistribución; no se incluyen aquí los términos.
- No se documentan límites de contexto efectivos distintos de los 32.768 tokens nominales, ni comportamiento con prompts largos en los runtimes ONNX.
- El repositorio contiene cinco carpetas de descarga; usar una sola carpeta y no el repositorio completo, y verificar el `sha256` de `model.onnx.data` si se necesita trazabilidad.
- `max_length` en `GeneratorParams` cuenta prompt más respuesta; con contexto largo se debe ajustar para no truncar la salida.
- La compatibilidad se ha comprobado solo en Apple M5 Pro con ONNX Runtime GenAI 0.20.0 (CPU y WebGPU); otros sistemas y versiones de runtime no están verificados.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no conviene asumirlas en producción.
- Riesgo de alucinación y sesgos: no se publica información específica; al ser un modelo de 350 M de uso general, debe tratarse con cautela en aplicaciones sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litetune/lfm2.5-350m-onnx-genai
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Página del modelo en litetune.dev: https://litetune.dev/models/lfm2-5-350m
- Mediciones de litetune para LFM2.5-350M: https://litetune.dev/measurements#liquidai-lfm25
- Mediciones de carpetas ONNX de los mismos checkpoints: https://litetune.dev/measurements#the-same-checkpoints-as-onnx-folders
- Mediciones de carpetas ONNX por execution provider: https://litetune.dev/measurements#onnx-folders-per-execution-provider
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Documentación de `litetune verify`: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Guía para usar los archivos en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Paquete Flutter `flutter_edge_ai_onnx`: https://pub.dev/packages/flutter_edge_ai_onnx
- Sitio litetune: https://litetune.dev
- Conjunto de datos de la verificación: `dair-ai/emotion` (referenciado en la model card; enlace no proporcionado)
