# litetune/gemma-3-270m-it-onnx-genai

## Resumen

`litetune/gemma-3-270m-it-onnx-genai` es una conversion a ONNX Runtime GenAI del modelo `google/gemma-3-270m-it`, la variante instruction-tuned de 270 millones de parametros de la familia Gemma 3 de Google. El repositorio lo publica el proyecto litetune y distribuye cuatro carpetas optimizadas para ejecucion en dispositivo (CPU y GPU via WebGPU), lo que permite desplegar el modelo sin dependencias de servidores de inferencia tradicionales.

El modelo resuelve el problema de llevar un LLM instruction-tuned a entornos con recursos muy limitados, como moviles, navegadores o dispositivos edge, manteniendo un contexto de 32.000 tokens. La relevancia actual radica en que la conversion y cuantizacion se validan contra el modelo original en una tarea de clasificacion de emociones (1.000 frases de `dair-ai/emotion`), sin diferencias estadisticamente significativas de precision en ninguna de las cuatro variantes.

El paquete pesa 2,8 GB en total, pero cada variante individual ocupa entre 530 MB y 1,17 GB, y se ejecuta con ONNX Runtime GenAI 0.20.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), convertido a ONNX |
| Parametros totales | 270 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | fp32, fp16, int8 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma |
| Formato de pesos | ONNX (con `model.onnx.data`), carpetas separadas por backend y precision |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-3-270m-it`, un transformer decoder-only instruction-tuned de la familia Gemma 3 de Google. La model card no detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO especificas para esta variante de 270M; esa informacion no esta disponible en los datos proporcionados. Lo que si se documenta es el proceso de conversion: litetune 0.13.3 (`litetune convert onnx`) transforma los checkpoints del modelo original (revision `ac82b4e8`) en cuatro carpetas (cpu-fp32, cpu-int8, webgpu-fp16, webgpu-int8) y las verifica con `litetune verify` sobre ONNX Runtime GenAI 0.20.0.

Las variantes WebGPU aplican la opcion `enableMatmulFp32Accumulation` en `genai_config.json`, de modo que las sumas de productos MatMul se acumulan en float32 aunque los pesos esten en fp16 o int8. El proceso de verificacion comprueba antes de medir que cada archivo responde con tokens no vacios, no repetidos y sin tokens especiales, y que el runtime y el modelo original renderizan los mismos tokens de prompt.

## Capacidades

- Generacion de texto condicionada por prompts de chat con plantilla (`apply_chat_template`).
- Instrucciones de formato y tareas de clasificacion corta (el test de emociones usa una instruccion para responder con una de seis palabras).
- Contexto de hasta 32.000 tokens, gestionado por `max_length` en GeneratorParams.
- Ejecucion en dispositivo: CPU y GPU via WebGPU.
- Integracion en aplicaciones Flutter mediante `flutter_edge_ai_onnx` (lee las carpetas `cpu-*`).
- Inferencia en streaming token a token con `tokenizer.create_stream()`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Clasificacion de texto corta en dispositivo: usar la instruccion de una palabra (sadness, joy, love, anger, fear, surprise) para etiquetar mensajes de usuario en una app movil, con la variante `cpu-int8` (591 MB) y sin red.
- Asistente de chat embebido en aplicaciones Flutter: integrar `flutter_edge_ai_onnx` con las carpetas `cpu-*` para respuestas generativas basicas en apps moviles sin backend.
- Generacion de respuestas en navegador: emplear `webgpu-int8` (530 MB) con `onnxruntime-ep-webgpu` 0.6.0 para ejecutar el modelo en el cliente via WebGPU, evitando latencia de red y costes de servidor.
- Prototipado de generacion de texto en portatiles y estaciones sin GPU: la variante `cpu-fp32` (1,17 GB) reproduce el comportamiento del original en CPU (Apple M5 Pro probado), util para demos y pruebas de integracion.
- Filtros y resumenes de bajo coste en pipelines locales: con 32.000 tokens de contexto se pueden procesar documentos largos para resumen o extraccion de campos, aunque con la calidad acotada de un modelo de 270M.
- Educacion y prototipos de investigacion sobre cuantizacion y despliegue ONNX: la tabla de validacion par a par (1.000 filas, intervalos de confianza al 95%) sirve como referencia reproducible para evaluar el impacto real de la cuantizacion.
- Completado asistido dentro de herramientas de escritorio: script de Python con `onnxruntime_genai` para generar sugerencias de una frase en editores o utilidades ofimaticas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la de la verificacion de calidad de la conversion sobre `dair-ai/emotion` (1.000 frases, coincidencia exacta con una de seis emociones):

| Modelo | Precision | Cambio vs. original (puntos porcentuales) | Diferencia clara |
|---|---|---|---|
| Original (`google/gemma-3-270m-it`) | 27,0 % | — | — |
| `cpu-fp32/` | 27,2 % | +0,2 | No |
| `cpu-int8/` | 27,0 % | 0,0 | No |
| `webgpu-fp16/` | 27,2 % | +0,2 | No |
| `webgpu-int8/` | 26,9 % | -0,1 | No |

Intervalos de confianza al 95 % de "original menos archivo": `cpu-fp32` -0,0020 [-0,0073, +0,0018]; `cpu-int8` +0,0000 ± 0,0073; `webgpu-fp16` -0,0020 [-0,0073, +0,0018]; `webgpu-int8` +0,0010 [-0,0038, +0,0064]. Ninguno excluye el cero, por lo que la conversion y la cuantizacion no alteran de forma medible las respuestas del modelo.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 530 MB (`webgpu-int8`) y 591 MB (`cpu-int8`) para las variantes cuantizadas; 603 MB (`webgpu-fp16`) y 1,17 GB (`cpu-fp32`) para las variantes de mayor precision.
- GPU probada: el repositorio se ha probado en la GPU de un Apple M5 Pro mediante WebGPU, con `onnxruntime-ep-webgpu` 0.6.0. No se documentan pruebas en GPUs NVIDIA, AMD o Intel.
- CPU probada: Apple M5 Pro con ONNX Runtime GenAI 0.20.0.
- Colapso en GPU de consumo: las variantes `webgpu-*` son aptas para GPU disponibles via WebGPU en navegador y en dispositivos con el backend instalado; no se ofrecen datos de compatibilidad especifica con RTX, A100 ni H100.
- Opciones de despliegue: ONNX Runtime GenAI 0.20.0 (Python `onnxruntime_genai`), con `onnxruntime-ep-webgpu` 0.6.0 para las variantes WebGPU; apps Android, iOS, web y Flutter via `flutter_edge_ai_onnx` para las carpetas `cpu-*`. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| `litetune/gemma-3-270m-it-onnx-genai` | 270 M | 32.000 tokens | Gemma | ONNX Runtime GenAI, WebGPU, Flutter | Conversion cuantizada del original; 94 descargas al consultar |
| `google/gemma-3-270m-it` (original) | 270 M | 32.000 tokens | Gemma | Transformers, pytorch | Modelo base del que deriva el repositorio; precision 27,0 % en el test de emociones |
| Otras variantes de Gemma 3 de 270M en ONNX | No disponible | No disponible | Gemma | ONNX | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Es la conversion de un modelo de 270M, por lo que su calidad (27 % de precision exacta en clasificacion de emociones) refleja la del modelo base y no la de modelos mas grandes.
- Riesgo de alucinacion y de respuestas fuera de formato: la verificacion solo comprueba tokens no vacios, no repetidos y sin tokens especiales, no la correccion factual.
- La model card no informa de sesgos conocidos ni de los idiomas realmente soportados; el tag de Hugging Face indica "idiomas no disponibles".
- La licencia Gemma tiene condiciones de uso propias; aunque la informacion proporcionada menciona que el modelo base se distribuye bajo licencia Gemma, no se detallan aqui las restricciones concretas para uso comercial.
- Los datos de rendimiento solo cubren Apple M5 Pro; no hay pruebas documentadas en hardware Windows, Linux con GPU o moviles.
- Las variantes WebGPU requieren instalar `onnxruntime-ep-webgpu` 0.6.0 y registrar el execution provider antes de cargar el modelo.
- `max_length` cuenta prompt y respuesta juntos, por lo que con 32.000 tokens de contexto el limite efectivo de respuesta es el que reste.
- El repositorio tiene 0 likes y 94 descargas en el momento de la consulta; el soporte comunitario es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litetune/gemma-3-270m-it-onnx-genai
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Pagina del modelo en litetune: https://litetune.dev/models/gemma-3-270m
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Sitio litetune: https://litetune.dev
- Documentacion de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Uso en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Mediciones Gemma 3 270M: https://litetune.dev/measurements#a-second-family-and-the-second-scorer
- Mediciones ONNX por checkpoint: https://litetune.dev/measurements#the-same-checkpoints-as-onnx-folders
- Mediciones ONNX por execution provider: https://litetune.dev/measurements#onnx-folders-per-execution-provider
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
- Dataset de evaluacion: https://huggingface.co/datasets/dair-ai/emotion
