# IteraCompute/IteraCoder-27B-v4-GGUF

## Resumen

IteraCoder-27B-v4-GGUF es la distribucion en formato GGUF del modelo IteraCoder-27B-v4, un modelo de lenguaje de 27.320.697.856 parametros (~27,3B) orientado a generacion de codigo y uso de herramientas, desarrollado por IteraCompute sobre el modelo base Qwen/Qwen3.8-27B. El repositorio ofrece tres cuantizaciones (Q4_K_M, Q6_K y Q8_0) pensadas para ejecucion local con llama.cpp, Ollama y LM Studio, con un objetivo de despliegue declarado de una unica GPU de 24 GB (RTX 4090) o un Mac de 32 GB.

El problema que aborda el modelo es el coste de latencia y el truncamiento en tareas de codigo con presupuesto de salida ajustado: segun la model card, IteraCoder-27B-v4 reduce un 61,4% el uso de etiquetas think y es 1,95 veces mas rapido que su base, alcanzando un 91,67% de Pass@1 en un diagnostico interno de 36 tareas con un limite estricto de 768 tokens de salida. Es relevante ahora porque permite ejecutar un modelo de codigo de ~27B en hardware de consumo con cuantizacion de 4 bits (15,84 GiB), manteniendo soporte de tool calling y compatibilidad con endpoints conversacionales.

El modelo esta publicado bajo licencia Apache-2.0, soporta ingles y chino, y esta etiquetado como modelo conversacional con capacidad de tool-use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: Qwen/Qwen3.8-27B; formato GGUF de llama.cpp) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Tabla de ficheros GGUF publicados:

| Fichero | Cuantizacion | Tamano |
|---|---|---:|
| `IteraCoder-27B-v4-Q4_K_M.gguf` | Q4_K_M | 16217,6 MiB (15,84 GiB) |
| `IteraCoder-27B-v4-Q6_K.gguf` | Q6_K | 21391,9 MiB (20,89 GiB) |
| `IteraCoder-27B-v4-Q8_0.gguf` | Q8_0 | 27701,5 MiB (27,05 GiB) |

Tamano total del repositorio: 68,5 GB. Fecha de creacion: 2026-12-27; ultima actualizacion: 2026-12-28.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (no se especifica si es un transformer denso, MoE o hibrido). El modelo deriva de Qwen/Qwen3.8-27B y ha sido publicado como version cuantizada en GGUF del modelo IteraCompute/IteraCoder-27B-v4. Los metadatos del Hub confirman 27.320.697.856 parametros de pesos completos.

Segun la model card, el desarrollo de la familia IteraCoder utiliza un pipeline de tres etapas: SFT + ORPO + KL-RLVR. La model card incluye ademas referencias a valores de compresion de razonamiento: reduccion del 61,4% en etiquetas think y un 1,95x de velocidad, lo cual sugiere un entrenamiento orientado a disciplina de cierre de bloques de razonamiento bajo presupuestos de tokens reducidos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y generacion de codigo en tareas de programacion (Python SWE, algoritmos y matematicas).
- Uso de herramientas y function calling, con plantilla de chat y formato de tool calling nativos.
- Modo conversacional (`conversational`) compatible con plantillas de chat nativas.
- Razonamiento con bloque think, disenado para cerrarse de forma fiable dentro de presupuestos de salida ajustados (94,4% de cierre en el diagnostico interno a <=768 tokens).
- Capacidades multilingues limitadas a ingles y chino.
- Compatible con endpoints OpenAI-style (`endpoints_compatible`), Ollama, LM Studio y llama.cpp.
- Orientado a agentes de codigo de un solo paso y flujos de completado de baja latencia.

## Casos de uso

