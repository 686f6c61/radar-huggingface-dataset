# gizai/Inkling-2-Mini-gizstack

## Resumen

Inkling-2-Mini-gizstack es un paquete de pesos cuantizados a 4 bits del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por gizai bajo licencia Apache-2.0. El modelo base es un MoE con transformer "looped" (48 visitas de capa) de 26.400 millones de parametros totales y 3.400 millones activos por token, con codificador de vision ViT nativo y una ventana de contexto de 65.536 tokens. Este paquete concreto reduce el checkpoint original (~20,2 GB en NVFP4/MXFP8/BF16) a 15,54 GB mediante un formato propietario de codebook de 4 bits denominado gizstack, e incluye el drafter especulativo DFlash 2 de incoai/Inkling-2-Mini-DFlash2.

La relevancia del paquete es de infraestructura: permite ejecutar un modelo MoE multimodal de 26B con decodificacion especulativa en GPUs de consumo de 16-24 GB, algo que el checkpoint upstream no consigue con comodidad por su mezcla de precisiones y el coste de dequantizacion en GPUs no Blackwell. En una RTX 4090 se reportan 174 tok/s de mediana en decodificacion mono-stream y 2.250-3.088 tok/s de prefill, con un incremento del 60% en velocidad de decodificacion en hardware AMD Strix Halo frente al NVFP4 original.

La contrapartida es el formato: no es un checkpoint NVFP4, FP8 ni GGUF estandar, y vLLM, Transformers y llama.cpp no pueden cargarlo. Requiere el stack propietario GizStack (binario de inferencia cerrado y gratuito, con compilador, runtime y CLI open source en GitHub), lo que condiciona fuertemente su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer looped (48 visitas de capa) y codificador de vision ViT |
| Parametros totales | 13.716.787.584 en el checkpoint safetensors del repo; el modelo base declara 26.400 millones totales |
| Parametros activos | 3.400 millones (MoE) |
| Longitud de contexto | 65.536 tokens (`--context 65536` en la configuracion recomendada) |
| Tipos de cuantizacion | 4 bits con codebook (formato gizstack); KV cache opcional a 2 bits (`--kv 2`) o 4 bits (`--kv 4`); el modelo base usa NVFP4/MXFP8/BF16 |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | gizstack (codebook de 4 bits, rama `cb4`); no compatible con safetensors estandar, GGUF, NVFP4 ni FP8 |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con arquitectura de transformer looped: las capas se reutilizan a lo largo de 48 visitas, lo que permite un total de 26.400 millones de parametros con solo 3.400 millones activos por token. Incorpora un codificador de vision ViT nativo para entrada image-text-to-text y se distribuye con el drafter de decodificacion especulativa por bloques DFlash 2, que acelera la generacion sin conversion adicional al descargar el paquete gizstack.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica del paquete publicado es la conversion a un codebook de 4 bits que reduce el tamano un 23% (de 20,2 GB a 15,54 GB), habilita kernels MoE con Tensor Cores FP8 en la version v0.2.2 y mantiene, segun el autor, el 100% de la precision de razonamiento upstream (6/6 en AIME y 62/67 en un examen interno multidominio, identico al NVFP4 original).

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think), con `effort` configurable (por ejemplo, `medium` en las mediciones publicadas).
- Generacion de codigo y matematicas: el autor reporta hasta 6,11 tok/step en Python con el drafter y resultados identicos al upstream en AIME.
- Vision: pipeline image-text-to-text con codificador ViT nativo; la version v0.2.2 anade entradas de video en las APIs OpenAI y Anthropic.
- Tool calling / function calling, con soporte declarado en el endpoint `/v1/models` (capacidades `vision`, `video`, `tool_calling`, `reasoning`).
- Soporte de agentes y razonamiento multi-paso mediante APIs compatibles con OpenAI y Anthropic, ademas de MCP.
- Multilingue en ingles, chino, coreano, japones y otras lenguas, con la opcion `--script-guard` para bloquear filtraciones entre sistemas de escritura.
- Decodificacion especulativa integrada (DFlash 2) con `--slots` para concurrencia y `--drafts 0` para desactivar el drafter.

## Casos de uso

- Asistencia de codigo en local: con 174 tok/s de mediana en mono-stream y 2.250-3.088 tok/s de prefill en una RTX 4090, el modelo puede servir autocompletado y generacion de funciones en un IDE sin depender de la nube, manteniendo el contexto de 65.536 tokens para repositorios medianos.
- Agentes con tool calling: las APIs compatibles con OpenAI y Anthropic y el soporte MCP permiten integrar el modelo en orquestadores de agentes existentes sin reescribir el cliente, usando el modo thinking para tareas de varios pasos.
- Analisis de documentos e imagenes: el pipeline image-text-to-text con ViT nativo sirve para extraer datos de capturas, diagramas o formularios escaneados y responder preguntas sobre ellos.
- Procesamiento de video en flujos de monitorizacion: la entrada de video anadida en v0.2.2 permite resumir o etiquetar clips cortos dentro de pipelines de analisis automatizado.
- Atencion al cliente multilingue: con contexto de 65.536 tokens y soporte de ingles, chino, coreano y japones, puede gestionar conversaciones multi-turno largas y derivar a herramientas internas mediante function calling.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 16-24 GB (RTX 4070 Ti SUPER, 4080, 5070 Ti, 4090) y en UMA AMD Strix Halo, es viable para prototipos y demos en equipos de desarrollo sin acceso a clúster.
- Evaluacion de razonamiento en hardware AMD: con 47,7 tok/s en Radeon 8060S y un 60% mas de velocidad que el NVFP4 upstream, resulta util para equipos que trabajan sobre ROCm/HIP.

