# Nanthasit/sakthai-context-1.5b-tools

## Resumen

SakThai Context 1.5B Tools es un adaptador LoRA de PEFT entrenado sobre `Qwen/Qwen2.5-1.5B-Instruct` (1,54 mil millones de parametros) para especializarlo en seleccion de herramientas y generacion de llamadas a funciones en formato JSON. Lo desarrolla el autor Nanthasit dentro de la familia SakThai, orientada a modelos pequenos con capacidad de tool calling para despliegue en entornos con recursos limitados.

El adaptador ensena al modelo base a interpretar bloques `<tools>` en el prompt y a responder con objetos de llamada estructurados, ademas de gestionar casos en los que no corresponde invocar ninguna herramienta. Es relevante porque demuestra que un ajuste de apenas 8,6 millones de parametros entrenables (0,56 % del modelo base) puede modificar de forma sustancial el comportamiento de un modelo de 1,5B en una tarea agente concreta, con un coste de adaptador de solo 8,75 MB.

El modelo se encuentra marcado como depreciado (v1) en su propia model card, que recomienda usar el adaptador `Nanthasit/sakthai-context-1.5b-tools-sft-v7` para nuevos desarrollos. La ficha se redacta a partir de la informacion publicada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1,54B en el modelo base; ~8,6M entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredaria la del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se publican variantes GGUF para este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA, `adapter_model.safetensors`, 8,75 MB) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA con rango 16, alpha 32 y dropout 0,1, aplicado a las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj` de `Qwen/Qwen2.5-1.5B-Instruct`. El repositorio contiene unicamente el adaptador y requiere cargar el modelo base por separado (`requires_base: true`, `adapter_only: true`); el autor indica que el artefacto recomendado para inferencia es el checkpoint fusionado `Nanthasit/sakthai-context-1.5b-merged`.

El entrenamiento es un SFT con enmascarado de prompt (prompt-masked SFT) sobre tres conjuntos de datos: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement` (orientado a casos sin herramienta relevante). La model card no especifica el numero de tokens de entrenamiento, la composicion detallada de los conjuntos ni si se utilizaron fases posteriores de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Seleccion estructurada de herramientas a partir de bloques `<tools>` presentes en el prompt.
- Generacion de argumentos en formato JSON para las funciones seleccionadas.
- Gestion de preguntas en las que no aplica ninguna herramienta (entrenamiento con suplemento de irrelevancia).
- Tool calling y function calling orientados a flujos agente.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte multilingue limitado al ingles segun la metadata del repositorio.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional con acceso a herramientas: el adaptador permite que un bot reciba un catalogo de funciones en el prompt y emita llamadas JSON validas cuando el usuario pide acciones como consultar el tiempo, con parametros extraidos del texto.
- Orquestacion de agentes en produccion ligera: puede actuar como planificador de primer nivel que decide que herramienta invocar y con que argumentos antes de delegar en servicios externos.
- Pipeline de atencion al cliente con function calling: integrable en un backend que expone funciones de consulta de pedidos o estado de cuenta y necesita un modelo pequeno ejecutable en CPU o GPU de consumo.
- Evaluacion de adaptadores LoRA en investigacion: el repositorio sirve como referencia para reproducir el flujo PEFT sobre Qwen2.5-1.5B con datasets publicos del mismo autor.
- Prototipado rapido de agentes en entornos con poca VRAM: al poder fusionarse en un modelo de 1,5B, es viable ejecutarlo en portatiles y maquinas sin GPU dedicada.
- Filtrado de intenciones enrutables: el suplemento de irrelevancia permite usarlo para distinguir solicitudes que requieren herramienta de las que deben responderse directamente.

## Benchmarks y rendimiento

Los datos siguientes provienen del `model-index` de la model card, declarados por el autor sobre el conjunto `Nanthasit/sakthai-bench-v2` (500 filas, scorer `multiset-selection-v2`). Todos los valores figuran como no verificados.