- Autocompletado de codigo en IDE local: con la cuantizacion Q4_K_M (15,84 GiB) puede cargarse en una RTX 4090 y responder con baja latencia, aprovechando la disciplina de cierre de razonamiento para evitar truncamientos en sugerencias cortas.
- Pipelines de CI/CD con tool calling: el modelo puede recibir esquemas de funciones y ejecutar llamadas estructuradas, integrantes como agente de revision o generador de parches dentro de un flujo automatizado.
- Asistentes de codigo en terminal via llama.cpp (`llama-cli -hf ... -cnv`) o Ollama (`ollama run hf.co/IteraCompute/IteraCoder-27B-v4-GGUF:Q4_K_M`), con despliegue en un solo equipo de escritorio.
- Generacion de codigo para tareas de SWE de alcance acotado: el diagnostico interno reporta un 91,7% en Python SWE (12 tareas) bajo 768 tokens de salida, adecuado para tareas de bajo presupuesto.
- Prototipado de agentes multi-paso con presupuesto de tokens: su comportamiento de cierre de razonamiento reduce el riesgo de agotar la ventana de salida en flujos de varios pasos.
- Evaluacion local y offline en entornos con datos sensibles: al ejecutarse totalmente en local con pesos Apache-2.0, permite procesar codigo propietario sin enviar datos a APIs externas.
- Integracion en LM Studio para desarrolladores que requieren un modelo de codigo con interfaz grafica y compatibilidad con plantillas conversacionales.

## Benchmarks y rendimiento

Diagnostico interno de eficiencia entre pares del mismo tamano con presupuesto acotado (`<= 768` tokens). El autor advierte que esta tabla mide fiabilidad de completado de baja latencia y disciplina de cierre de etiquetas think, NO el techo de razonamiento sin restricciones. Evaluacion sobre 36 tareas internas (`IteraCoder-36-Deterministic-Eval-v1`), decodificacion greedy en 4-bit NF4, 768 tokens maximos de salida, ejecutada en NVIDIA L4 / Tesla T4 con la plantilla de chat y formato de tool calling nativos de cada modelo.

| Modelo | Parametros | Licencia | Pass@1 <=768t | Tool-Use (12) | Python SWE (12) | Algo Math (12) | Cierre think | Avg think | Delta vs candidato |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **IteraCoder-27B-v4** | 27B | Apache-2.0 | **91,67%** | **91,7%** | **91,7%** | **91,7%** | 94,4% | 134,5t | Candidato |
| Qwen2.5-Coder-32B | 32B | Apache-2.0 | 88,89% | 100,0% | 83,3% | 83,3% | 100,0% | 0,0t | +2,78 pp |
| Mistral-Small-24B | 24B | Apache-2.0 | 86,11% | 100,0% | 83,3% | 75,0% | 100,0% | 0,0t | +5,56 pp |
| Mistral-Small-3.1-24B | 24B | Apache-2.0 | 83,33% | 100,0% | 75,0% | 75,0% | 100,0% | 0,0t | +8,34 pp |
| Qwen3.5-27B | 27B | Apache-2.0 | 66,67% | 100,0% | 50,0% | 50,0% | 77,8% | 392,5t | +25,00 pp |
| Qwen3.8-27B (Base) | 27B | Apache-2.0 | 63,89% | 91,7% | 16,7% | 83,3% | 77,8% | 348,5t | +27,78 pp |
| DeepSeek-R1-Distill-32B | 32B | MIT | 47,22% | 100,0% | 0,0% | 41,7% | 55,6% | 566,1t | +44,45 pp |
| Qwen3-32B | 32B | Apache-2.0 | 44,44% | 100,0% | 8,3% | 25,0% | 44,4% | 547,3t | +47,23 pp |

Nota del autor: los modelos no-thinking (Qwen2.5-Coder-32B, Mistral-Small-24B) alcanzan 100% de cierre y son la referencia directa para presupuesto ajustado. Para capacidad de codigo y tool-calling sin restriccion, la model card remite a benchmarks de terceros (EvalPlus, BFCL v3, LiveCodeBench, 4096t+), aunque esos resultados no se incluyen en la informacion proporcionada. No se han publicado en esta ficha resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos):
  - Q4_K_M: 15,84 GiB.
  - Q6_K: 20,89 GiB.
  - Q8_0: 27,05 GiB.
  - A estas cifras hay que anadir el overhead de contexto KV y runtime, no especificado en la informacion disponible.
