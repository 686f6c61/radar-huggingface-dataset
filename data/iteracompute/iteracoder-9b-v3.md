# IteraCompute/IteraCoder-9B-v3

## Resumen

IteraCoder-9B-v3 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B desarrollado por IteraCompute, orientado a tareas de ingenieria de software (SWE), generacion de codigo y uso estructurado de herramientas con razonamiento adaptativo. El modelo parte de una arquitectura multimodal de tipo transformer del backbone Qwen3.5 y mantiene intacta la capacidad de vision y la cabeza de decodificacion especulativa Multi-Token Prediction (`mtp.*`) del modelo base. Con 9B parametros en formato BF16 (17,98 GiB de pesos, 775 tensores) y un contexto heredado del backbone, se distribuye bajo licencia Apache-2.0.

Su relevancia para desarrolladores radica en el enfoque de razonamiento adaptativo: cierra la etiqueta think de forma temprana en invocaciones de herramientas simples (reduccion del 36,5 % en tokens de razonamiento, hasta el 57,1 % en tareas de nivel rapido) sin eliminar el razonamiento estructurado en correcciones SWE con multiples restricciones ni en tareas algoritmicas. Ademas, sustituye las limitaciones de los scripts habituales de exportacion de LoRA (que eliminan silenciosamente los tensores `mtp.*`) por una fusion directa sobre los shards safetensors, preservando los 333 tensores visuales y los 15 tensores MTP. Se publica en BF16, FP8 128x128 y GGUF (Q4_K_M, Q6_K y Q8_0), lo que lo hace desplegable tanto en servidores como en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5) con encoder de vision y cabeza MTP de decodificacion especulativa |
| Parametros totales | 9B (denominacion del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8 128x128, GGUF Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (775 tensores, 17,98 GiB), FP8 y GGUF |

## Arquitectura y entrenamiento

IteraCoder-9B-v3 hereda la arquitectura multimodal de Qwen/Qwen3.5-9B (commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`): un backbone transformer de lenguaje con encoder de vision integrado y una cabeza de decodificacion especulativa Multi-Token Prediction (`mtp.*`). El ajuste fino se aplica unicamente al backbone de lenguaje mediante LoRA con rango r=16 y alpha=16 sobre las 200 proyecciones del backbone, de modo que tanto el encoder visual como la cabeza MTP permanecen identicos bit a bit al modelo base.

El postentrenamiento se estructura en tres fases: SFT con LoRA, un ajuste posterior ligero de ORPO y RLVR en linea con divergencia KL. El conjunto de datos IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO incluye 1365 ventanas SFT y 505 pares ORPO contrastivos de eficiencia en longitud, disenados para penalizar el exceso de tokens de razonamiento en tareas sencillas mientras se retiene el razonamiento completo en tareas complejas. La fusion de los deltas LoRA se realiza directamente sobre los shards safetensors en lugar de emplear `merge_and_unload().save_pretrained()`, evitando la eliminacion no documentada de los pesos `mtp.*`.

## Capacidades

- Generacion de codigo en multiples lenguajes y resolucion de tareas de programacion competitiva (evaluable con LiveCodeBench).
- Agente SWE (correccion y manipulacion de repositorios de software con razonamiento multi-paso).
- Razonamiento adaptativo: minimiza la longitud de la etiqueta think en invocaciones de herramienta simples (-36,5 % global, -57,1 % en tareas fast) y la expande en tareas complejas.
- Tool calling y function calling estructurado (evaluado en BFCL v3: llamadas simples, multiples, paralelas, paralelas multiples e irrelevancia).
- Capacidades multimodales: entrada image-text-to-text gracias al encoder de vision preservado integramente.
- Decodificacion especulativa mediante la cabeza MTP, acelerando la inferencia.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Agentes de ingenieria de software (SWE agents): el modelo puede resolver issues de repositorios con razonamiento multi-paso, minimizando el coste de tokens gracias al comportamiento adaptativo de la etiqueta think. Es adecuado porque fue entrenado especificamente con datos de agentes SWE y mantiene el razonamiento cuando la tarea lo exige.
- Pipelines de CI/CD con generacion de codigo: integrando el modelo en flujos automatizados de revision o correccion de PRs mediante tool calling y function calling, con latencia reducida al cerrar la etiqueta think en tareas rutinarias.
- Asistentes de IDE con decodificacion especulativa: la cabeza MTP preservada permite acelerar la generacion de autocompletado en servidores con vLLM u otros backends que soporten MTP.
- Automatizacion de llamadas a funciones en aplicaciones empresariales: BFCL v3 evaluado cubre llamadas paralelas y deteccion de irrelevancia, util para orquestacion de APIs.
- Analisis de capturas y diagramas tecnicos: el encoder de vision permite procesar imagenes (capturas de errores, esquemas) junto con codigo fuente en tareas de depuracion.
- Despliegue en estaciones de trabajo: la variante GGUF Q4_K_M permite ejecutar el modelo en GPU de consumo para asistente de codigo local.

## Benchmarks y rendimiento

La model card declara evaluaciones en EvalPlus (HumanEval, HumanEval+, MBPP, MBPP+), BFCL v3 y LiveCodeBench con presupuesto estandar (max_new_tokens=4096), pero los resultados numericos no estan disponibles en la informacion proporcionada.

| Benchmark | Resultado |
|---|---|
| EvalPlus (HumanEval / HumanEval+) | No disponible |
| EvalPlus (MBPP / MBPP+) | No disponible |
| BFCL v3 | No disponible |
| LiveCodeBench | No disponible |

Diagnostico interno de eficiencia con presupuesto acotado (IteraCoder-36 deterministic eval v1): reduccion de tokens think del 36,5 % global y del 57,1 % en tareas fast frente al modelo base con `enable_thinking=True`.

## Requisitos de hardware

- VRAM estimada en BF16: ~18 GiB para pesos, ~20-22 GiB con cache KV segun contexto.
- VRAM en FP8 128x128: ~9-10 GiB para pesos.
- VRAM en GGUF Q4_K_M: ~5-6 GiB; Q6_K: ~8 GiB; Q8_0: ~10 GiB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 en produccion; RTX 4090 (24 GB) para BF16 con contexto moderado o FP8; RTX 3090, 4070 Ti y similares (12-16 GB) para GGUF Q4/Q6.
- Compatible con GPU de consumo en cuantizacion GGUF Q4_K_M.
- Opciones de despliegue: vLLM (recomendado, soporta MTP y FP8), llama.cpp y Ollama (GGUF), TGI y transformers.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP preservada reduce latencia en backends compatibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| IteraCoder-9B-v3 | 9B | No disponible | Codigo, SWE, tool-use, multimodal, MTP | Apache-2.0 |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Generalista multimodal | Apache-2.0 |
| IteraCoder-9B-v3-FP8 | 9B | No disponible | Variante FP8 128x128 del mismo modelo | Apache-2.0 |
| IteraCoder-9B-v3-GGUF | 9B | No disponible | Variante GGUF Q4/Q6/Q8 del mismo modelo | Apache-2.0 |

No se dispone de datos de rendimiento numericos para comparar con terceros; las variantes FP8 y GGUF son distribuciones alternativas del mismo checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la tarjeta del modelo.
- Idiomas: solo ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto: no especificada.
- Licencia Apache-2.0: uso comercial permitido con atribucion y avisos correspondientes.
- El recuento de parametros de 9B no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM de forma precisa; los pesos BF16 ocupan 17,98 GiB.
- Los benchmarks anunciados (EvalPlus, BFCL v3, LiveCodeBench) no publican resultados numericos en la ficha; conviene reproducirlos antes de adoptar el modelo en produccion.
- Al ser un fine-tune LoRA sobre Qwen3.5-9B, cualquier limitacion del modelo base (contenido sensible, generacion de codigo inseguro) se hereda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-9B-v3-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-9B-v3-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Repositorio GitHub de codigo de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Sitio de IteraCompute: https://iteracompute.com/models/
- Harness IteraBot: https://iteracompute.com/harness/
- EvalPlus: https://github.com/evalplus/evalplus
- BFCL: https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- LiveCodeBench: https://github.com/LiveCodeBench/LiveCodeBench
