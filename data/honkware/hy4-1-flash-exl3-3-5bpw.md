# Honkware/Hy4.1-flash-exl3-3.5bpw

## Resumen
Hy4.1-flash-exl3-3.5bpw es una cuantizacion EXL3 de 3.5 bits por peso (3.64 bpw efectivos) del modelo tencent/Hy4.1-flash, realizada por Honkware mediante la herramienta pack-llama con asignacion de bits sensible a la sensibilidad y un pulido posterior a la cuantizacion. El modelo base es un MoE de 155B parametros con 63.5B de Engram, un codificador ViT para vision y un drafter MTP DFly2-LC, orientado a tareas image-text-to-text y conversacionales.

La ficha corresponde a un artefacto cuantizado para inferencia en ExLlamaV3, no a un modelo entrenado desde cero. Su relevancia radica en que reduce el peso en disco a 106.3 GB (65.6 GiB de VRAM) manteniendo una degradacion de perplejidad de solo +2.38% en wiki2 y +2.05% en self-gen respecto a BF16, lo que permite desplegar un MoE de 155B en hardware de gama alta con un coste de memoria sensiblemente menor que el original.

Incluye un drafter MTP embebido (mtp.safetensors, 506 MB, 4.00 bpw mixto) para decodificacion especulativa, con una tasa de aceptacion global del 98.4% en modo greedy y del 100.7% a temperatura 0.6 respecto al MTP BF16 original. Requiere exllamav3 >= 1.7.6.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (155B) + Engram (63.5B) + ViT + DFly2-LC MTP |
| Parametros totales | 155B MoE + 63.5B Engram (segun model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.5 bpw (H6, 3.64 bpw efectivos); variantes 2.0, 3.0, 4.0 bpw en la coleccion del autor |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) de 155B parametros, complementado con una tabla Engram de 63.5B (residente en CPU, K=4), un codificador ViT para entrada de imagen y un drafter MTP DFly2-LC para decodificacion especulativa. La cuantizacion EXL3 se aplica con asignacion de bits sensible a la sensibilidad y un paso de pulido posterior, con un presupuesto de 3.5 bpw y formato H6.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable del artefacto es el drafter MTP embebido, optimizado con activaciones calibradas, asignacion sensible a la sensibilidad y pulido ridge .svh, que permite decodificacion especulativa con tamanos de draft dinamicos (dds, confidence_head_with_lc).

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen junto con texto mediante el codificador ViT.
- Razonamiento y codigo, con categorias de evaluacion especifica en agentic, coding, creative y translation.
- Decodificacion especulativa mediante el drafter MTP DFly2-LC embebido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: inferido por las categorias agentic de la evaluacion del MTP, sin detalle adicional.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entradas de texto e imagen; la longitud de contexto no esta disponible, por lo que el dimensionado de la ventana debe validarse contra el modelo base.
- Generacion de codigo en produccion: las categorias coding y agentic, code de la evaluacion del MTP muestran tasas de aceptacion de 1.87 y 5.06 tokens por ronda, lo que indica buen comportamiento en tareas de codigo y agentes.
- Asistentes con vision: el codificador ViT permite tareas image-text-to-text, como descripcion de imagenes o respuesta a preguntas sobre capturas.
- Traduccion automatica: la categoria translation del MTP alcanza 1.68 acc/draft en greedy y 2.05 a t=0.6, con un 108.6% y 103.6% respecto a BF16.
- Despliegue en servidor con TabbyAPI: el formato EXL3 y la libreria exllamav3 permiten servir el modelo con el loader TabbyAPI, adecuado para entornos con GPU de 80 GB o superior.
- Evaluacion de cuantizacion y decodificacion especulativa: el artefacto incluye scripts de eval/spec_decode.py para medir aceptacion del MTP y comparar variantes de bpw.
- Generacion creativa y razonamiento: las categorias creative y creative (reasoning) muestran aceptacion de 1.27 y 1.23 en greedy, utiles para tareas de redaccion y razonamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de calidad de cuantizacion (qbench vs BF16) y de aceptacion del drafter MTP:

