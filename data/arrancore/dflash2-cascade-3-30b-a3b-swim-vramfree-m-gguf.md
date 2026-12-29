# ARRANCORE/DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-M-GGUF

## Resumen

DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-M-GGUF es un modelo borrador (*drafter*) para decodificacion especulativa del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, distribuido en formato GGUF por el usuario ARRANCORE. Se trata de una recuantizacion tensor a tensor del drafter DFlash2 de leventct (528 millones de parametros, originalmente en BF16 con bloque de 8), orientada a reducir el consumo de VRAM del borrador sin degradar la tasa de aceptacion de tokens.

El problema que resuelve es concreto: en un objetivo MoE de 128 expertos cuantizado a 2,46 bits por peso (LayerFit-Q2_0), el drafter ocupa VRAM que podria dedicarse a contexto o a computo. Esta variante, mediante asignacion mixta de precision por grupo (SWIM: Surgical Weight-wise Imatrix Mixed-precision), reduce el drafter a 237,8 MiB frente a los 320,7 MiB de la referencia Q4_K, un ahorro del 25,8 % con paridad medida (delta de tau de -0,6 %, 5 positivos y 7 negativos sobre 12 pares). No implica entrenamiento ni pesos nuevos: es la misma arquitectura oficial con otra asignacion de precision.

