# jstarks/Rock-Soup-Lunch-Majorana-1-WSP

## Resumen

Rock-Soup-Lunch-Majorana-1-WSP es un artefacto GGUF "Weight-Space Programmed" (WSP) publicado por el usuario jstarks sobre el modelo base SyzygyResearch/Majorana-1, una arquitectura MoE con bucle recursivo (`inkling2_loop`) de 26,07B parametros según la model card. El artefacto empaqueta un banco LoRA de rango 32 fusionado directamente en los pesos (sin necesidad de `--lora` en tiempo de ejecución), junto con un borrador especulativo DSpark embebido y un control vector nativo, todo en un unico fichero de 5,887 GiB (7,1 GB de repositorio) orientado a GPUs de consumo de 12 GB.

La propuesta tecnica es poco habitual: solo 13 de 1.054 tensores se modifican (1.041 permanecen byte-exactos), aplicando proyecciones de Woodbury en FP64 sobre subespacios nulos para preservar el comportamiento del modelo base mientras se inyectan capacidades nuevas. El autor reporta una mejora media de +3,96 puntos sobre el base en una evaluacion de 6 benchmarks (912 tareas), con una retencion del 104,90 %, y una reduccion de 505 MiB de VRAM frente a servir el adaptador LoRA en runtime.

Es relevante porque demuestra un patron de despliegue alternativo al LoRA dinamico: fusionar adaptadores en espacio de pesos con reparacion de subespacio nulo y cuantizacion Q8_0 selectiva, manteniendo la arquitectura original intacta y permitiendo inferencia con llama.cpp en hardware de gama alta consumer. No obstante, el repositorio tiene 0 descargas, 0 likes, no incluye pipeline declarado y el creado/actualizado es del mismo dia, por lo que debe tratarse como un artefacto experimental sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: MoE con bucle recursivo 3x; pesos cuantizados en GGUF, con tensores Trellis MoE |
| Parametros totales | 3.555.288.180 (metadatos del Hub); la model card declara 26,07B para el base Majorana-1 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (perfil de serving indicado); evaluado hasta 24.576 tokens |
| Tipos de cuantizacion | GGUF; `Q8_0` en matrices `attn_output`, `output.weight` con parcheo disperso (45/201.024 filas); MoE Trellis sin tocar; KV cache asimetrica `q5_1`/`q4_0` |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5,887 GiB); incluye `adapters/rock_soup_lunch_cvec.gguf` (111.264 B) |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucle recursivo (`inkling2_loop`, 3 iteraciones) de SyzygyResearch, del que no se dispone de detalle de dataset, tokens de entrenamiento ni proceso de RLHF/DPO en la informacion proporcionada. Sobre ese base, el artefacto aplica seis cambios documentados: (1) bake quirurgico de 13 tensores mediante LoRA de rango 32 fusionado, dejando 1.041 tensores byte-exactos y los pesos Trellis MoE intactos; (2) escritores residuales de coda post-bucle con actualizaciones Woodbury FP64 en los subespacios nulos de `blk.{20,22,23}.attn_output.weight`, sincronizados con el nucleo en bucle `blk.{12,15,17}` (`loop_ffn_ctrl_gain`, `loop_ffn_ctrl_forget`); (3) reparacion post-fusion en FP64 re-proyectando el banco LoRA al subespacio nulo derecho de 28 activaciones ancla disjuntas, con supresion de fuga declarada de 54Mx en `output.weight` y 41-77Mx en `attn_output`; (4) borrador especulativo `DSpark` Aurora en BF16 (714,7 MiB) embebido en `blk.2.ffn_down.weight` con coseno 0,9999987; (5) control vector nativo compatible con `llama.cpp-mach` parcheado con `build_cvec(cur, il)`, con direcciones en capas 13..24; (6) perfil de serving para 12 GB con KV asimetrica, 32k de contexto y `--cache-ram 512`, que cabe en 9.915 MiB de VRAM con 724,9 MiB de RSS.

No se describe el dataset de entrenamiento del adaptador, el regimen de optimizacion ni si el proceso de "recursive self-learning" (etiqueta de la model card) tiene documento tecnico asociado. La fuga de preservacion declarada para los escritores de coda esta entre 2,64e-18 y 4,78e-17 RMS.