| Build | Huella | wiki2 KL | wiki2 PPL (Δ) | self-gen KL | self-gen PPL (Δ) |
|---|---|---|---|---|---|
| 2.0 bpw H5 | 61.4 GB / 38.5 GiB VRAM | 0.2872 | 8.99 (+14.53%) | 0.1545 | 1.99 (+15.62%) |
| 3.0 bpw H6 | 88.6 GB / 56.4 GiB VRAM | 0.1066 | 8.35 (+6.38%) | 0.0440 | 1.79 (+4.05%) |
| 3.5 bpw H6 (esta) | 106.3 GB / 65.6 GiB VRAM | 0.0587 | 8.04 (+2.38%) | 0.0231 | 1.75 (+2.05%) |
| 4.0 bpw H6 | 116.0 GB / 74.6 GiB VRAM | 0.0399 | 7.84 (-0.19%) | 0.0140 | 1.70 (-1.19%) |

Referencia BF16: wiki2 PPL 7.85 (32x2048) y self-gen PPL 1.72. El disco incluye mtp.safetensors (506 MB).

Aceptacion del MTP DFly2-LC embebido (acc/draft y % BF16):

| Categoria | Greedy acc/draft (% BF16) | t=0.6 acc/draft (% BF16) |
|---|---|---|
| Agentic, code | 5.06 (101.3%) | 4.27 (91.8%) |
| Agentic, curl | 3.52 (94.7%) | 3.40 (88.1%) |
| Coding | 1.87 (95.5%) | 1.73 (92.9%) |
| Creative | 1.27 (101.6%) | 1.22 (93.1%) |
| Creative (reasoning) | 1.23 (97.4%) | 1.32 (110.0%) |
| Translation | 1.68 (108.6%) | 2.05 (103.6%) |
| Translation (reasoning) | 1.49 (92.1%) | 2.12 (129.5%) |
| Trivial repetition | 1.88 (94.9%) | 1.59 (80.2%) |
| Overall | 1.96 (98.4%) | 2.02 (100.7%) |

## Requisitos de hardware
- VRAM estimada: 65.6 GiB para el modelo EXL3 3.5 bpw; anadir ~0.5 GiB si se activa el MTP. La tabla Engram (K=4) reside en CPU y no cuenta en la VRAM.
- GPU recomendadas: no se especifican en la informacion; por la VRAM requerida, el modelo no cabe en GPUs consumer de 24 GB ni en RTX 4090, y requiere GPU de 80 GB o superior (A100, H100) o configuraciones multi-GPU.
- Cabe en consumer GPU: no, con 65.6 GiB de VRAM no cabe en GPUs consumer actuales.
- Opciones de despliegue: exllamav3 (>= 1.7.6), TabbyAPI; llama.cpp, Ollama y TGI no son compatibles con el formato EXL3.
- Latencia y throughput: no disponible; la model card aporta metricas de aceptacion del MTP, no de latencia o tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-exl3-3.5bpw | 155B MoE + 63.5B Engram | no disponible | PPL +2.38% vs BF16 | other | Hugging Face (Honkware) |
| Hy4.1-flash-exl3-4.0bpw | 155B MoE + 63.5B Engram | no disponible | PPL -0.19% vs BF16 | other | Hugging Face (Honkware) |
| Hy4.1-flash-exl3-3.0bpw | 155B MoE + 63.5B Engram | no disponible | PPL +6.38% vs BF16 | other | Hugging Face (Honkware) |
| tencent/Hy4.1-flash (BF16) | 155B MoE + 63.5B Engram | no disponible | referencia | other | Hugging Face (Tencent) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- La licencia es "other": deben revisarse las condiciones del modelo base tencent/Hy4.1-flash antes de uso comercial.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Requiere exllamav3 >= 1.7.6; en v1.7.5 debe fijarse dfly_num_hidden_layers a 0 en config.json para cargar texto y vision sin MTP.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- La tabla Engram reside en CPU (K=4), por lo que el rendimiento depende tambien de la memoria del host.
- La cuantizacion a 3.5 bpw introduce una degradacion de perplejidad de +2.38% en wiki2 y +2.05% en self-gen respecto a BF16; para tareas sensibles a precision puede preferirse la variante de 4.0 bpw.

## Enlaces
- Hugging Face: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.5bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Coleccion de variantes: https://huggingface.co/collections/Honkware/hy41-flash-exl3-6b2d1b14c9173d0a8bf9cc8d
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Variante 2.0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-2.0bpw
- Variante 3.0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.0bpw
- Variante 4.0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-4.0bpw
