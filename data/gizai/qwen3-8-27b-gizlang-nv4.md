# gizai/Qwen3.8-27B-Gizlang-NV4

## Resumen

Qwen3.8-27B-Gizlang-NV4 es un paquete preconvertido del modelo Qwen/Qwen3.8-27B (27B parametros, denso) distribuido por el usuario gizai en el formato propietario gizstack, en variante FP4 con vision y decodificacion especulativa DFlash 2 integrada. No es un checkpoint estandar: combina los pesos NVFP4 calibrados con NVIDIA ModelOpt (nvidia/Qwen3.8-27B-NVFP4) con el drafter de incoai/Qwen3.8-27B-DFlash2, y solo puede cargarse con el motor `@giz/llm` de GizStack (binario cerrado y gratuito), no con vLLM, Transformers ni llama.cpp.

Su relevancia practica es que demuestra inferencia W4A4 completa (pesos, activaciones y cache KV en NVFP4) sobre una unica RTX 5090 de 32 GB, alcanzando cifras declaradas de ~350 tok/s en decodificacion monostream, 14.595 tok/s de prefill y 742.176 posiciones KV compartidas (8 slots x 262K de contexto). El modelo base es multimodal (image-text-to-text) con arquitectura DeltaNet, y el paquete anade soporte de video, tool calling, MCP y APIs compatibles con OpenAI y Anthropic.

El repo ocupa 19,5 GB, tiene licencia Apache-2.0 y declara 16.118.562.816 parametros en los metadatos del Hub. Es una opcion interesante para despliegue local de alta eficiencia en hardware Blackwell, pero con una dependencia fuerte de un runtime propietario y un ecosistema muy joven.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con DeltaNet (segun tags del repo); multimodal image-text-to-text |
| Parametros totales | 16.118.562.816 (metadatos del Hub; el nombre comercial indica 27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens por slot en configuracion NVFP4 (8 slots simultaneos); 32.768 en configuraciones con KV de 4 bits |
| Tipos de cuantizacion | NVFP4 (W4A4) para pesos y activaciones; cache KV en NVFP4 o 2/4 bits (`--kv nv4`, `--kv 4`, `--kv 2`); tag de 8-bit en el repo |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | Apache-2.0 (pesos); el motor de inferencia `@giz/llm` es binario cerrado bajo GizStack Inference Free License |
| Formato de pesos | gizstack (formato propietario, rama `fp4` como `main`); no compatible con safetensors estandar, GGUF, NVFP4 nativo ni FP8 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso con mecanismos DeltaNet, orientado a tareas de vision-lenguaje (pipeline image-text-to-text). Este paquete no reentrena el modelo: parte de los pesos NVFP4 calibrados por NVIDIA con ModelOpt y los empaqueta en gizstack junto con un drafter DFlash 2 de 5 capas procedente de incoai/Qwen3.8-27B-DFlash2. La innovacion tecnica principal es mantener pesos, activaciones y cache KV en NVFP4 de extremo a extremo (W4A4 con atencion QK·PV en Tensor Cores NVFP4), lo que reduce drasticamente el ancho de banda de memoria y permite sostener contextos muy largos en 32 GB de VRAM.

La decodificacion especulativa con DFlash 2 acelera la generacion en funcion de la tasa de aceptacion del drafter: el autor reporta hasta 1.279 tok/s en ediciones repetitivas, 135-157 tok/s en prosa de alta entropia y ~60 tok/s con `--drafts 0` (sin drafter). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), con modo de razonamiento reportado en `/v1/models`.
- Generacion de codigo y matematicas (el autor cita pruebas de reasoning/coding en su suite de prompts).
- Vision-lenguaje: entrada de imagenes (pipeline image-text-to-text) y, desde la v0.2.2, entrada de video a traves de las APIs OpenAI y Anthropic.
- Tool calling / function calling, con reporte de capacidades en `/v1/models` (`vision`, `video`, `tool_calling`, `reasoning`).
- Soporte de agentes y razonamiento multi-paso mediante MCP y APIs compatibles con OpenAI y Anthropic.
- Multilingue: ingles, chino, coreano, japones y otros idiomas.
- Contexto largo: hasta 262.144 tokens por slot con 8 slots concurrentes en una RTX 5090.
- Opcion `--script-guard` para evitar mezcla de alfabetos entre idiomas sin degradar el drafting.

## Casos de uso

- Atencion al cliente automatizada: con 262K tokens de contexto por slot y 8 slots concurrentes en una sola GPU, el modelo puede gestionar conversaciones multi-turno largas con historial extenso y documentos adjuntos sin perder contexto.
- Asistencia de codigo en produccion: el soporte de tool calling y APIs compatibles con OpenAI/Anthropic permite integrarlo en pipelines de CI/CD y editores, con ~350 tok/s de decodificacion que reducen la latencia percibida en autocompletado y refactorizacion.
- Analisis de documentos e imagenes: al ser multimodal image-text-to-text, sirve para extraer informacion de capturas, formularios o graficos dentro de flujos de back office.
- Procesamiento de video: la entrada de video anadida en la v0.2.2 habilita resumen y busqueda semantica sobre clips en despliegues locales.
- Agentes autonomos con MCP: el soporte de MCP y razonamiento multi-paso permite orquestar herramientas externas (bases de datos, APIs) en tareas de varias etapas.
- Despliegue local de alta eficiencia en una RTX 5090: para equipos que necesitan un 27B denso con contexto muy largo sin servidores H100/H200, el paquete ofrece 742.176 posiciones KV y ~350 tok/s en un unico consumidor.
- Razonamiento y matematicas en modo thinking: util para tareas de analisis que requieren cadenas de razonamiento largas y verificables, con la opcion de desactivar el drafter si se prioriza determinismo.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de inferencia (no benchmarks academicos como MMLU o HumanEval):

