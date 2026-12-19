# Nanthasit/sakthai-context-1.5b-tools

## Resumen

`sakthai-context-1.5b-tools` es un adaptador LoRA de tipo PEFT desarrollado por el usuario Nanthasit, diseñado para especializar el modelo base Qwen/Qwen2.5-1.5B-Instruct en tareas de tool calling y function calling dentro de flujos conversacionales y de agentes. El adaptador ocupa 63,4 MB en el repositorio (0,1 GB de tamaño total) y no es un modelo autónomo: requiere cargar los pesos del modelo base para funcionar.

El modelo se entrenó sobre tres datasets propios del autor (`sakthai-combined-v6`, `sakthai-combined-v7` y `sakthai-irrelevance-supplement`) y forma parte de la colección SakThai Model Family. Su relevancia práctica radica en que permite añadir capacidad de invocación de herramientas a un modelo de 1,5 mil millones de parámetros con un coste de almacenamiento mínimo, lo que lo hace apto para entornos con recursos limitados.

El propio autor marca el repositorio como obsoleto (DEPRECATED, v1) y recomienda migrar a `sakthai-context-1.5b-tools-v2` o `sakthai-plus-1.5b`. Los resultados declarados en su benchmark interno son modestos: 55,8 % de precisión de selección y 11 % de precisión estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/PEFT |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, 63,4 MB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. No se trata de un modelo entrenado desde cero: los pesos base se congelan y se añaden matrices de bajo rango entrenadas para la tarea de tool calling. El adaptador se distribuye en formato safetensors y se carga mediante la librería PEFT.

Los datos de entrenamiento proceden de tres datasets del autor: `sakthai-combined-v6`, `sakthai-combined-v7` y `sakthai-irrelevance-supplement`, orientados a invocación de herramientas y a la detección de consultas irrelevantes. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Los parámetros de inferencia recomendados en la model card son temperatura 0,3, `max_new_tokens` 128 y top_p 0,9.

## Capacidades

- Generación de texto orientada a conversación multi-turno.
- Tool calling y function calling: el modelo emite llamadas en formato de etiquetas tool_call con nombre de función y argumentos JSON, según el ejemplo de la model card.
- Integración en flujos de agente y razonamiento de varios pasos (etiqueta `agent` en los tags del repositorio).
- Detección de consultas irrelevantes o fuera de ámbito, gracias al dataset `sakthai-irrelevance-supplement`.
- Soporte multilingüe limitado al inglés (idioma declarado: en).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de atención al cliente con invocación de herramientas: el modelo puede decidir qué función llamar (por ejemplo, `get_weather`) y construir los argumentos en JSON a partir de una consulta en lenguaje natural, integrándose en un backend que ejecute la llamada real.
- Automatización de tareas internas en empresas: enrutado de peticiones a APIs internas mediante function calling, con un modelo de 1,5B que cabe en hardware modesto y reduce el coste de inferencia frente a modelos mayores.
- Agentes conversacionales de bajo coste en el edge: al ser un adaptador de 63,4 MB sobre un modelo de 1,5B, permite desplegar asistentes con capacidad de herramientas en dispositivos con poca memoria.
- Prototipado rápido de pipelines de agentes: útil para validar esquemas de herramientas y flujos multi-paso antes de escalar a un modelo mayor de la familia SakThai.
- Filtrado de consultas fuera de dominio: el suplemento de irrelevancia permite usar el modelo para descartar peticiones que no corresponden a ninguna herramienta disponible.
- Investigación sobre adaptación eficiente con LoRA: sirve como caso de estudio de especialización de un modelo base pequeño para una tarea concreta con un presupuesto de entrenamiento reducido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset SakThai Bench v2, 500 filas, scorer multiset-selection-v2; todos marcados como `verified: false`):

| Metrica | Valor |
|---|---|
| Selection Accuracy | 55,8 |
| Arguments Accuracy | 11,0 |
| Strict Accuracy | 11,0 |
| Held-Out Tool Accuracy | 31,7 |
| Degenerate Outputs | 0 |

La model card incluye además una tabla comparativa de la familia SakThai con puntuaciones BFCL v3 Non-Live AST (1.240 filas, externo):

| Modelo | Tamano y tipo | BFCL v3 AST | bench-v2 selection |
|---|---|---|---|
| sakthai-context-3b-merged-v3 | 3B, pesos completos | 74,3 % | 88,6 % |
| sakthai-context-1.5b-tools-sft-v3 | 1,5B, adaptador LoRA | 61,4 % | 90,2 % |
| sakthai-context-0.5b-merged-v8 | 0,5B, pesos completos | 47,6 % | 84,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 1,5B, la huella depende del modelo base y de la cuantización elegida (no se documentan cuantizaciones en la ficha).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la ficha; el tamaño del modelo base (1,5B) sugiere que podría ejecutarse en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base Qwen2.5-1.5B-Instruct; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | Licencia | Estado |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools (este) | 1,5B | LoRA | no disponible | Apache 2.0 | Deprecado (v1) |
| sakthai-context-1.5b-tools-sft-v3 | 1,5B | LoRA | 61,4 % | no disponible | Vigente |
| sakthai-context-3b-merged-v3 | 3B | Pesos completos | 74,3 % | no disponible | Vigente |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | no disponible | Vigente |

Dentro de la misma familia, el modelo recomendado para el segmento de 1,5B es `sakthai-context-1.5b-tools-sft-v3`, con 61,4 % en BFCL v3 AST frente a los resultados no comparables directamente de esta versión v1. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Estado obsoleto: el autor marca explícitamente el repositorio como DEPRECATED (v1) y recomienda usar `sakthai-context-1.5b-tools-v2` o `sakthai-plus-1.5b`.
- Precisión baja en argumentos: Arguments Accuracy y Strict Accuracy de 11,0 indican que la generación correcta de argumentos JSON es muy limitada en el benchmark interno.
- Held-Out Tool Accuracy de 31,7: el rendimiento cae notablemente en herramientas no vistas durante el entrenamiento.
- Solo inglés: el modelo declara únicamente el idioma `en`, sin soporte multilingüe documentado.
- Requiere el modelo base: no es un modelo autónomo; sin Qwen2.5-1.5B-Instruct no funciona.
- Riesgo de alucinación en llamadas a herramientas: con una precisión estricta del 11 %, no es adecuado para producción sin validación posterior de las llamadas generadas.
- Resultados no verificados: todas las métricas del model-index tienen `verified: false`.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen2.5-1.5B-Instruct.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones largas sin verificar el contexto del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset sakthai-irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Perfil del autor: https://huggingface.co/Nanthasit
- Sucesor v2: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-v2
- Alternativa plus: https://huggingface.co/Nanthasit/sakthai-plus-1.5b
