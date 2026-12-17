# akhilaaa3/inkling-2-mini-self-acting-context

## Resumen

Inkling-2-Mini Self-Acting Context es un adaptador LoRA (PEFT) publicado por el usuario akhilaaa3 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE con atencion de ventana deslizante 5:1 de 1024 tokens y 24 capas en bucle. El adaptador se ha entrenado en el marco de la competicion White Circle Halo 1.3.0 (track `ft-inkling`) con un pipeline de SFT calibrado seguido de GRPO offline con DAPO, con el objetivo de que el modelo gestione de forma proactiva su propia cache KV mediante cuatro herramientas que preservan el prefijo: `collapse_tail`, `fork_subtask`, `pin_ledger` y `reopen_or_grep`.

El problema que aborda es la gestion reactiva del contexto: en lugar de esperar a que se dispare una auto-compactacion de emergencia al llenarse la ventana, el modelo decide por si mismo cuando colapsar la cola, bifurcar subtareas o reabrir informacion. Segun la model card, esto reduce el pico de contexto en un 39 % y el tiempo por episodio entre un 34,5 % y un 53,5 % en tareas de codigo, con una mejora de +8,0 puntos en el benchmark Disjoint Dev Code.

El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador (no el modelo base). El adaptador raiz (`r=32, lora_alpha=64`) es la composicion exacta por suma de rangos de dos etapas secuenciales sobre las proyecciones de atencion del text tower (`q_proj`, `k_proj`, `v_proj`, `relative_position_bias`, `o_proj`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (24 capas) y atencion de ventana deslizante 5:1 de 1024 tokens (modelo base) |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 32; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K en evaluacion de codigo; 8K en evaluacion de matematicas; servido con `--max-model-len 36864` |
| Tipos de cuantizacion | NVFP4, MXFP8 (checkpoint nativo del modelo base); el adaptador se fusiona en CPU sobre esos formatos |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT LoRA); el modelo base se sirve en NVFP4/MXFP8 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un MoE con 24 capas en bucle y atencion de ventana deslizante con proporcion 5:1 de 1024 tokens. El adaptador raiz es una LoRA de rango 32 y alpha 64 que fusiona matematicamente (`max_abs_diff = 5.82e-11`) dos etapas de entrenamiento secuenciales sobre las mismas proyecciones de atencion: `stages/sft_v3_lora` (r=16, alpha=32, 78 pasos, `train_on_last_assistant_only: true`, loss de evaluacion 0,5037, 89,2 % de precision de tokens) y `stages/grpo_v1_lora` (r=16, alpha=32, 178 pasos, DAPO Offline GRPO con `kl_beta=0.015` y KL final de 0,0009).

El entrenamiento se realizo con White Circle Halo 1.3.0, un pipeline de SFT calibrado seguido de GRPO offline con DAPO. La innovacion tecnica destacable es el uso de cuatro herramientas que preservan el prefijo de la cache KV para que el modelo gestione su contexto de forma proactiva. El merge del adaptador sobre el checkpoint nativo NVFP4/MXFP8 se realiza en CPU en aproximadamente 35 segundos mediante `scripts/after_training/merge_peft_adapters.py`.

## Capacidades

- Generacion de texto y razonamiento matematico (evaluado en AIME 2018-2023, AIME 2025 y AIME 2026).
- Generacion de codigo y resolucion de tareas de ingenieria de software (SWE-smith, BigCodeBench-Hard, SWE-bench_Verified).
- Gestion proactiva del contexto mediante herramientas que preservan el prefijo: `collapse_tail`, `fork_subtask`, `pin_ledger`, `reopen_or_grep`.
- Soporte de tool calling y function calling en el servidor vLLM (`--enable-auto-tool-choice --tool-call-parser inkling --reasoning-parser inkling`).
- Capacidades de agente de codigo y razonamiento multi-paso (etiquetas think gestionadas por `--reasoning-parser inkling`).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agente de codigo en produccion: el modelo puede resolver tareas de edicion de repositorios con un pico de contexto de 12,5k tokens frente a 20,6k del modelo base con auto-compactacion, lo que reduce el coste de atencion y el tiempo por episodio (45,8 s frente a 98,6 s).
- Atencion al cliente automatizada multi-turno: la gestion proactiva de la cache KV permite mantener conversaciones largas sin disparar compactaciones de emergencia, reduciendo el contexto no cacheado en un 41 %.
- Razonamiento matematico en entornos de evaluacion: con 8K de contexto alcanza 78,7 % en AIME 2018-2023 y 88,0 % combinado en AIME 2025/2026, adecuado para tutoria o resolucion automatica de problemas.
- Pipelines de CI/CD con tool calling: el soporte de `--enable-auto-tool-choice` y el parser de tool calls de Inkling permiten integrar el modelo en flujos que invocan herramientas externas para pruebas y despliegue.
- Analisis de documentos cientificos (OOD): con 50,0 % y F1 de 0,495 en QASPER Papers sin entrenamiento previo en documentos, sirve para extraccion de informacion en articulos.
- Subtareas bifurcadas en agentes largos: la herramienta `fork_subtask` permite dividir el trabajo en ramas de contexto independientes, util en tareas de exploracion de repositorios o investigacion multi-fuente.
- Servido con prefix caching en vLLM: con `--enable-prefix-caching` y 36.864 tokens maximos, adecuado para cargas con prefijos compartidos (system prompts largos, documentacion fija).

