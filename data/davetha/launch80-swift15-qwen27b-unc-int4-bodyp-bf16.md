# davetha/launch80-swift15-qwen27b-unc-int4-bodyp-bf16

## Resumen

Launch80 Swift-1.5 Qwen3.8-27B Uncensored INT4 es una cuantizacion GPTQ de 4 bits del modelo Swift-1.5-Qwen3.8-27B-Uncensored, publicada por el usuario davetha. No se trata de un modelo entrenado desde cero, sino de un artefacto de compresion con una modificacion quirurgica: la capa 63 (self_attn.o_proj) se almacena en BF16 en lugar de INT4, tras un analisis de error de cuantizacion guiado por el Hessiano de activaciones. El objetivo es reducir el error de cuantizacion en el tensor con mayor desviacion (6,18 % de error de pesos) sin coste adicional de servicio.

El modelo base pertenece a la familia Qwen3.5 (tag qwen3_5) con 27.781.427.952 parametros totales y una ventana de contexto de 131k tokens segun la model card. La licencia declarada es Apache 2.0 y el repositorio ocupa 17,1 GB en safetensors. Es relevante para quienes despliegan el modelo base en produccion con vLLM y buscan una variante INT4 con mejor fidelidad numerica que la cuantizacion pura.

La model card documenta resultados de evaluacion propios (GSM8K, MMLU, HumanEval) y metricas de rendimiento en una GPU Intel B70 de 32 GB con vLLM 0.30 y decodificacion especulativa. El checkpoint se presenta como el primer incremento de un pipeline repetible de promocion selectiva de precision, no como un modelo distinto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag qwen3_5) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131k tokens (segun model card) |
| Tipos de cuantizacion | GPTQ 4-bit con isla BF16 en layer 63 o_proj; configuracion mixta |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 17,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con aproximadamente 27,8 mil millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; la model card del checkpoint cuantizado no detalla el proceso de entrenamiento del modelo original. El modelo base declarado es swift-1-5/swift-1-5-qwen3-8-27b-uncensored, una variante "uncensored" de la familia.

La innovacion tecnica del checkpoint reside en el proceso de cuantizacion: se capturo el Hessiano de activaciones sobre el objetivo INT4 con una mezcla de prompts del corpus BetterBench, se construyo una tabla de error en espacio de activaciones frente a una referencia BF16 y se promovio a BF16 el peor tensor lineal individual (model.layers.63.self_attn.o_proj, 6,18 % de error de pesos). El resto de los 409 tensores lineales mantiene la cuantizacion INT4 original. La model card menciona tambien decodificacion especulativa con un drafter DFlash2 (k=7) y cache KV en fp8 como parte del stack de servicio.

## Capacidades

- Generacion de texto en ingles, con perfil de comportamiento heredado del modelo base uncensored.
- Razonamiento y matematicas: la model card reporta 90,33 en GSM8K-400 con temperatura 0.
- Conocimiento general: 81,20 en MMLU-500 sobre 57 materias.
- Generacion de codigo: 24,44 en HumanEval-60 con metrica prefix-EM.
- Soporte de decodificacion especulativa mediante drafter externo DFlash2 (no integrado en los pesos).
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades de vision o audio: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en produccion con vLLM: el checkpoint incluye toda la metadata de cuantizacion en quantize_config.json, incluyendo los patrones dinamicos BF16-ignore para el tensor promovido, por lo que se puede servir con vLLM >= 0.30 sin configuracion adicional.
- Razonamiento matematico en pipelines de evaluacion: con 90,33 en GSM8K-400 y temperatura 0, es adecuado para tareas de resolucion de problemas aritmeticos donde se requiere reproducibilidad entre semillas.
- Generacion de codigo asistida: los 24,44 en HumanEval-60 prefix-EM lo situan como opcion para autocompletado y generacion de funciones en entornos con restricciones de VRAM, gracias a su formato INT4 de 17,1 GB.
- Inferencia de bajo coste en GPU de 32 GB: la model card documenta 92,0 tok/s y TTFT p50 de ~178 ms en una Intel B70 con cache KV fp8 y contexto de 131k, lo que permite servir conversaciones de contexto largo en hardware de gama media.
- Investigacion sobre cuantizacion selectiva: el checkpoint sirve como referencia reproducible para estudiar el impacto de promover tensores individuales a mayor precision, con tablas de error en espacio de activaciones y pesos.
- Clasificacion y respuesta a preguntas sobre conocimiento general: los 81,20 en MMLU-500 lo hacen util para tareas de QA en dominios academicos dentro de un contexto de 131k tokens.
- Servicio de chat multi-turno en ingles: la ventana de 131k tokens y la decodificacion especulativa permiten mantener conversaciones largas con latencia de primer token inferior a 200 ms en el hardware documentado.

