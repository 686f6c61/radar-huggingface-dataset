# gizai/Inkling-2-Mini-Gizlang-Q4

## Resumen

Inkling-2-Mini-Gizlang-Q4 es una cuantizacion de 4 bits en formato codebook (gizstack) del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por gizai. El modelo base es un transformer con arquitectura MoE y bucle iterativo (looped-transformer) de 26.400 millones de parametros totales y 3.400 millones activos por paso, con 48 visitas de capa y un codificador de vision ViT nativo. Esta version cuantizada reduce el paquete de 20,2 GB a 15,54 GB (un 23 % menos) e incorpora el borrador especulativo de bloques DFlash 2 de `incoai/Inkling-2-Mini-DFlash2` ya empaquetado.

El modelo resuelve inferencia multimodal imagen-texto en GPU de consumo (16-24 GB de VRAM) y en GPU AMD con memoria unificada, con soporte de APIs compatibles con OpenAI y Anthropic, tool calling y MCP. Es relevante ahora porque demuestra que un MoE de 26B con vision y decodificacion especulativa puede ejecutarse a velocidad de produccion (hasta ~237 tok/s en una RTX 4090) sin depender de PyTorch, CUDA toolkit ni de GPUs Blackwell, a traves de un runtime propio.

La licencia del paquete es Apache-2.0, pero el motor de inferencia `@giz/llm` es un binario cerrado gratuito; el compilador, runtime, IR de kernels GPU y CLI de gizlang son open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle iterativo (looped-transformer) y codificador de vision ViT |
| Parametros totales | 13.716.787.584 en los pesos cuantizados del Hub; el modelo base declara 26,4B totales |
| Parametros activos | 3,4B (MoE) |
| Longitud de contexto | Hasta 65.536 tokens (configurable en `giz serve --context`) |
| Tipos de cuantizacion | Q4 codebook (gizstack, rama `cb4`); cache KV opcional de 2 y 4 bits (`--kv 2`, `--kv 4`) |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | Apache-2.0 (pesos); motor de inferencia con licencia propia cerrada gratuita |
| Formato de pesos | gizstack codebook 4-bit (no es safetensors estandar, ni GGUF, ni NVFP4/FP8) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura MoE con bucle iterativo: el mismo bloque de capas se visita 48 veces por token, activando 3,4B de parametros sobre un total de 26,4B. Incluye un codificador de vision ViT nativo para entrada imagen-texto y un modo de razonamiento con etiquetas think. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

La cuantizacion de gizai convierte el checkpoint original mixto NVFP4/MXFP8/BF16 a un codebook de 4 bits propietario que reduce el peso a 15,54 GB y elimina la sobrecarga de de-cuantizacion software en GPUs no Blackwell. El paquete incluye DFlash 2, un borrador especulativo de bloques que acelera la decodificacion (hasta 6,11 tokens por paso en Python), y soporta un modo `--script-guard` para bloquear fugas entre escrituras (cross-script leakage) manteniendo la velocidad del borrador.

## Capacidades

- Generacion de texto, razonamiento y matematicas (se citan 6/6 en AIME y 62/67 en un examen interno multidominio).
- Generacion de codigo, con aceleracion especulativa notable en Python.
- Vision-lenguaje: entrada de imagenes y, desde v0.2.2, entrada de video a traves de las APIs compatibles con OpenAI y Anthropic.
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso mediante MCP.
- Modo de razonamiento con etiquetas think.
- Capacidades multilingues en ingles, chino, coreano y japones.
- Informe de capacidades en `/v1/models` (`vision`, `video`, `tool_calling`, `reasoning`).
- Multiples slots de inferencia concurrente (`--slots`) y cache KV reducida a 2 o 4 bits.

## Casos de uso

- Atencion al cliente multimodal automatizada: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias a su codificador ViT y a una ventana configurable de hasta 65.536 tokens, con un TTFT de 196 ms en turnos cacheados sobre Radeon 8060S.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision o generacion de parches, con hasta 6,11 tokens por paso en Python gracias a DFlash 2.
- Asistentes de escritorio locales en GPU de consumo: con 15,54 GB de peso cabe en una RTX 4090 (24 GB) o una RTX 4080/5070 Ti (16 GB con `--kv 4` y `--slots 2`), sin necesidad de CUDA toolkit ni PyTorch.
- Analisis de video: desde v0.2.2 acepta video en las APIs compatibles con OpenAI y Anthropic, util para resumen de clips o extraccion de eventos.
- Agentes automatizados con MCP: el soporte de MCP y de APIs compatibles con Anthropic/OpenAI permite conectarlo a herramientas externas en flujos multi-paso.
- Despliegue en hardware AMD: en Radeon 8060S (Strix Halo, 32+ GiB UMA) alcanza 47,7 tok/s con DFlash 2, un 60 % mas que el NVFP4 original, adecuado para estaciones de trabajo sin NVIDIA.
- Razonamiento matematico asistido: el modo de razonamiento con etiquetas think y los resultados de AIME lo hacen apto para tutoria o resolucion de problemas paso a paso.

