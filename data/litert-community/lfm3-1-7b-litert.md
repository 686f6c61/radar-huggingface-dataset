# litert-community/LFM3-1.7B-LiteRT

## Resumen

LFM3-1.7B-LiteRT es la conversión a LiteRT-LM del modelo de texto LFM3-1.7B de Liquid AI, publicada por la comunidad litert-community para su ejecución en dispositivos (on-device) y entornos edge. El modelo original es un transformer híbrido de 1,73 mil millones de parámetros y 24 capas que combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global, con un vocabulario de 128.000 tokens y soporte para 16 idiomas.

El repositorio distribuye seis archivos `.litertlm` en cuantizaciones int8 por canal y mixta int4/int8, en variantes para CPU y GPU, con caché KV de 2.048 o 4.096 tokens, además de paquetes AOT precompilados para NPU (Google Tensor G6 y Qualcomm SM8850). La relevancia actual radica en que permite ejecutar un modelo conversacional de 1,7B con modo de razonamiento y llamadas a herramientas en móviles y portátiles sin conexión, con un archivo int4 de 0,99 GB que decodifica a 32,42 tokens/s en la GPU de un Galaxy S26 tras un prefill de 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas (13 gated short convolutions, 5 sliding-window attention, 6 global attention) |
| Parametros totales | 1,73B (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; los archivos LiteRT distribuyen caché KV de 2.048 o 4.096 tokens |
| Tipos de cuantizacion | int8 por canal; mixta int4 (MLP gate/up, bloques de 32 pesos) + int8; int4 completo en capas fully connected y embeddings (solo variante GPU) |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base ofrece GGUF, MLX, ONNX, FP8 y NVFP4 |
| Vocabulario | 128.000 tokens |
| Libreria | litert-lm |
| Tamano del repo | 33,9 GB |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura híbrida que alterna convoluciones cortas con compuerta, atención de ventana deslizante y atención global, lo que reduce el coste computacional frente a un transformer de atención completa manteniendo capacidad de contexto largo. La conversión a LiteRT-LM, realizada con litert-torch (commit f61d0b7) y litert-lm-builder 0.18.1, genera grafos con firmas de prefill de 1.024, 256, 64, 16, 4 y 1 tokens, el tokenizador original byte a byte, la plantilla de chat del modelo fuente, un canal de pensamiento con etiquetas think y un muestreador top-k 50 a temperatura 0,1.

La variante `LFM3-1.7B_int4_gpu_ekv2048.litertlm` aplica int4 a todos los pesos fully connected y a la tabla compartida de embedding/salida, con ajuste sobre texto en los 16 idiomas del modelo; los taps de los filtros de convolución corta se mantienen en float32. Los archivos no declaran tipo de activación, por lo que en GPU LiteRT-LM los ejecuta con activaciones fp16. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida.
- Modo de razonamiento con etiquetas think antes de responder (activo por defecto en el modelo base).
- Llamadas a herramientas en formato XML (tool calling / function calling).
- Razonamiento matemático: el modelo base obtiene 277/300 en GSM8K y 257/350 en MGSM (7 idiomas) en la variante mixta int4 sobre GPU de Mac.
- Capacidad multilingüe en 16 idiomas, incluido español.
- Orientado a agentes locales y aplicaciones especializadas; el modelo fuente no lo recomienda para programación agéntica ni razonamiento multi-paso complejo.
- Ejecución on-device en CPU, GPU (WebGPU/Metal, Android, iOS) y NPU (Tensor G6, Qualcomm SM8850).

## Casos de uso

- Asistentes conversacionales sin conexión en móviles: los archivos int4 de 0,99 GB y mixtos de 1,44 GB caben en memoria de teléfonos de gama alta y decodifican a 32,42 tokens/s en una GPU Galaxy S26, lo que permite conversaciones fluidas offline.
- Automatización de tareas locales con llamadas a herramientas: el formato XML de tool calling permite integrar el modelo en asistentes que consultan calendarios, notas o APIs locales sin salir del dispositivo.
- Razonamiento matemático básico en aplicaciones educativas: los resultados de GSM8K (277/300) y MGSM (257/350 en 7 idiomas) lo hacen adecuado para tutores de aritmética y problemas de primaria.
- Clasificación y resumen de texto en el borde: con 16 idiomas y contexto de 2.048-4.096 tokens en los archivos LiteRT, sirve para resumir correos o notificaciones en el propio dispositivo sin enviar datos a la nube.
- Prototipado de agentes especializados en portátiles: la variante GPU con WebGPU sobre Metal (probada en Apple M4 Max) permite desarrollar y depurar agentes locales en macOS con LiteRT-LM 0.21.0.
- Despliegue en NPU para dispositivos Android de nueva generación: los paquetes AOT precompilados para Tensor G6 y Qualcomm SM8850 habilitan inferencia acelerada por NPU en hardware específico.
- Chat multilingüe de atención al cliente en kioscos o terminales: el soporte de 16 idiomas y la caché KV de 4.096 tokens permiten gestionar conversaciones con historial moderado en hardware empotrado.

## Benchmarks y rendimiento

| Metrica | LFM3-1.7B_mixed_int4_gpu_ekv2048 | LFM3-1.7B_int4_gpu_ekv2048 |
|---|---|---|
| Coincidencia de siguiente token (CPU x86, 2.682 posiciones) | 77,4 % | 74,4 % |
| GSM8K (300 preguntas, GPU Mac) | 277 correctas | 273 correctas |
| MGSM (350 preguntas, 7 idiomas, GPU Mac) | 257 correctas | 261 correctas |
| Velocidad de decodificacion (Galaxy S26 GPU, LiteRT-LM 0.18.1, mixta int4 vs int8) | 32,42 tokens/s | 28,86 tokens/s (int8) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 0,99 GB (int4 GPU) y 1,80 GB (int8) de pesos, más la caché KV de 2.048 o 4.096 tokens y overhead del runtime.
- GPU recomendadas: Apple M4 Max (WebGPU sobre Metal), Snapdragon Galaxy S26, Pixel 11 Pro e iPhone 18 Pro, todos validados con LiteRT-LM 0.21.0; los archivos GPU requieren LiteRT-LM 0.21.0.
- Cabe en GPU de consumo y en móviles de gama alta; no se especifican requisitos para GPU de escritorio NVIDIA en la información disponible.
- Opciones de despliegue: LiteRT-LM (0.18.1 para archivos CPU/GPU originales, 0.21.0 para los archivos GPU), paquetes AOT para NPU (Tensor G6, Qualcomm SM8850); el modelo base ofrece GGUF, MLX, ONNX, FP8 y NVFP4 para otros runtimes.
- Latencia y throughput: 32,42 tokens/s de decodificación en GPU Galaxy S26 con prefill de 1.024 tokens (media de dos ejecuciones, 2026-10-29); 28,86 tokens/s para la variante int8 en el mismo dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-LiteRT | 1,73B | 128.000 (base); 2.048/4.096 KV en LiteRT | lfm1.0 | `.litertlm` | Conversión on-device con modo think y tool calling XML |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 128.000 | lfm1.0 | safetensors (y GGUF, MLX, ONNX, FP8, NVFP4) | Modelo fuente; no optimizado para LiteRT |
| LiquidAI/LFM3-1.7B-GGUF | 1,73B | 128.000 | lfm1.0 | GGUF | Variante para llama.cpp y runtimes GGUF |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo fuente no está recomendado para programación agéntica ni razonamiento multi-paso complejo.
- Los archivos LiteRT limitan la caché KV a 2.048 o 4.096 tokens, muy por debajo del contexto de 128.000 tokens del modelo base; las conversaciones largas se truncarán.
- La cuantización int4 reduce la fidelidad frente al modelo fuente (74,4 % de coincidencia de siguiente token frente a 77,4 % de la mixta int4).
- Los archivos GPU requieren LiteRT-LM 0.21.0; versiones anteriores solo funcionan correctamente con los archivos CPU/GPU originales.
- La licencia lfm1.0 es "other": es necesario revisar el archivo LICENSE antes de usar el modelo comercialmente.
- Riesgo de alucinación inherente a un modelo de 1,7B; no se han publicado evaluaciones de sesgo en la información disponible.
- El repositorio ocupa 33,9 GB por incluir múltiples cuantizaciones y paquetes NPU; la descarga selectiva de un solo archivo es recomendable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT/blob/main/LICENSE
- GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- MLX 4-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit
- ONNX: https://huggingface.co/LiquidAI/LFM3-1.7B-ONNX
- FP8: https://huggingface.co/LiquidAI/LFM3-1.7B-FP8
- NVFP4: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