## Capacidades

- Generacion de texto conversacional (tag `conversational`, `endpoints_compatible`).
- Razonamiento matematico: 90,00 % en `math_500` (50/500) y 98,00 % en `gsm8k` (50/1.319).
- Generacion de codigo Python: 88,41 % en `humaneval_plus` completo (164/164), con 377,2 tokens/tarea frente a 472,6 del base.
- Seguimiento de instrucciones: evaluado con `ifeval` completo (541/541 prompts, 834 instrucciones), 67,84 % strict.
- Tool calling / function calling: evaluado en `bfcl_v3` en cinco subconjuntos (simple, multiple, parallel, irrelevance, live_simple), 84,00 %.
- Conocimiento general: `mmlu_redux` 80,70 % (57/5.700, 1 por asignatura).
- Decodificacion especulativa integrada mediante borrador DSpark en BF16, con tasa de aceptacion 17,77 % y 55,09 tok/s a 32k de contexto.
- Control de estilo/conducta mediante control vector nativo compatible con llama.cpp.
- Capacidades multilingues: no disponibles (campo de idiomas vacio en el Hub).
- No se declaran capacidades de vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Despliegue en GPU de 12 GB: el artefacto esta disenado para caber en 9.915 MiB de VRAM con 32k de contexto, KV asimetrica y cache en RAM, lo que permite servir un modelo de 26B en una RTX 4070 Ti, 4080 o 3060 de 12 GB.
- Asistente de codigo en local: con 88,41 % en HumanEval+ completo y un consumo de tokens un 20,2 % menor, es adecuado para autocompletado y generacion de funciones Python en entornos sin salida a internet.
- Automatizacion con herramientas: el resultado de 84 % en BFCL v3 permitiria agentes de dos o tres pasos que llamen a APIs, siempre que el contexto quede por debajo de 16.384 tokens por slot (el autor excluyo el subconjunto `multi_turn_long_context` por exceder ese limite).
- Tutoria matematica y resolucion de problemas: util para demos de razonamiento paso a paso con verificacion de resultados, dado el 90 % en Math500 y el 98 % en GSM8K (muestras reducidas de 50 tareas, por lo que la evidencia es debil).
- Evaluacion comparativa de tecnicas de fusion de adaptadores: el repositorio documenta 912 tareas con configuraciones identicas para base y adaptado, lo que lo convierte en un caso de estudio reproducible para ingenieros que investiguen weight-space programming.
- Prototipado de control de comportamiento: el control vector en `adapters/rock_soup_lunch_cvec.gguf` (una sola direccion, capas 13..24) permite experimentar con ajuste de estilo sin reentrenar.
- Benchmarking de decodificacion especulativa: el borrador DSpark embebido con aceptacion medida del 17,77 % sirve para comparar politicas de draft en llama.cpp.

## Benchmarks y rendimiento

Evaluacion declarada por el autor con EvalScope, `temperature=0.0`, `max_tokens=2048`, 912 tareas por modelo (1.824 evaluaciones, 0 errores):

| Benchmark | Split | Metrica | Base (%) | Rock-Soup-Lunch (%) | Delta | Retencion |
|---|---|---|---|---|---|---|
| `gsm8k` | 50 / 1.319 | accuracy | 96,00 | 98,00 | +2,00 pts | 102,08 % |
| `ifeval` | 541 / 541 (full) | prompt_level_strict | 68,95 | 67,84 | -1,11 pts | 98,39 % |
| `humaneval_plus` | 164 / 164 (full) | accuracy | 82,32 | 88,41 | +6,09 pts | 107,40 % |
| `math_500` | 50 / 500 | accuracy | 86,00 | 90,00 | +4,00 pts | 104,65 % |
| `mmlu_redux` | 57 / 5.700 | accuracy | 71,93 | 80,70 | +8,77 pts | 112,19 % |
| `bfcl_v3` | 50 / 4.441 | accuracy | 80,00 | 84,00 | +4,00 pts | 105,00 % |
| Media 6 benchmarks | 912 tareas | — | 80,87 | 84,83 | +3,96 pts | 104,90 % |

