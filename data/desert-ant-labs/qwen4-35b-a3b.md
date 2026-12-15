# desert-ant-labs/qwen4-35b-a3b

## Resumen

desert-ant-labs/qwen4-35b-a3b es un repositorio de pesos convertidos al formato `.antk` del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, desarrollado originalmente por el Qwen Team de Alibaba Cloud y redistribuido por Desert Ant Labs para su ejecucion nativa en Apple Silicon, NVIDIA CUDA, Vulkan y CPU mediante el SDK Desert Ant 7.0. El modelo no ha sido entrenado por Desert Ant Labs; se trata de una conversion de pesos del checkpoint BF16 original a perfiles cuantizados de 4 bits y sub-4 bits.

La relevancia de esta publicacion radica en que ofrece una via de despliegue on-device de un modelo MoE de gran tamano en equipos de escritorio y estaciones de trabajo con 32 GB o mas de memoria unificada o VRAM, con velocidades de decodificacion que alcanzan 527,2 tok/s en una RTX 5090 con el perfil 4-bit estandar y 762,6 tok/s con decodificacion especulativa en el perfil Silver. El repositorio se encuentra en estado beta, con dos perfiles de pesos publicados (26,91 GB y 24,23 GB) y un total de 51,2 GB en el repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MXFP4/NL4 (perfil estandar `qwen4-m3`); sub-4-bit 2-bit/3-bit en MoE enrutado (perfil Silver); perfil compacto `qwen4-x` para Mac de 32 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); SDK y runtime bajo Desert Ant Labs Source-Available License |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant); tokenizer.json en formato estandar |
| Tamano de los pesos | 26,91 GB (`qwen4-m3.antk`), 24,23 GB (`qwen4-x.antk`) |
| Plataformas | iOS, macOS, tvOS, visionOS, Linux |
| Backends de ejecucion | Apple Silicon (Metal), NVIDIA CUDA, Vulkan, CPU |
| Modelo base | Qwen/Qwen4-35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`) |
| Estado | Beta (v0.1.2) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que le permite mantener la calidad de un modelo de 35B con el coste computacional de inferencia de un modelo de 3B. El modelo fue entrenado por el Qwen Team de Alibaba Cloud; Desert Ant Labs no participa en el entrenamiento ni en el ajuste, solo realiza la conversion de pesos del checkpoint BF16 original a su formato `.antk` y empaqueta los perfiles cuantizados.

La innovacion tecnica destacable de esta distribucion es el soporte de decodificacion especulativa mediante un cabezal MTP (multi-token prediction) nativo en el perfil Silver, que acelera la generacion de forma significativa: de 546,0 a 762,6 tok/s en RTX 5090 y de 160,0 a 223,1 tok/s en M3 Ultra. Desert Ant Labs reporta paridad greedy token a token del 100 % entre decodificacion especulativa y no especulativa sobre el mismo archivo `.antk` (1024/1024 en escritorio, 512/512 en iPhone). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de este repositorio no los detalla.

## Capacidades

- Generacion de texto en ingles y otros idiomas (los idiomas concretos no estan detallados en la informacion disponible).
- Razonamiento multi-paso, segun la model card orientada a "complex coding, writing, and multi-step reasoning".
- Generacion y asistencia de codigo.
- Modo de razonamiento explicito (thinking mode) accesible a traves del SDK Desert Ant.
- Streaming de tokens con API asincrona en Swift (`llm.stream(...)`).
- Ejecucion nativa en iOS, macOS, tvOS, visionOS y Linux.
- Decodificacion especulativa con cabezal MTP nativo en el perfil Silver.
- No se menciona soporte de tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso

- Asistencia de codigo en estacion de trabajo local: con 3B parametros activos y perfil 4-bit de 26,91 GB, el modelo cabe en una RTX 5090 (24,81 GB de VRAM) y genera a 527,2 tok/s, lo que permite autocompletado y refactorizacion interactiva sin depender de la nube.
- Razonamiento multi-paso en portatiles Apple Silicon de 32 GB: el perfil compacto `qwen4-x` (24,23 GB) esta ajustado para Macs de memoria unificada de 32 GB, habilitando tareas de escritura y analisis con contexto largo en local.
- Generacion de codigo en pipelines de integracion: al ejecutarse via SDK Desert Ant en Linux con CUDA o Vulkan, puede integrarse en scripts de CI para revision de diffs, generacion de tests o resumenes de cambios.
- Chat interactivo en terminal: el CLI `da run qwen4-35b-a3b` permite sesiones de chat multi-turno con streaming, util para prototipado rapido y evaluacion de prompts.
- Benchmarking y comparativa local: `da bench qwen4-35b-a3b --compare --share` ejecuta mediciones de rendimiento y comparativas sobre el propio hardware, util para validar despliegues antes de produccion.
- Procesamiento de texto en dispositivos Apple (iOS, tvOS, visionOS): el modelo esta empaquetado para todas las plataformas Apple, lo que permite inferencia local en apps nativas que requieran privacidad de datos.
- Escritura y resumen de documentos largos en escritorio: la orientacion a "writing" y "multi-step reasoning" de la model card lo hace adecuado para tareas de redaccion asistida y sintesis en equipos con 32 GB o mas de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de rendimiento de inferencia del SDK Desert Ant 7.0:

| Dispositivo (backend) | Perfil | Plain (tok/s) | Especulativo (tok/s) | Cabezal especulativo | Huella de memoria |
|---|---|---:|---:|---|---|
| NVIDIA RTX 5090 (CUDA) | Standard 4-bit (`qwen4-m3`) | 527,2 | - | - | 24,81 GB VRAM |
| NVIDIA RTX 5090 (CUDA) | Silver (sub-4-bit: 2-bit/3-bit MoE enrutado) | 546,0 | 762,6 | MTP nativo | 15,3 GB VRAM + 5,95 GiB RAM fijada (tabla n-gram) |
| Apple M6 (Metal) | Silver (sub-4-bit) | 72,0 | 119,2 | MTP nativo | 20,6 GB mmap, 657 MB RAM dirty |
| Apple M3 Ultra (Metal) | Silver (sub-4-bit) | 160,0 | 223,1 | MTP nativo | 20,6 GB mmap, 935 MB RAM dirty |
| AMD Radeon 780M (Vulkan) | Silver (sub-4-bit) | 30,6 | 52,0 | MTP nativo | 15,3 GB GPU + 5,95 GiB RAM host |

Mediciones con B=1, medias limpias de 3 ejecuciones sobre 4 prompts en hardware inactivo.

## Requisitos de hardware

- VRAM/RAM minima: 32 GB o mas de memoria de sistema o VRAM, segun la model card. El modelo no esta orientado a telefonos.
- Perfil Standard 4-bit (`qwen4-m3`, 26,91 GB): 24,81 GB de VRAM en RTX 5090 con CUDA.
- Perfil Compact 32GB Mac (`qwen4-x`, 24,23 GB): ajustado para Macs de memoria unificada de 32 GB.
- Perfil Silver (sub-4-bit, 15,3 GB): 15,3 GB de VRAM en GPU + 5,95 GiB de RAM fijada en host para la tabla n-gram; 20,6 GB de mmap en Apple Silicon.
- GPU recomendadas: NVIDIA RTX 5090 (527,2 tok/s en 4-bit; 762,6 tok/s especulativo en Silver), AMD Radeon 780M (30,6 tok/s plain, 52,0 tok/s especulativo con Vulkan), Apple M3 Ultra (160,0 tok/s plain, 223,1 tok/s especulativo), Apple M6 (72,0 tok/s plain, 119,2 tok/s especulativo).
- No cabe en GPUs consumer de gama media con menos de 24 GB de VRAM en el perfil 4-bit; el perfil Silver (15,3 GB) abre la puerta a GPUs de 16 GB.
- Opciones de despliegue: SDK Desert Ant 7.0 (Swift package, CLI `da`), con backends Metal, CUDA, Vulkan y CPU. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks arriba. La decodificacion autoregresiva en CUDA usa muestreo greedy; el muestreo no greedy solo esta disponible en Metal, Vulkan o CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| desert-ant-labs/qwen4-35b-a3b | 35B (MoE) | 3B | no disponible | Apache 2.0 (pesos) | `.antk`, SDK Desert Ant |
| Qwen/Qwen4-35B-A3B (upstream) | 35B (MoE) | 3B | no disponible | Apache 2.0 | BF16, Hugging Face |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es con el checkpoint upstream `Qwen/Qwen4-35B-A3B`, del que este repositorio es una conversion cuantizada. No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos cuantizados son con perdida (lossy) respecto al checkpoint BF16 original de Qwen.
- Los limites de capacidad, la precision factual y el comportamiento de seguridad heredan los del modelo upstream `Qwen/Qwen4-35B-A3B`; no se detallan sesgos concretos en la informacion disponible.
- Requiere 32 GB o mas de memoria de sistema o VRAM; no esta orientado a telefonos.
- La decodificacion autoregresiva en CUDA usa muestreo greedy; el muestreo no greedy solo funciona en Metal, Vulkan o CPU.
- El SDK y el runtime de Desert Ant se distribuyen bajo Desert Ant Labs Source-Available License, no bajo Apache 2.0; solo los pesos convertidos conservan la licencia Apache 2.0. Es necesario revisar los terminos completos antes de uso comercial del SDK.
- El repositorio esta en estado Beta (v0.1.2); no se garantiza estabilidad de API ni de formato.
- No se detallan los idiomas soportados ni la longitud de contexto en la informacion disponible.
- Riesgo de alucinacion: no se reportan tasas especificas; aplican las limitaciones generales de un modelo de 3B parametros activos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/qwen4-35b-a3b
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Guia del LLM en el SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Licencia del SDK: https://license.desertant.com/
- Avisos de terceros: https://huggingface.co/desert-ant-labs/qwen4-35b-a3b/blob/main/THIRD_PARTY_NOTICES.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://desertant.com
- Contacto de licencias: licensing@desertant.com
