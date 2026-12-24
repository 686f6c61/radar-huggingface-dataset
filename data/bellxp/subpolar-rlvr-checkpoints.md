# BellXP/SubPolar-RLVR-Checkpoints

## Resumen
SubPolar RLVR Checkpoints es un repositorio de 16 checkpoints en precision BF16 resultantes del entrenamiento con RLVR (reinforcement learning with verifiable rewards) sobre modelos Qwen3-4B-Base y Qwen3-8B-Base del autor BellXP. El repositorio forma parte del trabajo "SubPolar: Subspace Polar Optimization for Memory-Efficient Full-Parameter LLM Pretraining and Post-Training", que propone un metodo de optimizacion que entrena pesos nativos en BF16 sin el sobrecoste de adaptadores (el autor cifra en 0,0 % la penalizacion de adapter rollout en vLLM Punica y 0,00 % de deriva de merge).

Los checkpoints cubren dos regimenes: R1-Zero (RL puro desde el modelo base con Dr.GRPO, 300 pasos online sobre DAPO-Math-17k) y SFT-to-RLVR (ciclo completo de ajuste supervisado seguido de RLVR). El objetivo es hacer comparable el coste en memoria y el rendimiento de optimizadores propuestos (SubPolar, en rangos r=8 y r=64 con vocabulario 16 o 64) frente a LoRA, APOLLO, Muon y AdamW, midiendo en tareas de razonamiento matematico (MATH-500, AIME24, AIME25, AMC23 y OlympiadBench).

La relevancia practica del repositorio es doble: sirve como evidencia reproducible de la eficiencia de memoria del optimizador (37,72 MiB de estado frente a 30.689 MiB de AdamW FP32 en el caso 4B) y proporciona pesos finales utilizables en tareas de razonamiento matematico. La ventana de contexto y el tamaño completo de los parametros no se detallan en la model card, pero heredan lo provisto por la familia Qwen3-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador denso (familia Qwen3-Base), entrenado con optimizador SubPolar y RLVR/GRPO |
| Parametros totales | 4B y 8B segun checkpoint (base: Qwen3-4B-Base, Qwen3-8B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-Base) |
| Tipos de cuantizacion | No se distribuye cuantizado; los pesos se publican en BF16. Compatible con cuantizacion estándar de BF16 a 8-bit/4-bit mediante herramientas externas |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors BF16 (6 archivos por subcarpeta; sin `config.json` raíz en el repo multi-checkpoint) |

## Arquitectura y entrenamiento
El repositorio se compone de 16 checkpoints independientes (ninguno sustituye al modelo base completo para usos generales; son checkpoints de adaptacion tras RL/SFT). El metodo SubPolar utiliza una formulacion de optimizacion en subespacio polar: mantiene pesos nativos en BF16 y sustituye el estado del optimizador completo (AdamW/AdamW-8bit) o adaptadores LoRA por una representacion de estado reducida en rango (r=8 o r=64) y vocabulario (Voc16 o Voc64). Los datos presentados por el autor indican que el estado del optimizador en el caso 4B con r=8 cae a 37,72 MiB, frente a 30.689 MiB con AdamW FP32, con picos de memoria de entrenamiento de 35,24 GB frente a 75,30 GB.

El entrenamiento RLVR se realiza con Dr.GRPO, 300 pasos online sobre `BytedTsinghua-SIA/DAPO-Math-17k`, sobre dos puntos de partida: R1-Zero (directamente desde Qwen3-*-Base) y SFT-to-RLVR (con una fase SFT previa cuyos detalles de datos y duracion no estan disponibles en la model card). La evaluacion se realiza sistematicamente en configuracion dual de muestreo (T=0,6 top_p=0,95 y T=1,0 top_p=1,0) sobre MATH-500, AIME24, AIME25, AMC23 y OlympiadBench, reportando la media "Math-5". El autor indica que los checkpoints LoRA se exportan como BF16 fusionado (`model.safetensors`) para carga homogenea, y que los checkpoints SubPolar entrenan pesos BF16 nativos sin adaptadores.

