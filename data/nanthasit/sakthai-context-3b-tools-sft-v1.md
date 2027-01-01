# Nanthasit/sakthai-context-3b-tools-sft-v1

## Resumen

SakThai Context 3B Tools SFT v1 es un adaptador LoRA (formato PEFT) publicado por el usuario Nanthasit sobre el modelo base Qwen2.5-3B-Instruct de Alibaba Cloud. Está especializado en llamada a funciones (function calling), selección de herramientas y flujos agénticos en entornos bilingües inglés-tailandés, y se distribuye como pesos de adaptador en safetensors (0,3 GB), no como modelo completo.

El modelo resuelve el problema de dotar a un LLM de 3.000 millones de parámetros de capacidades fiables de tool use con una huella de memoria reducida, pensado para despliegues en GPU de consumo o entornos edge. Su relevancia actual radica en que la familia SakThai publica métricas propias (SakThai Bench v2 y BFCL v3) para cada versión, lo que permite comparar versiones dentro de la misma familia.

Es importante señalar que el propio autor corrige en la model card una afirmación anterior: este adaptador **no supera a su modelo base** en BFCL v3 cuando se evalúa el base con su plantilla de chat nativa (84,1 % AST del base frente a 68,8 % de este adaptador). Todas las métricas declaradas están marcadas como no verificadas (`verified: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre Qwen2.5-3B-Instruct |
| Parametros totales | 3B en el modelo base; el adaptador LoRA se distribuye en un repo de 0,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador (el base Qwen2.5-3B-Instruct admite cuantizaciones estándar de la familia Qwen2.5) |
| Idiomas soportados | Inglés (en) y tailandés (th) según la model card; el campo `language` de los metadatos de Hugging Face aparece como no disponible |
| Licencia | Qwen Research License (uso exclusivamente no comercial); el tag de licencia es `other` |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), precisión bf16 declarada en tags |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado mediante ajuste supervisado (SFT) sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. No se modifican los pesos base: el adaptador se carga con la librería PEFT y se combina con el modelo Qwen original, lo que permite servir múltiples adaptadores sobre una misma instancia base mediante multi-LoRA en vLLM (etiqueta `multi-lora` y `vllm` presentes en los metadatos).

El entrenamiento se realizó sobre el dataset Nanthasit/sakthai-cycle-suite-v1, orientado a selección de herramientas, llamadas simples, llamadas paralelas, conversaciones multi-turno y detección de irrelevancia (cuándo no debe invocarse ninguna herramienta). No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset, ni sobre si se aplicaron fases de RLHF o DPO. La model card menciona una corrección de calibración en la que el prompt de SakThai penaliza aproximadamente 16 puntos a Qwen en su plantilla nativa, lo que sugiere que el ajuste está fuertemente acoplado al formato de prompt propio de la familia.

## Capacidades

- Generación de texto conversacional bilingüe inglés-tailandés.
- Llamada a funciones (function calling) y selección de herramientas entre un conjunto dado.
- Llamadas paralelas a varias herramientas en una misma turno.
- Razonamiento multi-turno para mantener el estado de una conversación agéntica.
- Detección de irrelevancia: capacidad declarada de no invocar herramientas cuando la consulta no lo requiere (100 % en irrelevancia sin herramientas y 88,7 % con herramientas provistas en SakThai Bench v2).
- Soporte de tool calling en formato AST (evaluado con BFCL v3).
- Compatibilidad con despliegue multi-LoRA en vLLM.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles/no declaradas.

## Casos de uso

- Asistentes de atención al cliente en tailandés e inglés: el modelo puede gestionar conversaciones multi-turno con selección de herramientas (92,7 % en selección multi-turno en SakThai Bench v2) para consultar pedidos, devoluciones o estado de cuenta.
- Automatización de flujos agénticos en pymes: con selección simple del 96,7 % y detección de irrelevancia del 100 % sin herramientas, es adecuado para asistentes internos que deciden cuándo llamar a una API y cuándo responder directamente.
- Integración en pipelines con multi-LoRA: al ser un adaptador PEFT, puede servirse junto a otros adaptadores SakThai sobre una única instancia de Qwen2.5-3B-Instruct en vLLM, reduciendo coste de GPU en entornos de investigación.
- Prototipado de agentes en GPU de consumo: el adaptador de 0,3 GB sobre un base de 3B en bf16 cabe en tarjetas de gama media, lo que permite iterar en local antes de escalar a un modelo mayor.
- Evaluación comparativa de técnicas de SFT para tool calling: la familia publica métricas por versión (v3, v6, v8.1) sobre el mismo benchmark, lo que permite estudiar el efecto de distintas iteraciones de ajuste.
- Enrutamiento de herramientas en entornos con catálogos amplios: la métrica de selección de herramientas no vistas (held-out, 85,4 %) indica cierta capacidad de generalizar a funciones no presentes en el entrenamiento, útil para catálogos que cambian con frecuencia.
- Clasificación de intenciones con rechazo: el comportamiento de irrelevancia (88,7 % con herramientas provistas) permite usarlo como filtro previo antes de invocar un agente de mayor tamaño.
- No recomendado como sustituto de un modelo mayor en producción comercial: ver limitaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`).

