# litert-community/LFM2.5-230M-Base

## Resumen
LFM2.5-230M-Base es un modelo de lenguaje de tipo decoder-only preentrenado (no ajustado a instrucciones) desarrollado por LiquidAI, empaquetado por la comunidad litert-community en formato LiteRT-LM para despliegue en dispositivos. La arquitectura es un híbrido LFM2.5 de 14 capas que combina 8 capas de convolución corta con 6 capas de atención completa con GQA, con una dimensión oculta de 1.024 y un vocabulario de 65.536 tokens. Su tamaño de 0,230B parámetros lo sitúa en la categoría de modelos ultraligeros pensados para ejecución en el borde (edge).

Este repositorio no contiene los pesos en formato convencional (safetensors o GGUF), sino bundles `.litertlm` precompilados para tres backends: CPU portable con XNNPACK (Android arm64, Linux, macOS), NPU Qualcomm SM8850 (Hexagon HTP v81) y NPU Google Tensor G6. Cada bundle incluye tokenizer, metadatos y el grafo TFLite de prefill/decode, con compilación AOT y offload del 100% de operadores en una única partición para los targets NPU.

La relevancia actual del modelo radica en su orientación a inferencia en dispositivo con contexto de 2.048 tokens y un peso de entre 251 MB y 466 MB según el bundle, lo que permite ejecutarlo en hardware móvil sin GPU dedicada. Al ser un modelo base, no incorpora plantilla de chat ni ajuste por preferencias, por lo que está pensado como base para fine-tuning o para tareas de continuación de texto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido LFM2.5 (8 capas short-conv + 6 capas full GQA) |
| Parametros totales | 0,230B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (KV cache `ekv2048`) |
| Tipos de cuantizacion | int8 (bundle CPU XNNPACK); pesos AOT compilados para NPU (sin dequantize en embedder) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM bundle con TFLite prefill/decode + pesos mmap) |
| Dimension oculta | 1.024 |
| Vocabulario | 65.536 tokens |
| Capas | 14 (8 short-conv, 6 full GQA) |
| Tamano de bundle CPU | 251,5 MB (`LFM2.5-230M-Base_int8_ekv2048.litertlm`) |
| Tamano de bundle Qualcomm SM8850 | 313,9 MB |
| Tamano de bundle Google Tensor G6 | 466,0 MB |
| Backends soportados | CPU XNNPACK (Android arm64, Linux, macOS), Qualcomm SM8850 (Hexagon HTP v81), Google Tensor G6 |
| Version de bundle | LiteRT-LM 0.1.3 |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura LFM2.5 de LiquidAI, un diseño híbrido que intercala capas de convolución corta (short-conv) con capas de atención completa con Grouped Query Attention. En esta variante de 230M se emplean 8 capas short-conv y 6 capas full GQA sobre una dimensión oculta de 1.024 y un vocabulario de 65.536 tokens. La ventana de contexto es de 2.048 tokens, coherente con el tamaño del KV cache empaquetado (`ekv2048`). El modelo es un decoder preentrenado, sin ajuste por instrucciones ni RLHF/DPO documentado en la información disponible.

El repositorio de litert-community no aporta detalles sobre el dataset de entrenamiento (número de tokens, composición, mezcla de idiomas más allá de la lista de idiomas soportados) ni sobre el proceso de preentrenamiento original, que corresponde al modelo base `LiquidAI/LFM2.5-230M-Base`. La innovación técnica destacable está en el empaquetado: los bundles NPU se compilan AOT con offload del 100% de operadores en una sola partición (prefill_128 1935/1935 en SM8850, 2014/2014 en Tensor G6; decode 939/939 y 1023/1023 respectivamente), con `vtcm_size=4` en el caso Qualcomm y un embedder libre de operaciones `DEQUANTIZE`. El bundle CPU usa cuantización int8 dinámica (`dynamic_wi8_afp32`) y buckets de prefill de 1024 a 1.

## Capacidades
- Generación de texto autoregresiva en modo continuación (modelo base, sin plantilla de chat).
- Razonamiento y generación de código no evaluados de forma específica en la información disponible; al ser un modelo base, su comportamiento depende del prompt.
- Soporte multilingüe declarado para 9 idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano, español y portugués.
- Ejecución en dispositivo con backend CPU (XNNPACK) y NPU (Qualcomm Hexagon HTP v81, Google Tensor G6).
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento explícito (thinking) en la información proporcionada.
- No se documentan capacidades de visión ni audio.
- Modo Session en LiteRT-LM (`create_session`) para saltar el envoltorio de plantilla de chat y permitir continuación de texto crudo.

