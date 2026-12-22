# Nanthasit/sakthai-context-0.5b-merged-v6

## Resumen

SakThai Context 0.5B — Merged v6 es un modelo de generacion de texto de 0,5 mil millones de parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se construye como un merge de pesos completos de Qwen/Qwen2.5-0.5B-Instruct con el adaptador LoRA sakthai-context-0.5b-tools-sft-v6 (r16), por lo que hereda la arquitectura Qwen2 y la ventana de contexto de la familia base.

El modelo esta orientado a agentes ligeros que necesitan emitir llamadas a funciones estructuradas y decidir cuando no invocar ninguna herramienta (capacidad de irrelevancia), con un enfasis declarado en "zero-leak" y en seleccion de herramientas. Su relevancia practica radica en que ocupa aproximadamente 1 GB en disco y puede ejecutarse en GPU de consumo o incluso en entornos de borde, lo que lo hace util para prototipado rapido de pipelines de agentes donde no se justifica un modelo de mayor tamano.

La model card marca el modelo como DEPRECATED y recomienda la version 0.5b-merged-v8 dentro de la misma familia. Los datos de evaluacion publicados por el autor son BFCL v3 non-live AST del 43,4 % y sakthai-bench-v2 selection del 83,6 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica GGUF para esta version) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de pesos completos (full-weight merge) entre Qwen/Qwen2.5-0.5B-Instruct y el adaptador LoRA sakthai-context-0.5b-tools-sft-v6 con rango r16. La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion causal estandar, sin mecanismos MoE ni atencion lineal.

El entrenamiento del adaptador se realizo sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0 en ingles unicamente, en una Colab T4 con precision fp16 durante 2 epocas. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona las etiquetas "zero-leak", "tool-calling" y "agent" como ejes del entrenamiento, pero no detalla el procedimiento tecnico asociado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: emision de llamadas estructuradas a funciones y seleccion de la herramienta adecuada.
- Deteccion de irrelevancia: capacidad de no invocar ninguna herramienta cuando la consulta no lo requiere.
- Razonamiento multi-paso orientado a agentes, segun las etiquetas del modelo.
- Soporte de modo conversacional multi-turno heredado de Qwen2.5-0.5B-Instruct.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Enrutamiento de herramientas en agentes ligeros: el modelo decide que funcion invocar a partir de una consulta del usuario y un esquema de herramientas, lo que permite construir routers de bajo coste en entornos con recursos limitados.
- Asistentes de atencion al cliente en el borde: al ocupar aproximadamente 1 GB, puede desplegarse en dispositivos con poca memoria para gestionar conversaciones multi-turno y disparar acciones estructuradas (consultas a bases de datos, creacion de tickets).
- Pipelines de CI/CD para validacion de esquemas de funciones: se puede usar como generador de llamadas de prueba para verificar que los esquemas JSON de herramientas son consumibles por un LLM.
- Prototipado rapido de agentes en portatiles: su tamano permite iterar sobre prompts y esquemas de herramientas en una GPU de consumo antes de escalar a un modelo mayor.
- Clasificacion y extraccion estructurada: generar salidas JSON con campos definidos a partir de texto libre, aprovechando la capacidad de function calling.
- Filtrado de irrelevancia en sistemas de retrieval: decidir si una consulta requiere invocar una herramienta de busqueda o puede responderse sin llamada, reduciendo coste en pipelines RAG.
- Evaluacion comparativa de tecnicas de merge: al ser un merge de LoRA sobre un modelo base conocido, sirve como referencia reproducible para estudiar el efecto del merge en tareas de tool calling.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| BFCL v3 non-live AST (n=1240) | overall_ast | 46,85 % |
| BFCL v3 non-live AST (n=1240) | ast_macro | 43,38 % |
| BFCL v3 non-live AST (n=1240) | overall_sel | 76,05 % |
| BFCL v3 non-live AST (n=1240) | sel_macro | 79,56 % |
| sakthai-bench-v2 (500) | selection | 83,6 % |
| sakthai-bench-v2 (500) | strict | 34,7 % |
| sakthai-bench-v2 (500) | partial | 46,1 % |
| sakthai-bench-v2 (500) | held-out | 87,8 % |
| sakthai-bench-v2 (500) | degen | 0 |

La evaluacion BFCL v3 se ejecuto en Colab T4 con un tiempo de 304,8 s. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits el requisito baja de forma proporcional, aunque el autor no publica ficheros GGUF para esta version.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno y evaluo en una Colab T4.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference) y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la unica referencia temporal es la evaluacion BFCL v3 de 304,8 s sobre 1240 filas en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v6 (este) | 0,5B | no disponible | 43,38 % (macro) | apache-2.0 | Hugging Face, safetensors |
| sakthai-context-0.5b-merged-v8 | 0,5B | no disponible | 47,6 % | apache-2.0 | Hugging Face, safetensors |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | no disponible | 65,6 % | apache-2.0 | Hugging Face, adaptador LoRA |
| sakthai-context-3b-merged-v6 | 3B | no disponible | 77,3 % | apache-2.0 | Hugging Face, safetensors y GGUF |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible | no disponible | apache-2.0 | Hugging Face, safetensors |

Dentro de la propia familia SakThai, la version v8 del mismo tamano supera a este modelo en BFCL v3 AST (47,6 % frente a 43,38 %), y las variantes de 1,5B y 3B ofrecen puntuaciones notablemente superiores a cambio de mayor huella de memoria. Frente al modelo base Qwen2.5-0.5B-Instruct no se dispone de una comparativa publicada en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como DEPRECATED por el autor; se recomienda migrar a sakthai-context-0.5b-merged-v8.
- Entrenado unicamente en ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinacion en la generacion de argumentos de llamadas a funciones, especialmente con esquemas complejos; la metrica strict de sakthai-bench-v2 es del 34,7 %, lo que indica una tasa baja de coincidencia exacta.
- La puntuacion BFCL v3 AST del 43,38 % es baja en terminos absolutos para tareas de tool calling en produccion.
- No se documenta la longitud de contexto efectiva; conviene verificarla antes de usarlo en conversaciones largas.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct impone sus propias condiciones que deben revisarse.
- No se publican ficheros GGUF para esta version, lo que limita el despliegue en entornos de cuantizacion ligera.
- El autor no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v6
- Version recomendada de 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version recomendada de 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Version recomendada de 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
