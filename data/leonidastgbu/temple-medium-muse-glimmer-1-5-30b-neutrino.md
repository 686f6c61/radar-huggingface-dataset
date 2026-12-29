# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Neutrino

## Resumen

Temple-Medium-Muse-Glimmer-1.5-30B-Neutrino es un checkpoint de la familia Muse-Glimmer 1.5 (30 000 millones de parametros, segun la nomenclatura del autor) publicado por LeonidasTGBU bajo licencia Apache 2.0. Se trata de una variante cuantizada en 8 bits del modelo Temple-Medium-Muse-Glimmer-1.5-30B-Complete, empaquetada en el formato propietario SuperTern-v3.5 `vq4d_256` (cuantizacion vectorial 4D con 256 centroides y transformada de Hadamard de 128) para caber en una unica GPU de 24 GB. El repo ocupa 16,4 GB y el peso empaquetado declarado es de 15,91 GB.

La version descrita en la model card es la v4, un "soup" con factor `alpha=0.40` construido sobre el checkpoint v3 y ajustado con un LoRA SFT (`Riemann-8K-SFT`) fusionado en FP32 sobre los 566 tensores del modelo. El autor reporta un incremento de +5,06 pp en GPQA-Diamond (de 45,45 % a 50,51 %), paridad exacta en HumanEval (89,63 %) y una macro media de cinco benchmarks de 64,76 % (+0,48 pp respecto a v3). Es un modelo de investigacion de autor individual, con cero descargas y cero likes en el momento de redactar la ficha.

