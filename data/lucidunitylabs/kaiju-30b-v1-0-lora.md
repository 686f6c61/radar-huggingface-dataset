# lucidunitylabs/Kaiju-30B-v1.0-LoRA

## Resumen

Kaiju-30B v1.0 es un adaptador LoRA en formato GGUF de ejecución ("runtime GGUF LoRA") publicado por lucidunitylabs sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. No es un modelo completo, sino un delta de bajo rango de 90,14 MB (`r = 8`) que se aplica en tiempo de inferencia con `llama.cpp --lora` sobre distintas cuantizaciones del modelo base, sin necesidad de fusionar pesos. Su objetivo es mejorar el rendimiento en *tool calling* y generación de código manteniendo prácticamente intacta la distribución del modelo original.

El entrenamiento se ha realizado con `DFlash-2` on-policy sobre el dataset `Team-ACE/ToolACE`, usando `Dr.GRPO` y una penalización de divergencia KL inversa de vocabulario completo con `kl_beta = 0.05` y una KL media final de 0,00276. El adaptador afecta únicamente a las proyecciones `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, dejando sin tocar la torre de visión, lo que conserva la capacidad image-text-to-text del modelo base.

Su relevancia práctica es que permite reutilizar cuantizaciones ya calibradas del modelo base (QAD INT4 de Meta o GSQ-RCO IQ3_XXS de ISTA-DASLab) y añadir mejoras de tool calling sin volver a cuantizar, con un coste de unos 15 % de rendimiento en decodificación. La licencia es Apache-2.0 y el repositorio tiene 0,1 GB, coherente con un adaptador y no con un modelo de 30 000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base `meta-models/Muse-Glimmer-1.5-30B` con adaptador LoRA (`r = 8`) en `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`; torre de vision sin modificar |
| Parametros totales | No aplica al adaptador; el modelo base se denomina "Muse-Glimmer-1.5-30B" (30B nominal) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Ventana utilizada en las pruebas: 8192 tokens (`-c 8192`); el maximo nativo del modelo base no se especifica |
| Tipos de cuantizacion | El adaptador opera sobre cuantizaciones del base: QAD INT4 Q4_K (14,6 GB) e IQ3_XXS GSQ-RCO IQ3_XXS (9,94-12,6 GB); formato de pesos: GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF LoRA (`90,14 MB`) |

## Arquitectura y entrenamiento

El adaptador se entrena con el metodo `DFlash-2` on-policy sobre `Team-ACE/ToolACE`, combinando `Dr.GRPO` y una pérdida de divergencia KL inversa sobre el vocabulario completo con `kl_beta = 0.05`. Tras 14 actualizaciones de KL ultra baja (`mean_kl = 0.00276`), el delta resultante es pequeño y solo modifica cinco matrices lineales del transformador base; la torre de visión queda intacta para conservar la tarea `image-text-to-text`.

La entrega es exclusivamente como LoRA GGUF de runtime: no se fusiona con los pesos cuantizados, sino que se apila con `llama.cpp --lora` sobre las cuantizaciones QAD INT4 de Meta o GSQ-RCO IQ3_XXS de ISTA-DASLab, preservando la calibración original y la decodificación especulativa `DFlash-2` (con un modelo draft opcional). El propio autor reconoce que las ganancias en solitario no son estadísticamente significativas (`p > 0.05`); las mejoras significativas aparecen al combinarlo con un modelo de compuerta `internlm/Sage-Decision-1.5-0.8B` en modo zero-shot (umbral 0,5).

## Capacidades

- Tool calling y *function calling*: es el objetivo principal del adaptador, evaluado con BFCL v4 (300 tareas).
- Generacion de codigo: evaluado con HumanEval+ (80 tareas).
- Razonamiento textual no visto: evaluado con tareas MATH y MMLU-Pro a 4096 tokens de contexto.
- Capacidades multimodal image-text-to-text: heredadas del modelo base, dado que la torre de visión no se modifica.
- Decodificacion especulativa acelerada mediante `DFlash-2` en `llama.cpp`.
- Inferencia local multiplataforma (macOS, Windows, Linux) mediante GGUF y `llama-server`.
- Comportamiento controlado por `reasoning_effort=low` en las pruebas publicadas (procedente del runtime, no del adaptador).

## Casos de uso

- Integracion en asistentes con herramientas (agentes): aplicar el adaptador sobre el base cuantizado permite elevar el acierto de tool calling de BFCL v4 de 82,0 % a 82,7 % en solitario, y hasta 88,7 % con la compuerta Sage 0.8B, con menor latencia total (`-42,1 %`). Es adecuado para escenarios donde el coste de cuantizar de nuevo el modelo completo es prohibitivo.
- Asistencia de programacion local: el adaptador mantiene el 87,50 % (70/80) en HumanEval+ frente al 86,25 % (69/80) del base, por lo que puede usarse como asistente de autocompletado y generacion de funciones en entornos sin GPU dedicada (tier 16 GB) usando IQ3_XXS.
- Enrutado de llamadas a herramientas con compuerta ligera: emparejar el modelo con `internlm/Sage-Decision-1.5-0.8B` en zero-shot mejora el BFCL a 88,7 % en INT4 (p = 0,0009) y 88,3 % en IQ3_XXS (p = 0,00055), con reduccion de latencia superior al 40 %; util para APIs internas que requieren decidir si invocar herramienta o responder directamente.
- Despliegue en portatiles Mac de 16 GB: la variante IQ3_XXS (9,94-12,6 GB) con `llama-server` y `--lora` permite ejecutar un modelo nominal de 30B en hardware sin GPU dedicada.
- Experimentacion con adaptadores LoRA de runtime en `llama.cpp`: su tamano de 90,14 MB permite versionar, clonar y probar deltas sin reempaquetar pesos, adecuado para equipos que iteran sobre prompts y herramientas.
- Evaluacion de inferencia local con decodificacion especulativa: las instrucciones documentan `--spec-type draft-dflash --spec-draft-n-max 15`, utiles para medir throughput (59,0 tok/s en HumanEval+ con el LoRA aplicado).
- Investigacion sobre regularizacion KL: el bajo `mean_kl = 0.00276` sobre 14 pasos hace del adaptador un caso de estudio de entrenamiento conservador para no degradar capacidades generales.

## Benchmarks y rendimiento

Datos reportados por el autor con `llama-server`, `DFlash-2` y `reasoning_effort=low` en NVIDIA L4:

| Benchmark | Stock Meta INT4 | Kaiju-30B v1.0 (Meta INT4 + LoRA) | Kaiju-30B + Sage 0.8B Gate |
|---|---:|---:|---:|
| BFCL v4 oficial (300 tareas) | 82,0 % (246/300) | 82,7 % (248/300; irrelevantes 58 % → 64 %) | 88,7 % (266/300; p = 0,0009; -42,1 % latencia) |
| BFCL v4 con IQ3_XXS compacto (300) | 82,0 % (246/300) | 82,0 % (246/300; irrelevantes 58 % → 66 %) | 88,3 % (265/300; p = 0,00055; -40,5 % latencia) |
| HumanEval+ (80 tareas) | 86,25 % (69/80) | 87,50 % (70/80; 59,0 tok/s) | no aplica |
| Razonamiento textual no visto (80 @ 4096) | 91,25 % (73/80) | 91,25 % (29/30 MATH; 44/50 MMLU-Pro) | no aplica |
| Pooled Solo (460 tareas publicas) | 84,35 % (388/460) | 85,00 % (391/460; 8W/5L) | no aplica |

Notas del autor: las diferencias en solitario no son estadisticamente significativas (`p > 0.05`); las mejoras significativas en BFCL se obtienen al incorporar la compuerta `Sage-Decision-1.5-0.8B` zero-shot.

## Requisitos de hardware

- VRAM estimada: 14,6 GB para el base en QAD INT4 Q4_K; 9,94-12,6 GB para el base en GSQ-RCO IQ3_XXS; añadir el LoRA GGUF de 90,14 MB.
- Tier 24 GB: Mac de 24 GB o GPU de 24 GB con `-ngl 999 -fa on -c 8192`.
- Tier 16 GB: Mac de 16 GB o GPU Windows/Linux de 12-16 GB con la cuantizacion IQ3_XXS.
- GPU de referencia en benchmarks: NVIDIA L4.
- Modelo draft opcional para decodificacion especulativa (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` o variante Q4_K) con `-ngld 999`.
- Opciones de despliegue: `llama-server` / `llama.cpp` con `--lora`, `--jinja` y `--spec-type draft-dflash`. No se documentan vLLM, TGI ni Ollama para este adaptador.
- Throughput medido: 69,6 tok/s sin LoRA frente a 59,0 tok/s con LoRA en HumanEval+ con `DFlash-2` (coste aproximado del 15 %).
- Flag de aceleracion indicado: `-fa on` (flash attention) y `-ngl 999` (todas las capas en GPU).