**SakThai Bench v2 (500 filas, multiset-selection-v2):**

| Metrica | Valor |
|---|---|
| Overall Selection | 89,0 % |
| Overall Args (Strict) | 36,7 % |
| Partial Args | 52,3 % |
| Held-Out Tools Selection | 85,4 % |
| Multi-Turn Selection | 92,7 % |
| Simple Selection | 96,7 % |
| Simple Args | 36,0 % |
| Parallel Selection | 78,0 % |
| Parallel Args | 37,3 % |
| Irrelevance (Tools Provided) | 88,7 % |
| Irrelevance (No Tools) | 100,0 % |

**BFCL v3 Non-Live AST + Irrelevance (1.240 filas):**

| Metrica | Valor |
|---|---|
| Non-Live AST Selection (Macro 4) | 89,8 % |
| Non-Live AST Exact (Macro 4) | 68,8 % |
| Overall Selection (Micro 5) | 85,4 % |
| Overall AST (Micro 5) | 69,5 % |
| Simple Selection | 99,0 % |
| Simple AST | 84,5 % |
| Multiple Selection | 98,0 % |
| Multiple AST | 84,5 % |
| Parallel Selection | 84,0 % |
| Parallel AST | 56,0 % |
| Parallel Multiple Selection | 78,0 % |
| Parallel Multiple AST | 50,0 % |
| Irrelevance | 59,6 % |

**Corrección del autor (25 de diciembre de 2026):** el modelo base Qwen2.5-3B-Instruct, evaluado con su plantilla de chat nativa, alcanza **84,1 % AST** en BFCL v3 frente al **68,8 %** de este adaptador. Es decir, el adaptador rinde peor que su base en llamada a funciones cuando se compara en condiciones justas.