| Metrica | Gizlang (1x RTX 5090, 32 GB) | SGLang (1x H200, 141 GB, BF16, drafter DFlash 2 externo) |
|---|---:|---:|
| Decodificacion monostream (c1) | 349-353 tok/s (reasoning/code, TTFT 17 ms) | 184-236 tok/s |
| Concurrencia 8x (c8) | 191-235 tok/s por chat (~1.768 tok/s agregado) | 1.090-1.368 tok/s total |
| Prefill (8K / 32K / 128K) | 14.595 / 13.097 (2,5 s) / 9.097 tok/s (14,4 s) | No disponible |
| Capacidad KV en VRAM | 742.176 posiciones NVFP4 (8 slots x 262K) | 141 GB HBM3e |
| Huella de runtime | Binario unico + plugins (`@giz/llm`, 0 Python) | Python + PyTorch + CUDA |

Metodologia declarada: RTX 5090 dedicada (`sm_120`, `--slots 8 --context 262144 --kv nv4`), pesos gizstack NVFP4 de 17,41 GB, `temperature=0`, suite de 8 prompts de reasoning/coding y needle-in-a-haystack al 50% de profundidad. La fila de H200 se cita de la model card de incoai/Qwen3.8-27B-DFlash2 y no es directamente comparable (BF16 frente a NVFP4, distinta GPU y muestreo).

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~17,41 GB solo de pesos NVFP4; el repo completo ocupa 19,5 GB. Con cache KV NVFP4 y 8 slots de 262K se ajusta en 32 GB (RTX 5090).
- GPU recomendadas: NVIDIA RTX 5090 (32 GB, sm_120) o B200/Blackwell para Tensor Cores FP4 nativos y KV NVFP4; RTX 4090 (24 GB, sm_89) funciona con KV de 4 bits y contexto de 32K (4 slots); AMD ROCm/HIP (por ejemplo Strix Halo Radeon 8060S con 32+ GiB UMA) con KV de 4 bits y `--drafts 3`.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y RTX 4090 (24 GB con configuracion reducida de contexto y KV).
- Opciones de despliegue: exclusivamente `giz serve` / `giz ai chat` mediante `@gizai/cli` (npm) o instalacion directa del binario `gizlang` en Linux, macOS y Windows. No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 17 ms y 349-353 tok/s monostream en RTX 5090 segun el autor; 191-235 tok/s por chat con 8 concurrentes; prefill de 14.595 tok/s a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gizai/Qwen3.8-27B-Gizlang-NV4 | 16,1B (metadatos; 27B nominal) | 262K por slot (8 slots) | ~350 tok/s c1, 14.595 tok/s prefill en RTX 5090 | Apache-2.0 (pesos); runtime cerrado | Solo GizStack (`@giz/llm`) |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | No disponible | Apache-2.0 | Hugging Face, ecosistema estandar |
| nvidia/Qwen3.8-27B-NVFP4 | 27B denso | No disponible | No disponible | No disponible | Requiere runtime compatible NVFP4 (vLLM/TensorRT-LLM) |
| incoai/Qwen3.8-27B-DFlash2 | 27B + drafter | No disponible | 184-236 tok/s c1 en H200 BF16 | No disponible | Hugging Face, SGLang |

La ventaja diferencial del paquete gizstack es el rendimiento en una GPU de consumo y el contexto efectivo de 742K posiciones KV; la desventaja es la dependencia de un runtime propietario y la ausencia de benchmarks academicos publicados.

## Limitaciones y advertencias

- Dependencia de runtime propietario: `@giz/llm` es un binario cerrado bajo GizStack Inference Free License; el compilador, runtime, kernel IR y CLI son abiertos, pero el motor de inferencia no. No se puede cargar en vLLM, Transformers, llama.cpp ni Ollama.
- Licencia: los pesos son Apache-2.0, pero el uso comercial del motor de inferencia esta sujeto a los terminos de GizStack Inference Free License, que deben revisarse antes de produccion.
- Alucinaciones: no hay benchmarks publicados que cuantifiquen la tasa de alucinacion; el modo thinking y la decodificacion especulativa pueden introducir variabilidad.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas: cobertura declarada de ingles, chino, coreano, japones y multilingue; el espanol no aparece listado explicitamente, aunque el tag "multilingual" sugiere soporte parcial.
- Contexto: la ventana de 262K por slot depende de la configuracion de KV (NVFP4 en RTX 5090, 4 bits en RTX 4090 con 32K); reducir `--kv` o el numero de slots reduce la capacidad.
- Madurez del ecosistema: el proyecto esta en versiones 0.1.x-0.2.x con cambios frecuentes (video, script-guard, KV de 2 bits); conviene fijar version y verificar compatibilidad de GPU antes de desplegar.
- Rendimiento variable: la decodificacion especulativa depende de la tasa de aceptacion del drafter (135-157 tok/s en prosa de alta entropia, ~60 tok/s sin drafter), por lo que las cifras de ~350 tok/s no son universales.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-27B-Gizlang-NV4
- Rama fp4: https://huggingface.co/gizai/Qwen3.8-27B-Gizlang-NV4/tree/fp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Drafter DFlash 2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Documentacion de formatos gizstack: https://gizstack.com/docs/platform/llm-formats
- Licencia del motor de inferencia: https://gizstack.com/license#gizstack-inference
- Repositorio gizlang: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- GizBench: https://bench.gizstack.com
- Modelo hermano: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
