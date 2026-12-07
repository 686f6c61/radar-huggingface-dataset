# keio-csg/tsumiki-27b-lora

## Resumen

TSUMIKI-27B (v2) es un adaptador LoRA de rango 32 (`alpha=64`, `dropout=0.05`) sobre el modelo base denso Qwen/Qwen3.8-27B, desarrollado por el grupo Keio-CSG (Kentaro Yoshioka, Universidad de Keio). No es un modelo de proposito general: esta especializado en generacion de layout de circuitos integrados analogicos sobre el PDK abierto SkyWater SKY130 (1.8 V), una tarea de EDA (Electronic Design Automation) tradicionalmente reservada a herramientas propietarias y a ingenieros humanos.

El adaptador se entrena con SFT de 12k ejemplos sin truncamiento, una fase de SFT de "thinking" restringida a reparacion, y RL multi-iteracion con Dr.GRPO usando recompensas de verificadores reales (Magic DRC, Netgen LVS y ngspice con RC-PEX post-layout). Se publica junto a un paper (arXiv:2612.03056), un benchmark abierto de 195 tareas SKY130 y un API v1.0 para evaluacion reproducible.

Su relevancia es doble: por un lado demuestra que un modelo abierto de 27B con un adaptador compacto (1.3 GB) puede acercarse a modelos frontera en una tarea de ingenieria altamente especializada; por otro, ofrece una alternativa que corre en 1-2 GPUs locales, lo que permite desplegarlo "detras del cortafuegos de la fundicion" sin enviar propiedad intelectual a APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (modelo base Qwen/Qwen3.8-27B) |
| Parametros totales | 27B en el modelo base; el adaptador LoRA ocupa 1.3 GB en disco |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en el quickstart de vLLM con `--max-model-len 16384`) |
| Tipos de cuantizacion | No disponible en la model card; existe una variante FP8 pre-fusionada (`keio-csg/tsumiki-27b-fp8`, 27,6 GiB) |
| Idiomas soportados | No disponible de forma explicita; la model card menciona edicion de layout en lenguaje natural bilingue (NL_EDIT_16) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); variante FP8 fusionada en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer denso de 27B parametros. El LoRA usa rango 32, alpha 64 y dropout 0.05, y se entrena en tres fases: (1) SFT de 12k ejemplos con truncamiento cero sobre circuitos SKY130 1.8 V abiertos; (2) SFT de modo "thinking" restringido exclusivamente a reparacion (el modelo solo razona cuando corrige un layout fallido, no en la generacion inicial); (3) RL multi-iteracion con Dr.GRPO, donde la recompensa proviene de verificadores reales: Magic DRC, Netgen LVS, ngspice con RC-PEX post-layout, sintesis multi-bloque dura y edicion de layout en lenguaje natural bilingue.

La innovacion tecnica destacable es el "souping" de checkpoints mediante ΔW-SVD de rango 32 exacto, que combina varios checkpoints de RL en el espacio de la actualizacion de pesos (ΔW) preservando el rango del adaptador. El resultado es un adaptador de 1.3 GB que se sirve con `--enable-lora --max-lora-rank 32` en vLLM sobre el modelo base, sin necesidad de fusionar pesos, y que puede convivir con otros adaptadores sobre la misma instancia base.

## Capacidades

- Generacion de layout de circuitos analogicos SKY130: produce geometria GDS a partir de una especificacion de tarea (JSON) y documentacion del API v1.0.
- Razonamiento de reparacion: modo "thinking" activado solo en rondas de reparacion (`--thinking-mode repair_only`), guiado por errores de DRC/LVS/simulacion.
- Verificacion iterativa: el modelo opera en bucles de hasta 5 rondas con recompensa de verificadores (Magic, Netgen, ngspice), no en generacion de un solo tiro.
- Sintesis jerarquica multi-bloque: capaz de descomponer subsistemas de 58-110 dispositivos en hojas y coordinar su generacion.
- Edicion de layout en lenguaje natural bilingue: modificaciones sobre un layout existente descritas en NL (tarea NL_EDIT_16).
- Post-layout RC-PEX: razona sobre parásitos extraidos y ajusta en consecuencia (track RC-PEX con ngspice).
- Tool calling / function calling: no documentado de forma explicita en la model card; el API v1.0 actua como interfaz estructurada, pero no se describe soporte generico de function calling.
- Capacidades multilingues: no disponibles de forma general; solo se documenta edicion bilingue de layout.

## Casos de uso