## Casos de uso
- Autocompletado de texto en aplicaciones móviles Android: el bundle CPU int8 de 251,5 MB permite ejecutar continuación de texto en `arm64` con 4 hilos XNNPACK, adecuado para sugerencias de escritura o completado de campos sin conexión.
- Procesamiento de texto en el propio dispositivo para privacidad: al ejecutarse íntegramente en el terminal (CPU o NPU), los datos no salen del dispositivo, lo que encaja en aplicaciones de dictado, resumen local o clasificación de texto sensible.
- Base para fine-tuning específico de dominio: al ser un modelo preentrenado de 230M, sirve como punto de partida para ajuste supervisado en tareas acotadas (clasificación, extracción, normalización) con coste de cómputo bajo.
- Inferencia en NPU de smartphones de gama alta: los bundles para Qualcomm SM8850 (Galaxy S26 Ultra) y Google Tensor G6 permiten offload total a NPU con compilación AOT, útil para asistentes embebidos con latencia baja y bajo consumo.
- Generación de texto en dispositivos macOS/Linux de recursos limitados: el bundle CPU portable permite prototipado y pruebas en portátiles sin GPU mediante `litert-lm` en Python.
- Experimentación con LiteRT-LM y despliegue en el borde: el repositorio incluye `recipe/` con el `ModelExtension` de `litert-torch`, script de build, verificador de paridad y tests, lo que facilita reproducir el pipeline de exportación y AOT para otros modelos.
- Tareas de continuación de texto en pipelines de datos: con contexto de 2.048 tokens y modo Session, puede emplearse para generar variantes o completar plantillas en procesos batch ligeros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el bundle CPU ocupa 251,5 MB en disco y se carga con pesos int8; el consumo en memoria es del orden de cientos de MB. Los bundles NPU ocupan 313,9 MB (SM8850) y 466,0 MB (Tensor G6).
- GPU recomendadas: no aplica; el modelo está pensado para CPU y NPU en dispositivo, no para GPU de servidor.
- Cabe en GPU consumer: no se documenta soporte GPU; el despliegue objetivo es CPU XNNPACK y NPU móvil.
- Opciones de despliegue: LiteRT-LM (`litert_lm_advanced_main` en Android arm64; paquete Python `litert-lm` en macOS/Linux; SDK Kotlin/C++ para Android). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Los datos de offload (100% de operadores en una partición) indican que los bundles NPU están optimizados para ejecución completa en el acelerador, pero no se aportan cifras de latencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M-Base (este) | 0,230B | 2.048 | `.litertlm` (CPU, Qualcomm SM8850, Tensor G6) | LFM Open License v1.0 | Modelo base, híbrido short-conv + GQA, orientado a edge |
| LiquidAI/LFM2.5-230M-Base (original) | 0,230B | 2.048 | safetensors (formato original de LiquidAI) | LFM Open License v1.0 | Modelo base sin empaquetar para LiteRT-LM |
| Otros modelos edge de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias
- Es un modelo base preentrenado, no un asistente ajustado a instrucciones: no responde bien a formatos de chat y requiere modo Session (`create_session`) para continuación de texto crudo.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación y de generación de contenido sesgado o incorrecto inherente a un modelo preentrenado de 230M sin alineamiento por preferencias.
- No se documenta el dataset de entrenamiento ni la composición lingüística, por lo que el rendimiento real en idiomas distintos del inglés no está verificado en la información disponible.
- La licencia LFM Open License v1.0 ("other") impone condiciones específicas; debe revisarse el archivo `LICENSE` antes de uso comercial.
- El despliegue está restringido a los backends empaquetados (CPU XNNPACK, Qualcomm SM8850, Google Tensor G6); no hay soporte documentado para GPU, vLLM, llama.cpp u otros runtimes.
- Los bundles NPU están compilados AOT para SoC concretos (SM8850, Tensor G6), por lo que no son portables a otros aceleradores sin recompilación.
- No se han publicado benchmarks que permitan estimar calidad frente a alternativas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-230M-Base
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- Licencia LFM Open License v1.0: archivo `LICENSE` en el repositorio