## Capacidades
- Generacion de texto en ingles orientada a razonamiento matematico (cadenas de razonamiento tipo "thinking", implementadas mediante etiquetas think en los modelos base Qwen3).
- Resolucion de problemas matematicos de competicion (AIME24/25, AMC23, OlympiadBench) y aritmetica/razonamiento simbolico, con mejora sustancial sobre la base en MATH-500 (p. ej. 4B base 30,77 % a 37,82 % en Math-5 con Muon T=0,6; 8B base 37,75 % a 40,78 % con SubPolar r=64 T=0,6).
- Modo de muestreo controlado por temperatura/top_p con comportamiento medido en dos regimenes (T=0,6 y T=1,0), util para reproducir el protocolo experimental.
- No se documenta tool calling, function calling, soporte de agentes, vision, audio ni capacidades multilingues mas alla del ingles en la model card.
- Compatibilidad con `transformers` y `vllm` (perfil nativo BF16 sin adaptadores) y carga selectiva por subcarpeta mediante `snapshot_download` / `from_pretrained(subfolder=...)`.

## Casos de uso
- Evaluacion reproducible de optimizadores para LLM: el repositorio contiene 16 checkpoints con resultados pareados en cinco benchmarks y dos temperaturas, permitiendo comparar SubPolar frente a LoRA, APOLLO, Muon y AdamW en condiciones controladas; util para laboratorios que publican ablaciones de memoria de entrenamiento.
- Entrenamiento de razonamiento matematico con presupuesto de memoria reducido: sirve de referencia para diseñar pipelines RLVR en GPUs de gama alta single node (pico 35,24 GB en 4B y 43,60-43,93 GB en 8B con SubPolar), frente a los 75-84 GB de AdamW/AdamW-8bit.
- Generacion de explicaciones paso a paso para problemas de competicion: los checkpoints 8B R1-Zero alcanzan 76,70 % en MATH-500 con SubPolar r=64 a T=0,6, adecuado para prototipos de tutoria matematica en ingles.
- Investigacion sobre la relacion entre temperatura de muestreo y rendimiento en RLVR: el repositorio aporta datos emparejados (T=0,6 frente a T=1,0) que muestran caidas acusadas a T=1,0 en varios checkpoints (p. ej. SubPolar r=8 4B: 36,67 % a 8,15 %), util para diseñar estrategias de decodificacion.
- Integracion en pipelines de evaluacion con vLLM: al no requerir adaptadores Punica, los checkpoints se pueden servir directamente en BF16 con el motor de vLLM por ruta de subcarpeta.
- Reentrenamiento posterior con SFT o RLVR continuo: al conservarse pesos BF16 nativos y sin deriva de merge (0,00 % reportado), estos checkpoints sirven como inicializacion para nuevas rondas de post-entrenamiento sin necesidad de fusionar LoRA.

## Benchmarks y rendimiento

Los datos provienen de la model card (300 pasos de Dr.GRPO sobre DAPO-Math-17k). Se reporta la media Math-5 y el desglose MATH-500 / AIME24 / AIME25 / AMC23 / OlympiadBench.