## Benchmarks y rendimiento

| Hardware / Runtime | Configuracion | Decodificacion (codigo/mates) | Decodificacion (mediana mixta) | Prefill | Huella |
|---|---|---:|---:|---:|---:|
| NVIDIA RTX 4090 (24 GB, sm_89) | Gizlang Q4 + DFlash 2 (`--slots 8`) | ~200-237 tok/s (hasta 6,11 tok/paso en Python) | 174 tok/s (vs. 150 tok/s sin borrador) | 2.250-3.088 tok/s (8K-16K); 2.843 tok/s (32K) | 15,54 GB |
| AMD Radeon 8060S (Strix Halo, gfx1151) | Gizlang Q4 + DFlash 2 (ROCm/HIP) | 47,7 tok/s (+60 % vs. 29,8 tok/s NVFP4 original) | 40,7 tok/s (Q4 sin borrador) | 862-882 tok/s (1K); 196 ms TTFT cacheado | 15,54 GB UMA |
| H200 (141 GB, tarjeta DFlash 2 externa) | SGLang BF16 + DFlash 2 (referencia externa) | 2,0-2,8x de aceleracion (GSM8K 4,96 / HumanEval 4,80 tok/paso) | no disponible | no disponible | Python + PyTorch + CUDA |

Resultados de precision citados por el autor: 6/6 en AIME y 62/67 en un examen interno multidominio, identicos al NVFP4 original. No se han publicado resultados de MMLU, HumanEval o GSM8K en sentido absoluto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,54 GB de pesos; con `--slots 8` y contexto 65.536 se recomienda 24 GB; con `--slots 2`, contexto 16.384 y `--kv 4` cabe en 16 GB.
- GPU recomendadas: RTX 4090/5090 (24 GB+), RTX 4070 Ti SUPER / 4080 / 5070 Ti (16 GB), H200 (referencia con SGLang), Radeon 8060S (Strix Halo, 32+ GiB UMA).
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs de 16 GB con configuracion reducida.
- Opciones de despliegue: `giz serve` (runtime gizstack, binario `@giz/llm`), `giz ai chat` para chat local; no es compatible con vLLM, Transformers ni llama.cpp.
- Latencia y throughput: ~200-237 tok/s en RTX 4090, 47,7 tok/s en Radeon 8060S, prefill de 2.250-3.088 tok/s en RTX 4090 y 862-882 tok/s en Radeon 8060S; TTFT cacheado de 196 ms en Radeon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Gizlang-Q4 | 26,4B total / 3,4B activos (13,7B en pesos Q4) | 65.536 | ~200-237 tok/s en RTX 4090 con DFlash 2 | Apache-2.0 (pesos); motor cerrado gratuito | Hugging Face (formato gizstack) |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B total / 3,4B activos | no disponible | 29,8 tok/s en Radeon 8060S (NVFP4); ~150 tok/s en RTX 4090 sin borrador | no disponible en la informacion | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | borrador especulativo | no disponible | 2,0-2,8x de aceleracion en H200 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El formato gizstack no es estandar: vLLM, Transformers y llama.cpp no pueden cargarlo; el despliegue queda atado al runtime `@giz/llm`, que es un binario cerrado gratuito.
- El motor de inferencia tiene licencia propia (GizStack Inference Free License), distinta de la Apache-2.0 de los pesos; revisar restricciones antes de uso comercial en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo incluye modo de razonamiento, pero no se detallan tasas de error.
- Idiomas soportados limitados a ingles, chino, coreano y japones; el espanol no aparece en la lista de idiomas declarados.
- Existe un modo `--script-guard` para bloquear fugas entre escrituras, lo que sugiere un problema conocido de mezcla de alfabetos o idiomas en la generacion.
- Los benchmarks absolutos (MMLU, HumanEval, GSM8K) no estan publicados en la informacion disponible; los datos de rendimiento son mediciones del autor en condiciones concretas (temperature=0, effort=medium).
- La cuantizacion a 4 bits puede degradar tareas sensibles a precision; el autor afirma preservar la precision del NVFP4 original, pero no hay verificacion independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Inkling-2-Mini-Gizlang-Q4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Rama de formato cb4: https://huggingface.co/gizai/Inkling-2-Mini-Gizlang-Q4/tree/cb4
- Documentacion de gizstack: https://gizstack.com/docs/platform/llm-formats
- Licencia de inferencia GizStack: https://gizstack.com/license
- Repositorio gizlang: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- GizBench: https://bench.gizstack.com
- Modelo insignia relacionado: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
