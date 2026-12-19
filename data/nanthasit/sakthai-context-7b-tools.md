# Nanthasit/sakthai-context-7b-tools

## Resumen

SakThai Context 7B — Tools es un adaptador LoRA (PEFT) que anade capacidades de tool calling y function calling a Qwen2.5-7B-Instruct. Lo desarrolla el usuario Nanthasit dentro de la familia SakThai, un conjunto de adaptadores y modelos afinados especificamente para seleccion de herramientas, generacion de argumentos y flujos de agente. El adaptador tiene r=16 y alpha=32, ocupa unos 19 MB (49,5 MB en el repositorio completo) y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: que un LLM de 7B emita llamadas a herramientas en un formato estructurado (etiquetas tool_call) de forma fiable, incluyendo la seleccion de la herramienta correcta y la construccion de sus argumentos. Es relevante porque los adaptadores LoRA permiten anadir esta capacidad sin reentrenar los pesos base, reduciendo coste de almacenamiento y facilitando el despliegue sobre el modelo original.

No obstante, la propia model card marca este adaptador como DEPRECATED y superseded por versiones posteriores de la familia (por ejemplo, sakthai-context-3b-merged-v1). Los resultados declarados en su benchmark interno son modestos: 56,4 % de precision de seleccion y 12,3 % de precision estricta de argumentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA PEFT (r=16, alpha=32) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de ~19 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador es compatible con cuantizacion del modelo base via QLoRA/PEFT) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parametros. El adaptador usa rango r=16 y alpha=32, y se entrena con QLoRA segun las etiquetas de la model card. Al ser un adaptador PEFT, no modifica los pesos base: se carga junto a Qwen2.5-7B-Instruct y anade las capas de bajo rango entrenadas para la tarea de tool calling.

Los datos de entrenamiento declarados son tres conjuntos del propio autor: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`, este ultimo orientado a ejemplos de irrelevancia (casos en los que no debe invocarse ninguna herramienta). No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se aplico RLHF o DPO. La model card no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles como asistente.
- Tool calling y function calling: emite llamadas en formato estructurado con etiquetas tool_call, incluyendo nombre de herramienta y argumentos en JSON.
- Seleccion de herramienta: decide que funcion invocar a partir del enunciado del usuario.
- Manejo de casos de irrelevancia: el dataset supplement sugiere entrenamiento para no invocar herramientas cuando no procede.
- Soporte de agentes y razonamiento multi-paso: orientado a flujos de agente con llamadas encadenadas.
- Capacidades multilingues: solo ingles declarado; no se indica soporte de otros idiomas.
- No se declaran capacidades de vision, audio, modo thinking ni matematicas avanzadas.

## Casos de uso

- Asistentes de atencion al cliente con acciones: el modelo interpreta la peticion del usuario y selecciona la herramienta adecuada (consultar pedido, abrir ticket) emitiendo la llamada en JSON para que el backend la ejecute.
- Orquestacion de agentes en pipelines internos: integrado como nodo de decision que elige entre varias APIs disponibles segun el contexto de la conversacion.
- Automatizacion de tareas de back-office: el adaptador traduce instrucciones en lenguaje natural a llamadas a funciones internas (crear registro, consultar estado) con argumentos estructurados.
- Prototipado rapido de function calling: al ser un LoRA de 19 MB sobre Qwen2.5-7B-Instruct, permite experimentar con tool calling sin desplegar un modelo especifico de mayor tamano.
- Evaluacion comparativa de adaptadores: util como punto de referencia en la familia SakThai para medir seleccion de herramienta y precision de argumentos frente a versiones posteriores.
- Filtrado de peticiones irrelevantes: gracias al dataset de irrelevancia, puede usarse para decidir cuando NO llamar a una herramienta y responder en texto plano.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset SakThai Bench v2, 500 filas, scorer multiset-selection-v2). Todos los valores tienen `verified: false`.

| Metrica | Valor |
|---|---|
| Selection Accuracy | 56,4 |
| Arguments Accuracy | 12,3 |
| Strict Accuracy | 12,3 |
| Held-Out Tool Accuracy | 53,7 |
| Degenerate Outputs | 0 |

La model card tambien menciona resultados externos de BFCL v3 Non-Live AST para otros modelos de la familia (3b-merged-v3: 74,3 %; 1.5b-tools-sft-v3: 61,4 %; 0.5b-merged-v8: 47,6 %), pero no se proporciona el valor de BFCL v3 para este adaptador 7B concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre Qwen2.5-7B-Instruct, la VRAM depende del modelo base. En FP16/BF16 se estiman aproximadamente 14-16 GB; en cuantizacion 4-bit (QLoRA/GGUF) puede bajar a unos 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090 (24 GB) suficiente para FP16 y cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs de 8-12 GB con cuantizacion 4-bit del modelo base.
- Opciones de despliegue: PEFT con transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador en el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| sakthai-context-7b-tools (este) | 7B base + LoRA | Adaptador PEFT | no disponible | Bench v2 selection 56,4 %; strict 12,3 % | Apache 2.0 |
| sakthai-context-3b-merged-v3 | 3B | Pesos completos | no disponible | BFCL v3 AST 74,3 %; bench-v2 selection 88,6 % | no disponible |
| sakthai-context-1.5b-tools-sft-v3 | 1,5B | Adaptador LoRA | no disponible | BFCL v3 AST 61,4 %; bench-v2 selection 90,2 % | no disponible |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | no disponible | BFCL v3 AST 47,6 %; bench-v2 selection 84,4 % | no disponible |
| Qwen2.5-7B-Instruct (base) | 7B | Pesos completos | no disponible | no disponible | Apache 2.0 |

La comparativa interna de la familia SakThai muestra que versiones mas pequenas y posteriores superan a este adaptador 7B en las metricas declaradas, lo que coincide con su estado de deprecacion.

## Limitaciones y advertencias

- Estado DEPRECATED: la model card indica explicitamente que este adaptador ha sido superseded y recomienda usar sakthai-context-3b-merged-v1 en su lugar.
- Precision de argumentos muy baja: 12,3 % en Arguments Accuracy y Strict Accuracy, lo que implica que rara vez genera argumentos completamente correctos. No es adecuado para produccion sin validacion adicional.
- Precision de seleccion moderada: 56,4 % en Selection Accuracy, insuficiente para flujos de agente criticos.
- Solo ingles declarado: no hay evidencia de soporte multilingue.
- Resultados no verificados: todas las metricas del model-index tienen `verified: false` y proceden de un benchmark interno del propio autor.
- Riesgo de alucinacion en llamadas a herramientas: con una precision estricta del 12,3 %, es esperable que invoque herramientas inexistentes o con parametros erroneos.
- Dependencia del modelo base: requiere cargar Qwen2.5-7B-Instruct junto al adaptador; no es un modelo autonomo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen2.5-7B-Instruct (tambien Apache 2.0 segun la informacion disponible).
- Caveat para produccion: dado su estado deprecado y sus metricas, no se recomienda su uso en produccion; usar versiones posteriores de la familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
- Modelo recomendado en sustitucion: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Paper de referencia (arxiv:2412.15115): https://arxiv.org/abs/2412.15115