| Checkpoint | Optimizador | T=0,6 Math-5 (%) | Desglose T=0,6 | T=1,0 Math-5 (%) | Desglose T=1,0 |
|---|---|---:|---|---:|---|
| qwen3-4b/r1-zero/muon/lr1e-6 | Muon BF16 | 37,82 | 74,95 / 13,33 / 11,67 / 50,78 / 38,39 | 22,86 | 46,30 / 6,67 / 5,83 / 33,44 / 22,07 |
| qwen3-4b/r1-zero/lora/r64/seed-1337 | LoRA r=64 | 36,79 | 73,65 / 11,25 / 11,67 / 49,38 / 37,98 | 20,10 | 42,05 / 5,83 / 4,17 / 27,81 / 20,66 |
| qwen3-4b/r1-zero/lora/r64/seed-1338 | LoRA r=64 | 35,63 | 72,55 / 10,62 / 9,58 / 48,91 / 36,50 | 13,60 | 31,30 / 3,54 / 1,87 / 18,28 / 13,02 |
| qwen3-4b/r1-zero/subpolar/r8/seed-1338 | SubPolar r8 Voc16 | 36,67 | 74,25 / 12,29 / 9,38 / 49,84 / 37,57 | 8,15 | 19,45 / 1,67 / 1,67 / 10,00 / 7,94 |
| qwen3-4b/r1-zero/subpolar/r8/seed-1339 | SubPolar r8 Voc16 | 36,67 | 73,80 / 11,46 / 11,46 / 49,06 / 37,57 | 7,42 | 18,65 / 0,83 / 0,63 / 9,22 / 7,75 |
| qwen3-4b/r1-zero/apollo/r64 | APOLLO r=64 | 36,13 | 73,65 / 11,46 / 9,38 / 49,06 / 37,09 | 9,28 | 20,20 / 2,71 / 2,71 / 11,56 / 9,20 |
| qwen3-4b/r1-zero/adamw/seed-1338 | AdamW FP32 | 36,05 | 73,25 / 12,29 / 8,75 / 48,91 / 37,05 | 10,22 | 23,60 / 1,46 / 2,50 / 13,75 / 9,79 |
| qwen3-4b/sft-to-rlvr/subpolar/r64-to-r8-lr1e-6 | SubPolar r64→r8 | 34,02 | 69,10 / 10,00 / 7,92 / 48,75 / 34,31 | 29,42 | 62,90 / 6,04 / 5,63 / 44,06 / 28,45 |
| qwen3-4b/sft-to-rlvr/subpolar/r64-to-r64-lr3e-6 | SubPolar r64→r64 | 32,71 | 68,10 / 10,21 / 7,71 / 43,91 / 33,61 | 9,93 | 26,50 / 0,63 / 0,21 / 13,91 / 8,38 |
| qwen3-4b/sft-to-rlvr/lora/r64 | LoRA r64 | 31,82 | 62,75 / 8,96 / 13,33 / 42,81 / 31,23 | 29,08 | 61,30 / 6,04 / 9,17 / 40,78 / 28,12 |
| qwen3-4b/sft-to-rlvr/adamw | AdamW | 31,69 | 64,30 / 9,79 / 7,92 / 44,06 / 32,38 | 28,71 | 58,25 / 7,08 / 8,13 / 39,06 / 31,01 |
| qwen3-8b/r1-zero/subpolar/r64 | SubPolar r64 Voc64 | 40,78 | 76,70 / 15,21 / 14,37 / 56,87 / 40,73 | 18,13 | 34,45 / 5,83 / 5,63 / 29,84 / 14,91 |
| qwen3-8b/r1-zero/lora/r64 | LoRA r=64 | 40,40 | 74,40 / 15,21 / 15,00 / 56,87 / 40,54 | 19,11 | 38,00 / 5,83 / 5,63 / 29,38 / 16,69 |
| qwen3-8b/r1-zero/subpolar/r8 | SubPolar r8 Voc16 | 40,03 | 75,90 / 14,79 / 12,50 / 57,03 / 39,91 | 10,23 | 18,90 / 3,33 / 3,12 / 18,59 / 7,20 |

Las baselines Step-0 aparecen en la model card: Qwen3-4B-Base 30,77 % en Math-5 a T=0,6 y Qwen3-8B-Base 37,75 % a T=0,6. El checkpoint `qwen3-8b/r1-zero/adamw/8bit` se lista pero su fila de resultados en la model card esta truncada en la informacion disponible ("10,21 / 5").

## Requisitos de hardware

| Checkpoint base | VRAM inferencia (BF16) | GPU recomendada | Consumer GPU |
|---|---|---|---|
| Qwen3-4B-Base (4B) | ~8-9 GB en BF16 (pesos + overhead de KV cache) | A100 40/80GB, H100, L40S | Si, cabe en RTX 4090 (24 GB) y en GPUs de 12-16 GB con cuantizacion |
| Qwen3-8B-Base (8B) | ~16-17 GB en BF16 | A100 40/80GB, H100 | Si, cabe en RTX 4090 (24 GB) con margen justo; en GPUs de 16 GB solo con cuantizacion |