- Generacion de layouts analogicos en SKY130 para prototipado academico: el modelo produce GDS verificables con DRC/LVS a partir de una especificacion, lo que acelera la exploracion de disenos en cursos y proyectos de investigacion con PDK abierto.
- Reparacion automatica de layouts fallidos: integrado en un bucle con Magic/Netgen/ngspice, el modelo recibe el error de verificacion y propone correcciones en modo "thinking" restringido a reparacion, reduciendo el trabajo manual de depuracion.
- Sintesis jerarquica de subsistemas: para bloques de 58-110 dispositivos, el modelo descompone en hojas, las genera por separado y las compone, con una tasa de exito del 81,2% (13/16) en el track Hard-16.
- Edicion de layout por lenguaje natural: un ingeniero describe un cambio ("mueve el par diferencial 0,2 um a la derecha y aumenta el W del espejo") y el modelo aplica la modificacion sobre un GDS existente, util para iteraciones rapidas.
- Verificacion post-layout con RC-PEX: el modelo ajusta el layout para cumplir restricciones de parásitos extraidos y valida con ngspice, adecuado para disenos sensibles a matching y ruido.
- Despliegue on-premise en entorno confidencial: al correr en 1-2 GPUs locales con pesos abiertos (Apache-2.0), permite generar layouts de circuitos propietarios sin enviar la especificacion a APIs en la nube, cumpliendo el requisito de "detras del cortafuegos de la fundicion".
- Evaluacion reproducible de agentes EDA: el benchmark de 195 tareas y el API v1.0 permiten comparar modelos (abiertos o en la nube) bajo un protocolo identico de 4 ejecuciones x 5 rondas.

## Benchmarks y rendimiento

Resultados del benchmark abierto SKY130 (verificador independiente GDS-only: Magic DRC + Netgen LVS + signoff estructural/restricciones/densidad, con ngspice RC-PEX en el track correspondiente). Presupuesto identico para todos: 4 ejecuciones x hasta 5 rondas.

| Modelo | Despliegue | Easy (108) best-of-4 | Medium (36) best-of-4 | RC-PEX (20) best-of-4 | Pooled (164) single-run | Pooled (164) best-of-4 | Hard (16) jerarquico best-of-4 |
|---|---|---|---|---|---|---|---|
| Greedy-Row (no LLM) | Local | 38/108 (35,2%) | 10/36 (27,8%) | 6/20 (30,0%) | 216/656 (32,9%) | 54/164 (32,9%) | 0/16 (0,0%) |
| claude-haiku | API nube | 75/108 (69,4%) | 25/36 (69,4%) | 14/20 (70,0%) | 347/656 (52,9%) | 114/164 (69,5%) | 3/16 (18,8%) |
| gpt-6.1-terra (med) | API nube | 101/108 (93,5%) | 34/36 (94,4%) | 19/20 (95,0%) | 519/656 (79,1%) | 154/164 (93,9%) | 10/16 (62,5%) |
| gpt-6.1-sol (med) | API nube | 103/108 (95,4%) | 35/36 (97,2%) | 19/20 (95,0%) | 583/656 (88,9%) | 157/164 (95,7%) | 15/16 (93,8%) |
| TSUMIKI-9B (v2) | Local (1 GPU) | 75/108 (69,4%) | 28/36 (77,8%) | 15/20 (75,0%) | 341/656 (52,0%) | 118/164 (72,0%) | 11/16 (68,8%) |
| TSUMIKI-27B (v2, este modelo) | Local (1-2 GPUs) | 103/108 (95,4%) | 34/36 (94,4%) | 18/20 (90,0%) | 473/656 (72,1%) | 155/164 (94,5%) | 13/16 (81,2%) |

Desglose por track de TSUMIKI-27B (v2):

| Track SKY130 | First-shot | Single-run (5r) | Best-of-4 (5r) |
|---|---|---|---|
| Easy (108 circuitos de bloque unico, 39 familias) | 43,3% | 73,4% | 95,4% (103/108) |
| Medium (36 macros multi-bloque, 15 familias) | 41,7% | 72,9% | 94,4% (34/36); 41/45 = 91,1% full |
| RC-PEX post-layout (20 circuitos, ngspice) | 33,8% | 63,8% | 90,0% (18/20) |
| Pooled leaf blocks (164 tareas) | 41,8% | 72,1% | 94,5% (155/164); estricto 158/164 |
| Hard-16 jerarquico (16 subsistemas de 58-110 dispositivos) | no disponible | no disponible | 81,2% (13/16 full; 76/80 hojas) |

