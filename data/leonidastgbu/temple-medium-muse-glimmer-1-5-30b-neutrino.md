# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Neutrino

## Resumen

Temple-Medium-Muse-Glimmer-1.5-30B-Neutrino es un modelo de lenguaje de la familia Temple-Medium-Muse-Glimmer-1.5-30B, publicado por el usuario LeonidasTGBU en Hugging Face bajo el nombre de espacio de proyecto `temple-models` / `runa-os` / `muse-glimmer`. Se trata de un ajuste fino (finetune) del checkpoint `Temple-Medium-Muse-Glimmer-1.5-30B-Complete`, del mismo autor, que integra un conjunto de tecnicas propietarias etiquetadas como `supertern-v3.5`, `engram-v2`, `ws-loop` y cuantizacion `nvfp4`. El modelo esta orientado a razonamiento de dominio cientifico, generacion de codigo e instrucciones multi-turno.

El checkpoint base (v4, `alpha=0.40` Soup) se entreno mediante un ajuste fino supervisado con mascara solo en las respuestas del asistente y anclaje KL (`KL_BETA=0.50`) sobre un conjunto de datos llamado `Riemann-8K-SFT`, fusionado en FP32 con escala `alpha=0.40` sobre 566/566 tensores. El autor reporta mejoras sobre la version `v3` en GPQA-Diamond (+5,06 pp) y en el promedio macro de cinco benchmarks (+0,48 pp), con paridad en HumanEval.

Es relevante ahora porque combina un empaquetado BF16 completo (59,55 GB), una variante NVFP4 (23,38 GB) y una variante SuperTern-v3.5 (15,91 GB) que cabe en una unica RTX 3090 de 24 GB, junto con un bundle de servido con decodificacion especulativa (`dflash_drafter.pt`) y soporte K3 de lazo (`WS-Loop-K3`). La model card no detalla la arquitectura interna ni el tamano exacto de parametros; el identificador sugiere 30B, pero el recuento de parametros figura como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card; tags asociados `muse-glimmer`, `supertern-v3.5`, `engram-v2`, `ws-loop`) |
| Parametros totales | no disponible (el nombre indica 30B, pero el autor senala que el alcance del recuento de parametros es no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona un ajuste `Riemann-8K-SFT`, sin declarar ventana de contexto) |
| Tipos de cuantizacion | BF16 (59,55 GB), NVFP4 base `22,0 -> 23,38 GB` (coseno de pesos 0,9955), SuperTern-v3.5 `vq4d_256` (15,911 GB, coseno 0,9474) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 78,8 GB); bundle adicional con `kv_qat_fhead_sidecar.safetensors`, `v4_engram_l2_gate.safetensors` y `dflash_drafter.pt` |

## Arquitectura y entrenamiento

La model card disponible no describe en detalle la arquitectura del transformer ni su configuracion (numero de capas, dimension oculta, mecanismo de atencion). Si identifica componentes propietarios: un sistema `Engram v2` con una compuerta `HotSwapEngramGate` que en la version v4 se ha movido al `layer_idx=2` (antes del lazo) en lugar de `layer_idx=26`, y un soporte `WS-Loop-K3` (lazo de reutilizacion de pesos) cuyo funcionamiento no se detalla. Estos componentes sugieren una arquitectura modificada respecto a un transformer denso convencional.