Es relevante ahora porque los flujos de decodificacion especulativa sobre modelos MoE cuantizados son sensibles al presupuesto de VRAM, y este trabajo documenta tanto el beneficio (83 MiB liberados, equivalentes a unos 14.000 tokens de contexto en f16 sobre este objetivo) como los resultados negativos: con muestreo estocastico el borrador no acelera y llega a penalizar (hasta x0,55 en prosa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer como borrador (*drafter*) para decodificacion especulativa DFlash2; 6 capas de atencion, anchura 2688, selectores de 256, bloque nativo 8 |
| Parametros totales | 528.123.648 (528M) segun metadatos del Hub |
| Parametros activos | No aplica (el MoE de 30B-A3B y 128 expertos es el modelo objetivo, no el drafter) |
| Longitud de contexto | No disponible como valor propio; el drafter opera sobre la sesion especulativa del objetivo (ejemplo de la card con ventana de 32768) |
| Tipos de cuantizacion | Mixta por grupo: atencion output IQ3_XXS; atencion q/k/v, fc, conv_proj, selector_hidden IQ4_NL; selectores Q3_K; FFN down IQ2_XXS; FFN gate/up IQ4_NL; todas las IQ con matriz de importancia on-policy |
| Idiomas soportados | No disponibles (la evaluacion reportada cubre material en ingles y ruso) |
| Licencia | openmdw-1.1 (campo `license: other` en la card) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DFlash2 pensado para acompañar a `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`. Consta de 6 capas de atencion con anchura 2688, tensores *selector* de 256 y un bloque nativo de 8 tokens, lo que fija el parametro de especulacion `--spec-draft-n-max 7` (7 tokens mas el bonus). El borrador consume los *taps* (activaciones de entrada de capa) que `nemotron_h_moe` ya registra en llama.cpp a partir de la build b13724, sin necesidad de parches.

No hay entrenamiento asociado a esta publicacion: es una recuantizacion tensor a tensor del drafter DFlash2 de leventct. La innovacion tecnica es el esquema SWIM (asignacion de precision mixta por grupo guiada por matriz de importancia): cada grupo de tensores se rebaja de precision por separado y solo se mantiene si la tasa de aceptacion se conserva en paridad. Los tipos de bloque 256 (Q3_K, IQ2, IQ3) no encajan en los tensores de anchura 2688, por lo que esos grupos usan IQ4_NL (bloque 32), mientras que los selectores de anchura 256 si aceptan Q3_K. La matriz de importancia se recoge on-policy sobre una sesion especulativa real del propio drafter.

## Capacidades

- Generacion de tokens candidatos en bloque para decodificacion especulativa sobre un modelo objetivo Cascade-3-30B-A3B.
- Aceptacion de secuencias de hasta 7 tokens candidatos por ronda de verificacion (bloque nativo 8).
- Verificacion de paridad de tasa de aceptacion frente a la referencia Q4_K y frente al Q4_K_M oficial del mismo drafter.
- Integracion directa en llama.cpp stock (b13724 o posterior) mediante `--model-draft` y `--spec-type draft-dflash`.
- Carga completa en GPU con `--n-gpu-layers-draft 99`.
- No es un modelo generativo autonomo: no produce respuestas finales, solo propuestas que el objetivo acepta o rechaza.
- Sin capacidades declaradas de tool calling, agentes, vision, audio ni modo de razonamiento propios; el soporte de trayectorias de tool calling se evalua indirectamente en el objetivo (delta de -0,4 %).

## Casos de uso

- Aceleracion de decodificacion greedy en generacion de codigo: con temperatura 0 y n_max 7 el borrador logra x1,19 sobre el tronco en material de codigo en ingles, porque la tasa de aceptacion alcanza 3,63 en tau y supera el punto de equilibrio de 2,9.
- Servir un Cascade-3-30B-A3B cuantizado a Q2_0 en una GPU de 16 GB: el tronco ocupa 9265 MiB de pesos y el drafter solo 237,8 MiB, lo que deja margen para una ventana de 32768 tokens mas el borrador.
- Despliegue con llama-server en entornos de baja VRAM: la configuracion de la card usa `-ngl 99`, `-c 32768`, `--spec-draft-n-max 7` y `--n-gpu-layers-draft 99` sobre una RTX 4070 Ti SUPER.
- Reasignacion del presupuesto de memoria a contexto: los 83 MiB ahorrados equivalen a unos 14.000 tokens de contexto en f16 sobre este objetivo (6 capas de atencion, 6 KiB por token).
- Reasignacion del presupuesto a computo MoE: los mismos 83 MiB pueden invertirse en margen de calculo del tronco en lugar de en el borrador.
- Comparacion de esquemas de cuantizacion de borradores: las tres variantes SWIM publicadas (M, L y candidate-combo3) permiten medir el compromiso entre VRAM de borrador, tipo de cuantizacion y delta de tau en un banco de 12 pares.
- Validacion de metricas de decodificacion especulativa: el endpoint `/metrics` de llama-server permite comprobar si tau supera el punto de equilibrio de 2,9 antes de mantener el borrador activo en produccion.

## Benchmarks y rendimiento

| Metrica (RTX 4070 Ti SUPER 16 GB, llama.cpp b13724, tronco LayerFit-Q2_0) | Referencia Q4_K | Esta variante (M) |
|---|---|---|
| VRAM del borrador (MiB) | 320,7 | 237,8 |
| Ahorro de VRAM vs referencia | - | -25,8 % |
| Delta de tau vs referencia (12 pares, greedy, n_max 7) | base | -0,6 % (5+/7-) |
| Delta de tau vs Q4_K_M oficial del drafter | - | -28,1 % en VRAM |
| Trayectorias de tool calling de agente | base | -0,4 % |
| Perdida (loss) | base | identica |
| Tau en codigo en ingles (greedy, n_max 7) | 3,63 | paridad |
| Tau en codigo en ruso (greedy, n_max 7) | 2,61 | paridad |
| Tau en prosa en ingles (greedy, n_max 7) | 1,81 | paridad |
| Aceleracion vs tronco, contrato de muestreo (temp 1.0, top_p 0.95, top_k -1) | - | x0,94 (en-code), x0,69 (ru-code), x0,60 (en-prose), x0,55 (ru-prose) |
| Aceleracion vs tronco, greedy | - | x1,19 (en-code); resto mas lento |
| Rendimiento del tronco aislado | 163 t/s (contrato), 214 t/s (greedy) | - |

Datos adicionales de la card: la referencia acepta tau 3,63 en codigo ingles frente a los 4,02 que el drafter reporta sobre un profesor BF16 (-9,7 %), atribuido a que un objetivo de 2,5 bits entrega al borrador caracteristicas para las que no fue entrenado. El segundo borrador publico (latencylabs, 6 taps) es mas debil en las mismas celdas (tau 3,30 frente a 3,63 en codigo ingles greedy). Con `--top-k 20` en lugar de -1 el tronco sube de 163 a 214 t/s. Punto de equilibrio del par en este objetivo MoE de 128 expertos: tau aproximadamente 2,9.

## Requisitos de hardware

- VRAM del borrador: 237,8 MiB con esta variante M, frente a 285,5 MiB en la variante L y 320,7 MiB en la referencia Q4_K.
- VRAM del tronco en la medicion publicada: 9265 MiB de pesos (LayerFit-Q2_0, 2,46 bits por peso) mas el borrador, compatibles con una ventana de 32768 tokens en 16 GB.
- GPU utilizada y verificada: RTX 4070 Ti SUPER 16 GB.
- No cabe en GPUs consumer de 8 GB con el tronco completo en el ejemplo publicado; el borrador aislado si es trivial en cualquier GPU.
- No medido: objetivos de mayor precision (Q2_0_M, Q8_0, BF16), sesiones de agente con razonamiento activado a mayor profundidad, otras GPU.
- Despliegue: llama.cpp b13724 o posterior, stock, con `--model-draft`, `--spec-type draft-dflash`, `--spec-draft-n-max 7`, `--spec-draft-p-min 0` y `--n-gpu-layers-draft 99`.
- Rendimiento: tronco a 163 t/s (contrato de muestreo) y 214 t/s (greedy); el borrador solo compensa a partir de tau 2,9 y, con muestreo estocastico, penaliza.
- Resultados negativos publicados: con razonamiento activado el borrador empeora (x0,84 en codigo, x0,65-0,78 en prosa); `--spec-draft-p-min 0.3` cuesta mas de lo que ahorra.

## Comparativa con modelos similares

| Modelo | Tipo | VRAM del borrador (MiB) | Delta de tau vs referencia | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-M (esta ficha) | Drafter GGUF, IQ mixta | 237,8 | -0,6 % (5+/7-) | openmdw-1.1 | Hugging Face, ARRANCORE |
| DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-L | Drafter GGUF, FFN down Q3_K, gate/up Q4_0 | 285,5 | -0,2 % (3+/3-) | openmdw-1.1 | Hugging Face, ARRANCORE |
| DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-candidate-combo3 | Drafter GGUF, Q3_K/Q4_0 | 240,4 | -0,6 % (4+/6-) | openmdw-1.1 | Hugging Face, ARRANCORE |
| Referencia Q4_K (llama-quantize, fallbacks Q5_0/Q4_0) | Drafter GGUF | 320,7 | base | segun fuente original | Repo de ARRANCORE |
| DFlash2 de leventct | Drafter BF16, bloque 8 | No disponible en MiB | tau 4,02 sobre profesor BF16 | No disponible | Hugging Face, leventct |
| Borrador publico de latencylabs (6 taps) | Drafter | No disponible | tau 3,30 vs 3,63 en codigo ingles greedy | No disponible | No especificada |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` y el soporte de llama.cpp b13724 para `nemotron_h_moe` y `draft-dflash` no tiene utilidad.
- Con el contrato de muestreo de NVIDIA (temp 1.0, top_p 0.95, top_k -1) el borrador no acelera: x0,94 en codigo ingles y hasta x0,55 en prosa en ruso.
- Solo compensa cuando la tasa de aceptacion supera tau 2,9; en este objetivo 2,46 bpw el borrador solo lo logra en codigo greedy (3,63).
- Un objetivo de 2,5 bits degrada la aceptacion: -9,7 % frente al 4,02 reportado sobre profesor BF16.
- Con razonamiento activado los resultados empeoran de forma consistente (x0,84 en codigo, x0,65-0,78 en prosa); las sesiones de agente con razonamiento a mayor profundidad no se midieron.
- `--spec-draft-p-min 0.3` empeora el rendimiento neto.
- La evaluacion se limita a 12 pares (12 materiales, 1 reinicio) con decodificacion greedy, donde tau es determinista; no hay datos de otros idiomas fuera de ingles y ruso.
- No se midio sobre objetivos de mayor precision (Q2_0_M, Q8_0, BF16) ni sobre otras GPU.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; la card la declara con `license: other` y enlaza https://openmdw.ai/license/1-1/.
- El modelo hereda los sesgos y riesgos del drafter original y del objetivo; el borrador no introduce texto por si mismo pero condiciona la velocidad de generacion del objetivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-M-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Drafter original: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio llama.cpp (build b13724 o posterior): https://github.com/ggml-org/llama.cpp
