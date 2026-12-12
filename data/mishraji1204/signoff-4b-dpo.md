# MishraJi1204/signoff-4b-dpo

## Resumen

Signoff-4B es una familia de modelos de 4.200 millones de parametros afinados a partir de Qwen/Qwen3.5-4B por Srajan Mishra (MishraJi1204) para la depuracion, reparacion y verificacion estricta de RTL en Verilog-2001 y SystemVerilog. El problema que aborda es concreto: los modelos generalistas fallan al generar codigo HDL que pase un lint estricto y compile sin errores, y este modelo se ha optimizado especificamente para cerrar esa brecha mediante SFT y DPO verificados por compilador.

La variante `signoff-4b-dpo` es la insignia de la familia: combina SFT (v1) con un proceso de DPO guiado por compilador y conserva el modo de razonamiento nativo del modelo base (etiquetas think). El resultado es un salto de 35,00% a 93,33% en Signoff-Bench-60 Pass@1 y de 61,67% a 100,00% en compilacion limpia, quedando a 3,34 puntos de un profesor de 397B parametros.

El modelo esta disenado para ejecucion completamente offline en hardware de consumo (unos 2,7 GB en cuantizacion Q4_K_M), lo que lo hace adecuado para entornos air-gapped de diseno de circuitos. Se distribuye bajo licencia Apache-2.0 y esta orientado a ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (~2,7 GB), Q8_0 (~4,3 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4.200 millones de parametros, y se afina en dos etapas: primero SFT (v1) y despues DPO verificado por compilador. La innovacion clave del pipeline es que los pares de preferencia del DPO se filtran mediante comprobaciones estrictas de compilacion con `iverilog -g2001 -Wall`, de modo que las respuestas preferidas son las que pasan el lint y la simulacion. Se conserva el modo de razonamiento nativo del modelo base (etiquetas think), lo que segun el autor aporta +15,38 puntos sobre la inferencia directa en VerilogEval-v2.

El corpus de entrenamiento incluye tres conjuntos auditados: `v3_golden_sft_strict2001.jsonl` (79.257 filas limpias), `v3_golden_sft_sv2012.jsonl` (86.569 filas) y `v3_golden_dpo_strict.jsonl` (13.993 filas). Todos se filtraron por compilacion y se auditaron contra las 251 tareas de evaluacion mediante SHA-256 normalizado y solapamiento de 12-gramas (se purgaron 17 solapamientos). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de estas cifras.

## Capacidades

- Generacion y reparacion de RTL en Verilog-2001 y SystemVerilog.
- Diagnostico de bugs en modulos RTL de un solo fichero, con reparacion guiada por especificacion.
- Lint estricto tipo signoff (`iverilog -Wall`) con salida que compila limpia en el 100% de los casos de Signoff-Bench-60.
- Razonamiento multi-paso mediante modo think nativo (chain-of-thought preservado).
- Traduccion de especificacion a RTL (spec-to-RTL synthesis).
- Edicion de repositorios multi-fichero mediante parches JSON (limitada a escala 4B).
- Soporte de despliegue local via Ollama y llama.cpp, con endpoints compatibles.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision, audio ni tool calling generico.

## Casos de uso

- Depuracion de RTL en un solo fichero: el modelo diagnostica y repara modulos Verilog/SystemVerilog con un 93,33% de Pass@1 en Signoff-Bench-60, ideal como primer asistente antes de la revision humana.
- Verificacion de lint previa a signoff: genera codigo que compila limpio con `iverilog -Wall` en el 100% de los casos evaluados, reduciendo iteraciones en el flujo de CI de HDL.
- Entornos air-gapped: al ejecutarse offline en unos 2,7 GB con Q4_K_M, encaja en estaciones de trabajo sin conexion de equipos de VLSI.
- Generacion de testbenches y estimulos: util para producir codigo de simulacion que se valida con `vvp`.
- Asistencia en sintesis spec-to-RTL: convierte especificaciones en modulos RTL candidatos que luego se validan con herramientas deterministas.
- Formacion y docencia en diseno digital: sirve como tutor local que explica y corrige errores de RTL sin depender de la nube.
- Edicion de repositorios multi-fichero: aunque limitada (22,86% en CVDP cid016), puede asistir en parches JSON pequenos con validacion posterior.

## Benchmarks y rendimiento

| Modelo | Signoff-Bench-60 Pass@1 | Signoff-60 Compile | VerilogEval-v2 Pass@1 (Think) | VerilogEval-v2 Compile | CVDP cid016 Pass@1 |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 35,00% (21/60) | 61,67% (37/60) | 42,95% (67/156) | 61,54% (96/156) | 0,00% (0/35) |
| signoff-4b-sft (v1) | 88,33% (53/60) | 95,00% (57/60) | 60,26% (94/156) | 82,69% (129/156) | 22,86% (8/35) |
| signoff-4b-dpo (v1) | 93,33% (56/60) | 100,0% (60/60) | 64,10% (100/156) | 89,10% (139/156) | 22,86% (8/35) |
| signoff-4b-v2-sft | 83,33% (50/60) | 100,0% (60/60) | 42,95% (67/156) | 85,26% (133/156) | 28,57% (10/35) |
| Qwen3.5-397B (profesor) | 96,67% (58/60) | 96,67% (58/60) | no disponible | no disponible | no disponible |

Ablacion de razonamiento: en VerilogEval-v2, el modo directo sin think de `signoff-4b-dpo` alcanza 48,72% (76/156) frente a 64,10% (100/156) con think nativo. La cuantizacion Q4_K_M mantiene paridad funcional con Q8_0 (83,33% frente a 83,33% en Signoff-60; 51,92% frente a 51,28% en VerilogEval-v2).

## Requisitos de hardware

- VRAM estimada: ~2,7 GB en Q4_K_M y ~4,3 GB en Q8_0 para inferencia.
- Cabe en GPU de consumo con 6-8 GB de VRAM (el autor menciona portatiles estandar).
- GPU recomendadas: no se especifican modelos concretos; por tamano, cualquier GPU consumer con 8 GB o mas es suficiente.
- Despliegue: Ollama (`ollama create` / `ollama run`) y llama.cpp; tambien compatible con transformers.
- Latencia y throughput: no disponibles.
- Ejecucion completamente offline, apta para entornos air-gapped.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Signoff-60 Pass@1 | VerilogEval-v2 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| signoff-4b-dpo | 4,2B | no disponible | 93,33% | 64,10% | Apache-2.0 | Hugging Face, GGUF |
| Qwen3.5-4B (base) | 4,2B | no disponible | 35,00% | 42,95% | no disponible | Hugging Face |
| signoff-4b-v2-sft | 4,2B | no disponible | 83,33% | 42,95% | Apache-2.0 | Hugging Face, GGUF |
| Qwen3.5-397B (profesor) | 397B | no disponible | 96,67% | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos especializados en RTL de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado como asistente de depuracion, no como sustituto de la verificacion determinista: siempre hay que validar el RTL generado con simulacion y sintesis.
- La reparacion multi-fichero (CVDP cid016) es debil a escala 4B: 22,86%-28,57% frente al 93,33% en modulos de un solo fichero.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion en especificaciones ambiguas o modulos de gran complejidad; el filtrado por compilacion reduce pero no elimina este riesgo.
- No se documentan sesgos especificos, pero al derivar de un modelo generalista puede heredar sesgos del base.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre correccion funcional del RTL generado.
- La longitud de contexto no esta publicada, lo que limita la planificacion de tareas con ficheros muy grandes.
- El modelo base Qwen3.5-4B no tiene licencia explicitada en la informacion disponible; conviene verificar la cadena de licencias antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MishraJi1204/signoff-4b-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
