# litetune/lfm2-700m-onnx-genai

## Resumen

LFM2-700M es un modelo de lenguaje de 700 millones de parámetros desarrollado por Liquid AI, post-entrenado como parte de la familia LFM2 (Liquid Foundation Models) diseñada para despliegue en el borde y en dispositivo (edge AI, on-device). La arquitectura es híbrida y admite un contexto de 32.768 tokens orientado a generación de texto en entornos con recursos limitados.

Esta ficha documenta la conversión y cuantización publicada por litetune bajo el identificador `litetune/lfm2-700m-onnx-genai`: seis carpetas de modelo en formato ONNX para ONNX Runtime GenAI 0.20.0, cubriendo CPU (fp32, int8, int4) y GPU mediante WebGPU (fp16, int8, int4). El modelo base es `LiquidAI/LFM2-700M` (revisión `86f49fc9`).

Es relevante ahora porque permite ejecutar un LLM de 700M con 32K de contexto en CPU, navegador o dispositivos con GPU vía WebGPU sin necesidad de servidores de inferencia, con verificaciones empíricas publicadas de fidelidad entre las variantes cuantizadas y el original. El repositorio ocupa 7,5 GB y acumula 273 descargas desde su creación el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida propia de la familia LFM2 de Liquid AI (detalle interno no disponible en la información proporcionada) |
| Parametros totales | 700M (según nomenclatura y modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | fp32, fp16, int8, int4 (variantes por hardware: cpu-fp32, cpu-int8, cpu-int4, webgpu-fp16, webgpu-int8, webgpu-int4) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (licencia propia de Liquid AI, categoría "other" en Hugging Face) |
| Formato de pesos | ONNX (con `model.onnx.data`), formato ONNX Runtime GenAI 0.20.0 |
| Tamaño del repositorio | 7,5 GB |
| Modelo base | LiquidAI/LFM2-700M (revisión 86f49fc9) |
| Librería | onnxruntime-genai 0.20.0 |
| Tamaños por carpeta | cpu-fp32: 3,01 GB · cpu-int8: 986 MB · cpu-int4: 566 MB · webgpu-fp16: 1,51 GB · webgpu-int8: 917 MB · webgpu-int4: 503 MB |
| Operaciones WebGPU | `enableMatmulFp32Accumulation` en fp16 e int8 para acumulación en fp32 de MatMuls |

## Arquitectura y entrenamiento

El modelo base `LiquidAI/LFM2-700M` es un checkpoint post-entrenado de LFM2, la familia híbrida de Liquid AI orientada a inferencia en dispositivo. La información proporcionada no detalla la composición interna de la arquitectura (mezcla de bloques Transformer, capas recurrentes u otras primitivas), el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Lo que sí se especifica es la ventana de contexto de 32.768 tokens y la naturaleza de modelo híbrido.

Sobre la conversión: litetune 0.13.3 ejecutó `litetune convert onnx` sobre la revisión `86f49fc9` del modelo base, produciendo seis carpetas (fp32, fp16, int8, int4 para CPU y WebGPU). Las variantes webgpu-fp16 y webgpu-int8 activan `enableMatmulFp32Accumulation` en `genai_config.json` para acumular MatMuls en fp32. La verificación (`litetune verify`) comprueba previamente que cada archivo responde (sin respuestas vacías, repetidas ni tokens especiales) y que el runtime y el modelo original renderizan los mismos tokens de prompt; después compara la precisión contra el original en 1.000 frases del dataset `dair-ai/emotion` con instrucción de responder con una de seis emociones (sadness, joy, love, anger, fear, surprise), contando acierto solo con la palabra exacta.

## Capacidades

- Generación de texto en inglés (u otros idiomas, sin lista explícita publicada) con ventana de 32.768 tokens.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template` en el tokenizador de ONNX Runtime GenAI).
- Streaming token a token (`create_stream`) y decodificación incremental.
- Clasificación de emociones en seis categorías (sadness, joy, love, anger, fear, surprise) según el test publicado, con una precisión del 42,6 % en el original.
- Ejecución en CPU sin GPU y en GPU vía WebGPU, incluida integración en Flutter (`flutter_edge_ai_onnx`) y en apps Android, iOS o web.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes, multi-step reasoning o thinking mode: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Chat local en escritorio sin GPU: con `cpu-int4/` (566 MB) el modelo corre en CPU de portátiles o equipos de desarrollo usando ONNX Runtime GenAI, suficiente para prototipos de asistentes con 32K de contexto sin servidores externos.
- Clasificación de texto con instrucciones: el test de emociones demuestra que puede usarse para etiquetado de sentimiento en seis clases; útil en canalizaciones de análisis de reseñas o mensajes con datos no sensibles que no deben salir del dispositivo.
- Aplicaciones móviles y Flutter embebidas: `flutter_edge_ai_onnx` lee las carpetas `cpu-*`, permitiendo integrar generación de texto offline en apps Flutter sin backend.
- Inclusión de LLM en el navegador vía WebGPU: las carpetas `webgpu-int4/` (503 MB) y `webgpu-int8/` (917 MB) permiten inferencia en cliente con acumulación fp32 en MatMuls, útil para funcionalidades de texto en aplicaciones web con privacidad local.
- Generación asistida en entornos de borde con GPU limitada: `webgpu-fp16/` (1,51 GB) proporciona un punto intermedio de fidelidad y latencia en GPU de portátiles y estaciones de trabajo pequeñas.
- Resumen y transformación de textos largos: la ventana de 32.768 tokens permite procesar documentos técnicos extensos en CPU con `cpu-int8/` (986 MB) evitando llamadas externas.
- Pipeline de conversión y verificación para otros modelos: el flujo `litetune convert onnx` + `litetune verify` documentado sirve como plantilla reproducible para portar modelos Liquid a ONNX Runtime GenAI en hardware propio.

## Benchmarks y rendimiento

Los únicos datos publicados son la prueba de clasificación de emociones sobre 1.000 frases de `dair-ai/emotion`, con instrucción de una de seis palabras y acierto exacto.

| Modelo o carpeta | Precisión | Cambio vs. original | Intervalo 95 % (original − archivo) | ¿Diferencia clara? |
|---|---|---|---|---|
| Original (LiquidAI/LFM2-700M, float32 en Transformers) | 42,6 % | — | — | — |
| `cpu-fp32/` | 42,6 % | 0,0 pp | +0,0000 [-0,0038, +0,0038] | No |
| `cpu-int8/` | 42,8 % | +0,2 pp | -0,0020 ±0,0048 | No |
| `cpu-int4/` | 43,5 % | +0,9 pp | -0,0090 ±0,0134 | No |
| `webgpu-fp16/` | 42,6 % | 0,0 pp | +0,0000 [-0,0038, +0,0038] | No |
| `webgpu-int8/` | 42,7 % | +0,1 pp | -0,0010 [-0,0076, +0,0052] | No |
| `webgpu-int4/` | 43,5 % | +0,9 pp | -0,0090 ±0,0137 | No |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- CPU: soportado nativamente con las carpetas `cpu-*`. Tamaño en disco de 3,01 GB (fp32), 986 MB (int8) y 566 MB (int4).
- GPU vía WebGPU: soportado con `webgpu-*` (fp16 1,51 GB, int8 917 MB, int4 503 MB). Requiere `onnxruntime-ep-webgpu==0.6.0` y registro previo del execution provider.
- VRAM estimada para GPU: no disponible explícitamente; el tamaño de cada carpeta es el límite inferior para pesos, más activaciones y KV cache (32K de contexto) no cuantificados en la información.
- GPU probadas: Apple M5 Pro (CPU y GPU de la misma máquina). No se documenta compatibilidad con NVIDIA, AMD ni otros aceleradores.
- GPU de consumo: no hay datos de latencia ni pruebas en RTX 4090 u otras tarjetas domésticas; al no usarse CUDA/CoreML en esta conversión, la ruta esperada en consumer es WebGPU.
- Opciones de despliegue: ONNX Runtime GenAI 0.20.0 (Python, C++/C# vía bindings), apps Android/iOS/web, Flutter con `flutter_edge_ai_onnx`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| litetune/lfm2-700m-onnx-genai (esta ficha) | 700M | 32.768 tokens | lfm1.0 | ONNX Runtime GenAI (CPU/WebGPU) | Conversión y cuantización verificada de LiquidAI/LFM2-700M |
| LiquidAI/LFM2-700M | 700M | 32.768 tokens | lfm1.0 | Safetensors (Transformers) | Original; precisión de referencia 42,6 % en la prueba de emociones |
| liquidai-checkpoints lfm2.5-230m | 230M (según referencia en la documentación de litetune) | No disponible | lfm1.0 | No disponible | Mencionado en mediciones de litetune, sin datos comparativos en la información |
| liquidai-checkpoints lfm2.5-2.6b | No disponible (según el nombre, ~2,6B) | No disponible | lfm1.0 | No disponible | Mencionado en la misma página de mediciones de litetune |

No hay datos suficientes en la información proporcionada para establecer comparativas numéricas con modelos de otros desarrolladores de tamaño similar.

## Limitaciones y advertencias

- La precisión del modelo base en tareas de razonamiento o generación abierta no está documentada: el único resultado publicado es un 42,6 % en una tarea de seis clases, lo que sugiere capacidades limitadas fuera de tareas muy acotadas.
- Riesgo de alucinación: no evaluado en la información proporcionada; se recomienda evaluación propia antes de usar en producción.
- Idiomas soportados: no disponibles; no se garantiza el español ni otros idiomas distintos del inglés.
- Licencia `lfm1.0`: es una licencia propia de Liquid AI que requiere revisión de sus términos (el repositorio incluye `LICENSE`); no es Apache, MIT ni equivalente. Las restricciones comerciales exactas no están detalladas en la información proporcionada.
- La verificación de litetune comprueba que la conversión no altera las respuestas en una prueba de clasificación; no mide capacidades de generación, código, matemáticas ni razonamiento.
- Solo probado en Apple M5 Pro con ONNX Runtime GenAI 0.20.0 y `onnxruntime-ep-webgpu` 0.6.0: no hay pruebas de rendimiento o corrección en Windows, Linux con GPU NVIDIA ni dispositivos Android/iOS en la información proporcionada.
- El contexto de 32.768 tokens no incluye mediciones de memoria KV cache ni degradación por longitud; hay que validar en la aplicación concreta.
- `apply_chat_template` en el tokenizador de ONNX Runtime GenAI es necesario para obtener el formato correcto; omitirlo degrada la calidad.
- El modelo es un derivado cuantizado del base: cambios de versión de ONNX Runtime GenAI, WebGPU o del modelo original invalidan la verificación documentada.
- El repositorio pesa 7,5 GB por contener las seis carpetas: hay que descargar solo la carpeta correspondiente al hardware destino para limitar espacio y ancho de banda.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/lfm2-700m-onnx-genai
- Modelo base: https://huggingface.co/LiquidAI/LFM2-700M
- Página en litetune.dev: https://litetune.dev/models/lfm2-700m
- Repositorio GitHub de litetune: https://github.com/DenisovAV/litetune
- Documentación de apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Documentación de verify: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Mediciones de checkpoints Liquid: https://litetune.dev/measurements#more-liquidai-checkpoints-lfm25-230m-lfm2-700m-and-lfm25-26b
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
- Instalación: `pip install onnxruntime-genai==0.20.0 huggingface_hub` y `pip install litetune`
