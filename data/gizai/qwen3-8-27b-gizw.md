# gizai/Qwen3.8-27B-gizw

## Resumen

Qwen3.8-27B-gizw es un paquete de pesos preconvertidos del modelo Qwen/Qwen3.8-27B, empaquetado por gizai en el formato propietario gizw y optimizado para el motor de inferencia Gizlang. El modelo base es un transformer denso de 27B con capacidades de vision y lenguaje (image-text-to-text), y este paquete integra pesos NVFP4 calibrados con NVIDIA ModelOpt, un cabezal de decodificacion especulativa DFlash 2 de 5 capas y soporte de vision, todo en un unico artefacto de 19,5 GB.

La propuesta de valor es el rendimiento en hardware de consumo: segun el autor, alcanza aproximadamente 350 tok/s en decodificacion de un solo flujo y 742.176 posiciones de KV cache compartida en una unica RTX 5090 de 32 GB, manteniendo pesos, activaciones (W4A4) y KV cache en NVFP4 de extremo a extremo. Esto lo posiciona para despliegues locales de alta concurrencia sin depender de GPUs de centro de datos.

Es importante senalar que no es un checkpoint estandar: el formato gizw no se carga con vLLM, Transformers ni llama.cpp, y requiere el runtime Gizlang, cuyo motor de inferencia es un binario cerrado distribuido bajo la licencia GizInfer Free License. El modelo base Qwen3.8-27B y los pesos empaquetados se distribuyen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con soporte de vision (base Qwen3.8-27B); empaquetado con decodificador especulativo DFlash 2 de 5 capas y attention NVFP4 QK·PV |
| Parametros totales | 16.118.562.816 (~16,1B en safetensors del repo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens por slot (hasta 8 slots, 742.176 posiciones KV compartidas en 32 GB) |
| Tipos de cuantizacion | NVFP4 (W4A4), KV cache NVFP4 / 4-bit / 2-bit (`--kv nv4`, `--kv 4`, `--kv 2`) |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 (pesos); motor GizInfer bajo GizInfer Free License (binario cerrado) |
| Formato de pesos | gizw (formato propietario de Gizlang; no compatible con safetensors/GGUF estandar en carga directa) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen3.8 con torre de vision, disenado para tareas image-text-to-text. Sobre esa base, este paquete aplica cuantizacion NVFP4 calibrada con NVIDIA ModelOpt (procedente de nvidia/Qwen3.8-27B-NVFP4) y anade el cabezal de decodificacion especulativa DFlash 2 de incoai/Qwen3.8-27B-DFlash2, que acelera la generacion mediante borradores de bloques de 5 capas. La atencion usa NVFP4 QK·PV sobre Tensor Cores, manteniendo pesos, activaciones y KV cache en 4 bits de extremo a extremo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es la combinacion de cuantizacion NVFP4 completa (W4A4 + KV NVFP4) con decodificacion especulativa integrada, lo que permite alcanzar velocidades de decodificacion muy superiores a las tipicas de un modelo denso de 27B limitado por ancho de banda en GPU de consumo.

## Capacidades

- Generacion de texto, razonamiento y codigo, con modo de razonamiento (etiquetas think) segun la model card.
- Vision y lenguaje: entrada de imagenes y video (video anadido en v0.2.2) a traves de APIs compatibles con OpenAI y Anthropic.
- Tool calling / function calling, con reporte de capacidades en `/v1/models` (`vision`, `video`, `tool_calling`, `reasoning`).
- Soporte de agentes y razonamiento multi-paso mediante APIs compatibles con OpenAI y Anthropic, e integracion MCP.
- Capacidades multilingues: ingles, chino, coreano, japones y multilingue general.
- Decodificacion especulativa DFlash 2 integrada para acelerar la generacion.
- Guardia de script (`--script-guard`) para evitar filtraciones entre sistemas de escritura sin degradar el borrador especulativo.
- Cache KV configurable (NVFP4, 4-bit, 2-bit) para ajustar capacidad de contexto a la VRAM disponible.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto por slot y hasta 8 slots concurrentes, el modelo puede gestionar conversaciones multi-turno largas y mantener historial extenso sin perder contexto, con throughput de 191-235 tok/s por chat a 8 de concurrencia.
- Generacion de codigo en produccion: soporta tool calling y APIs compatibles con OpenAI/Anthropic, lo que permite integrarlo en pipelines de CI/CD y asistentes de codigo con razonamiento multi-paso.
- Agentes autonomos locales: la integracion MCP y el soporte de function calling lo hacen adecuado para agentes que orquestan herramientas en entornos de desarrollo o automatizacion.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede procesar capturas, graficos y documentos escaneados junto con texto en una misma conversacion.
- Procesamiento de video y multimodal: la entrada de video permite tareas de descripcion, resumen o extraccion de informacion de clips en flujos locales.
- Despliegue local de alta concurrencia en una sola GPU: con 742.176 posiciones KV en 32 GB, un unico equipo con RTX 5090 puede servir varios usuarios simultaneos con latencias bajas (17 ms TTFT).
- Razonamiento y analisis en idiomas asiaticos: el soporte de chino, coreano y japones lo habilita para tareas de traduccion, resumen o asistencia en esos mercados.
- Prototipado rapido sin infraestructura cloud: el binario unico sin Python ni CUDA toolkit simplifica el despliegue en estaciones de trabajo Linux, macOS o Windows.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (medidos en una RTX 5090 de 32 GB con `--slots 8 --context 262144 --kv nv4`):

| Metrica | Gizlang (1x RTX 5090, 32 GB) | SGLang (1x H200, 141 GB, BF16) |
|---|---|---|
| Decodificacion un solo flujo (c1) | 349-353 tok/s (17 ms TTFT) | 184-236 tok/s |
| Concurrencia 8x | 191-235 tok/s por chat (~1.768 tok/s agregado) | 1.090-1.368 tok/s total |
| Prefill 8K / 32K / 128K | 14.595 / 13.097 (2,5 s) / 9.097 tok/s (14,4 s) | no disponible |
| Capacidad KV en VRAM | 742.176 posiciones NVFP4 (8 slots x 262K) | 141 GB HBM3e |
| Huella de runtime | binario unico + plugins | Python + PyTorch + CUDA |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los datos anteriores son de throughput y latencia. Las cifras de decodificacion dependen de la aceptacion del borrador: hasta 1.279 tok/s en ediciones repetitivas, 135-157 tok/s en prosa aleatoria de alta entropia y ~60 tok/s con `--drafts 0`.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 19,55 GB en disco y los pesos NVFP4 ~17,41 GB; con KV cache y overhead de runtime se recomienda al menos 24 GB para contexto moderado y 32 GB para contexto largo (262K por slot).
- GPU recomendadas: RTX 5090 (32 GB, sm_120) para maxima capacidad y velocidad; B200/Blackwell para FP4 Tensor Cores nativos; RTX 4090 (24 GB, sm_89) con KV 4-bit y contexto reducido (32K); H200 para comparativas de referencia.
- Cabe en GPU de consumo: si, en RTX 5090 con contexto completo; en RTX 4090 con contexto y slots reducidos.
- Soporte AMD ROCm/HIP (por ejemplo Strix Halo Radeon 8060S con 32+ GiB UMA), con `--kv 4` y `--drafts 3`.
- Opciones de despliegue: exclusivamente el runtime Gizlang (`giz serve`, `giz ai chat`); no compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 17 ms TTFT en un solo flujo; 349-353 tok/s en decodificacion; 14.595 tok/s de prefill a 8K; 191-235 tok/s por chat a 8 de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-gizw (este) | ~16,1B densos | 262.144 por slot | ~350 tok/s c1 en RTX 5090; 742K posiciones KV | Apache-2.0 (pesos) / GizInfer Free License (motor) | HF, solo runtime Gizlang |
| Qwen/Qwen3.8-27B (base) | 27B densos | no disponible | no disponible | Apache-2.0 | HF, formatos estandar |
| nvidia/Qwen3.8-27B-NVFP4 | 27B densos | no disponible | no disponible | no disponible | HF, NVFP4 |
| incoai/Qwen3.8-27B-DFlash2 | 27B densos | no disponible | 184-236 tok/s en H200 (BF16) | no disponible | HF, con drafter DFlash 2 |

## Limitaciones y advertencias

- Formato propietario: el checkpoint gizw no se carga con vLLM, Transformers ni llama.cpp; requiere el runtime Gizlang, lo que limita la portabilidad y la integracion con ecosistemas estandar.
- Motor de inferencia cerrado: `@giz/llm` es un binario de codigo cerrado bajo GizInfer Free License; solo el compilador, runtime, IR de kernels y CLI son open source (Apache-2.0). Revisar los terminos de la licencia antes de uso comercial en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento largo o con contexto muy extenso.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo hereda los del base Qwen3.8-27B.
- Limitaciones de idioma: el soporte declarado se limita a ingles, chino, coreano, japones y multilingue general; el rendimiento en castellano no esta verificado en la informacion proporcionada.
- Dependencia de la aceptacion del borrador: el throughput de decodificacion varia mucho segun el contenido (de ~60 tok/s sin drafts a 1.279 tok/s en ediciones repetitivas), por lo que las cifras de ~350 tok/s no son universales.
- Cifras de rendimiento autoinformadas: los benchmarks de throughput proceden del autor y no han sido verificados de forma independiente; la comparacion con H200 usa BF16 frente a NVFP4 y distinta GPU.
- La fecha de creacion del repositorio (2026-12-13) y el bajo numero de descargas sugieren un modelo muy reciente con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-27B-gizw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Drafter DFlash 2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Documentacion del formato gizw: https://gizstack.com/docs/platform/llm-formats#gizw-the-gizlang-weights-format
- Licencia GizInfer: https://gizstack.com/license#gizinfer
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- GizBench: https://bench.gizstack.com
- Modelo insignia relacionado: https://huggingface.co/gizai/Qwen4-35B-A3B-gizw
- Plataforma giz.ai: https://giz.ai
