# keio-csg/tsumiki-9b-lora

## Resumen

TSUMIKI-9B (v2) es un adaptador LoRA de generacion de codigo especializado en el diseno automatico de layout de circuitos integrados analogicos, desarrollado por el grupo Keio-CSG (Keio University, Computer Science Group). Se construye sobre el modelo base Qwen/Qwen3.5-9B y resuelve un problema muy concreto: la sintesis de layouts analogicos verificables (DRC, LVS, RC-PEX) sobre el proceso abierto SkyWater SKY130 a 1.8 V, una tarea tradicionalmente reservada a herramientas propietarias y a ingenieros expertos.

El adaptador es ligero (repo de 0.5 GB, LoRA con r=32, alpha=64 y dropout=0.05) y esta pensado para ejecutarse en una sola GPU de consumo de 24-32 GB, lo que lo hace relevante para equipos que necesitan automatizar layout analogico detras del cortafuegos de la fundicion sin depender de APIs en la nube ni de pesos propietarios. Su interes actual radica en que combina SFT multi-ronda con GRPO de recompensa verificada (Magic/Netgen/ngspice) y un modo de razonamiento restringido a reparacion, logrando resultados competitivos con modelos frontera en tareas jerarquicas.

La version v2 anade sobre la v1.0 (solo SFT) un entrenamiento GRPO con recompensa de verificador y "souping" de pesos LoRA, mejorando la tasa de exito en una sola pasada de 39.3% a 52.0% en el benchmark SKY130 de 164 tareas. La licencia es Apache-2.0 y el modelo se distribuye como adaptador PEFT en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-9B |
| Parametros totales | 9B (modelo base); adaptador LoRA r=32, alpha=64, dropout=0.05 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 576 tokens (segun el ejemplo de despliegue con `--max-model-len 24576`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3.5-9B, un transformer decoder-only de 9B parametros. El adaptador usa rango 32, alpha 64 y dropout 0.05, y se distribuye como pesos PEFT en safetensors. El entrenamiento se realizo estrictamente sobre circuitos abiertos SkyWater SKY130 a 1.8 V, con una combinacion de SFT multi-ronda equilibrado y edicion en lenguaje natural, seguido de GRPO con recompensa de verificador (Magic para DRC, Netgen para LVS y ngspice para simulacion post-layout con RC-PEX). El modo de razonamiento se restringe a reparacion ("repair-only thinking"), es decir, el modelo solo emite etiquetas think durante las rondas de correccion, no en la generacion inicial.

La innovacion tecnica principal es el bucle de verificacion real: el modelo recibe un JSON de tarea y la documentacion de la API TSUMIKI v1.0, genera un layout, y las rondas de reparacion se guian por la salida de los verificadores fisicos. Ademas, se aplico "souping" de pesos LoRA para combinar checkpoints y estabilizar el rendimiento. El presupuesto de evaluacion es de 4 ejecuciones por tarea con hasta 5 rondas cada una. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset mas alla de la restriccion a SKY130.

## Capacidades

- Generacion de codigo de layout analogico en el flujo TSUMIKI API v1.0 sobre SKY130 1.8 V (single-block, macros multi-bloque y subsistemas jerarquicos de 58-110 dispositivos).
- Razonamiento de reparacion guiado por verificadores: interpreta errores de DRC (Magic y KLayout), LVS (Netgen) y simulacion post-layout (ngspice RC-PEX) para corregir el layout en rondas sucesivas.
- Modo de razonamiento "repair-only" mediante etiquetas think, activable con `--thinking-mode repair_only`.
- Generacion de texto y codigo general heredada del modelo base Qwen3.5-9B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (no se documenta explicitamente para el adaptador).
- Capacidades de agente multi-paso: el bucle de reparacion multi-ronda actua como razonamiento multi-paso acotado al dominio EDA.
- Capacidades multilingues: no disponible.
- Capacidades especiales: verificacion fisica integrada (DRC/LVS/RC-PEX) y evaluacion sobre benchmark abierto de 195 tareas SKY130.

## Casos de uso

- Sintesis de layouts analogicos en una sola GPU: un equipo de diseno puede desplegar el adaptador con vLLM en una GPU de 24-32 GB y generar layouts SKY130 verificables sin salir de su infraestructura, evitando enviar propiedad intelectual a APIs en la nube.
- Reparacion automatica de DRC/LVS: dado un layout que falla las comprobaciones de Magic o Netgen, el modelo en modo `repair_only` recibe el informe del verificador y propone correcciones iterativas, reduciendo el tiempo de depuracion manual.
- Prototipado rapido de bloques analogicos: para circuitos de un solo bloque (track Easy), el modelo alcanza 69.4% best-of-4, lo que permite generar candidatos iniciales que el ingeniero revisa y refina.
- Macros multi-bloque: en el track Medium (36 macros primarios de 15 familias) logra 77.8% best-of-4, util para componer macros como amplificadores o referencias a partir de bloques ya validados.
- Verificacion post-layout con RC-PEX: el modelo obtiene 75.0% best-of-4 en el track RC-PEX con ngspice, adecuado para iterar sobre parásitos y constraints de densidad antes del signoff.
- Subsistemas jerarquicos: en Hard-16 (subsistemas de 58-110 dispositivos) alcanza 68.8% full, superando a claude-haiku (18.8%) y gpt-6.1-terra (62.5%), lo que lo hace viable para descomponer y resolver subsistemas completos de forma local.
- Integracion en pipelines CI/CD de EDA: el arnes de evaluacion (`eval/eval_vllm.py`) y la API v1.0 permiten automatizar la generacion y verificacion de layouts como paso de un flujo de integracion continua.

## Benchmarks y rendimiento

Resultados del benchmark abierto SKY130 (verificador GDS-only: Magic DRC + Netgen LVS + signoff estructural/constraint/densidad, mas ngspice RC-PEX en su track), con presupuesto 4 ejecuciones x hasta 5 rondas y cero solapamiento de familias:

| Modelo | Despliegue | Easy (108) best-of-4 | Medium (36) best-of-4 | RC-PEX (20) best-of-4 | Pooled (164) single-run | Pooled (164) best-of-4 | Hard (16) best-of-4 |
|---|---|---|---|---|---|---|---|
| Greedy-Row (no LLM) | Local | 38/108 (35.2%) | 10/36 (27.8%) | 6/20 (30.0%) | 216/656 (32.9%) | 54/164 (32.9%) | 0/16 (0.0%) |
| claude-haiku | API nube | 75/108 (69.4%) | 25/36 (69.4%) | 14/20 (70.0%) | 347/656 (52.9%) | 114/164 (69.5%) | 3/16 (18.8%) |
| gpt-6.1-terra (med) | API nube | 101/108 (93.5%) | 34/36 (94.4%) | 19/20 (95.0%) | 519/656 (79.1%) | 154/164 (93.9%) | 10/16 (62.5%) |
| gpt-6.1-sol (med) | API nube | 103/108 (95.4%) | 35/36 (97.2%) | 19/20 (95.0%) | 583/656 (88.9%) | 157/164 (95.7%) | 15/16 (93.8%) |
| TSUMIKI-9B (v2) | Local (1 GPU) | 75/108 (69.4%) | 28/36 (77.8%) | 15/20 (75.0%) | 341/656 (52.0%) | 118/164 (72.0%) | 11/16 (68.8%) |
| TSUMIKI-27B (v2) | Local (1-2 GPU) | 103/108 (95.4%) | 34/36 (94.4%) | 18/20 (90.0%) | 473/656 (72.1%) | 155/164 (94.5%) | 13/16 (81.3%) |

Desglose por track de TSUMIKI-9B v2 (Magic DRC + KLayout DRC + Netgen LVS):

| Track | First-shot | Single-run (5r) | Best-of-4 (5r) |
|---|---|---|---|
| Easy (108 circuitos, 39 familias) | 27.1% | 47.5% | 69.4% (75/108) |
| Medium (36 macros, 15 familias) | 46.5% | 61.8% | 77.8% (28/36) |
| RC-PEX post-layout (20 circuitos, ngspice) | 42.5% | 58.8% | 75.0% (15/20) |
| Pooled leaf blocks (164 tareas) | 33.2% | 52.0% | 72.0% (118/164) |
| Hard-16 jerarquico (subsistemas 58-110 dispositivos) | — | — | 68.8% (11/16 full; 73/80 hojas) |

La v2 mejora la tasa single-run de la v1.0 en +12.7 pp (52.0% vs 39.3%) y mas que duplica el baseline no-LLM Greedy-Row (32.9%).

## Requisitos de hardware

- VRAM estimada: apto para una sola GPU de consumo de 24-32 GB segun el autor (modelo base 9B en precision de servicio; el adaptador LoRA ocupa 0.5 GB).
- GPU recomendadas: RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB); el autor indica explicitamente una GPU de 24-32 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y tarjetas de 32 GB.
- Despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 32 --lora-modules tsumiki-9b=keio-csg/tsumiki-9b-lora --max-model-len 24576`); el adaptador es PEFT y compatible con el ecosistema Hugging Face (transformers/peft). No se documenta en la informacion disponible soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El benchmark usa 4 ejecuciones x hasta 5 rondas por tarea, pero no se publican cifras de tokens/s ni latencia por layout.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Despliegue | Hard-16 best-of-4 |
|---|---|---|---|---|---|---|
| TSUMIKI-9B (v2) | 9B (LoRA) | 24 576 | Layout analogico SKY130 | Apache-2.0 | 1 GPU local | 68.8% |
| TSUMIKI-27B (v2) | 27B (LoRA) | no disponible | Layout analogico SKY130 | Apache-2.0 (segun repo hermano) | 1-2 GPU local | 81.3% |
| claude-haiku | no disponible | no disponible | LLM general via API | propietaria | API nube | 18.8% |
| gpt-6.1-terra (med) | no disponible | no disponible | LLM general via API | propietaria | API nube | 62.5% |
| gpt-6.1-sol (med) | no disponible | no disponible | LLM general via API | propietaria | API nube | 93.8% |

Frente a los LLM generales en la nube, TSUMIKI-9B v2 ofrece un rendimiento superior a claude-haiku en casi todos los tracks y competitivo con gpt-6.1-terra en Hard-16, con la ventaja de ejecutarse localmente y bajo licencia permisiva. Para precision frontera en hojas y macros, el autor remite a la variante de 27B.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado estrictamente en SkyWater SKY130 1.8 V; no se garantiza transferencia a otros nodos, tecnologias o voltajes.
- Rendimiento por debajo de modelos frontera en tracks Easy, Medium y RC-PEX (69.4%, 77.8% y 75.0% frente a 95.4%, 97.2% y 95.0% de gpt-6.1-sol).
- Tasa single-run de 52.0% en Pooled: casi la mitad de las generaciones fallan en una sola pasada, por lo que requiere el bucle de reparacion multi-ronda para ser util.
- Dependencia de verificadores externos (Magic, KLayout, Netgen, ngspice): el valor del modelo esta ligado a disponer de ese stack EDA y de su integracion en el pipeline.
- Riesgo de alucinacion en codigo de layout: puede producir geometrias o constraints que no cumplen DRC/LVS, de ahi la necesidad de verificacion fisica obligatoria antes de cualquier signoff.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un adaptador de dominio tecnico, el riesgo de sesgo social es bajo pero no se ha documentado una evaluacion al respecto.
- Idiomas soportados: no disponibles; no se documenta comportamiento multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Longitud de contexto: el ejemplo de despliegue fija 24 576 tokens; no se documenta el maximo nativo del modelo base en esta informacion.
- Resultados de benchmark autoinformados por el autor y ligados a su propio arnes de evaluacion (API v1.0 y verificador GDS-only); la reproducibilidad depende de ese stack.

## Enlaces

- Hugging Face: https://huggingface.co/keio-csg/tsumiki-9b-lora
- Paper arXiv: https://arxiv.org/abs/2612.03056
- Pagina del proyecto: https://keio-csg.github.io/tsumiki/
- Demo (showcase precompilado): https://huggingface.co/spaces/keio-csg/tsumiki-demo
- Codigo, API v1.0, verificador y benchmark SKY130 de 195 tareas: https://github.com/Keio-CSG/tsumiki
- Variante 27B: https://huggingface.co/keio-csg/tsumiki-27b-lora
- Checkpoint anterior v1.0 (SFT single-GPU): https://huggingface.co/keio-csg/tsumiki-9b-lora/tree/v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
