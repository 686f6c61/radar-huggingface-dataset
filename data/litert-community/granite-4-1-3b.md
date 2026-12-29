# litert-community/granite-4.1-3b

## Resumen

Granite 4.1 3B es la variante de 3.400 millones de parámetros del modelo instructivo denso de IBM, publicado en abril de 2026. Esta ficha corresponde a la conversión de `ibm-granite/granite-4.1-3b` al formato **LiteRT-LM** (`.litertlm`) realizada por la comunidad `litert-community`, pensada para inferencia en dispositivo (móviles, portátiles y navegador) con el runtime LiteRT-LM de Google. Requiere LiteRT-LM ≥ 0.16.

La relevancia de esta conversión está en que comprime un modelo de 3,4B con capacidad de contexto largo y *tool calling* en ficheros de 2,19 GB (int4) y 3,83 GB (int8), ejecutables íntegramente en la GPU de un iPhone 17 Pro, un Galaxy S26, un Pixel 8a o un Mac con Apple Silicon, y también en el navegador mediante WebGPU. El repositorio acumula 2.698 descargas y se actualizó por última vez el 27 de diciembre de 2026.

La arquitectura original es un transformer denso de 40 capas, dimensión oculta 2560, atención GQA 40:8, *embeddings* atados y vocabulario de 100k tokens. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (LiteRT-LM, conversión cuantizada del modelo base Granite 4.1-3B) |
| Parámetros totales | 3,4B (modelo base); variantes cuantizadas int4 e int8 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens de presupuesto de KV en el bundle LiteRT-LM (modelo base: contexto largo, valor exacto no disponible) |
| Tipos de cuantización | int4 *blockwise-32* + OCTAV en lineales con *embedding* int8 (2,19 GB); int8 dinámico en lineales y *embedding* (3,83 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base utiliza safetensors |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-4.1-3b` es un transformer denso de 40 capas con dimensión oculta de 2560, atención con *grouped query attention* en proporción 40:8, *embeddings* atados y vocabulario de 100.000 tokens. Está entrenado como modelo instructivo y soporta *tool calling* y contexto largo. El bundle LiteRT-LM incluye el tokenizador y los marcadores de rol de Granite (`<|start_of_role|>…<|end_of_role|>`).

La conversión a LiteRT-LM aplica dos recetas de cuantización: la variante int4 usa cuantización *blockwise* de bloque 32 con OCTAV en las capas lineales y *embedding* en int8; la variante int8 usa cuantización dinámica int8 tanto en lineales como en *embedding*. El bundle expone seis firmas de *prefill* (1024, 256, 64, 16, 4 y 1 tokens) en lugar de once, porque cada firma exportada consume memoria del motor independientemente de si se invoca; una build de once firmas con los mismos pesos fue terminada por iOS durante la inicialización de Metal salvo que la aplicación limitase el contexto a 1024. Detalles sobre datos de entrenamiento, composición del dataset y fases de RLHF/DPO del modelo base: no disponibles.

## Capacidades

- Generación de texto instructivo en modo conversacional, con soporte de marcadores de rol de Granite.
- Razonamiento de cadena de pensamiento (evaluado con *chain-of-thought* en GSM8K).
- *Tool calling* / *function calling* (capacidad declarada del modelo base).
- Contexto largo (el bundle LiteRT-LM concede 4096 tokens de presupuesto KV; el modelo base admite más, valor exacto no disponible).
- Ejecución en dispositivo: GPU de móvil (Android vía OpenCL, iOS vía Metal), CPU y GPU de Mac, CPU de PC y WebGPU en navegador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión, audio ni *thinking mode* en esta ficha.

## Casos de uso

- **Asistente conversacional offline en móvil**: el fichero int4 (2,19 GB) cabe en un iPhone 17 Pro o un Galaxy S26 y genera a 15,3 tok/s en GPU con un TTFT de 900 ms, lo que permite chats de varias vueltas sin conexión con un presupuesto de 4096 tokens de contexto.
- **Agente local con *tool calling***: el modelo base está entrenado para invocar funciones, de modo que se puede embebir en una aplicación móvil que consulte APIs locales (calendario, contactos, ficheros) sin enviar datos a la nube.
- **Procesado de documentos privados en el portátil**: el fichero int8 (3,83 GB) corre en CPU de PC y en Mac M4 Max a 32,7 tok/s, adecuado para resumir o responder preguntas sobre textos sensibles que no deben salir del equipo.
- **Demo interactiva en navegador**: la demo web de LiteRT-LM carga el int4 vía WebGPU, útil para validar el modelo antes de integrarlo en una aplicación de escritorio o móvil.
- **Resolución de problemas de matemáticas en educación**: con un 84 % en GSM8K (int4) y un 87 % (int8) bajo 0-shot CoT, el modelo sirve para tutores de matemáticas básicas ejecutados íntegramente en el dispositivo del estudiante.
- **Generación de texto en aplicaciones Android con NPU/GPU**: los 1784 operadores del grafo de *prefill* y los 1614 de *decode* se delegan íntegramente al delegado OpenCL en un Pixel 8a, lo que permite integrar el modelo en apps Kotlin mediante LiteRT-LM sin fallback a CPU.
- **Prototipado de pipelines de texto en CI**: al ser un runtime autocontenido con CLI (`litert-lm run`), puede integrarse en pruebas automáticas de calidad de generación en entornos sin GPU dedicada.

## Benchmarks y rendimiento

GSM8K, *greedy*, 0-shot *chain-of-thought*, `max-tokens` 512, n=100, mismo arnés, prompt y extracción de respuesta para todas las filas:

| Configuración | GSM8K |
|---|---|
| PyTorch bf16 (referencia, MPS) | 88,0 % |
| LiteRT int8 | 87,0 % |
| LiteRT int4 | 84,0 % |

Rendimiento en dispositivo medido con `edge-compat` (TTFT según LiteRT-LM 0.16.0):

| Dispositivo | Fichero | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | int4 | GPU | 15,3 | 243 | 900 ms |
| Galaxy S26 | int8 | GPU | 9,5 | 162 | 1,35 s |
| Mac M4 Max | int4 | GPU | 38,1 | 715 | 405 ms |
| Mac M4 Max | int8 | GPU | 32,7 | 743 | 399 ms |

Delegación de operadores: 1784/1784 en GPU en Galaxy S26 y Pixel 8a (int4), y 1784/1784 en el grafo de *prefill* de 1024 tokens más 1614/1614 en *decode* en Pixel 8a. Pureza de unión: 8/8 en una comprobación de cordura de 8 preguntas en CPU y GPU de Mac (int4), 8/8 en iPhone 17 Pro con Metal (7/8 en CPU, fallo en la línea de rima en un prompt combinado), 8/8 en Mac para int8. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: int4 ≈ 2,19 GB de pesos, con pico de 1394 MiB en Galaxy S26 (GPU, LiteRT-LM 0.16.0); int8 ≈ 3,83 GB de pesos, con pico de 1476 MiB en el mismo dispositivo.
- **GPU de servidor**: no aplica al objetivo del formato; el modelo base de 3,4B puede ejecutarse cómodamente en A100, H100 o L40S, pero esta conversión está orientada a *edge*.
- **GPU de consumo**: cabe en RTX 4090, RTX 5080 Laptop (probado con LiteRT-LM 0.21.0 en Windows), Apple M4 Max y GPUs integradas de móviles Android (OpenCL) y iPhones recientes (Metal).
- **CPU**: int8 está pensado para la CPU de un ordenador; int4 es la opción recomendada en móvil (menor tamaño y más rápido en Apple).
- **Opciones de despliegue**: LiteRT-LM CLI (`litert-lm run`), LiteRT-LM como librería en iOS/Android, y demo WebGPU en navegador. No hay conversión a GGUF, vLLM ni Ollama en esta ficha; el modelo base sí puede servirse con runtimes estándar sobre safetensors.
- **Latencia y throughput conocidos**: ver tabla de benchmarks (15,3 tok/s en Galaxy S26 con int4; 38,1 tok/s en Mac M4 Max con int4; TTFT entre 399 ms y 1,35 s según configuración).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato de despliegue | Rendimiento GSM8K | Disponibilidad |
|---|---|---|---|---|---|---|
| granite-4.1-3b (LiteRT-LM, int4) | 3,4B | 4096 tokens KV en el bundle | Apache 2.0 | `.litertlm` | 84,0 % (0-shot CoT) | Hugging Face, demo WebGPU |
| granite-4.1-3b (LiteRT-LM, int8) | 3,4B | 4096 tokens KV en el bundle | Apache 2.0 | `.litertlm` | 87,0 % (0-shot CoT) | Hugging Face |
| ibm-granite/granite-4.1-3b (bf16) | 3,4B | Contexto largo (valor exacto no disponible) | Apache 2.0 | safetensors | 88,0 % (referencia) | Hugging Face |
| Otros modelos de 3B en LiteRT-LM | No disponible | No disponible | No disponible | `.litertlm` | No disponible | No disponible |

## Limitaciones y advertencias

- **Problema conocido de `granite-4.1-3b_int8_gpu.litertlm`**: en GPU con la configuración por defecto puede copiar números largos de forma incorrecta y sin error cuando el prompt supera unos 2.048 tokens (contando el texto de sistema y los turnos anteriores en un chat). En la prueba documentada, falló al copiar un número de 48 dígitos en 9 de 9 prompts de 2.300 a 3.600 tokens en texto plano sin plantilla de chat, y acertó 9 de 9 con activaciones de 32 bits (Windows con GeForce RTX 5080 Laptop, LiteRT-LM 0.21.0).
- **Posible problema de `granite-4.1-3b_int4.litertlm` e `granite-4.1-3b_int8.litertlm`** (no probado específicamente): en GPU y configuración por defecto, podrían copiar mal los números largos o caer en repeticiones sin aviso cuando el prompt supera unos 2.048 tokens. La model card recomienda usar CPU si los prompts pueden llegar a esa longitud.
- **Contexto limitado a 4096 tokens** en el bundle LiteRT-LM por presupuesto de KV, muy por debajo del contexto largo del modelo base.
- **Pérdida de calidad por cuantización**: int4 cuesta 4 puntos en GSM8K respecto a la referencia bf16 (84,0 % frente a 88,0 %), un resultado típico de cuantización *blockwise* int4.
- **Restricciones de licencia**: Apache 2.0, permisiva para uso comercial, con obligación de conservar avisos de copyright y licencia.
- **Riesgo de alucinación**: el modelo no dispone de verificación factual; en tareas de matemáticas o copia literal de datos debe validarse la salida, especialmente con cuantizaciones int4/int8.
- **Idiomas**: no hay datos publicados sobre cobertura multilingüe en esta ficha; no asumir buen rendimiento fuera del inglés sin evaluarlo.
- **Compatibilidad de runtime**: requiere LiteRT-LM ≥ 0.16; versiones anteriores no cargan correctamente las firmas de *prefill*.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/granite-4.1-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Fichero int4: https://huggingface.co/litert-community/granite-4.1-3b/blob/main/granite-4.1-3b_int4.litertlm
- Fichero int8: https://huggingface.co/litert-community/granite-4.1-3b/blob/main/granite-4.1-3b_int8.litertlm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/granite-4.1-3b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.1-3b-int4/CARD.md
- Registro edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.1-3b-int8/CARD.md