## Benchmarks y rendimiento

Resultados verificados en hardware coincidente (NVIDIA B200) segun la model card:

| Benchmark | Base + Auto-Compact | GRPO v1 + Auto (control) | GRPO v1 + Self-Acting | Delta |
|---|---:|---:|---:|---:|
| Disjoint Dev Code (25 repos SWE-smith @ 32K) | 48,0 % (98,6 s/ep, 20,6k pico) | 48,0 % (70,0 s/ep, 17,9k pico) | 56,0 % (45,8 s/ep, 12,5k pico) | +8,0 pts, -39 % pico, -41 % no cacheado |
| Disjoint Dev Math (15 AIME 2018-2023 x 5 @ 8K) | 69,3 ± 6,0 % (62,3 s/ep) | 70,7 ± 3,7 % (61,6 s/ep) | 78,7 ± 5,6 % (51,9 s/ep) | +9,4 pts vs base, +8,0 vs control |
| Pooled Disjoint Dev (n=100, bootstrap emparejado 10k) | 64,0 % | 65,0 % (701,8 s wall) | 73,0 % (549,5 s wall) | +9,0 pts (p=0,0038), -21,7 % wall |
| Locked Test AIME 2025 (30 x 5 = 150 @ 8K) | — | — | 86,7 ± 3,3 % (2.548 pico mediano) | Test sin contaminacion |
| Locked Test AIME 2026 (30 x 5 = 150 @ 8K) | — | — | 89,3 ± 3,7 % (2.627 pico mediano) | Combinado AIME 25/26: 88,0 ± 1,4 % |
| Locked Test BigCodeBench-Hard (30 @ 16K) | — | — | 100,0 % (30/30, 5,9 turnos) | Test sin contaminacion |
| Locked Test OOD QASPER Papers (24 @ 8K) | — | — | 50,0 % (F1 0,495, 6,8 s/ep) | Transferencia OOD |
| Locked Test SWE-bench_Verified (4 Py3.14 @ 32K) | — | — | 25,0 % (1/4), 93,2 % KV hit | Test sin contaminacion |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint nativo del modelo base ocupa aproximadamente 20 GB en NVFP4/MXFP8 segun la model card.
- GPU recomendadas: NVIDIA B200 para los resultados reportados; el servidor vLLM usa `--quantization inkling2 --moe-backend triton`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con la imagen de White Circle Halo (`--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser inkling`, `--reasoning-parser inkling`); merge del adaptador en CPU con `merge_peft_adapters.py`.
- Latencia y throughput: 45,8 s por episodio en Disjoint Dev Code y 51,9 s por episodio en Disjoint Dev Math (B200); 549,5 s de wall time en el conjunto pooled de 100 tareas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card solo compara el adaptador con su propio modelo base (`thinkingmachines/Inkling-2-Mini`) y con un control intermedio (GRPO v1 + Auto-Compact).

## Limitaciones y advertencias

- El adaptador se ha entrenado especificamente para el track `ft-inkling` de la competicion White Circle Halo; su comportamiento fuera de ese marco no esta documentado.
- La licencia es `other`: no se especifican los terminos exactos de uso comercial en la informacion disponible, por lo que debe revisarse la licencia del modelo base y del adaptador antes de usarlo en produccion.
- Los resultados de SWE-bench_Verified son muy limitados (4 tareas, 25,0 %), por lo que no son representativos del rendimiento general en ingenieria de software.
- El rendimiento en QASPER Papers (50,0 %) indica transferencia OOD moderada en documentos cientificos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- El adaptador depende del modelo base `thinkingmachines/Inkling-2-Mini` y de la imagen vLLM de White Circle Halo con `--quantization inkling2`; no es un modelo autonomo.
- El repositorio solo contiene el adaptador (0,1 GB); es necesario descargar el modelo base completo para la inferencia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/akhilaaa3/inkling-2-mini-self-acting-context
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Space interactivo: https://huggingface.co/spaces/akhilaaa3/self-acting-context-inkling
- Datasets de entrenamiento y evaluacion: https://huggingface.co/datasets/akhilaaa3/self-acting-context-inkling-data
- Codigo (rama `ft-inkling-self-acting`): https://github.com/adola700/halo/tree/ft-inkling-self-acting