- Los picos de memoria reportados corresponden al **entrenamiento** completo (con estado del optimizador y activaciones): 35,24 GB para SubPolar r=8 en 4B, 75,30 GB para AdamW FP32 en 4B, 43,60-43,93 GB para SubPolar en 8B y 83,86 GB para AdamW-8bit en 8B.
- Estado del optimizador: entre 37,72 MiB (SubPolar r=8 4B) y 30.689 MiB (AdamW FP32 4B); en 8B, 53,51 MiB (SubPolar r8) frente a 22.953,35 MiB (AdamW-8bit).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., subfolder=...)`, `vllm` con ruta local apuntando a la subcarpeta del checkpoint (requiere `snapshot_download` con patrones), y herramientas compatibles con safetensors BF16 (`llama.cpp`, Ollama y TGI) tras conversion o cuantizacion, aunque no se documentan recetas oficiales en la model card.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento matematico de referencia |
|---|---|---|---|---|---|
| SubPolar RLVR Checkpoints (Qwen3-Base + RLVR) | 4B / 8B | No disponible en la model card | Apache 2.0 | Hugging Face (16 checkpoints, 170,4 GB) | Math-5 37,82 % (4B, T=0,6) y 40,78 % (8B, T=0,6) |
| Qwen3-4B-Base (modelo base) | 4B | Definido por Qwen3-Base (no en esta ficha) | Apache 2.0 | Hugging Face | Math-5 30,77 % (Step-0, T=0,6) |
| Qwen3-8B-Base (modelo base) | 8B | Definido por Qwen3-Base (no en esta ficha) | Apache 2.0 | Hugging Face | Math-5 37,75 % (Step-0, T=0,6) |
| Checkpoints LoRA r=64 del mismo repo | 4B / 8B | No disponible en la model card | Apache 2.0 | Hugging Face (mismo repo) | Math-5 36,79 % (4B seed-1337) y 40,40 % (8B, T=0,6) |

Nota: las referencias comparables dentro del propio repositorio son los checkpoints LoRA, APOLLO, Muon y AdamW entrenados sobre los mismos datos y pasos. No se facilitan comparativas con otros modelos de terceros.

## Limitaciones y advertencias
- Sesgos: no se documenta analisis de sesgos; el modelo se entrena exclusivamente en ingles y sobre problemas matematicos (DAPO-Math-17k), por lo que el dominio fuera de matematicas puede degradarse.
- Alucinacion: los modelos Qwen3-Base y sus derivados pueden generar soluciones matematicas incorrectas con apariencia de plausibilidad; la evaluacion reporta resultados exactos en cinco benchmarks, pero no garantiza precision en produccion.
- Idioma: la model card declara solo `en`; no hay soporte multilingue verificado.
- Licencia: Apache 2.0 en el repo, pero el uso comercial debe respetar la licencia del modelo base Qwen3-Base y la de los pesos derivados.
- Caveat de carga: no existe `config.json` raiz en el repo multi-checkpoint; hay que cargar por subcarpeta. En vLLM es necesario descargar la subcarpeta con `snapshot_download` para obtener la ruta local valida.
- Caveat de decodificacion: los resultados muestran caidas severas de rendimiento a T=1,0 en varios checkpoints (por ejemplo 36,67 % → 8,15 % en SubPolar r8 4B), lo que indica sensibilidad a los parametros de muestreo y recomienda fijar T=0,6 y top_p=0,95 para reproducir el protocolo.
- Tamaño del repo: 170,4 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren todos los checkpoints.
- El checkpoint `qwen3-8b/r1-zero/adamw/8bit` no tiene resultado completo visible en la model card, por lo que no debe usarse como referencia cuantitativa.
- Los checkpoints son resultados de investigacion de una campana de 300 pasos; no se documenta validacion fuera del dominio matematico.

## Enlaces
- Hugging Face (checkpoints RLVR): https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
- Coleccion SubPolar en Hugging Face: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- Repositorio GitHub: https://github.com/BellXP/subpolar
- Preprint (PDF): https://github.com/BellXP/subpolar/blob/main/docs/assets/SubPolar_preprint.pdf
- Logs de la campana (dataset): https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints de pretrain (34 modelos): https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Checkpoints SFT (18 modelos): https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
