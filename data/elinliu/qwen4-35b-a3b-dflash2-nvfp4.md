# ElinLiu/Qwen4-35B-A3B-Dflash2-NVFP4

## Resumen

ElinLiu/Qwen4-35B-A3B-Dflash2-NVFP4 es un modelo borrador (draft model) cuantizado en formato NVFP4, derivado de RadixArk/Qwen4-35B-A3B-Dflash2 y preparado con NVIDIA Model Optimizer. Su funcion es actuar como drafter en decodificacion especulativa (metodo dflash) junto a un modelo principal Qwen4-35B-A3B tambien cuantizado en NVFP4, acelerando la generacion de tokens en hardware Blackwell. El autor lo ha probado sobre una NVIDIA GB10 (DGX Spark, Grace Blackwell Superchip).

El repositorio tiene un tamano de 0,5 GB y el recuento real de parametros en los tensores safetensors es de 274.572.544, muy inferior al que sugiere el nombre "35B-A3B" del modelo base. Esto es coherente con su naturaleza de modelo borrador de pocas capas, no con un modelo completo de 35.000 millones de parametros. La model card no documenta arquitectura, datos de entrenamiento ni resultados de evaluacion.

La relevancia del artefacto es de nicho: sirve para desplegar un stack de inferencia especulativa de Qwen4 sobre DGX Spark con vLLM parcheado, no como modelo autonomo de proposito general. La informacion publica disponible es muy limitada y la mayoria de campos tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa dflash; tag qwen3) |
| Parametros totales | 274.572.544 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el drafter; el ejemplo de despliegue del modelo principal usa max-model-len 1048576 |
| Tipos de cuantizacion | NVFP4 (W4A16, formato modelopt_fp4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelopt_fp4) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo borrador. Por el contexto de uso, se trata de un drafter para decodificacion especulativa del metodo dflash, con 3 tokens especulativos configurados en el ejemplo de servicio. El modelo base del que deriva es RadixArk/Qwen4-35B-A3B-Dflash2, descrito en la model card como asociado a "DeepSeek-V4.1 Flash Agent", aunque no se detalla la relacion tecnica exacta.

La cuantizacion se realizo con NVIDIA Model Optimizer a W4A16 en formato NVFP4. No se documentan tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO. No se describen innovaciones adicionales mas alla del propio esquema de decodificacion especulativa dflash y el uso de KV cache en nvfp4.

## Capacidades

- Generacion de tokens como modelo borrador dentro de un pipeline de decodificacion especulativa; no esta pensado para uso autonomo.
- Integracion con vLLM mediante el metodo especulativo dflash y num_speculative_tokens configurable.
- Compatibilidad con tool calling y reasoning parser de Qwen4 en el servidor vLLM de ejemplo (flags enable-auto-tool-choice, tool-call-parser qwen4, reasoning-parser qwen4), aunque estas capacidades pertenecen al modelo principal.
- Soporte de prefix caching y async scheduling en el despliegue de referencia.
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio o modo thinking: no disponibles para este artefacto.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B en DGX Spark: el drafter se carga junto al modelo principal con speculative-config method dflash y 3 tokens especulativos, reduciendo la latencia por token en hardware Blackwell GB10.
- Despliegue de servicio OpenAI-compatible en local: el ejemplo de docker run levanta vLLM con --served-model-name Qwen4-35B-A3B-NVFP4 y api-key, apto para entornos de desarrollo aislados.
- Prototipado de agentes con contexto largo: el stack permite max-model-len de 1048576 tokens con KV cache en nvfp4, util para experimentar con agentes multi-paso sobre documentos extensos.
- Evaluacion de cuantizacion NVFP4 en Blackwell: sirve para medir el impacto de W4A16 y KV cache nvfp4 en calidad y throughput frente a FP8 o BF16.
- Pipeline de tool calling en pruebas: con enable-auto-tool-choice y tool-call-parser qwen4 se puede validar la integracion de function calling en un servidor vLLM parcheado.
- Reproduccion de stacks de decodificacion especulativa: util para ingenieros que quieran comparar dflash frente a otras tecnicas de speculative decoding en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: el repo ocupa 0,5 GB en disco; la VRAM en inferencia es del mismo orden, no disponible con precision.
- El stack completo requiere ademas el modelo principal Qwen4-35B-A3B en NVFP4, con una imagen Docker de aproximadamente 26,7 GB.
- GPU probada: NVIDIA GB10 (DGX Spark, Grace Blackwell Superchip), arquitectura sm_121a.
- Compatibilidad con GPU consumer: no confirmada; el ejemplo usa CUTE_DSL_ARCH=sm_121a y kv-cache-dtype nvfp4, propios de Blackwell.
- Despliegue: vLLM con imagen vllm/vllm-openai:qwen4 parcheada mediante el repositorio MhaWay/Qwen4-Hybrid-Spark (build.sh genera qwen4-spark:hybrid-v3).
- Parametros de servicio del ejemplo: gpu-memory-utilization 0.6, tensor-parallel-size 1, enable-prefix-caching, async-scheduling, disable-flashinfer-autotune, engram-config con disk_offload.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (drafters NVFP4 para decodificacion especulativa de Qwen4) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo borrador: no debe usarse como modelo autonomo de generacion; su salida solo tiene sentido dentro del pipeline especulativo dflash.
- Dependencia de parches: requiere la imagen vLLM parcheada de MhaWay/Qwen4-Hybrid-Spark; la imagen oficial vllm/vllm-openai:qwen4 no soporta el drafter dflash segun la model card.
- Licencia no declarada: no se especifica licencia, por lo que el uso comercial es incierto y requiere consulta al autor.
- Idiomas no declarados: no hay garantia de cobertura multilingue.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: senal de escasa validacion comunitaria; conviene verificar integridad y comportamiento antes de produccion.
- Cuantizacion NVFP4 W4A16: puede degradar la calidad respecto a pesos originales; no se aportan metricas de degradacion.
- Hardware restringido: el ejemplo esta afinado para GB10/sm_121a; su funcionamiento en otras GPU no esta documentado.
- Riesgo de alucinacion del modelo principal: no evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElinLiu/Qwen4-35B-A3B-Dflash2-NVFP4
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Parches vLLM para Qwen4 en Spark: https://github.com/MhaWay/Qwen4-Hybrid-Spark
