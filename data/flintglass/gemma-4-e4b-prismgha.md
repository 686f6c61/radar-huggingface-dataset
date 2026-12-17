# flintglass/Gemma-4-E4B-PrismGHA

## Resumen

`flintglass/Gemma-4-E4B-PrismGHA` es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass. Su especialidad es la generacion de flujos de trabajo YAML para GitHub Actions (CI/CD) con verificacion determinista de estructura, DAG de dependencias, resolucion de referencias y buenas practicas de seguridad.

El adaptador se ha entrenado exclusivamente sobre `flintglass/PrismGHA-Hard-Corpus`, un corpus 100 % sintetico que cubre 14 stacks de ingenieria. Segun la model card, mejora al modelo base sin ajustar en el benchmark propio `PrismGHA-Hard` de un 51,20 % a un 87,60 % de All-Pass@1, con un 98,20 % en higiene de seguridad y una reduccion del 24 % en tokens generados.

Es relevante porque demuestra que un adaptador compacto (0,6 GB de repo) sobre un modelo de 4B puede superar en una tarea vertical muy especifica a modelos frontera de decenas de miles de millones de parametros evaluados zero-shot, a un coste de inferencia mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA PEFT sobre transformer `google/gemma-4-e4b-it` (arquitectura interna del base no disponible) |
| Parametros totales | No disponible (adaptador LoRA; repo de 0,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en `flintglass/Gemma-4-E4B-PrismGHA-GGUF` (niveles no especificados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, PEFT LoRA); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango cargado sobre `google/gemma-4-e4b-it` mediante PEFT. No se especifica en la informacion disponible el rango, los modulos objetivo ni la configuracion exacta del LoRA. Tampoco se detallan hiperparametros de entrenamiento como learning rate, batch size o numero de pasos.

El entrenamiento es SFT sobre `flintglass/PrismGHA-Hard-Corpus`, un dataset 100 % sintetico generado con un pipeline oraculo dual (`google/gemma-4-26b-a4b-it` + `openai/gpt-oss-120b`) que verifica deterministamente los workflows YAML de GitHub Actions en 14 stacks de ingenieria. Los splits de entrenamiento, validacion (300 tareas) y test (500 workflows, 4 stacks no vistos) son estrictamente disjuntos por stack. El checkpoint seleccionado es el de la epoca 2, elegido por mejor All-Pass@1 en validacion (90,33 %). No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto especializada en YAML de GitHub Actions: workflows completos con triggers, inputs, concurrencia, jobs y matrices.
- Razonamiento estructurado sobre grafos de dependencias: construccion de DAG `needs` aciclicos y resolucion de referencias cruzadas `needs.<job>.outputs.<key>`, `matrix.<k>` e `inputs.<k>`.
- Aplicacion de higiene de seguridad: permisos de minimo privilegio, acciones fijadas por version y ausencia de inyeccion de shell.
- Generacion de codigo YAML con validacion estructural determinista (5 comprobaciones estrictas en la evaluacion).
- Capacidad multilingue: limitada al ingles segun los metadatos.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito (etiquetas think), vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de workflows de CI/CD desde cero: dado un stack (por ejemplo, Node, Python, Rust o Go) y requisitos de build/test/deploy, el modelo produce un YAML valido con jobs, matrices y dependencias correctas, evitando errores tipicos de DAG.
- Revision automatizada de pull requests con workflows: integrado en un bot de revision, comprueba que los cambios en `.github/workflows/*.yml` mantienen permisos minimos, acciones fijadas y referencias validas antes del merge.
- Migracion de pipelines entre stacks: al haber sido entrenado sobre 14 stacks, puede reescribir un workflow de un ecosistema a otro conservando la logica de jobs y matrices.
- Plantillas de seguridad para repositorios open source: genera workflows con `permissions` restringidos y acciones pineadas, reduciendo la superficie de ataque de supply chain.
- Asistente en IDE o CLI para desarrolladores: sugiere fragmentos de workflow (jobs, matrices, condiciones `if`) con contexto del repositorio, con un coste de inferencia bajo al estar sobre un modelo de 4B.
- Generacion de matrices de pruebas multi-version y multi-SO: produce combinaciones de `matrix` con `include`/`exclude` y referencias correctas en los pasos, tarea donde los modelos generalistas fallan con frecuencia.
- Validacion previa en pipelines de integracion: como paso de linting semantico que comprueba aciclicidad de `needs` y resolucion de expresiones antes de ejecutar el workflow real.

## Benchmarks y rendimiento

Evaluacion sobre `PrismGHA-Hard` (`hard_test`, n = 500 workflows, 4 stacks no vistos), con `temperature=0.0` y `max_tokens=1536`:

| Modelo | All-Pass@1 | DAG & Jobs | Refs & Expr | Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismGHA` (Ep 2) | 87,60 % | 96,60 % | 88,00 % | 98,20 % | 696,6 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 51,20 % | 64,20 % | 77,00 % | 97,00 % | 916,8 |
| `google/gemma-4-31b-it` | 89,40 % | 96,60 % | 90,20 % | 97,40 % | 779,6 |
| `qwen/qwen3.6-35b-a3b` | 81,20 % | 95,40 % | 83,20 % | 97,20 % | 956,6 |
| `openai/gpt-oss-120b` | 80,00 % | 95,00 % | 80,40 % | 95,80 % | 987,6 |
| `qwen/qwen3.8-27b` | 76,80 % | 87,00 % | 85,60 % | 96,60 % | 846,7 |
| `deepseek/deepseek-v3.2` | 76,20 % | 89,00 % | 78,00 % | 92,40 % | 936,6 |

Nota de la model card: los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus, y todos los splits son sinteticos y generados por el mismo oraculo dual.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un adaptador sobre un modelo de 4B, la inferencia en precision completa (bf16/fp16) requiere del orden de 8-10 GB de VRAM; en cuantizacion GGUF de 4 bits, aproximadamente 2,5-3,5 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas. Por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; para despliegue en servidor, A10G, L4, A100 o H100 son sobradas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas usando GGUF cuantizado.
- Opciones de despliegue: PEFT + Transformers (cargando el adaptador sobre el base), llama.cpp u Ollama mediante el repo GGUF `flintglass/Gemma-4-E4B-PrismGHA-GGUF`. vLLM y TGI no se mencionan, aunque podrian soportar el modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | All-Pass@1 (PrismGHA-Hard) | Avg Tokens | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `flintglass/Gemma-4-E4B-PrismGHA` | 4B (base) + LoRA | 87,60 % | 696,6 | Apache-2.0 | HF (adaptador + GGUF) |
| `google/gemma-4-e4b-it` | 4B | 51,20 % | 916,8 | No disponible en la info | HF |
| `google/gemma-4-31b-it` | 31B | 89,40 % | 779,6 | No disponible en la info | HF |
| `qwen/qwen3.6-35b-a3b` | 35B (MoE) | 81,20 % | 956,6 | No disponible en la info | HF |
| `openai/gpt-oss-120b` | 120B | 80,00 % | 987,6 | No disponible en la info | HF |

El adaptador iguala o supera a modelos 8-30 veces mayores en esta tarea vertical concreta, a costa de estar especializado unicamente en YAML de GitHub Actions.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado solo a workflows de GitHub Actions; su rendimiento fuera de esa tarea no esta evaluado y podria degradarse respecto al modelo base.
- Solo ingles: los metadatos declaran unicamente `en`; el soporte de otros idiomas no esta verificado.
- Dataset 100 % sintetico: los resultados provienen de un corpus generado por un oraculo dual; el rendimiento en workflows reales de produccion puede diferir.
- Riesgo de alucinacion: como todo modelo generativo, puede producir acciones, versiones o claves inexistentes; se recomienda validacion con un linter de GitHub Actions antes de aplicar los YAML.
- Evaluacion limitada: solo se reporta el benchmark propio `PrismGHA-Hard`; no hay resultados en benchmarks estandar (MMLU, HumanEval, etc.).
- Licencia Apache-2.0 en el adaptador; la licencia del modelo base `google/gemma-4-e4b-it` no se detalla en la informacion disponible y debe verificarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni validacion independiente.
- Al ser un adaptador LoRA, requiere cargar el modelo base; para inferencia autonoma hay que usar el repo GGUF o fusionar los pesos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGHA
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGHA-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
