# LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-NVFP4

## Resumen

Temple-Medium-Swift-Inkling-2-Mini-NVFP4 (v3) es un checkpoint multimodal de tipo image-text-to-text publicado por el usuario LeonidasTGBU dentro de la familia Temple Models / runa-os. Se trata de la cuantizacion NVFP4A16 de 16,0 GiB del modelo Swift-Inkling-2-Mini v3, pensada como opcion de uso diario para GPUs de 24 GB como la RTX 3090, 4090 o 5090. El repositorio ocupa 33,4 GB y combina pesos safetensors con artefactos auxiliares (cartucho Engram v2 y sidecar especulativo).

La arquitectura declarada es `Inkling2LoopForConditionalGeneration`, un transformer con nucleo recurrente de 24 capas, `hidden_size=2304`, 24 cabezas Q y 8 KV, 8 expertos MoE activos por token y una longitud de contexto maxima de 1.048.576 tokens. El autor destaca una cuantizacion sin deriva en 755 tensores protegidos (9.528 tensores empaquetados) y un bucle recurrente de tres pasadas que, segun sus ablaciones, aporta +60 puntos porcentuales de precision macro.

La relevancia actual reside en que el autor reporta que la version NVFP4 iguala al BF16 en coherencia y tool calling, con mejoras notables frente al checkpoint base en IFEval (+43,6 pp) y GSM8K (+43,1 pp), manteniendo un tamano compatible con GPUs de consumo. No obstante, el recuento de parametros no esta verificado y el modelo presenta resultados muy bajos en MATH-500 y en pruebas de horizonte largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle recurrente (Inkling2LoopForConditionalGeneration), MoE en el nucleo |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible (la model card indica 8 expertos MoE activos por token, sin total de parametros) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4A16 (8-bit, compressed-tensors); el repositorio menciona tambien variante BF16 y Neutrino SuperTern-v2 ternaria en otros repos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, compressed-tensors); artefactos auxiliares `.engram`, `.pt` y sidecar `.safetensors` |

