# litert-community/LFM2.5-1.2B-Instruct

## Resumen

LFM2.5-1.2B-Instruct en formato LiteRT-LM es la conversión de LiquidAI/LFM2.5-1.2B-Instruct, el modelo insignia de Liquid AI para dispositivos, empaquetada por la comunidad litert-community para el runtime LiteRT-LM de Google (el nuevo nombre de TensorFlow Lite, con litert-torch como conversor desde PyTorch). El modelo original es un LLM híbrido de 1.2B parámetros que combina bloques de convolución corta con compuerta (gated short-convolution) y atención con query agrupada (grouped-query attention), pensado para inferencia local en móviles, Raspberry Pi y Macs.

El problema que resuelve es ejecutar un modelo de instrucciones con calidad competitiva sin depender de la nube ni de GPUs de datacenter: los ficheros `.litertlm` ocupan entre 736 MB (int4) y 1.25 GB (int8) y corren en CPU y GPU de teléfono o en GPU WebGPU de Mac. Según la model card del modelo base, supera a Qwen3-1.7B y Gemma 3 1B en benchmarks de conocimiento y seguimiento de instrucciones con una huella menor.

Es relevante ahora porque LiteRT-LM 0.20.0 ha añadido soporte de GPU para los ficheros `_v0200`, con recetas cuantizadas verificadas en Pixel 8a y mediciones publicadas en Galaxy S26 y Raspberry Pi 5 (hasta 41 tok/s de decodificación en CPU de móvil con int8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: bloques de convolución corta con compuerta (ShortConv) + atención con query agrupada (GQA) |
| Parametros totales | 1.2B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens máximo (caché KV; ver nota `--max-num-tokens`) |
| Tipos de cuantizacion | int8 dinámico (linears + convs + embedding); int4 blockwise-32 con OCTAV en linears, embedding int8 y convs en float; variantes `_v0200` con composites GPU |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamaños de 736 MB a 1.25 GB según receta |

## Arquitectura y entrenamiento

El modelo base es un LLM híbrido de Liquid AI: intercala bloques de convolución corta con compuerta, que extraen características locales de forma eficiente, con bloques de atención con query agrupada que aportan comprensión de contexto global. Esta mezcla reduce el coste de atención frente a un transformer puro y explica el rendimiento en dispositivos con recursos limitados. La model card cita el modelo base para la descripción arquitectónica; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión a LiteRT-LM la realiza litert-community con litert-torch (antes ai-edge-torch). Hay dos exportaciones distintas: una para LiteRT-LM ≥ 0.15/0.16 y otra (`_v0200`) para LiteRT-LM 0.20.0, que incluye composites GPU (canales de estado de ShortConv en channels-last). La receta int4 usa cuantización blockwise de tamaño 32 con OCTAV en las capas lineales, embedding en int8 y convoluciones en float; la int8 cuantiza dinámicamente linears, convs y embedding. La plantilla de chat acepta tanto la forma de cadena como la forma de content-parts de la versión 0.18.

## Capacidades

- Generación de texto en modo instrucciones (Instruct), con plantilla de chat compatible con dos formatos de mensaje.
- Razonamiento y resolución de problemas matemáticos de primaria/secundaria: GSM8K 81% en int8 (referencia bf16: 79%) y 72% en int4.
- Comprensión de conocimiento general y seguimiento de instrucciones, según el modelo base por encima de Qwen3-1.7B y Gemma 3 1B.
- Ejecución en dispositivo (on-device/edge) con backends CPU y GPU (Android OpenCL, macOS/WebGPU).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de texto en móvil sin conexión: el fichero int4 (736 MB) corre en CPU y GPU de un Pixel 8a con LiteRT-LM 0.16.1 y responde turnos de texto; adecuado para apps Android que necesitan privacidad y funcionamiento offline.
- Autocompletado y resumen local en Raspberry Pi 5: con int8 en CPU a 4 hilos se miden 9.3 tok/s de decodificación (int4) y 7.0 tok/s (int8) con TTFT de 3.5-4.8 s, suficiente para resúmenes de notas o correos en un dispositivo de 8 GB.
- Chat integrado en macOS vía PyPI: `uvx --from litert-lm==0.20.0 litert-lm run ... --backend gpu` ejecuta los ficheros `_v0200` sobre WebGPU en un Mac M4 Max, útil para prototipos de escritorio sin GPU dedicada.
- Tareas de aritmética y razonamiento paso a paso en el borde: con GSM8K del 81% en int8, puede resolver problemas de matemáticas escolares en una app educativa sin enviar datos a la nube.
- Clasificación y extracción de información en pipelines de Android: al ser un modelo de 1.2B con contexto de 4096 tokens, encaja en tareas de etiquetado de texto, extracción de campos y respuestas cortas dentro de una app.
- Evaluación comparativa de runtimes on-device: los ficheros y las mediciones publicadas en edge-compat permiten reproducir pruebas de latencia y calidad (GSM8K n=100) entre recetas int4 e int8 en hardware concreto.

## Benchmarks y rendimiento

| Metrica | int8 | int4 | bf16 (referencia) |
|---|---|---|---|
| GSM8K (n=100) | 81% | 72% | 79% |
| Tamano del fichero | 1.25 GB | 736 MB | no disponible |

Mediciones en dispositivo publicadas en la model card:

| Dispositivo | Runtime | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 (int8) | LiteRT-LM 0.16.0 | CPU | 41.0 tok/s | 491 tok/s | 440 ms |
| Galaxy S26 (int4) | LiteRT-LM 0.16.0 | GPU | no ejecutó (fallo al crear el engine) | - | - |
| Raspberry Pi 5 (int4) | LiteRT-LM 0.16.1 | CPU, 4 hilos | 9.3 tok/s | 54 tok/s | 4.84 s |
| Raspberry Pi 5 (int8) | LiteRT-LM 0.16.1 | CPU, 4 hilos | 7.0 tok/s | 75 tok/s | 3.56 s |

No hay resultados de MMLU, HumanEval ni otros benchmarks en la información disponible; los ficheros `_v0200` no tienen GSM8K medido.

## Requisitos de hardware

- VRAM/RAM: 736 MB para int4 y 1.25 GB para int8 (pesos); el contexto de 4096 tokens añade la caché KV, cuyo coste no se detalla.
- GPU recomendadas: GPU de móvil Android (OpenCL) con litert-lm ≥ 0.16.0 para `_int4_gpu`; GPU de Mac vía WebGPU con LiteRT-LM 0.20.0 para los ficheros `_v0200`; NPU de Snapdragon SM8850 o Google Tensor G6 mediante paquetes AOT precompilados (referenciados en la model card, no incluidos en los datos disponibles).
- Cabe en consumer: sí, en Pixel 8a (verificado con `_int4_gpu` en GPU y CPU), Galaxy S26 y Raspberry Pi 5. No se mencionan requisitos para RTX 4090, A100 o H100 porque el formato `.litertlm` está orientado a dispositivo.
- Despliegue: runtime LiteRT-LM (CLI `litert-lm`, paquete PyPI `litert-lm==0.20.0`, requiere Python 3.10 o superior; librería Android `com.google.ai.edge.litert:litert`; AI Edge Gallery). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (41 tok/s de decode en CPU de Galaxy S26 con int8; 7-9 tok/s en Raspberry Pi 5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct (LiteRT-LM) | 1.2B | 4096 | GSM8K 81% int8 / 72% int4; supera a Qwen3-1.7B y Gemma 3 1B según el modelo base | lfm-open-license-v1.0 | Hugging Face (litert-community), 8000 descargas |
| Qwen3-1.7B | 1.7B | no disponible | inferior en conocimiento y seguimiento de instrucciones según la model card del modelo base | no disponible | no disponible |
| Gemma 3 1B | 1B | no disponible | inferior en conocimiento y seguimiento de instrucciones según la model card del modelo base | no disponible | no disponible |

La comparación se limita a lo afirmado en la model card del modelo base; no hay cifras de benchmarks de los competidores en la información disponible.

## Limitaciones y advertencias

- Contexto máximo de 4096 tokens (caché KV), insuficiente para documentos largos o conversaciones muy extensas.
- La receta int4 pierde 9 puntos de GSM8K frente a int8 (72% frente a 81%); en tareas sensibles a precisión conviene int8.
- En Galaxy S26 con LiteRT-LM 0.16.0 el fichero int4 en GPU falló al crear el engine (2026-08-23); el soporte GPU no es uniforme entre dispositivos y versiones.
- Los ficheros `_v0200` en GPU con LiteRT-LM 0.19.2 imprimen texto corrupto sin error y con código de salida 0; hay que usar LiteRT-LM 0.20.0. No se han probado en teléfono con 0.20.0 ni en iOS.
- El CLI de litert-lm puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/...` y reutilizarlas sin comprobar el tamaño, provocando bus errors (código 138 en Mac) o errores "too large for file size".
- Licencia lfm-open-license-v1.0 (etiquetada como `other`): deben revisarse sus términos antes de uso comercial; no se detallan en la información disponible.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Riesgo de alucinación propio de un modelo de 1.2B; no hay datos de sesgos ni de evaluación de seguridad.
- El repo ocupa 17.0 GB por acumular varias recetas y exportaciones; hay que elegir el fichero concreto según dispositivo y versión del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-instruct-int4/CARD.md
- Ficha edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-instruct-int8/CARD.md
