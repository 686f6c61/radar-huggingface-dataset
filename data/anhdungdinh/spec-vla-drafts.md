# anhdungdinh/spec-vla-drafts

## Resumen

`anhdungdinh/spec-vla-drafts` es un repositorio de checkpoints de modelos borrador (draft models) disenados para decodificacion especulativa en modelos vision-language-action (VLA) orientados a conduccion autonoma. Los desarrollan Anh-Dung Dinh (UNSW Sydney), Simon Khan (Air Force Research Laboratory) y Flora D. Salim (UNSW Sydney), y se asocian al articulo arXiv:2606.31160, "VLAs Acceleration with Reasoning-Aware Speculative Decoding".

El repositorio no contiene modelos base completos, sino borradores DFlash (block-diffusion) y EAGLE-3 que aceleran el razonamiento chain-of-causation de modelos VLA objetivo como NVIDIA Alpamayo-R1 (10B), Alpamayo-R1.5 (10B), Alpamayo-2 Edge (2B, backbone Cosmos3-Edge), AutoVLA y ORION. La verificacion es greedy, por lo que el texto generado es identico al de la decodificacion autoregresiva del modelo objetivo.

Es relevante porque propone una via practica para reducir la latencia de inferencia en sistemas de conduccion autonoma que requieren razonamiento textual extenso antes de emitir una accion, manteniendo la fidelidad de salida. El repositorio ocupa 9,4 GB y contiene cinco checkpoints, uno por modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft models DFlash (block-diffusion) y EAGLE-3 sobre modelos VLA objetivo |
| Parametros totales | No disponible (depende del checkpoint; los objetivos van de 2B a 10B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other ("see-licence-of-each-target-model") |
| Formato de pesos | Checkpoints PyTorch `.pt` (diccionarios con `state_dict`, `mask_token_id`, `num_draft_layers`, `block_size`) |

## Arquitectura y entrenamiento

Los borradores son de dos familias: DFlash, un esquema de block-diffusion con bloques de 8 o 16 tokens y entre 2 y 4 capas de borrador, y EAGLE-3 (etiquetado en el repositorio, aunque la tabla de checkpoints publicada solo detalla variantes DFlash). Las variantes DFlash emplean FlatRoPE y, en la mayoria de los casos, AARL (un mecanismo de entrenamiento asociado al articulo). Cada checkpoint se empareja con un modelo objetivo concreto y se carga mediante `load_draft_checkpoint` en `alpamayo/src/alpamayo_r1/models/dflash_draft.py` (para R1 y R1.5) o `dflash_draft_cosmos3.py` (para Alpamayo-2 Edge).

El entrenamiento se realizo por SFT con distintas epocas y pasos segun el objetivo (por ejemplo, epoch 15 y paso 18750 para Alpamayo-R1; epoch 8 y paso 8250 para Alpamayo-R1.5; epoch 11 para Alpamayo-2 Edge; paso 2500 para AutoVLA). Los numeros de tokens aceptados por paso en held-out oscilan entre 2,74 y 6,66 segun objetivo y configuracion on/off. No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa con verificacion greedy: el texto producido es identico al de la decodificacion autoregresiva del modelo objetivo.
- Aceleracion del razonamiento chain-of-causation en modelos VLA de conduccion autonoma.
- Soporte de bloques de borrador de 8 y 16 tokens con 2 a 4 capas de borrador.
- Integracion con cinco modelos objetivo: Alpamayo-R1 (10B), Alpamayo-R1.5 (10B), Alpamayo-2 Edge (2B), AutoVLA y ORION.
- Variantes con FlatRoPE y AARL para mejorar la aceptacion de tokens.
- No es un modelo generativo autonomo: no genera texto por si solo, sino que propone tokens que el modelo objetivo verifica.
- Soporte de tool calling, agentes, multilingue, vision o audio: no disponible (depende del modelo objetivo, no del borrador).

## Casos de uso

- Aceleracion de inferencia en vehiculos autonomos: desplegar el borrador junto al VLA objetivo para reducir la latencia del razonamiento previo a la accion, manteniendo salidas identicas gracias a la verificacion greedy.
- Evaluacion de planificadores de conduccion en simulacion: usar los borradores para generar trazas de razonamiento mas rapidas en bucles de simulacion con muchos episodios.
- Investigacion en decodificacion especulativa: comparar DFlash con FlatRoPE y AARL frente a EAGLE-3 sobre los mismos objetivos y medir tokens aceptados por paso.
- Integracion en pipelines de conduccion con requisitos de tiempo real: los checkpoints se cargan automaticamente desde el repositorio de GitHub cuando falta el archivo local, lo que facilita el despliegue en entornos de investigacion.
- Benchmarking de modelos VLA: reproducir los experimentos del articulo arXiv:2606.31160 con los cinco checkpoints liberados y los manifiestos `MANIFEST_*.tsv` con md5.
- Prototipado de sistemas de razonamiento multimodal en automocion: emplear Alpamayo-2 Edge (2B) con su borrador DFlash L2 para pruebas en hardware mas modesto.

## Benchmarks y rendimiento

Los datos disponibles son tokens aceptados por paso en held-out para cada checkpoint liberado:

| Checkpoint | Objetivo | Borrador | Tokens aceptados / paso |
|---|---|---|---|
| `alpamayo_r1/dflash_L4_b16_flatrope_aarl_e15_s18750.pt` | Alpamayo-R1 (10B) | DFlash L4, bloque 16, FlatRoPE + AARL | test-on 5,03 / test-off 5,38 (SFT epoch 15: on 5,06 / off 5,31) |
| `alpamayo_r15/dflash_L4_b16_flatrope_aarl_e8_s8250_offshelf.pt` | Alpamayo-R1.5 (10B) | DFlash L4, bloque 16, FlatRoPE + AARL | test-off 6,66 (SFT epoch 8: on 5,80 / off 6,62) |
| `alpamayo2_edge/dflash_L2_b16_flatrope_sft_e11.pt` | Alpamayo-2 Edge (2B) | DFlash L2, bloque 16, FlatRoPE | test 5,64 / test-off 6,00 (clips de razonamiento) |
| `autovla/dflash_L3_b8_flatrope_aarl_s2500.pt` | AutoVLA | DFlash L3, bloque 8, FlatRoPE + AARL | test-off 2,74 (SFT: on 3,07 / off 2,73) |
| `orion/dflash_L4_b16_flatrope_aarl_final.pt` | ORION | DFlash L4, bloque 16, FlatRoPE + AARL | test-on 6,31 / test-off 4,04 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni latencias o throughput absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio completo ocupa 9,4 GB; cada checkpoint individual es una fraccion de ese total. Los modelos objetivo van de 2B (Alpamayo-2 Edge) a 10B (Alpamayo-R1 y R1.5), por lo que la VRAM dominante la determina el objetivo, no el borrador.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de los objetivos (2B a 10B), caben en GPUs de gama alta de consumo y en A100/H100; no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible como dato explicito; depende del modelo objetivo y de la cuantizacion aplicada.
- Opciones de despliegue: carga mediante PyTorch con los loaders del repositorio `cruiseresearchgroup/spec_reasoning_auto_driving` (`load_draft_checkpoint` en `dflash_draft.py` o `dflash_draft_cosmos3.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; solo se reportan tokens aceptados por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| spec-vla-drafts (DFlash / EAGLE-3) | Borrador de decodificacion especulativa para VLA | No disponible | No disponible | 2,74 a 6,66 tokens aceptados / paso en held-out | other (segun modelo objetivo) | Hugging Face (5 checkpoints) |
| EAGLE-3 (referencia) | Borrador de decodificacion especulativa | No disponible | No disponible | No disponible en la informacion | No disponible | No disponible |
| Alpamayo-R1 (objetivo) | VLA de conduccion | 10B | No disponible | No disponible | No disponible | Fuente original del modelo |
| Alpamayo-2 Edge (objetivo) | VLA de conduccion (backbone Cosmos3-Edge) | 2B | No disponible | No disponible | No disponible | Fuente original del modelo |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Los checkpoints son borradores: no funcionan sin el modelo objetivo correspondiente, que no se incluye en el repositorio.
- La licencia es "other" y remite a la licencia de cada modelo objetivo; es necesario revisar las condiciones de uso comercial de Alpamayo-R1, Alpamayo-R1.5, Alpamayo-2 Edge, AutoVLA y ORION antes de desplegar.
- Cada checkpoint esta emparejado con un objetivo concreto; usar un borrador con otro objetivo invalida la verificacion greedy y la equivalencia de salida.
- El numero de tokens aceptados por paso varia notablemente segun objetivo (de 2,74 en AutoVLA a 6,66 en Alpamayo-R1.5), lo que condiciona la ganancia real de velocidad.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto; estos aspectos dependen del modelo objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; se trata de un artefacto de investigacion reciente sin validacion comunitaria.
- No se especifican requisitos de hardware ni opciones de cuantizacion, lo que complica la planificacion de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/anhdungdinh/spec-vla-drafts
- Repositorio de codigo, recetas y evaluacion: https://github.com/cruiseresearchgroup/spec_reasoning_auto_driving
- Articulo: https://arxiv.org/abs/2606.31160 (arXiv:2606.31160)
- Checkpoints de referencia (CRUISEResearchGroup/ReasonSpec-VLA): https://huggingface.co/CRUISEResearchGroup/ReasonSpec-VLA