Su relevancia es limitada pero tecnica: ejemplifica una cadena de cuantizacion agresiva (BF16 -> NVFP4 -> QAT -> SuperTern 4D-VQ) con verificacion de coseno de pesos, un "Engram" de memoria externa con compuerta `HotSwapEngramGate` y un borrador de decodificacion especulativa (`dflash_drafter.pt`). No hay documentacion independiente que valide estas afirmaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse-Glimmer 1.5); sin detalles de capas, atencion ni dimensiones publicados |
| Parametros totales | 30B segun la nomenclatura del nombre del modelo (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (59,553 GB), NVFP4A16 (23,380 GB, coseno de pesos 0,9955), SuperTern-v3.5 `vq4d_256` (15,911 GB, coseno de pesos 0,9474); 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (variante empaquetada `vq4d_256`); sidecars: `kv_qat_fhead_sidecar.safetensors`, `v4_engram_l2_gate.safetensors`, `dflash_drafter.pt` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura base del transformer (cabezas, capas, atencion, contexto). Lo que si describe es la cadena de modificaciones propias: un LoRA SFT denominado `Riemann-8K-SFT`, con mascara solo sobre el turno del asistente y anclaje KL (`KL_BETA=0.50`), fusionado en FP32 con escala de soup `alpha=0.40` sobre 566/566 tensores. El autor reporta una NLL en el conjunto de test de Riemann-8K-SFT que baja de 1,14773 a 1,06532 (`true_test_kl = 0,22194`).

Ademas incorpora un modulo "Engram v2" de memoria externa con compuerta `HotSwapEngramGate`, reubicada de `layer_idx=26` (donde la v3 mostraba una regresion de +0,219 NLL) a `layer_idx=2` antes del bucle de capas; sobre 1211 aciertos de cartucho la NLL pasa a ser estrictamente positiva (`1,38574 < 1,38628 off < 1,38649 shuffled`). Tambien se menciona soporte `WS-Loop-K3` y un borrador de decodificacion especulativa `dflash_drafter.pt` con MSE reducido de 3,8176 a 3,2016. Las etiquetas think aparecen en la evaluacion de "greedy sanity" (3/3 frente a 0/3 degenerados). No se indican el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento de opcion multiple (GPQA-Diamond).
- Generacion de codigo en formato instruccion (HumanEval, pass@1 de 89,63 % reportado por el autor).
- Seguimiento de instrucciones formateadas (IFEval strict e inst-level loose).
- Razonamiento aritmetico de varios pasos (GSM8K strict-match de 92,27 % reportado).
- Modo de razonamiento con etiquetas think, con sanity check de plantilla en 3/3.
- Memoria externa mediante "Engram v2" activable o desactivable por compuerta.
- Decodificacion especulativa con borrador `dflash_drafter.pt`.
- Tool calling, capacidades de agente, vision, audio y soporte multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion experimental de cuantizacion 4D-VQ: el checkpoint SuperTern-v3.5 `vq4d_256` sirve como caso de estudio para medir la perdida de calidad a coseno de pesos 0,9474 frente al BF16 de 59,553 GB.
- Inferencia en una unica RTX 3090 de 24 GB: el empaquetado de 15,911 GB deja margen para la cache KV y permite ejecutar un modelo de 30B en una GPU consumer de gama alta.
- Investigacion sobre decodificacion especulativa: el par compuesto por el modelo y `dflash_drafter.pt` (MSE 3,2016) permite medir aceleracion de throughput y tasa de aceptacion de tokens.
- Investigacion sobre memoria externa: `HotSwapEngramGate` con `v4_engram_l2_gate.safetensors` permite activar o desactivar cartuchos de conocimiento y medir el delta de NLL sobre conjuntos de codigo.
- Punto de partida para fine-tuning con LoRA: licencia Apache 2.0 y pesos safetensors permiten continuar el ajuste sobre tareas de razonamiento o codigo propias.
- Replicacion de benchmarks: la model card detalla el protocolo (`lm_eval`, `vllm tp=2` sobre dos RTX 3090) y los comandos de tarea, lo que facilita reproducir GPQA-Diamond, HumanEval, IFEval, GSM8K y ARC-Challenge.

## Benchmarks y rendimiento

Resultados reportados por el autor con `lm_eval`, `vllm tp=2` y dos RTX 3090, comparando v3 NVFP4 frente a v4 alpha=0.40 soup NVFP4:

| Benchmark | v3 NVFP4 | v4 NVFP4 | Delta |
|---|---:|---:|---:|
| GPQA-Diamond (`gpqa_diamond_zeroshot`) | 45,45 % | 50,51 % | +5,06 pp |
| HumanEval (`humaneval_instruct`, pass@1) | 89,63 % | 89,63 % | 0,00 pp |
| IFEval strict (prompt-level) | 27,36 % | 27,73 % | +0,37 pp |
| IFEval loose (inst-level) | 45,20 % | 45,80 % | +0,60 pp |
| GSM8K strict-match | 93,18 % | 92,27 % | -0,91 pp |
| ARC-Challenge | 65,78 % | 63,65 % | -2,13 pp |
| Macro media de 5 benchmarks | 64,28 % | 64,76 % | +0,48 pp |

Metricas de verificacion a nivel de palanca (autor):

| Metrica | v3 | v4 |
|---|---:|---:|
| NLL en held-out Riemann-8K-SFT | 1,14773 | 1,06532 |
| Engram v2 (on vs off) | +0,21912 (regresion en L26) | -0,00054 (L2) |
| `dflash_drafter.pt` MSE oculto | 3,8176 | 3,2016 |
| Tamano BF16 | 59,55 GB | 59,553 GB |
| Cos de pesos NVFP4A16 | no disponible | 0,9955 |
| Cos de pesos SuperTern-v3.5 | no disponible | 0,9474 |

No hay resultados publicados por terceros ni comparacion con modelos externos a la familia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta que la variante SuperTern-v3.5 de 15,911 GB cabe en una unica RTX 3090 de 24 GB y que la NVFP4 de 23,380 GB se sirve con `vllm tp=2`, es decir, repartida en dos GPU.
- GPU recomendadas: 1x RTX 3090 (24 GB) para SuperTern-v3.5; 2x RTX 3090 para NVFP4 con tensor parallel 2, segun el protocolo de evaluacion del autor.
- Cabida en GPU consumer: si, en RTX 3090 de 24 GB con la variante `vq4d_256`; no cabria en GPU de 16 GB sin cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM (`tp=2`) es la unica verificada en la model card; llama.cpp, Ollama y TGI no estan documentados para este formato propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Temple-Medium-Muse-Glimmer-1.5-30B-Neutrino | 30B (sin verificar) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Variante cuantizada 4D-VQ de 15,911 GB |
| Temple-Medium-Muse-Glimmer-1.5-30B-Complete | 30B (sin verificar) | no disponible | no disponible en la informacion | Hugging Face (modelo base) | BF16 de 59,553 GB, referencia de calidad |
| Otros modelos abiertos de ~30B | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion de la ficha |

## Limitaciones y advertencias

- Modelo de autor individual sin revision por pares: todas las metricas de la model card son autodeclaradas y no hay evaluaciones independientes.
- 0 descargas y 0 likes en el momento de la ficha: sin evidencia de uso en produccion ni comunidad de validacion.
- La cuantizacion SuperTern-v3.5 `vq4d_256` degrada el coseno de pesos del modelo BF16 al 0,9474, con perdida de calidad no cuantificada en benchmarks publicados.
- Regresiones no resueltas: -2,13 pp en ARC-Challenge y -0,91 pp en GSM8K frente a la version v3.
- IFEval strict de 27,73 %: muy bajo, lo que sugiere poca fiabilidad en el seguimiento estricto de formatos de instruccion.
- La model card no documenta sesgos, datos de entrenamiento, idiomas soportados ni longitud de contexto; cualquier despliegue en un caso sensible exige evaluacion propia.
- Riesgo de alucinacion no medido: no hay evaluaciones de fidelidad, calibracion ni refusal.
- Licencia Apache 2.0: permite uso comercial, pero el formato de cuantizacion propietario y la ausencia de documentacion de arquitectura dificultan verificar procedencia y reproducibilidad.
- El recuento de parametros del nombre (30B) esta explicitamente sin verificar y no debe usarse para inferir el tamano real de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Neutrino
- Modelo base: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Complete
- Recibos citados en la model card (archivos del repo): `glimmer_v4_templehorse_receipt.json`, `glimmer_v4_soup040_receipt.json`, `v4_s1c_s2_receipt.json`, `glimmer_v4_lever5_receipt.json`
- Ficheros auxiliares citados: `kv_qat_fhead_sidecar.safetensors`, `dflash_drafter.pt`, `v4_engram_l2_gate.safetensors`
- Paper, blog, repositorio de codigo y demo: no disponibles.