- GPU objetivo declarada por el autor: 1x 24 GB (RTX 4090) o Mac de 32 GB. La Q4_K_M es la unica que cabe comodamente en 24 GB con margen para contexto; Q6_K cabe ajustadamente con contexto reducido; Q8_0 excede los 24 GB y requiere GPU de 32-48 GB o mas (A6000, A100 40GB, H100).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M; en GPUs de 32 GB o superiores podria usarse Q6_K. La Q8_0 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf IteraCompute/IteraCoder-27B-v4-GGUF:Q4_K_M -cnv`), Ollama (`ollama run hf.co/IteraCompute/IteraCoder-27B-v4-GGUF:Q4_K_M`), LM Studio. Compatibilidad con endpoints conversacionales OpenAI-style.
- Latencia y throughput estimados: no disponibles de forma directa. La model card indica una mejora de 1,95x en velocidad respecto al modelo base, pero no reporta tokens por segundo ni latencia en ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 <=768t | Licencia | Disponibilidad |
| :--- | :---: | :---: | :---: | :---: | :--- |
| IteraCoder-27B-v4-GGUF | 27B | No disponible | 91,67% | Apache-2.0 | Hugging Face (GGUF) |
| Qwen2.5-Coder-32B | 32B | No disponible | 88,89% | Apache-2.0 | No disponible |
| Mistral-Small-24B | 24B | No disponible | 86,11% | Apache-2.0 | No disponible |
| Qwen3-32B | 32B | No disponible | 44,44% | Apache-2.0 | No disponible |
| DeepSeek-R1-Distill-32B | 32B | No disponible | 47,22% | MIT | No disponible |

La comparativa de la model card se limita al diagnostico acotado a 768 tokens; no se dispone de comparativas en benchmarks de codigo sin restriccion de presupuesto.

## Limitaciones y advertencias

- La ventana de contexto no se indica en la informacion proporcionada; debe verificarse antes de usarlo en tareas con prompts largos.
- Los benchmarks reportados son internos y de alcance limitado (36 tareas, greedy, 4-bit NF4, 768 tokens), y miden disciplina de cierre de razonamiento bajo presupuesto, no capacidad de razonamiento sin restricciones.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible. El modelo esta entrenado principalmente en ingles y chino; el soporte de castellano no esta garantizado mas alla del multilingue del modelo base.
- Riesgo de alucinacion: inherente a modelos de generacion de codigo; el diagnostico reporta 94,4% de cierre de etiquetas think, lo que implica que un 5,6% de tareas no cierran el bloque en el presupuesto acotado, con riesgo de truncamiento.
- La licencia Apache-2.0 permite uso comercial con atribucion y sin restricciones de copyleft; aun asi, verificar la licencia del modelo base Qwen3.8-27B.
- Modelo cuantizado en 4-bit (Q4_K_M): puede haber perdida de precision respecto a los pesos originales en tareas muy sensibles; la informacion no proporciona comparativa de calidad por cuantizacion.
- Datos de entrenamiento y composicion del dataset no disponibles: no es posible evaluar contaminacion de benchmarks ni sesgos de dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-GGUF
- Modelo base (no cuantizado): https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Plataforma IteraCompute: https://iteracompute.com/ · Catalogo de modelos: https://iteracompute.com/models/ · Enrutado automatico: https://iteracompute.com/auto/ · Precios: https://iteracompute.com/pricing/ · Documentacion de API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/ · Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N · GitHub Releases: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pipeline IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Skills para agentes (MCP): https://github.com/IteraCompute/agent-skills-mcp
- Otros lanzamientos: IteraCoder-9B-v3 (https://huggingface.co/IteraCompute/IteraCoder-9B-v3)