Mejoras respecto a v1.0 (`-RL10`): Hard-16 pasa de 12/16 (75,0%) a 13/16 (81,2%); Easy-108 de 101/108 (93,5%) a 103/108 (95,4%), igualando a gpt-6.1-sol; Pooled-164 single-run sube a 473/656 (72,1%), con 155/155 best-of-4 pasando KLayout DRC=0; NL_EDIT_16 mejora a 10/16 (62,5%) frente a ~50% en v1.0.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3.8-27B en BF16 requiere aproximadamente 54 GB de pesos; con el adaptador LoRA (1,3 GB) y overhead de KV cache para 16.384 tokens, se recomienda 2 GPUs de 40-48 GB en tensor-parallel. La variante FP8 pre-fusionada (`keio-csg/tsumiki-27b-fp8`) ocupa 27,6 GiB y cabe en 1 GPU de 40 GB o en 2 de 24 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB, RTX 6000 Ada 48 GB. Para la variante FP8, A100 40 GB o L40S 48 GB en una sola GPU.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en BF16 ni en la variante FP8 completa; requeriria cuantizacion adicional a 4-8 bits (no publicada en la model card) o tensor-parallel en 2x RTX 4090 (24 GB cada una) para FP8.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules tsumiki-27b=keio-csg/tsumiki-27b-lora --max-model-len 16384 --tensor-parallel-size 2`; la variante FP8 se sirve con `vllm serve` en un solo comando. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la model card. El benchmark reporta rondas de hasta 5 pasos y 4 ejecuciones por tarea, pero no tiempos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SKY130 (Pooled best-of-4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSUMIKI-27B (v2) | 27B + LoRA r=32 | 16.384 | 155/164 (94,5%) | Apache-2.0 | Pesos abiertos en HF |
| TSUMIKI-9B (v2) | 9B + LoRA | no disponible | 118/164 (72,0%) | Apache-2.0 | Pesos abiertos en HF |
| gpt-6.1-sol (med) | no disponible | no disponible | 157/164 (95,7%) | Propietaria | Solo API en la nube |
| gpt-6.1-terra (med) | no disponible | no disponible | 154/164 (93,9%) | Propietaria | Solo API en la nube |
| claude-haiku | no disponible | no disponible | 114/164 (69,5%) | Propietaria | Solo API en la nube |

En la misma categoria (generacion de layout analogico SKY130) no hay otros modelos abiertos publicos ademas de la familia TSUMIKI. Frente a modelos de codigo generalistas, la diferencia clave es la verificacion con DRC/LVS/ngspice real, no solo similitud de texto.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre SkyWater SKY130 1.8 V; no se garantiza transferencia a otros PDK (TSMC, GF, IHP) ni a nodos avanzados.
- Dependencia del bucle de verificacion: el rendimiento reportado es best-of-4 con hasta 5 rondas y verificadores externos (Magic, Netgen, ngspice). En single-run baja al 72,1% (Pooled) y al 63,8% en RC-PEX, lo que refleja alta varianza entre ejecuciones.
- Modo "thinking" restringido: el razonamiento extendido solo esta entrenado para reparacion; usarlo en generacion inicial puede degradar resultados.
- Riesgo de alucinacion geometrica: como todo LLM, puede producir geometria sintacticamente valida pero electricamente incorrecta; el DRC/LVS es imprescindible antes de cualquier tape-out.
- Idiomas: no se documenta soporte multilingue general; solo edicion bilingue de layout. El uso en castellano no esta validado.
- Licencia Apache-2.0 en el adaptador, pero el modelo base Qwen/Qwen3.8-27B tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- Requisitos de hardware no triviales: BF16 exige 2 GPUs de 40-48 GB; la variante FP8 reduce a 1 GPU pero no se publica cuantizacion de 4 bits para consumer GPU.
- Madurez: creado en diciembre de 2026, 93 descargas y 4 likes en el momento de la consulta; ecosistema de evaluacion aun pequeno fuera del harness oficial.
- Reproducibilidad: los resultados dependen del API v1.0 y del harness del repositorio; cambios en el verificador o en el prompt pueden alterar las cifras.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/keio-csg/tsumiki-27b-lora
- Variante FP8 fusionada: https://huggingface.co/keio-csg/tsumiki-27b-fp8
- Variante compacta 9B: https://huggingface.co/keio-csg/tsumiki-9b-lora
- Checkpoint anterior v1.0: https://huggingface.co/keio-csg/tsumiki-27b-lora/tree/v1.0
- Paper (arXiv): https://arxiv.org/abs/2612.03056
- Project page: https://keio-csg.github.io/tsumiki/
- Demo (Space): https://huggingface.co/spaces/keio-csg/tsumiki-demo
- Codigo, API v1.0, verificador y benchmark: https://github.com/Keio-CSG/tsumiki
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