Metricas adicionales de `ifeval` completo: `inst_level_strict` 69,42 % base frente a 69,18 %; `prompt_level_loose` 70,24 % frente a 69,69 %; `inst_level_loose` 70,26 % frente a 70,38 %. Intervalos de confianza Wilson al 95 % para HumanEval+: [75,76; 87,40] en base y [82,61; 92,45] en adaptado. Estos numeros proceden exclusivamente del README del autor y no tienen replicacion independiente.

## Requisitos de hardware

- VRAM estimada: 9.915 MiB en el perfil recomendado de 32k de contexto con `-ctk q5_1 -ctv q4_0`, `--cache-ram 512` y 724,9 MiB de RSS; 7.301 MiB con `-np 2 -c 8192` frente a 7.806 MiB sirviendo el LoRA en runtime.
- GPU recomendadas: tarjetas de 12 GB (serie RTX 3060 12 GB, 4070 Ti, 4080) para el perfil de contexto largos; no se mencionan A100 ni H100, pero por tamano de pesos (5,887 GiB) cabria en cualquiera.
- Cabe en GPU consumer: si, en modelos de 12 GB con las configuraciones indicadas; con 8 GB no hay datos.
- Opciones de despliegue: llama.cpp (libreria `gguf`); el control vector requiere una variante parcheada `llama.cpp-mach` con `build_cvec(cur, il)`; se declara `endpoints_compatible`. No hay datos para vLLM, Ollama ni TGI.
- Throughput: 55,09 tok/s frente a 55,95 tok/s del base a 32k de contexto con el borrador DSpark; tasa de aceptacion 17,77 % frente a 17,76 %. El autor menciona una mejora de 2,11x en contexto repetido con el perfil de 12 GB.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rock-Soup-Lunch-Majorana-1-WSP | 3,56B (metadatos) / base declarado 26,07B | 32k declarado | Media 84,83 % en 6 benchmarks (EvalScope, autor) | Apache-2.0 | GGUF en HF, 0 descargas |
| SyzygyResearch/Majorana-1 (base) | 26,07B | no disponible | Media 80,87 % en los mismos 6 benchmarks | Apache-2.0 | Modelo base referenciado |
| Majorana-1 + LoRA en runtime | 26,07B | 8.192 en la medicion | Paridad con el bake: 77,78 % == 77,78 % y 91,67 % == 91,67 % en pruebas de paridad | Apache-2.0 | Requiere `--lora` en llama.cpp; 505 MiB mas de VRAM |

No se ha comparado con modelos de terceros de la misma categoria porque la informacion disponible no aporta resultados comparables fuera de la familia Majorana-1.

## Limitaciones y advertencias

- Verificacion independiente inexistente: 0 descargas, 0 likes, creado y actualizado el 2026-12-29; todos los resultados provienen del README del autor.
- Muestras muy reducidas en varios benchmarks: 50 tareas para GSM8K, Math500, BFCL y 57 para MMLU redux; los deltas de +2 a +8,77 puntos tienen intervalos de confianza amplios.
- El subconjunto `multi_turn_long_context` de BFCL v3 quedo excluido porque el bucle multi-turno de EvalScope superaba 16.384 tokens por slot, por lo que el soporte real de tool calling de multiples turnos largos no esta verificado.
- Contexto maximo declarado de 32k; no hay datos sobre comportamiento mas alla de 24.576 tokens evaluados.
- Idiomas no declarados en el Hub; no hay evidencia de rendimiento fuera del ingles.
- Riesgo de alucinacion: el MMLU redux evalua una sola pregunta por asignatura, lo que no mide calibracion ni conocimiento factual a fondo.
- La cuantizacion impuesta (`Q8_0` en `attn_output`, KV `q5_1`/`q4_0`) es parte del artefacto; cambiar la configuracion de KV o del contexto puede alterar los resultados reportados.
- Dependencia de un fork de llama.cpp (`llama.cpp-mach`) para el control vector; sin ese parche el `cvec` no es operable.
- Discrepancia entre los 26,07B declarados en la model card y los 3.555.288.180 parametros de los metadatos del Hub, que el propio README no resuelve.
- Licencia Apache-2.0 permitiria uso comercial, pero la ausencia de model card detallada y de auditoria de sesgos no permite asumir cumplimiento sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/Rock-Soup-Lunch-Majorana-1-WSP
- Modelo base: https://huggingface.co/SyzygyResearch/Majorana-1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