## Benchmarks y rendimiento

Resultados de la model card (harness fijo, temperatura 0, semillas {0,1,2}):

| Arm | GSM8K | MMLU | HumanEval-prefix |
|---|---|---|---|
| Este checkpoint (INT4 + L63 o_proj BF16) | 90,33 | 81,20 | 24,44 |
| Sibling 12-group + L63 fused-qkv (interno) | 94,75 | 79,93 | 26,67 |
| Sibling + int8-islands native kernel (produccion desde 2026-10-27) | 95,67 | 80,40 | 28,33 |

Rendimiento medido en una GPU Intel B70 de 32 GB, vLLM 0.30, decodificacion especulativa con drafter Qwen3.8-27B-DFlash2 (k=7), cache KV fp8, contexto 131k:

| Metrica | Este checkpoint | INT4 puro |
|---|---|---|
| BetterBench ponderado (5 pasadas) | 92,0 tok/s | 90,6 tok/s |
| TTFT p50 | ~178 ms | 199 ms |
| Aceptacion spec-decode | 4,6-5,4 tok/update | 4,2-5,1 tok/update |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,1 GB solo para pesos en INT4; con cache KV fp8 y contexto de 131k se necesita margen adicional, por lo que una GPU de 32 GB es el minimo practico documentado.
- GPU recomendadas: Intel B70 de 32 GB (documentada en la model card); por tamano, GPUs con 24-32 GB o superiores como A100 40 GB, H100 o RTX 4090 24 GB (esta ultima con contexto reducido).
- Cabe en GPU consumer: si, en RTX 4090 24 GB con contexto limitado; en GPUs de 16 GB no cabe sin cuantizacion adicional.
- Opciones de despliegue: vLLM >= 0.30 con soporte GPTQ (requerido segun la model card); no se documentan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 92,0 tok/s en BetterBench ponderado y TTFT p50 de ~178 ms en la configuracion documentada.
- Nota de compatibilidad: vLLM <= 0.30 stock no puede cargar tensores BF16 densos en modulos qkv_proj fusionados; el fix esta abierto en vllm-project/vllm#63631.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (INT4 + L63 BF16) | 27,8B | 131k | 90,33 | 81,20 | Apache 2.0 | Hugging Face |
| Sibling fused 12+L63 int8 (davetha) | 27,8B | 131k | 95,67 | 80,40 | Apache 2.0 | Hugging Face |
| Modelo base Swift-1.5-Qwen3.8-27B-Uncensored | 27,8B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El delta de calidad frente al INT4 puro es pequeno por diseno: se trata de anular el error de un unico modulo, no de un modelo diferente.
- Aplican las limitaciones propias de los artefactos GPTQ INT4: posibles degradaciones en tareas sensibles a la precision numerica no cubiertas por los benchmarks reportados.
- El perfil de comportamiento hereda del modelo base uncensored, lo que puede implicar respuestas sin filtros de seguridad y requiere evaluacion propia antes de uso en produccion.
- Idioma limitado al ingles segun el campo language; no se garantiza calidad en castellano.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y su procedencia deben verificarse por separado.
- El checkpoint no es el recomendado para produccion por el propio autor: la model card indica que el endpoint en produccion usa el sibling fused 12+L63 con int8.
- Requiere vLLM >= 0.30; versiones anteriores no cargan correctamente los tensores BF16 en modulos fusionados.
- Solo 9 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/launch80-swift15-qwen27b-unc-int4-bodyp-bf16
- Checkpoint sibling en produccion: https://huggingface.co/davetha/launch80-swift15-qwen27b-unc-int4-fused-12l63
- Pull request de fix para vLLM: https://github.com/vllm-project/vllm/pull/63631
- Modelo base: swift-1-5/swift-1-5-qwen3-8-27b-uncensored (referenciado en la model card, sin URL directa disponible)
