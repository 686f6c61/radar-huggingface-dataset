# Goshenkata/vela3.1-pico-150m-ONNX-fast

## Resumen

Vela 3.1 pico 150M (ONNX-fast) es una conversión optimizada para WebGPU de un modelo de clasificación de texto de 150 millones de parámetros. Lo publica el usuario Goshenkata a partir de la conversión ONNX de GIA-UH, que a su vez deriva del modelo original `vllm-sr/vela3.1-pico-150m` de vLLM Semantic Router / KR Labs, basado en `dmis-lab/UltraBERT-150M`. Su función es responder preguntas de opción múltiple y de sí/no sobre un texto dado.

El modelo se distribuye como un único fichero ONNX de precisión mixta (`model_fp16.onnx`, 0,31 GB) pensado para ejecutarse en el navegador mediante transformers.js y WebGPU. La modificación principal no implica reentrenamiento: fusiona operadores y pasa el encoder a FP16 para reducir el número de dispatches en GPU de 1211 a 481 por llamada, lo que reduce la latencia entre un 30 % y un 50 % según el navegador.

Su relevancia radica en que permite ejecutar un clasificador de decisión completamente en cliente, sin servidor, con latencias de entre 11 y 47 ms en una GPU de portátil (RTX 4070 Laptop), lo que abre la puerta a filtrado, moderación o enrutamiento de decisiones en aplicaciones web en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (derivado de UltraBERT-150M), exportado a ONNX |
| Parametros totales | 150 millones (denominacion del modelo; no se detalla el desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en esta version (el original acepta 32768) |
| Tipos de cuantizacion | FP16 para el encoder; FP32 para máscaras de atención y cabeza de decisión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_fp16.onnx`, 0,31 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 150 millones de parámetros derivado de `dmis-lab/UltraBERT-150M`, adaptado como modelo de decisión para responder preguntas de opción múltiple y de sí/no sobre un texto. La tarea se resuelve mediante una cabeza de clasificación que produce logits por opción a partir de los token ids de entrada.

No se ha realizado ningún reentrenamiento en esta conversión. Los cambios son de optimización de grafo y precisión: se fusionan operadores pequeños (normalización, atención, rotary embedding y activación) en operadores únicos, y se convierte el encoder de FP32 a FP16, manteniendo las máscaras de atención y la cabeza de decisión en FP32. No hay información disponible sobre el dataset de entrenamiento original, el número de tokens, la composición del corpus ni si se aplicó RLHF o DPO.

## Capacidades

- Clasificación de texto: responde preguntas de sí/no y de opción múltiple sobre un texto de entrada.
- Modelo de decisión: diseñado para enrutamiento y toma de decisiones binarias o multiopción.
- Ejecución en navegador mediante transformers.js con backend WebGPU.
- Inferencia en cliente sin servidor, con soporte de FP16 en GPU.
- Entrada de hasta 4096 tokens en esta versión.
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión ni audio según la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Moderación de contenido en el navegador: el modelo puede clasificar si un texto cumple una política concreta (por ejemplo, "¿este comentario es spam?") ejecutándose en WebGPU del cliente, sin enviar datos a un servidor y con latencias de 11-47 ms.
- Enrutamiento de consultas en aplicaciones web: decidir a qué flujo o endpoint debe ir una petición del usuario (soporte, ventas, técnico) mediante preguntas de opción múltiple sobre el texto de la consulta.
- Filtrado de formularios y solicitudes: validar automáticamente si una descripción cumple criterios de admisión (por ejemplo, "¿el texto describe un producto físico?") antes de enviarla al backend.
- Clasificación de tickets en clientes ligeros: integrar el modelo en una SPA o extensión para etiquetar incidencias por categoría o urgencia usando preguntas sí/no y de opción múltiple.
- Sistemas de decisión en edge: desplegar en dispositivos con GPU compatible con WebGPU para tareas de clasificación de baja latencia donde no se puede depender de conectividad.
- Evaluación de contenido en pipelines de anotación: usar el modelo como preetiquetador en herramientas de etiquetado web, reduciendo el trabajo manual con una ventana de 4096 tokens por documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de latencia en una NVIDIA RTX 4070 Laptop GPU para tres preguntas sí/no sobre un texto:

| Texto | Chromium, original | Chromium, este fichero | Firefox, original | Firefox, este fichero |
|---|---|---|---|---|
| 1 frase | 18,6 ms | 11,6 ms | 34,9 ms | 17,1 ms |
| 4 frases | 31,8 ms | 19,9 ms | 47,3 ms | 44,1 ms |
| 12 frases | 74,4 ms | 46,8 ms | 130,3 ms | 127,8 ms |

Según el autor, sobre 1845 preguntas sí/no en Chromium las probabilidades se desviaron como máximo 0,11 respecto al fichero original (0,001 de media).

## Requisitos de hardware

- VRAM estimada: el fichero pesa 0,31 GB en FP16; el uso real de memoria en GPU será algo superior por buffers intermedios y máscaras en FP32.
- GPU recomendadas: cualquier GPU con soporte de la característica WebGPU `shader-f16`. Las mediciones publicadas se hicieron en una NVIDIA RTX 4070 Laptop.
- Cabe en GPU de consumo: sí, en GPUs de portátil y escritorio con WebGPU y `shader-f16`; en GPUs sin `shader-f16` hay que usar el fichero original.
- Opciones de despliegue: transformers.js en navegador (Chromium y Firefox) con backend WebGPU; el fichero ONNX puede cargarse con otros runtimes ONNX, aunque no se documentan en la información disponible.
- Latencia: 11,6 ms (1 frase) a 46,8 ms (12 frases) en Chromium sobre RTX 4070 Laptop; en Firefox, de 17,1 ms a 127,8 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Goshenkata/vela3.1-pico-150m-ONNX-fast | 150 M | 4096 | ONNX FP16 | Apache 2.0 | Optimizado para WebGPU; 481 dispatches |
| gia-uh/vela3.1-pico-150m-ONNX | 150 M | No disponible | ONNX | No disponible | Conversión original, 1211 dispatches |
| vllm-sr/vela3.1-pico-150m | 150 M | 32768 | No disponible | No disponible | Modelo base original |
| dmis-lab/UltraBERT-150M | 150 M | No disponible | No disponible | No disponible | Modelo del que deriva Vela 3.1 pico |

## Limitaciones y advertencias

- Requiere que la GPU soporte la característica WebGPU `shader-f16`; en GPUs sin ella debe usarse el fichero original.
- La longitud de contexto se reduce a 4096 tokens frente a los 32768 del modelo original.
- El modelo solo responde preguntas de opción múltiple y sí/no; no genera texto libre ni soporta tool calling.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Riesgo de alucinación en el sentido de respuestas incorrectas a las preguntas de decisión: no hay benchmarks publicados que cuantifiquen su precisión.
- La conversión a FP16 introduce desviaciones de probabilidad de hasta 0,11 respecto al fichero original en las mediciones del autor.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0 permite uso comercial, con atribución a vLLM Semantic Router / KR Labs y a GIA-UH / decision-toolkit según el NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Goshenkata/vela3.1-pico-150m-ONNX-fast
- Conversión ONNX original: https://huggingface.co/gia-uh/vela3.1-pico-150m-ONNX
- Modelo base: https://huggingface.co/vllm-sr/vela3.1-pico-150m
- Modelo de origen: https://huggingface.co/dmis-lab/UltraBERT-150M