| Metrica | Valor |
|---|---|
| Selection Accuracy | 55,8 |
| Arguments Accuracy | 11,0 |
| Strict Accuracy | 11,0 |
| Held-Out Tool Accuracy | 31,7 |
| Degenerate Outputs | 0 |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K, BFCL) para esta version concreta. La model card si incluye cifras comparativas de otros modelos de la familia SakThai (no de este adaptador): `sakthai-context-3b-merged-v8.1` con 86,5 % en BFCL v3 AST y 86,0 % en bench-v2 selection; `sakthai-context-1.5b-tools-sft-v7` con 65,6 % en BFCL v3 AST y 90,6 % en bench-v2 selection; y `sakthai-context-0.5b-merged-v8` con 47,6 % en BFCL v3 AST y 84,4 % en bench-v2 selection.

## Requisitos de hardware

- El adaptador pesa 8,75 MB y se carga junto al modelo base Qwen2.5-1.5B-Instruct; la VRAM necesaria es la del modelo base.
- En bfloat16, el modelo base de 1,54B ocupa aproximadamente 3-3,5 GB de memoria, lo que cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 o equivalentes.
- Con cuantizacion de 8 bits o 4 bits puede ejecutarse en GPUs con 4-6 GB de VRAM o en CPU, aunque el autor no publica variantes GGUF de este repositorio.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card); tambien es posible fusionar el adaptador con `merge_and_unload` y exportar a formatos compatibles con llama.cpp u Ollama, aunque esta ruta no esta documentada para este modelo concreto.
- Latencia y throughput estimados: no disponibles.
- Parametros de inferencia recomendados por el autor: temperature 0,3, max_new_tokens 128 y top_p 0,9.

## Comparativa con modelos similares

| Modelo | Tipo y tamano | Bench-v2 selection | BFCL v3 AST | Licencia | Estado |
|---|---|---|---|---|---|
| `Nanthasit/sakthai-context-1.5b-tools` (este) | LoRA sobre Qwen2.5-1.5B | 55,8 | No disponible | Apache-2.0 | Depreciado (v1) |
| `Nanthasit/sakthai-context-1.5b-tools-sft-v7` | LoRA sobre Qwen2.5-1.5B | 90,6 | 65,6 | Apache-2.0 | Activo, recomendado |
| `Nanthasit/sakthai-context-3b-merged-v8.1` | Pesos completos 3B | 86,0 | 86,5 | Apache-2.0 | Activo, buque insignia |
| `Nanthasit/sakthai-context-0.5b-merged-v8` | Pesos completos 0,5B | 84,4 | 47,6 | Apache-2.0 | Activo, gama edge |

La comparativa se limita a la propia familia SakThai, ya que la informacion proporcionada no incluye modelos externos comparables en la misma categoria de adaptadores de tool calling para modelos de 1,5B.

## Limitaciones y advertencias

- Estado depreciado: la model card marca explicitamente esta version como v1 y recomienda `sakthai-context-1.5b-tools-sft-v7` para nuevos desarrollos.
- Es un adaptador LoRA, no un modelo autonomo: no puede cargarse sin `Qwen/Qwen2.5-1.5B-Instruct`.
- El rendimiento en seleccion de argumentos es muy bajo (11 %), por lo que la generacion de argumentos correctos en llamadas a herramientas es poco fiable en esta version.
- El rendimiento en herramientas fuera de distribucion (held-out) es de 31,7 %, lo que indica escasa generalizacion a funciones no vistas durante el entrenamiento.
- Toda la evaluacion es sobre un benchmark propio del autor (bench-v2) y los valores figuran como no verificados; no hay evaluaciones independientes.
- El modelo solo declara ingles como idioma soportado.
- Los sesgos conocidos no estan documentados en la model card.
- Riesgo de alucinacion elevado en la generacion de argumentos JSON, dado el bajo valor de Arguments Accuracy.
- La licencia Apache-2.0 permite uso comercial y modificaciones con atribucion y avisos de cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools
- Model card completa: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools/blob/main/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Adaptador sucesor recomendado: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Checkpoint fusionado: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- Buque insignia de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo edge: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Coleccion de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard en vivo: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Datasets de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6, https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7, https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Perfil del autor: https://huggingface.co/Nanthasit
