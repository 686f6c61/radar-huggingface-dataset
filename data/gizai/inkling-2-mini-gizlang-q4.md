# gizai/Inkling-2-Mini-Gizlang-Q4

## Resumen

Inkling-2-Mini-Gizlang-Q4 es un paquete de pesos cuantizados a 4 bits del modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE "looped" (48 visitas de capa) de 26.4B parametros totales y 3.4B activos, con codificador de vision ViT nativo. Lo publica el usuario gizai dentro del ecosistema GizStack, y su proposito es reducir el checkpoint original (un mixto NVFP4/MXFP8/BF16 de aproximadamente 20.2 GB) a un paquete de 15.54 GB que quepa en GPUs de 16 GB y acelere la decodificacion en hardware no Blackwell mediante un drafter especulativo DFlash 2 incluido.

La relevancia del modelo reside en su empaquetado: no es un checkpoint estandar y no se carga con vLLM, Transformers ni llama.cpp, sino exclusivamente con el motor propietario `@giz/llm` de GizStack (binario cerrado y gratuito), aunque el compilador, el runtime y las herramientas CLI son de codigo abierto bajo Apache-2.0. El modelo es multimodal (image-text-to-text), soporta APIs compatibles con OpenAI y Anthropic, tool calling y MCP, y esta orientado a despliegue local en estaciones de trabajo.

La ficha describe el paquete cuantizado y su ecosistema de ejecucion; los datos de arquitectura y entrenamiento del modelo base subyacente no se detallan en la informacion disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (48 visitas de capa) con codificador de vision ViT nativo |
| Parametros totales | 26.4B (13.716.787.584 parametros en pesos segun metadatos del Hub) |
| Parametros activos | 3.4B |
| Longitud de contexto | Hasta 65.536 tokens (configuracion recomendada en RTX 4090/5090); configuraciones reducidas de 16.384 y 32.768 en GPUs de menor VRAM |
| Tipos de cuantizacion | 4-bit codebook (gizstack); KV cache configurable a 4 bits o 2 bits (`--kv 4`, `--kv 2`); el modelo base original usa NVFP4/MXFP8/BF16 mixto |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue (segun metadatos); existe un flag `--script-guard` para evitar filtraciones entre escrituras |
| Licencia | Apache-2.0 (pesos); el motor de inferencia `@giz/llm` es un binario cerrado bajo GizStack Inference Free License |
| Formato de pesos | gizstack (rama `cb4` como `main`); no compatible con safetensors estandar, GGUF, NVFP4, FP8 ni vLLM/Transformers/llama.cpp |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con capas "looped": el mismo bloque se visita 48 veces, lo que permite 26.4B parametros totales con solo 3.4B activos por token. Incluye un codificador de vision ViT nativo, lo que lo convierte en un modelo image-text-to-text capaz de procesar imagenes y, tras la version v0.2.2 del runtime, tambien video. El paquete Gizlang Q4 reempaqueta estos pesos en un codebook de 4 bits y anade el drafter especulativo DFlash 2 de incoai/Inkling-2-Mini-DFlash2, que acelera la decodificacion por bloques sin conversion adicional en la descarga.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion destacable del paquete es la combinacion de cuantizacion 4-bit codebook, decodificacion especulativa DFlash 2 integrada, soporte de KV cache a 2 bits y kernels FP8 Tensor Core para MoE en la version v0.2.2 del motor.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) preservado en la cuantizacion.
- Codigo y matematicas: el autor reporta hasta 6.11 tokens por paso en Python con el drafter y precision de razonamiento identica al modelo original (6/6 en AIME).
- Vision: entrada de imagenes mediante codificador ViT nativo (pipeline image-text-to-text).
- Video: soportado desde la version v0.2.2 en las APIs compatibles con OpenAI y Anthropic.
- Tool calling / function calling, con reporte de capacidades en `/v1/models` (`vision`, `video`, `tool_calling`, `reasoning`).
- Soporte de agentes y MCP (Model Context Protocol) segun las etiquetas del repositorio.
- Multilingue: ingles, chino, coreano, japones y cobertura multilingue general.
- APIs compatibles con OpenAI y Anthropic, lo que facilita la integracion con clientes existentes.
- Flag `--script-guard` para bloquear filtraciones entre escrituras manteniendo el rendimiento del drafter.

## Casos de uso

- Asistente de codigo local: el modelo puede generar y revisar codigo en Python y otros lenguajes con decodificacion de hasta 200-237 tok/s en una RTX 4090, adecuado para autocompletado e iteracion rapida en el IDE sin depender de la nube.
- Analisis de documentos con imagenes: gracias al codificador ViT nativo y a un contexto de hasta 65.536 tokens, puede procesar capturas, diagramas o PDFs escaneados junto con texto largo en una sola llamada.
- Agentes con tool calling: la compatibilidad con MCP y function calling permite construir agentes que consulten APIs, ejecuten comandos o recuperen informacion externa en flujos multi-paso.
- Atencion al cliente multilingue: con soporte de ingles, chino, coreano y japones y KV cache de 2 bits para conversaciones multi-turno largas, es viable desplegar un chatbot local con contexto extendido.
- Procesamiento de video en local: desde v0.2.2 acepta entradas de video a traves de las APIs OpenAI/Anthropic, util para resumen o descripcion de clips en entornos con requisitos de privacidad.
- Despliegue en estaciones de trabajo sin GPU de datacenter: el paquete de 15.54 GB cabe en GPUs de 16-24 GB (RTX 4070 Ti SUPER, 4080, 5070 Ti, 4090) y en APUs Strix Halo con memoria unificada, lo que permite inferencia privada sin telemetria ni login.
- Servicio multi-cliente en una sola GPU: con `--slots 8` y prefill de 2.250-3.088 tok/s en RTX 4090, puede atender varias sesiones concurrentes en un servidor local compatible con OpenAI.