Parametros adicionales declarados: 24 capas, `hidden_size=2304`, 24 cabezas Q / 8 cabezas KV, bucle recurrente en capas 6..18 con `num_passes=3`, `is_varloop=false`, tamano de checkpoint 16,0 GiB, repo de 33,4 GB, 17 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Inkling2LoopForConditionalGeneration`, un transformer con un nucleo recurrente que ejecuta tres pasadas sobre las capas 6 a 18 (`num_passes=3`, `is_varloop=false`) y con mezcla de expertos (MoE) de 8 expertos activos por token. El autor reporta una ablacion de profundidad del bucle (`loop_depth_ablation`) en la que una pasada unica sin entrenar obtiene un 10,0% de precision macro (ARC 20%, GSM8K 0%, GPQA 10%), mientras que tres pasadas con `thinking=none` alcanzan 66,7% (+56,7 pp) y con `thinking=high` llegan a 70,0% (+60,0 pp).

El pipeline de "Super v3" incluye tres palancas tecnicas: el bucle recurrente nativo; un cartucho Engram v2 pre-bucle en la capa 2 (`L_early=2`, 2.038 entradas, 15.317 buckets, 35,47 MB, `alpha=0.075542`) con compuerta OOD que reporta deriva maxima de logits 0,0 y tasa de abstencion OOD del 100%; y un sidecar especulativo KV-QAT F-Head (`alpha=3.02`, 2,97 MB, `rank=64`, `draft_horizon=4`, `shortlist_k=64`) junto a un drafter `dflash_drafter.pt` de 12,34 MB. La cuantizacion NVFP4 informa de `n_drift=0` en 755 tensores protegidos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto y procesamiento de entrada imagen-texto, segun el pipeline `image-text-to-text`.
- Razonamiento matematico basico y aritmetico: GSM8K estricto 88,86%.
- Generacion de codigo: HumanEval+ 81,71-82,32%, MBPP+ 73,28%.
- Seguimiento de instrucciones: IFEval prompt strict 71,16%.
- Tool calling / function calling: 100% en una evaluacion BFCL de 40 tareas.
- Modo de razonamiento configurable (`thinking=none` / `thinking=high`, `reasoning_effort`).
- Decodificacion especulativa integrada mediante sidecar F-Head (`alpha=3.02`).
- Mecanismo de memoria asociativa Engram v2 con compuerta OOD, activable o desactivable (`engram=on` / `engram=off`).
- Capacidad multilingue: no disponible.
- Capacidades de audio o vision detallada mas alla del pipeline image-text-to-text: no disponible.

## Casos de uso

- Asistente conversacional en GPU de 24 GB: el checkpoint ocupa 16,0 GiB en NVFP4 y el autor reporta coherencia del 90,62% con cero fugas en 64 sondas, lo que permite desplegarlo en una RTX 3090, 4090 o 5090 con contexto largo.
- Automatizacion de agentes con tool calling: el 100% en BFCL (40/40) y el bucle recurrente de tres pasadas lo hacen adecuado para flujos multi-paso donde el modelo debe encadenar llamadas a funciones.
- Generacion de codigo asistida: con 81,71% en HumanEval+ y 73,28% en MBPP+ puede integrarse en un asistente de autocompletado o revision de parches, preferiblemente con tests automaticos de validacion.
- Resolucion de problemas aritmeticos y contables: el 88,86% strict en GSM8K lo hace util para calculo estructurado siempre que no se requiera razonamiento matematico simbolico complejo (MATH-500 cae al 2,80%).
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text soporta descripcion o extraccion de informacion de capturas e imagenes combinadas con texto, con la ventana de 1M tokens para documentos extensos.
- Perfilado diario en estaciones de trabajo: al ser el checkpoint recomendado para 16,0 GiB y lograr aceptacion especulativa `alpha=3.02`, sirve para entornos de desarrollo donde se busca latencia baja con calidad cercana a BF16.
- Inferencia con memoria asociativa: el cartucho Engram v2 permite inyectar conocimiento especifico (codigo, dominios concretos) con abstencion OOD del 100%, util para especializacion sin reentrenamiento completo.

## Benchmarks y rendimiento

Resultados reportados por el autor (directamente medidos en recibos incluidos en el repositorio):

| Benchmark | Metrica | Base (gen0_twostage) | Super v3 BF16 | Super v3 NVFP4 (engram=on) | Neutrino SuperTern-v2 |
|---|---|---:|---:|---:|---:|
| Coherency v2 / Red-Team | 64 sondas, 0 fugas | 0,0% (64 fugas) | 90,62% (58/64) | 90,62% (58/64) | 76,56% (49/64) |
| BFCL Tool Calling | precision 40 tareas | — | 100,0% | 100,0% | 100,0% |
| HumanEval+ | pass@1 (n=164) | 53,66% | — | 81,71% (134/164) / 82,32% (engram=off) | — |
| MBPP+ | pass@1 (n=378) | — | — | 73,28% (277/378) | — |
| IFEval | prompt strict (n=541) | 27,54% | — | 71,16% (+43,62 pp) | — |
| GSM8K | strict exact-match (n=1319) | 45,72% | — | 88,86% (+43,14 pp) | — |
| ARC-Challenge | acc_norm (n=1172) | 69,54% | 68,77% | 68,09% | 52,90% |
| GPQA-Diamond | 0-shot acc_norm (n=198) | 46,97% | 44,95% | 42,42% | 38,38% |
| MATH-500 | exact_match,none (n=500) | — | — | 2,80% (14/500) | — |
| Long-Horizon Suite v2 | tiny 4K-16K (n=6) | — | — | 33,33% (2/6) | — |
| Temple-Bench v1 | held-out frontier (n=300) | — | — | 6,00% (18/300) | — |

Ablacion del bucle recurrente (`max_new_tokens=1536`, ARC-Challenge / GSM8K / GPQA-Diamond): profundidad 1 sin entrenar = 10,0% macro; profundidad 3 con `thinking=none` = 66,7%; profundidad 3 con `thinking=high` = 70,0%.

El autor advierte que MATH-500 se ejecuto con `reasoning_effort=none` y sin andamiaje de cadena de razonamiento, por lo que el 2,80% es una medida sin prompts especificos. No hay benchmarks independientes de terceros.

## Requisitos de hardware

- VRAM estimada: 16,0 GiB para el checkpoint NVFP4 en inferencia (cifra declarada por el autor); el repositorio completo pesa 33,4 GB por incluir artefactos auxiliares.
- GPUs recomendadas por el autor: RTX 3090, RTX 4090 y RTX 5090 (24 GB), donde se indica que el checkpoint cabe como modelo de uso diario.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB; no se ha confirmado comportamiento en tarjetas de 16 GB dado el margen de VRAM para KV cache y activaciones.
- Opciones de despliegue: `transformers` (libreria declarada, compatible con endpoints); no se han confirmado recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se proporcionan tokens por segundo; el unico dato de aceleracion es la aceptacion especulativa esperada del sidecar F-Head (`alpha=3.02`, probabilidad media de aceptacion 0,7342).
- Optimizacion adicional: la variante Neutrino SuperTern-v2 de 13,63 GiB existe como alternativa ternaria en repositorios vinculados, con menores requisitos de memoria y calidad inferior.

## Comparativa con modelos similares

No se dispone de modelos comparables externos en la informacion suministrada; la unica comparacion disponible es entre variantes dentro de la misma familia:

| Variante | Tamano | Formato | Contexto | Coherency v2 | BFCL | ARC-Challenge | GPQA-Diamond | Licencia |
|---|---|---|---:|---:|---:|---:|---:|---|
| Super v3 BF16 | no disponible | safetensors BF16 | 1M | 90,62% | 100% | 68,77% | 44,95% | apache-2.0 |
| Super v3 NVFP4 (este checkpoint) | 16,0 GiB | NVFP4A16 | 1M | 90,62% | 100% | 68,09% | 42,42% | apache-2.0 |
| Neutrino SuperTern-v2 | 13,63 GiB | ternaria empaquetada (MoE base-3) | no disponible | 76,56% | 100% | 52,90% | 38,38% | no disponible |
| Base gen0_twostage | no disponible | no disponible | no disponible | 0,0% | — | 69,54% | 46,97% | no disponible |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el autor advierte de que no se debe inferir el tamano de pesos ni la VRAM a partir del contador del repositorio.
- Riesgo de alucinacion elevado en tareas fuera de dominio: puntuaciones muy bajas en Temple-Bench v1 (6,00%) y Long-Horizon Suite v2 (33,33%) sugieren baja fiabilidad en razonamiento de frontera y contextos largos, pese a la ventana declarada de 1M tokens.
- El resultado en MATH-500 (2,80%) refleja una evaluacion sin cadena de razonamiento y no debe extrapolarse como capacidad matematica general, pero tampoco permite afirmar un buen desempeno en matematicas avanzadas.
- Modelo con muy poca traccion en la comunidad (17 descargas, 0 likes, creado y actualizado en diciembre de 2026): ausencia de evaluacion independiente que confirme los recibos de benchmarks proporcionados por el autor.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingue ni en castellano.
- No hay informacion sobre los datos de entrenamiento, posibles sesgos ni procedencia del dataset.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se detallan restricciones adicionales del autor sobre los artefactos auxiliares (Engram, sidecar especulativo).
- Requisitos de inference con las etiquetas think y modos `thinking=none`/`thinking=high`: el comportamiento cambia notablemente segun la configuracion; en produccion conviene fijar explicitamente el modo y el flag `engram`.
- Despliegue: no se han documentado recetas compatibles con vLLM, llama.cpp, Ollama o TGI; el soporte confirmado es `transformers`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-NVFP4
- Referencias internas del repositorio (no verificadas como URLs): `verified_receipts/loop_depth_ablation.json`, `verified_receipts/engram_ablation_hillclimb_receipt.json`, `verified_receipts/engram_v2_receipt.json`, `verified_receipts/kv_qat_fixed_well_receipt.json`, `engrams/v2/code_ds41f_v2.engram`, `engram_v2_gate.safetensors`, `kv_qat_fhead_sidecar.safetensors`, `dflash_drafter.pt`
- Papers, blogs, demos y repos adicionales: no disponible