El ajuste fino se realizo sobre el checkpoint `Temple-Medium-Muse-Glimmer-1.5-30B-Complete` aplicando un LoRA con mascara apenas en los turnos del asistente, anclaje KL (`KL_BETA=0.50`) y un conjunto SFT llamado `Riemann-8K-SFT`, fusionado en FP32 a escala de soup `alpha=0.40` (566/566 tensores actualizados). El autor verifica el resultado con evaluacion head-to-head en `lm_eval` servido en `vllm tp=2` sobre dos RTX 3090. Se reportan metricas de convergencia: NLL en `Riemann-8K-SFT` de 1,14773 a 1,06532 (reduccion de 0,08241; KL de test 0,22194), `dflash_drafter.pt` con MSE de 3,8176 a 3,2016, y una prueba de cordura de generacion greedy con 3 de 3 salidas etiquetadas con etiquetas think y 0 degeneraciones. La model card no reporta el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y ajuste a instrucciones: soporta `IFEval` estricto a nivel de prompt (27,73%) y suelto a nivel de instruccion (45,80%).
- Razonamiento cientifico y de dominio: evaluado en GPQA-Diamond (`50,51%` zero-shot).
- Generacion y understanding de codigo: `HumanEval pass@1` de `89,63%`.
- Razonamiento matematico elemental: `GSM8K` strict-match `92,27%`.
- Razonamiento de sentido comun: `ARC-Challenge` `63,65%`.
- Decodificacion especulativa: bundle con `dflash_drafter.pt` para acelerar la generacion.
- Soporte de lazo de reutilizacion (`WS-Loop-K3`) y de compuerta Engram v2 en capa 2.
- Modo de razonamiento: la model card verifica la emision de etiquetas think en generacion greedy (3/3).
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes: no disponible (no se menciona explicitamente).

## Casos de uso

- Razonamiento cientifico asistido en investigacion: el modelo obtiene 50,51% en GPQA-Diamond, por lo que es adecuado para preguntas de nivel de posgrado en fisica, quimica y biologia en un bucle de verificacion humana.
- Generacion de codigo en pipelines de desarrollo: con HumanEval pass@1 de 89,63%, puede actuar como asistente de autocompletado o de generacion de tests en un CI/CD con revision humana.
- Automatizacion de matematicas basicas en aplicaciones educativas: GSM8K al 92,27% permite construir tutores de paso a paso con validacion posterior de la respuesta.
- Cumplimiento de instrucciones complejas: IFEval al 27,73% estricto y 45,80% suelto lo situa como modelo aceptable para tareas de formateo condicionado, aunque con revision para produccion.
- Evaluacion comparativa de frameworks de servido: al incluir variants BF16, NVFP4 y SuperTern-v3.5, permite reproducir experimentos de servido en una o dos RTX 3090 usando `vllm tp=2`, util para benchmarking de cuantizacion.
- Aceleracion de inferencia mediante especulacion: el `dflash_drafter.pt` permite desplegar decodificacion especulativa sobre la variante BF16 o cuantizada, siendo un caso de estudio realista de optimizacion de latencia.
- Experimentacion con reutilizacion de lazos (`WS-Loop-K3`) y memoria externa Engram: el modelo sirve como referencia para estudiar el rendimiento marginal del componente Engram v2 al activarlo y desactivarlo.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (evaluacion `lm_eval`, `vllm tp=2`, doble RTX 3090, comparando `v3` en NVFP4 frente a `v4 alpha=0.40 Soup` en NVFP4):

| Benchmark | Antes (`v3` NVFP4) | Despues (`v4` NVFP4) | Delta |
|---|---:|---:|---:|
| GPQA-Diamond (`gpqa_diamond_zeroshot`) | 45,45% | 50,51% | +5,06 pp |
| HumanEval (`humaneval_instruct`, pass@1) | 89,63% | 89,63% | 0,00 pp |
| IFEval (prompt-level strict) | 27,36% | 27,73% | +0,37 pp |
| IFEval (inst-level loose) | 45,20% | 45,80% | +0,60 pp |
| GSM8K (strict-match) | 93,18% | 92,27% | -0,91 pp |
| ARC-Challenge | 65,78% | 63,65% | -2,13 pp |
| Promedio macro 5 benchmarks | 64,28% | 64,76% | +0,48 pp |

Metricas adicionales de convergencia del ajuste:

| Metrica | Antes (`v3`) | Despues (`v4`) |
|---|---:|---:|
| NLL en `Riemann-8K-SFT` (held-out) | 1,14773 | 1,06532 (`-0,08241`) |
| Engram v2 (NLL on vs off) | +0,21912 (regresion L26) | -0,00054 (L2, `-0,00075` vs shuffled) |
| `dflash_drafter.pt` hidden MSE | 3,8176 | 3,2016 |
| Talla BF16 Complete | 59,55 GB | 59,553 GB |
| Talla NVFP4A16 y coseno | 22,0 GB | 23,380 GB (`cos = 0,9955`, 416/416 linears) |
| SuperTern-v3.5 (`vq4d_256`) y coseno | v2 (`packed_5trit`) | 15,911 GB (`cos = 0,9474`) |