**Comparación dentro de la familia SakThai (datos de la model card):**

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 sel | bench-v2 strict |
|---|---|---|---|---|---|
| 3b-merged-v8.1 | 3B | Pesos completos + GGUF | 86,5 % | 86,0 % | 30,3 % |
| 3b-merged-v6 | 3B | Pesos completos + GGUF | 77,3 % | 89,4 % | 34,0 % |
| 3b-tools-sft-v6 | 3B | Adaptador LoRA | 77,3 % | 89,4 % | 34,0 % |
| 3b-tools-sft-v3 | 3B | Adaptador LoRA | 74,3 % | 88,6 % | 34,7 % |
| Este modelo (v1) | 3B | Adaptador LoRA | 68,8 % | 89,0 % | 36,7 % |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,3 GB; el modelo base Qwen2.5-3B-Instruct en bf16 requiere del orden de 6-7 GB, y en cuantización de 4 bits aproximadamente 2-3 GB. Las cifras exactas para este adaptador no están publicadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; para cuantización de 4 bits, GPUs de consumo con 4-6 GB son suficientes (no se especifican modelos concretos en la información disponible).
- Cabe en GPU de consumo: sí, por el tamaño del base (3B) y la naturaleza del adaptador.
- Opciones de despliegue: vLLM (con soporte multi-LoRA, mencionado en la model card), librería PEFT sobre transformers; llama.cpp, Ollama y TGI no están declarados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B Tools SFT v1 (este) | 3B (base) + LoRA | No disponible | 68,8 % (propio); 84,1 % el base nativo | Qwen Research (no comercial) | Adaptador PEFT en HF |
| SakThai Context 3B Merged v8.1 (misma familia) | 3B | No disponible | 86,5 % | Qwen Research (no comercial) | Pesos completos + GGUF |
| Qwen2.5-3B-Instruct (base) | 3B | 32K en la familia Qwen2.5 (no confirmado en la información disponible) | 84,1 % (con plantilla nativa) | Qwen Research | Pesos completos en HF |
| Modelos comparables de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa dentro de la familia es directa: el flagship `3b-merged-v8.1` supera a este adaptador en AST de BFCL v3 (86,5 % frente a 68,8 %), mientras que v6 y v3 también lo superan. El base Qwen sin ajustar supera a este adaptador en BFCL con su plantilla nativa.

## Limitaciones y advertencias

- **Licencia no comercial:** el modelo se distribuye bajo Qwen Research License, **uso exclusivamente no comercial**. La model card corrige explícitamente una versión anterior de la tarjeta que indicaba Apache 2.0 por error.
- **Rendimiento inferior al base en BFCL v3:** el propio autor advierte que este adaptador no supera a Qwen2.5-3B-Instruct en llamada a funciones cuando el base se evalúa con su plantilla de chat nativa (68,8 % frente a 84,1 %). No usarlo como mejora sobre el base sin validar en el benchmark propio.
- **Métricas no verificadas:** todos los resultados declarados (`verified: false`) proceden del autor, no de un tercero independiente. Los benchmarks SakThai Bench v2 son propiedad del mismo autor que el modelo.
- **Argumentos débiles:** la precisión estricta en argumentos es baja (36,7 % en SakThai Bench v2, 36,0 % en Simple Args, 37,3 % en Parallel Args), lo que implica que el modelo selecciona bien la herramienta pero introduce errores frecuentes en los parámetros. En paralelo, AST cae al 56,0 % (Parallel AST) y al 50,0 % (Parallel Multiple AST) en BFCL v3.
- **Irrelevancia limitada en BFCL:** 59,6 % en la categoría Irrelevance de BFCL v3, muy por debajo del 88,7 % en el benchmark propio; riesgo de invocaciones innecesarias en catálogos externos.
- **Idiomas:** solo inglés y tailandés según la model card; otros idiomas no están soportados.
- **Longitud de contexto no especificada:** no se declara la ventana de contexto efectiva tras el ajuste; las necesidades de atención al cliente con conversaciones largas deberían validarse empíricamente.
- **Acoplamiento al prompt:** el autor mide una penalización de 16 puntos en el base al usar el prompt de SakThai, lo que indica una fuerte dependencia del formato de prompt; usar la plantilla de chat correcta es crítico.
- **No apto para razonamiento general:** el ajuste SFT se centra en tool calling; no se recomienda para matemáticas, código complejo o tareas de conocimiento abierto sin validación.
- **Sesgos:** no se han publicado análisis de sesgos en la información disponible; al derivar de Qwen2.5-3B-Instruct hereda los sesgos del base.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluación SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Planificador BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Modelo flagship de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Versión previa (v6 adaptador): https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Versión previa (v3 adaptador): https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Versión 1.5B equilibrada: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Versión 0.5B edge: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
