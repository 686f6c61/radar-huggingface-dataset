# Nanthasit/sakthai-context-3b-merged-v1

## Resumen
SakThai-Context-3B-Merged-v1 es un modelo de generación de texto de 3,09 mil millones de parámetros derivado de Qwen/Qwen2.5-3B-Instruct mediante ajuste fino y posterior fusión de pesos. Lo desarrolla el usuario de Hugging Face Nanthasit dentro de la familia SakThai, orientada específicamente al uso de herramientas (tool calling) y a la selección de funciones en flujos agénticos. El problema que aborda es el de la fiabilidad en la invocación de funciones: seleccionar la herramienta correcta, construir argumentos estrictos y gestionar llamadas paralelas y conversaciones multiturno.

La relevancia del modelo radica en su tamaño reducido, que permite ejecutarlo en hardware de consumo, combinado con un entrenamiento bilingüe inglés-thai y un formato de chat ChatML compatible con text-generation-inference y endpoints compatibles. Su arquitectura es Qwen2 (transformer denso) con pesos en safetensors y bf16, y un total de 3.085.938.688 parámetros. El repositorio ocupa 6,2 GB.

Es importante una advertencia emitida por el propio autor el 25 de diciembre de 2026: el modelo no supera a su base Qwen2.5-3B-Instruct en BFCL v3 cuando el base se evalúa con su propia plantilla de chat (84,1 % AST frente a 68,8 %), sino que las cifras elevadas de la tarjeta se obtuvieron usando el prompt SakThai, que penaliza a Qwen puro en unos 16 puntos. Además, la licencia es Qwen Research License, de solo uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso), base Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.938.688 (3,09 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles y tailandes (en, th); etiqueta language de Hugging Face: no disponible |
| Licencia | qwen-research (Qwen Research License, solo uso no comercial) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de la familia Qwen2. El ajuste se realizó sobre el dataset Nanthasit/sakthai-cycle-suite-v1 y posteriormente los pesos se fusionaron (modelo "merged") a partir de una adaptación LoRA; el autor indica que los modelos fusionados comparten la puntuación del adaptador del que provienen. El repositorio está marcado como bf16 y etiquetado con ChatML, function-calling, tool-use y agentic. No se dispone de información sobre número de tokens de entrenamiento, composición detallada del dataset, uso de RLHF o DPO, ni innovaciones técnicas específicas más allá del ajuste para selección de herramientas y argumentos.

El modelo se ofrece con licencia Qwen Research License, y el autor corrige explícitamente una indicación previa errónea de Apache 2.0. No se documentan detalles de decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades
- Generación de texto conversacional en inglés y tailandés.
- Selección de herramientas y function calling, incluyendo llamadas simples, múltiples y paralelas.
- Gestión de conversaciones multiturno con llamadas encadenadas.
- Detección de irrelevancia: el modelo declina invocar herramientas cuando no son necesarias.
- Capacidad de razonamiento agéntico en varios pasos (multi-step tool use).
- Formato de chat ChatML, compatible con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de visión, audio, código general ni matemáticas más allá de lo heredado de la base.

## Casos de uso
- Orquestación de asistentes agénticos: el modelo decide qué herramienta invocar y con qué argumentos a partir de un catálogo definido, integrándose en pipelines con function calling mediante su formato ChatML.
- Atención al cliente automatizada en tailandés e inglés: gestiona conversaciones multiturno con detección de irrelevancia (100 % cuando no se proporcionan herramientas) para evitar invocaciones innecesarias.
- Ejecución de llamadas paralelas a APIs: con una tasa del 84 % de selección en BFCL v3 Parallel, puede resolver peticiones que requieren varias herramientas simultáneas, aunque hay que validar los argumentos por su 56 % AST.
- Enrutado de intenciones a servicios internos: se puede desplegar como clasificador-seleccionador de endpoints en arquitecturas de microservicios, aprovechando su baja huella (3,09 B en bf16).
- Prototipado de agentes en entornos de borde o equipos de desarrollo modestos: al caber en GPUs de consumo, permite experimentar con flujos de tool calling sin infraestructura dedicada.
- Evaluaciones comparativas de selección de funciones: útil como línea base en investigaciones sobre tool selection, ya que publica métricas detalladas en sakthai-bench-v2 y BFCL v3.
- Localización de asistentes para el mercado tailandés: su entrenamiento bilingüe en inglés y tailandés permite desplegar asistentes de funciones en ambos idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en sakthai-bench-v2 (500 filas, multiset-selection-v2, BF16):

| Metrica | Valor |
|---|---|
| Overall Tool Selection | 89,0 % |
| Overall Strict Argument Match | 36,7 % |
| Partial Argument Match | 52,3 % |
| Held-Out Tools Selection | 85,4 % |
| Multi-Turn Selection | 92,7 % |
| Simple Selection | 96,7 % |
| Simple Strict Arguments | 36,0 % |
| Parallel Selection | 78,0 % |
| Parallel Strict Arguments | 37,3 % |
| Irrelevance (Tools Provided) | 88,7 % |
| Irrelevance (No Tools) | 100,0 % |

Resultados declarados por el autor (no verificados) en Berkeley Function Calling Leaderboard v3 (Non-Live AST + Irrelevance, 1.240 filas, BF16):

| Metrica | Valor |
|---|---|
| Non-Live AST Macro-4 Selection | 89,8 % |
| Non-Live AST Macro-4 AST | 68,8 % |
| BFCL v3 Overall Micro-5 Selection | 85,4 % |
| BFCL v3 Overall Micro-5 AST | 69,5 % |
| BFCL v3 Simple Selection | 99,0 % |
| BFCL v3 Simple AST | 84,5 % |
| BFCL v3 Multiple Selection | 98,0 % |
| BFCL v3 Multiple AST | 84,5 % |
| BFCL v3 Parallel Selection | 84,0 % |
| BFCL v3 Parallel AST | 56,0 % |
| BFCL v3 Parallel Multiple Selection | 78,0 % |
| BFCL v3 Parallel Multiple AST | 50,0 % |
| BFCL v3 Irrelevance | 59,6 % |

Advertencia del autor (25 de diciembre de 2026): Qwen2.5-3B-Instruct evaluado con su propia plantilla de chat obtiene 84,1 % AST en BFCL v3, frente al 68,8 % de este modelo. No hay datos de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 6,2 GB en bf16 (pesos del repo); las cuantizaciones a 8 o 4 bits no están publicadas, pero reducirían la huella a unos 3-4 GB o 2 GB respectivamente.
- GPU recomendadas: A100, H100, L40S o similares de centro de datos para alta concurrencia; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti Super para desarrollo y despliegue de baja latencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 o fp16; con GPU de 6-8 GB conviene cuantizar.
- Opciones de despliegue: compatible con text-generation-inference y endpoints compatibles (etiqueta endpoints_compatible) en el Hub; transformers como librería base; llama.cpp, Ollama y vLLM no están documentados expresamente. No hay pesos GGUF publicados en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v1 | 3,09 B | no disponible | 68,8 % (prompt SakThai) | qwen-research | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09 B | no disponible | 84,1 % con plantilla propia | qwen-research | Hugging Face |
| sakthai-context-3b-merged-v6 | 3 B | no disponible | 77,3 % | no disponible | Hugging Face (recomendado por el autor) |
| sakthai-context-3b-merged-v3 | 3 B | no disponible | 74,3 % | no disponible | Hugging Face |

Dentro de la propia familia SakThai, la versión v6 (merged-v6) y la v3 superan a esta v1 en BFCL v3 AST (77,3 % y 74,3 % frente a 68,8 %), por lo que el autor recomienda la v6 como flagship. Frente a su modelo base, la advertencia del propio autor indica que v1 no lo supera cuando el base se evalúa con su plantilla nativa.

## Limitaciones y advertencias
- La licencia qwen-research es de uso no comercial; no es apta para producción comercial sin autorización de Alibaba Cloud.
- El autor reconoce una corrección: la tarjeta citó Apache 2.0 por error antes del 25 de diciembre de 2026; la licencia real es Qwen Research License.
- Las métricas de la tarjeta se midieron con el prompt SakThai, que penaliza al modelo base en unos 16 puntos; la comparación con Qwen2.5-3B-Instruct con plantilla propia no es favorable para este modelo (68,8 % frente a 84,1 % AST).
- El ajuste estricto de argumentos es bajo (36,7 % en bench-v2, 69,5 % Micro-5 en BFCL v3); expectativas de precisión en argumentos deben validarse antes de uso productivo, especialmente en llamadas paralelas (56 % AST en BFCL v3 Parallel).
- La detección de irrelevancia en BFCL v3 es de 59,6 %, sustancialmente inferior al 88,7 % de sakthai-bench-v2, lo que indica dependencia del conjunto y del prompt.
- No hay datos publicados de sesgos, riesgo de alucinación, context window ni cuantizaciones; tampoco GGUF en este repositorio.
- Modelo bilingüe inglés-thai; el rendimiento en otros idiomas, incluido el castellano, no está documentado.
- Al ser un modelo "merged" a partir de un adaptador, cualquier limitación de la versión v1 (compromisos de fusión) se traslada íntegra.
- Repositorio creado el 15 de diciembre de 2026 y actualizado el 25 de diciembre de 2026, con 1.471 descargas y 0 likes; los resultados del model-index están marcados como no verificados.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluación bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2 (referenciado en el model-index)
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard en vivo: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo recomendado (flagship) de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