## Requisitos de hardware

- Variante BF16 completa: 59,55 GB, requiere al menos dos GPU de 40-80 GB para servido con `vllm tp=2` (el autor usa dos RTX 3090 para las pruebas, aunque 59,55 GB no cabe integro en 2 x 24 GB en BF16 sin offload).
- Variante NVFP4: 23,38 GB, apta para una GPU de 24 GB si el overhead de servido es pequeno; mas comodo en dos GPU de 24 GB en `tp=2`.
- Variante SuperTern-v3.5 (`vq4d_256`): 15,911 GB, cabe en 1x RTX 3090 (24 GB) segun el autor.
- GPU recomendadas: RTX 3090 (24 GB) para SuperTern-v3.5; par de RTX 3090 para NVFP4 y BF16 segun la model card. No se han publicado recomendaciones explicitas para A100, H100 ni RTX 4090.
- Opciones de despliegue: `vllm` con `tp=2` (utilizado en las evaluaciones); no se mencionan `llama.cpp`, Ollama ni TGI en la model card.
- Latencia y throughput estimados: no disponible; no se reportan numeros de tokens por segundo ni latencia por token.

## Comparativa con modelos similares

No se han publicado en la model card comparaciones con modelos externos de la misma categoria y tamano. Por tanto, la comparativa con alternativas concretas (por ejemplo, modelos densos de ~30B en licencia Apache 2.0) no esta disponible. Se puede usar como referencia la propia evolucion interna del proyecto:

| Modelo | Talla tras cuantizacion | GPQA-Diamond | HumanEval | Licencia |
|---|---:|---:|---:|---|
| `v3` NVFP4 | 22,0 GB | 45,45% | 89,63% | Apache 2.0 |
| `v4` alpha=0.40 NVFP4 | 23,38 GB | 50,51% | 89,63% | Apache 2.0 |
| `v4` SuperTern-v3.5 | 15,911 GB | no disponible | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- El repositorio pesa 78,8 GB, muy por encima de lo esperado para el checkpoint BF16 (59,55 GB), porque incluye multiples variantes, sidecars y el drafter. Conviene descargar solo los ficheros necesarios.
- El autor advierte que la variante etiquetada como "30B" no lleva recuento de parametros verificado; no se debe asumir VRAM ni latencia a partir del nombre.
- La model card no describe la arquitectura ni los datos de entrenamiento en el nivel habitual: no se especifica composicion del dataset, numero de tokens, ni ventana de contexto.
- Los resultados de benchmarks se reportan en NVFP4, no en BF16, y solo con `vllm tp=2`; el rendimiento en otros motores de inferencia podria diferir.
- Regresiones visibles respecto a `v3`: `GSM8K` cae 0,91 pp y `ARC-Challenge` cae 2,13 pp. El modelo apuesta por GPQA/IFEval/HumanEval en detrimento de estos dos benchmarks.
- La evaluacion de cordura con etiquetas think es limitada (3/3 muestras), lo que no descarta desviaciones de plantilla en otros prompts.
- Riesgo de alucinacion esperable en un modelo de lenguaje: no se han presentado evaluaciones especificas de factualidad ni de calibracion.
- Las pruebas son sobre 5 benchmarks reducidos; puede sobredimensionar la calidad real en dominios abiertos.
- Soporte multilingue, tool calling y capacidades de agentes no documentados: no hay garantia de que el modelo funcione para estos usos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar el comportamiento del modelo antes de pasar a produccion (especialmente por la advertencia de parametros no verificados y la ausencia de documentacion de datos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Neutrino
- Modelo base: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Complete
- No se han encontrado en la busqueda web otros enlaces relevantes (papers, blogs, repo, demos).