## Comparativa con modelos similares

No hay modelos comparables documentados en la información disponible. Los datos publicados permiten comparar el adaptador frente al modelo base `meta-models/Muse-Glimmer-1.5-30B` en sus variantes cuantizadas:

| Modelo | Contexto | BFCL v4 | HumanEval+ | Licencia | Formato |
|---|---|---:|---:|---|---|
| Muse-Glimmer-1.5-30B INT4 (base) | 8192 en pruebas | 82,0 % | 86,25 % | no disponible | GGUF |
| Kaiju-30B v1.0 (LoRA sobre base) | 8192 en pruebas | 82,7 % | 87,50 % | Apache-2.0 | GGUF LoRA |
| Kaiju-30B + Sage 0.8B Gate | 8192 en pruebas | 88,7 % | no disponible | Apache-2.0 | GGUF + compuerta |

## Limitaciones y advertencias

- Las ganancias en solitario del LoRA son pequenas y no estadisticamente significativas (`p > 0.05`); el autor lo declara explicitamente. No debe presentarse como una mejora sustancial de capacidades.
- El uso de `--lora` en runtime añade aproximadamente un 15 % de coste de decodificacion (69,6 a 59,0 tok/s en HumanEval+ con `DFlash-2`).
- El salto significativo en BFCL depende de una compuerta externa (`internlm/Sage-Decision-1.5-0.8B`, Apache-2.0, umbral 0,5 zero-shot); sin ella el resultado es marginal.
- Es un adaptador, no un modelo autonomo: sin el base cuantizado compatible y `llama.cpp` no puede ejecutarse.
- Requiere `--jinja` y configuracion concreta de `llama-server`; el comportamiento puede variar con otras versiones del runtime.
- Los idiomas soportados no estan documentados en la informacion disponible; el rendimiento fuera del ingles no esta verificado.
- Riesgo de alucinacion estandar de los modelos de 30B cuantizados a 3-4 bits; las benchmarks publicadas solo cubren 460 tareas y no evaluan seguridad ni sesgos.
- El recuento de parametros no esta verificado por la plataforma; no inferir tamano de pesos, VRAM o throughput a partir del nombre "30B".
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2026-12-28); la validacion independiente es inexistente.
- La licencia Apache-2.0 se declara en el README, pero no se confirma de forma independiente para el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/lucidunitylabs/Kaiju-30B-v1.0-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Compuerta recomendada: https://huggingface.co/internlm/Sage-Decision-1.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Team-ACE/ToolACE
- Benchmarks y metodologia del autor: https://clank.online/benchmarks