## Benchmarks y rendimiento

Datos reportados por el autor del paquete (mediciones empiricas en Gizlang, `temperature=0`, `effort=medium`):

| Metrica | RTX 4090 (24 GB) | Radeon 8060S (Strix Halo) | H200 (referencia externa) |
|---|---|---|---|
| Decodificacion mono-flujo (codigo/matematicas) | ~200-237 tok/s (hasta 6.11 tok/paso en Python) | 47.7 tok/s (+60% vs. 29.8 tok/s NVFP4 original) | 2.0-2.8x de aceleracion con drafter (GSM8K 4.96 / HumanEval 4.80 tok/paso) |
| Decodificacion mono-flujo (mediana mixta) | 174 tok/s (vs. 150 tok/s sin drafter) | 40.7 tok/s sin drafter | no disponible |
| Throughput de prefill | 2.250-3.088 tok/s (8K-16K); 2.843 tok/s (32K) | 862-882 tok/s (1K); 196 ms TTFT con cache multi-turno | no disponible |
| Huella de memoria | 15.54 GB | 15.54 GB UMA | no disponible |

Precision de razonamiento: 6/6 en AIME y 62/67 en un examen interno multi-dominio, identico al checkpoint NVFP4 original segun el autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15.54 GB para los pesos en 4 bits; con KV cache a 4 bits y contexto de 16.384 se recomienda un minimo de 16 GB; con KV a 2 bits se reduce el consumo adicional.
- GPUs recomendadas: RTX 4090/5090 (24 GB+) para maxima velocidad (~200-237 tok/s); RTX 4070 Ti SUPER, 4080 y 5070 Ti (16 GB) con `--slots 2 --context 16384 --kv 4 --reserve 0`; H200 para referencia con SGLang BF16 y drafter externo.
- AMD: Radeon 8060S (Strix Halo, `gfx1151`) con ROCm/HIP y 32+ GiB de memoria unificada, a 47.7 tok/s.
- Cabe en GPU de consumo: si, en modelos de 16 GB o mas con la configuracion adecuada.
- Opciones de despliegue: exclusivamente GizStack (`giz serve`, `giz ai chat`), instalable via npm (`@gizai/cli`) o binario directo en Linux, macOS y Windows. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: prefill de 2.250-3.088 tok/s y TTFT de 196 ms con cache multi-turno en Strix Halo; el drafter DFlash 2 aporta hasta +60% en decodificacion en hardware no Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Gizlang-Q4 | 26.4B totales / 3.4B activos | hasta 65.536 | gizstack, solo GizStack | Apache-2.0 (pesos); motor cerrado | Hugging Face, 83 descargas |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B totales / 3.4B activos | no disponible | NVFP4/MXFP8/BF16 mixto, ~20.2 GB | no disponible en la informacion | Hugging Face |
| gizai/Qwen4-35B-A3B-Gizlang-NV4 | 35B totales / 3B activos | no disponible | gizstack NV4 | no disponible en la informacion | Hugging Face (flagship del mismo autor) |

El paquete Gizlang Q4 reduce un 23% el tamano frente al checkpoint base y mejora un 60% la decodificacion en hardware no Blackwell, a cambio de atarse al motor propietario de GizStack. No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint estandar: vLLM, Transformers y llama.cpp no pueden cargarlo; requiere el binario cerrado `@giz/llm` de GizStack, lo que limita la portabilidad y la inspeccion del codigo de inferencia.
- El motor de inferencia es software propietario bajo GizStack Inference Free License; conviene revisar sus terminos antes de un uso comercial, aunque los pesos sean Apache-2.0.
- Riesgo de alucinacion inherente a los modelos generativos; la cuantizacion a 4 bits puede degradar tareas sensibles aunque el autor reporte precision de razonamiento identica en sus pruebas.
- Cobertura linguistica limitada a ingles, chino, coreano, japones y multilingue generico; el castellano no figura de forma explicita y puede rendir por debajo del ingles. El flag `--script-guard` sugiere problemas de filtracion entre escrituras.
- Los benchmarks publicados son mediciones del propio autor en su runtime, no evaluaciones independientes; no hay resultados en MMLU, HumanEval o GSM8K verificables.
- El contexto maximo de 65.536 tokens depende de la VRAM disponible; en GPUs de 16 GB hay que reducirlo a 16.384 con KV a 4 bits.
- El ecosistema es reciente (creado en diciembre de 2026) y con pocas descargas (83), por lo que la madurez y el soporte a largo plazo no estan contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Inkling-2-Mini-Gizlang-Q4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo insignia del autor: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Documentacion de formatos GizStack: https://gizstack.com/docs/platform/llm-formats
- Licencia del motor de inferencia: https://gizstack.com/license
- Repositorio del compilador y CLI: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- Benchmarks GizBench: https://bench.gizstack.com
- Plataforma giz.ai: https://giz.ai
