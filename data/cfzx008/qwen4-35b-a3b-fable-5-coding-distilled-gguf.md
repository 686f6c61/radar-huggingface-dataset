# cfzx008/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen
Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es un modelo derivado por ajuste fino (LoRA) de Qwen/Qwen4-35B-A3B, publicado por el usuario cfzx008. El ajuste se realizó sobre un conjunto de trazas de codificación y depuración atribuidas a "Fable 5" (dataset DSFFGFG456/fable-5-coding-and-debugging-traces), con el objetivo de transferir un estilo de trabajo orientado a leer el problema, razonar, corregir y explicar el arreglo.

El modelo base es un transformer de mezcla de expertos (MoE) con 35.896.231.808 parámetros totales y unos 3.000 millones de parámetros activos por token, lo que reduce de forma sustancial el coste de inferencia frente a un modelo denso del mismo tamaño. La distribución se ofrece en formato GGUF (7 cuantizaciones, de Q8_0 a IQ2_XXS) junto con el adaptador LoRA en BF16, lo que permite ejecutarlo en llama.cpp y en equipos con GPU de consumo.

Su relevancia práctica reside en dos factores: el bajo número de parámetros activos (apto para portátiles con GPU de 8 GB si se descargan los expertos a RAM del sistema) y la disponibilidad de llamadas a herramientas nativas en el formato de Qwen4, pensado para flujos de agentes y clientes compatibles con OpenAI. El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, por lo que se trata de una publicación muy reciente y sin validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con GatedDeltaNet en las capas indicadas por el adaptador LoRA; incluye tabla de embeddings por capa (engram / PLE) |
| Parámetros totales | 35.896.231.808 |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XS, IQ2_XXS; adaptador LoRA BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35,9 mil millones de parámetros totales y 3 mil millones activos por token. El adaptador LoRA de rango 32 en BF16 se aplicó sobre las capas de atención, las capas GatedDeltaNet y el experto compartido, manteniendo congelados los enrutadores (routers). El ajuste fue de una sola época, con fusión posterior en FP32 y exportación a BF16 antes de generar las cuantizaciones GGUF. El conjunto de entrenamiento son trazas de codificación y depuración del dataset DSFFGFG456/fable-5-coding-and-debugging-traces.

Un detalle técnico crítico es la tabla de embeddings n-gram por capa (engram / PLE, `per_layer_token_embd.weight`), con 20,5 mil millones de valores. El ajuste no la modifica, por lo que los GGUF publicados la omiten para ahorrar unos 22 GB por descarga. Es obligatorio descargarla aparte y pasarla con la opción `--ple` de llama.cpp; sin ella el modelo no arranca. Las versiones Q8_0, Q6_K, IQ2_XS e IQ2_XXS se construyeron fusionando directamente `adapter_bf16.safetensors` sobre cuantizaciones de Unsloth. No se documentan en la información disponible detalles sobre RLHF, DPO ni sobre el número total de tokens de entrenamiento.

## Capacidades
- Generación de texto y razonamiento orientado a código, con estilo de depuración: leer el problema, razonar, corregir y explicar.
- Llamadas a herramientas nativas en el formato `<tool_call>` de Qwen4, funcional a través de `llama-server --jinja`.
- Integración con clientes compatibles con OpenAI (OpenCode, Cline, Roo y similares).
- Flujos de agentes y razonamiento multi-paso, según la orientación del ajuste (etiquetas de agente y razonamiento en los tags).
- Conversacional (tag `conversational`) y generación de texto en general.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio o modo de pensamiento explícito: no disponibles en la información proporcionada.

