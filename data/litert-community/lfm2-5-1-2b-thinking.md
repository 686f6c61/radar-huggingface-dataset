# litert-community/LFM2.5-1.2B-Thinking

## Resumen

LFM2.5-1.2B-Thinking es la variante de razonamiento del modelo estrella de Liquid AI, una arquitectura híbrida conv-attention (convolution + attention) de 1.200 millones de parámetros orientada a dispositivos edge. El modelo trabaja los problemas dentro de etiquetas think antes de responder, lo que mejora su rendimiento en tareas que requieren razonamiento multi-paso como matemáticas o lógica.

Esta ficha corresponde a la conversión comunitaria realizada por litert-community al formato LiteRT-LM (`.litertlm`) de Google, el runtime on-device sucesor de TensorFlow Lite, para ejecución en Android, Raspberry Pi, macOS y otros entornos con recursos limitados. El repositorio incluye múltiples recetas de cuantización (int8 e int4) con variantes específicas para CPU y GPU.

Su relevancia actual radica en que demuestra que un modelo de razonamiento de 1.2B puede ejecutarse en un Raspberry Pi 5 a 7-9 tokens por segundo o en un smartphone Galaxy S26 a 35 tokens por segundo (int8, CPU), con una ventana de contexto de 4096 tokens y una licencia abierta con restricciones comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida conv-attention (Liquid AI LFM2.5), con capas ShortConv y atención |
| Parámetros totales | 1.200 millones (1.2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (KV cache máximo) |
| Tipos de cuantización | int8 dinámico (linears + embedding, convs en float); int4 blockwise-32 + OCTAV linears, int8 embedding, convs en float |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en LiquidAI/LFM2.5-1.2B-Thinking |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-1.2B-Thinking de Liquid AI, una arquitectura híbrida que combina capas convolucionales (ShortConv) con capas de atención, un diseño pensado para reducir el coste computacional en inferencia respecto a transformers puros manteniendo capacidad de modelado de secuencias. La variante "Thinking" añade un canal de razonamiento explícito: el modelo genera su cadena de pensamiento entre etiquetas think antes de producir la respuesta final.

La conversión a LiteRT-LM la realiza litert-community mediante `litert_torch` (antiguo `ai-edge-torch`), el conversor de PyTorch de LiteRT. Según la model card, una conversión sin modificar con `litert_torch.convert` igualó al original con un error de 4e-7 en un Galaxy S26. Los archivos `.litertlm` declaran el canal de pensamiento en sus metadatos, de modo que el runtime LiteRT-LM transmite el razonamiento por un canal `thought` separado que la aplicación puede mostrar u ocultar, y el pensamiento pasado se elimina automáticamente del contexto multi-turno. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto con modo de razonamiento explícito (etiquetas think) antes de la respuesta final.
- Razonamiento matemático y resolución de problemas multi-paso: el modelo necesita presupuesto de tokens (la evaluación usa max-tokens 2048) para completar su cadena de pensamiento.
- Canal `thought` nativo en LiteRT-LM: el razonamiento se emite por un canal separado y se elimina del contexto en turnos posteriores.
- Ejecución on-device en CPU y GPU (GPU en LiteRT-LM 0.20.0 con los archivos `_v0200`, `_int4_gpu` e `_int8_gpu`).
- Plantilla de chat incluida en el archivo, compatible con el formato de string y con el formato content-parts de la versión 0.18.
- Soporte de cuantización int8 e int4 para reducir huella de memoria.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües en la información disponible.

## Casos de uso

- Asistentes de razonamiento en smartphone: el modelo int8 corre en CPU de un Galaxy S26 a 35,5 tok/s de decode y 600 ms de TTFT, suficiente para un asistente conversacional local que resuelve problemas matemáticos o lógicos sin conexión.
- Automatización en Raspberry Pi 5: con 4 hilos de CPU, el int4 alcanza 9,2 tok/s de decode y 55 tok/s de prefill, y el int8 7,1 tok/s y 75 tok/s; útil para prototipos de IoT, domótica o kioscos con razonamiento local.
- Aplicaciones Android con LiteRT: al ser el runtime oficial de Google para on-device (paquete `com.google.ai.edge.litert:litert`), el modelo se integra en apps Android que necesiten privacidad de datos y funcionamiento offline.
- Tutoría educativa de matemáticas: el canal `thought` separado permite mostrar u ocultar el razonamiento paso a paso al estudiante, y el modelo obtiene un 77% en GSM8K (int8, n=100) con cadena de pensamiento 0-shot.
- Procesamiento de documentos con contexto moderado: la ventana de 4096 tokens permite resumir o responder preguntas sobre fragmentos de texto en entornos sin GPU.
- Evaluación y benchmarking de runtimes edge: el repositorio sirve como referencia para comparar recetas de cuantización (int8 frente a int4) y backends (CPU frente a GPU) en LiteRT-LM, con métricas publicadas de decode, prefill y TTFT.
- Aplicaciones de escritorio en macOS: con `litert-lm` 0.20.0 desde PyPI y `--backend gpu` (WebGPU), el modelo ejecuta razonamiento local en Mac (verificado en M4 Max).

## Benchmarks y rendimiento

Evaluación de GSM8K (greedy, 0-shot CoT, max-tokens 2048, n=100, mismo script para todas las filas):

| Modelo / receta | GSM8K |
|---|---|
| PyTorch bf16 (referencia) | 81% |
| LiteRT int8 (`LFM2.5-1.2B-Thinking_int8.litertlm`) | 77% (−4 pt) |
| LiteRT int4 (`LFM2.5-1.2B-Thinking_int4.litertlm`) | 72% (−9 pt) |
| LiteRT int8 GPU (`_int8_gpu`) | 77% (igual que int8, medido cara a cara) |
| LiteRT int4 GPU (`_int4_gpu`) | Igual que int4 |
| `_v0200` (int8 e int4) | No medido |

Rendimiento en dispositivo (edge-compat):

| Dispositivo | Archivo | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | int8 | CPU (LiteRT-LM 0.16.0) | 35,5 tok/s | 357 tok/s | 600 ms |
| Galaxy S26 | int4 | GPU (LiteRT-LM 0.16.0) | No ejecutó (`engine_create_failed`) | — | — |
| Galaxy S26 | int8 | GPU (LiteRT-LM 0.16.0) | No ejecutó (`engine_create_failed`) | — | — |
| Raspberry Pi 5 | int8 | CPU, 4 hilos (LiteRT-LM 0.16.1) | 7,1 tok/s | 75 tok/s | 3,56 s |
| Raspberry Pi 5 | int4 | CPU, 4 hilos (LiteRT-LM 0.16.1) | 9,2 tok/s | 55 tok/s | 4,78 s |

## Requisitos de hardware

- VRAM/RAM para inferencia: 736 MB (int4) y 1,24 GB (int8); las variantes `_v0200` pesan 737 MB (int4) y 1,25 GB (int8).
- Cabe en cualquier GPU consumer y en dispositivos móviles; no requiere GPU dedicada, ya que el backend principal es CPU.
- GPU verificadas: WebGPU en Mac M4 Max con `litert-lm` 0.20.0 (PyPI, Python ≥3.10) usando los archivos `_v0200`, `_int4_gpu` o `_int8_gpu`. En Galaxy S26 con LiteRT-LM 0.16.0 el backend GPU falló con `engine_create_failed`.
- Despliegue: runtime LiteRT-LM (`litert-lm` CLI, paquete Python desde PyPI, librería Android `com.google.ai.edge.litert:litert`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- En iOS hay que fijar `maxNumTokens` a 1024; un valor distinto rompe la creación del engine.
- Throughput y latencia: ver tabla de benchmarks (35,5 tok/s en Galaxy S26 CPU int8; 7-9 tok/s en Raspberry Pi 5 CPU).
- Nota operativa: los archivos `_v0200` solo funcionan en GPU con LiteRT-LM 0.20.0; con 0.19.2 en GPU producen texto corrupto sin error. Si la descarga queda incompleta (bus error, exit 138, o log `too large for file size`), hay que borrar el archivo en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-1.2B-Thinking/` y reintentar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking (LiteRT int8, esta ficha) | 1,2B | 4096 | 77% (n=100) | LFM Open License v1.0 | `.litertlm` on-device |
| LFM2.5-1.2B-Thinking (base LiquidAI, bf16) | 1,2B | No disponible | 81% (n=100) | LFM Open License v1.0 | Safetensors, Hugging Face |
| LFM2.5-1.2B-Instruct (litert-community) | 1,2B | No disponible | No disponible | LFM Open License v1.0 (según familia) | `.litertlm` on-device |
| Otras alternativas de 1-2B con razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de alternativas de otros fabricantes en la información proporcionada; la comparación se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- El modelo es una conversión comunitaria cuantizada: pierde 4 puntos en GSM8K con int8 y 9 puntos con int4 respecto a la referencia bf16 (81%).
- La ventana de contexto es de solo 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- El modo de razonamiento consume presupuesto de tokens: la evaluación usa max-tokens 2048; con presupuestos menores la calidad puede degradarse.
- Idiomas soportados no documentados; no asumir multilingüismo.
- Licencia LFM Open License v1.0 con restricciones: revisar el archivo LICENSE antes de uso comercial.
- El backend GPU tiene caveats importantes: falló en Galaxy S26 con LiteRT-LM 0.16.0, los `_v0200` solo funcionan en GPU con 0.20.0, y no se han probado en teléfono con 0.20.0 ni en iOS.
- En iOS, `maxNumTokens` debe ser 1024 o falla la creación del engine.
- El CLI de litert-lm puede reutilizar descargas incompletas sin verificar el tamaño, provocando fallos silenciosos o bus errors.
- Riesgo de alucinación inherente a modelos de 1.2B; no se documentan sesgos específicos.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines complejos.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/litert-community/LFM2.5-1.2B-Thinking
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Variante Instruct de la misma familia: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-thinking-int4/CARD.md
- Ficha edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-thinking-int8/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