## Benchmarks y rendimiento

| Hardware / runtime | Configuracion | Decodificacion mono-stream (codigo/matematicas) | Decodificacion mono-stream (mediana mixta) | Prefill | Huella |
|---|---|---|---|---|---|
| NVIDIA RTX 4090 (24 GB, sm_89) | Gizlang Q4 + DFlash 2 (`--slots 8`) | ~200-237 tok/s (hasta 6,11 tok/step en Python) | 174 tok/s (frente a 150 tok/s sin drafter) | 2.250-3.088 tok/s (8K-16K); 2.843 tok/s (32K) | 15,54 GB |
| AMD Radeon 8060S (Strix Halo, gfx1151) | Gizlang Q4 + DFlash 2 (ROCm/HIP) | 47,7 tok/s (+60% frente a 29,8 tok/s del NVFP4 upstream) | 40,7 tok/s (Q4 sin drafter) | 862-882 tok/s (1K); 196 ms de TTFT en multi-turno cacheado | 15,54 GB UMA |
| H200 (141 GB, tarjeta DFlash 2 externa) | SGLang BF16 + DFlash 2 (referencia externa) | 2,0-2,8x de aceleracion por drafter (GSM8K 4,96 / HumanEval 4,80 tok/step) | no disponible | no disponible | Python + PyTorch + CUDA |

Precision reportada por el autor: 6/6 en AIME y 62/67 en un examen interno multidominio, identicos al checkpoint NVFP4 upstream. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,54 GB para los pesos en Q4; con `--context 65536` y KV cache a 4 bits se recomienda una GPU de 24 GB o mas; para GPUs de 16 GB, el autor sugiere `--context 16384 --kv 4 --reserve 0` con `--slots 2`.
- GPUs recomendadas: RTX 4090 y 5090 (24 GB+) con `--slots 8`; RTX 4070 Ti SUPER, 4080 y 5070 Ti (16 GB) con configuracion reducida; AMD Radeon 8060S (Strix Halo, 32+ GiB UMA) con ROCm/HIP y `--slots 4 --context 32768 --kv 4`; H200 solo como referencia externa con SGLang BF16.
- Cabe en GPU de consumo: si, en el rango de 16-24 GB y en soluciones UMA AMD.
- Opciones de despliegue: exclusivamente GizStack mediante `giz serve` o `giz ai chat` (CLI `@gizai/cli` via npm o binario directo en Linux, macOS y Windows). No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 174 tok/s de mediana y 2.250-3.088 tok/s de prefill en RTX 4090; 40,7-47,7 tok/s y 862-882 tok/s de prefill en Radeon 8060S, con 196 ms de TTFT en multi-turno cacheado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-gizstack (este) | 26,4B totales / 3,4B activos | 65.536 | gizstack Q4, solo GizStack | Apache-2.0 (pesos); binario de inferencia cerrado | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (upstream) | 26,4B totales / 3,4B activos | no disponible | NVFP4/MXFP8/BF16, ~20,2 GB | no disponible en la informacion | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | drafter especulativo | no aplica | tarjeta DFlash 2 para SGLang/vLLM | no disponible en la informacion | Hugging Face |
| gizai/Qwen4-35B-A3B-gizstack | 35B totales / 3B activos | no disponible | gizstack Q4, solo GizStack | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria fuera del ecosistema Inkling en la informacion proporcionada.

## Limitaciones y advertencias

- El formato gizstack no es estandar: vLLM, Transformers y llama.cpp no pueden cargarlo, lo que bloquea cualquier pipeline basado en esas herramientas.
- El motor de inferencia `@giz/llm` es un binario cerrado y gratuito bajo la GizStack Inference Free License; solo el compilador, runtime, IR de kernels y CLI son open source. Esto introduce dependencia de un proveedor y riesgo de licencia para uso comercial a gran escala.
- El autor no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; el checkpoint tiene 0 descargas y 0 likes, sin validacion independiente.
- La precision reportada (6/6 en AIME, 62/67 en un examen interno) procede del propio autor y no de una evaluacion externa.
- El contexto maximo practico depende de la VRAM: en GPUs de 16 GB se reduce a 16.384 tokens con KV cache a 4 bits.
- El soporte de video y la declaracion de capacidades en `/v1/models` son recientes (v0.2.2, 13 de diciembre de 2026) y pueden presentar inestabilidad.
- La discrepancia entre los 13.716.787.584 parametros del safetensors del repo y los 26,4B declarados del modelo base sugiere que el checkpoint publicado no contiene todos los parametros del modelo original; conviene verificarlo antes de confiar en las cifras de tamano.
- Idioma: aunque se declara multilingue, la cobertura verificada se limita a ingles, chino, coreano y japones; no hay evidencia de calidad en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Inkling-2-Mini-gizstack
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo insignia gizstack: https://huggingface.co/gizai/Qwen4-35B-A3B-gizstack
- Documentacion del formato gizstack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia del motor de inferencia: https://gizstack.com/license#gizstack-inference
- Repositorio gizlang: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- GizBench: https://bench.gizstack.com
- Plataforma giz.ai: https://giz.ai