## Casos de uso
- Asistente de depuración en el IDE: el modelo está ajustado sobre trazas de lectura, razonamiento, corrección y explicación, por lo que encaja en extensiones tipo Cline o Roo para analizar un fallo, proponer un parche y justificarlo en un solo turno.
- Agente de código con herramientas: mediante `--jinja` y el formato `<tool_call>`, puede invocar funciones (leer ficheros, ejecutar tests, aplicar cambios) dentro de bucles multi-paso en pipelines de integración continua.
- Revisión de código en local: con cuantizaciones IQ2_XS o IQ2_XXS (13,7-14,7 GB) y la tabla engram en RAM, puede ejecutarse en estaciones sin GPU dedicada para revisiones de pull requests.
- Portátiles con GPU de 8 GB: con Q4_K_M y `--n-cpu-moe 99`, la atención queda en GPU y los expertos en RAM del sistema (48 GB o más), permitiendo asistencia de código sin conexión.
- Generación de parches y tests unitarios: el ajuste sobre trazas de depuración favorece la producción de cambios pequeños y verificables, adecuados para flujos de revisión automatizada.
- Sustitución de un modelo denso de mayor tamaño en servidores con 24 GB de VRAM: con Q4_K_M (22,0 GB) y 3B activos por token, el coste por token es menor que el de un denso de 30B o más.
- Reutilización del adaptador: `adapter_bf16.safetensors` permite fusionar este ajuste en otras construcciones de Qwen4-35B-A3B, por ejemplo para combinar estilos de código con ajustes propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según cuantización): Q8_0 39,6 GB; Q6_K 30,5 GB; Q4_K_M 22,0 GB; IQ4_XS 19,7 GB; Q3_K_M 17,4 GB; IQ2_XS 14,7 GB; IQ2_XXS 13,7 GB. A ello se suma la tabla engram en RAM del sistema: 21,8 GB con Q8_0 o 11,5 GB con IQ4_NL.
- GPU recomendadas por cuantización: 48 GB o más de VRAM para Q8_0; 32 GB para Q6_K; 24 GB para Q4_K_M; 20 GB para IQ4_XS; 16 GB para Q3_K_M con `--n-cpu-moe 8`; 12-16 GB o solo CPU para IQ2_XS / IQ2_XXS; 8 GB de VRAM en portátil con Q4_K_M y `--n-cpu-moe 99` (requiere 48 GB o más de RAM del sistema).
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB con cuantizaciones bajas y en GPUs de 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`) y clientes compatibles con OpenAI; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35,9B totales / 3B activos | no disponible | Apache 2.0 | GGUF (7 cuantizaciones) + LoRA BF16 | Ajuste sobre trazas de codificación y depuración |
| Qwen/Qwen4-35B-A3B | 35,9B totales / 3B activos | no disponible | no disponible en la información proporcionada | Modelo base | Sin el ajuste de estilo de codificación y depuración |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B totales / 3B activos | no disponible | no disponible en la información proporcionada | GGUF (incluye tabla engram IQ4_NL) | Cuantizaciones de referencia del base, sin ajuste |

## Limitaciones y advertencias
- Riesgo de alucinación: no hay benchmarks publicados que permitan acotarlo; el ajuste se hizo en una sola época sobre un dataset de trazas no auditado en la información disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se documentan.
- Dependencia obligatoria de la tabla engram: los GGUF omiten `per_layer_token_embd.weight`; sin descargarla y pasarla con `--ple`, llama.cpp no arranca. Hay que presupuestar 21,8 GB de RAM (Q8_0) o 11,5 GB (IQ4_NL).
- Cuantizaciones muy bajas (IQ2_XS, IQ2_XXS): la calidad de generación de código puede degradarse; se recomienda Q4_K_M o superior cuando el hardware lo permita.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B, no documentada en la información disponible.
- Madurez: repositorio con 0 descargas y 0 me gusta en el momento de la consulta; no hay validación comunitaria ni resultados de evaluación.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Enlaces
- Hugging Face: https://huggingface.co/cfzx008/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engram Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Cuantizaciones de referencia (engram IQ4_NL): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Colección Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Colección Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Todas las colecciones del autor: https://huggingface.co/banyohavlusu23/collections
