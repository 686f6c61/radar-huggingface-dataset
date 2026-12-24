# BellXP/SubPolar-SFT-Checkpoints

## Resumen

SubPolar-SFT-Checkpoints es un repositorio de 18 checkpoints de ajuste fino supervisado (SFT) en BF16 publicados por BellXP, que acompañan al articulo "SubPolar: Subspace Polar Optimization for Memory-Efficient Full-Parameter LLM Pretraining and Post-Training". Los checkpoints cubren tres modelos base: Qwen3-4B-Base, Qwen3-8B-Base y Llama-3.1-8B, y se entrenaron sobre los conjuntos OpenThoughts-114k (razonamiento long-CoT) y Tulu-3 (instrucciones generales), con 1.000 pasos, batch global de 64 y longitud de secuencia de 2.048 tokens.

El objetivo del proyecto es demostrar que un optimizador basado en subespacios (SubPolar) reduce de forma drastica el estado del optimizador (por ejemplo, 373,51 MiB frente a 62.490,35 MiB de AdamW en Qwen3-8B) y la VRAM maxima durante el entrenamiento, manteniendo calidad comparable o superior en tareas de matematicas (MATH-500, AIME24/25, AMC23, Olympiad) e instrucciones generales (MMLU, IFEval, GSM8K). El repositorio incluye tambien lineas base con LoRA mergeado, AdamW, Muon y APOLLO para comparacion directa.

Es relevante ahora porque permite reproducir ajuste fino de parametros completos en GPUs de gama alta pero no extremas (por ejemplo, 22-23 GB de VRAM pico en Qwen3-8B con SubPolar r=8/r=64), y porque publica todos los checkpoints intermedios junto con los logs de la campana experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base Qwen3-4B-Base, Qwen3-8B-Base y Llama-3.1-8B), checkpoints CausalLM en BF16 |
| Parametros totales | 4B (Qwen3-4B), 8B (Qwen3-8B), 8B (Llama-3.1-8B); repositorio completo: 108 archivos, 243,9 GB (227,34 GiB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card; el entrenamiento SFT uso secuencia L=2048 y la evaluacion con vLLM max_tokens=3072 |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16 sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 para los 15 checkpoints Qwen3-4B y Qwen3-8B; Meta Llama 3.1 Community License Agreement para los 3 checkpoints derivados de Llama-3.1-8B |
| Formato de pesos | Safetensors (BF16), cargables con transformers; subcarpetas compatibles con vLLM mediante snapshot_download |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre transformers causales estandar (Qwen3 y Llama 3.1). El ajuste fino es de parametros completos usando SubPolar, un optimizador que proyecta las actualizaciones en un subespacio de rango reducido (configuraciones r=8 con vocabulario de subespacio Voc16, y r=64 con Voc64), con actualizaciones asincronas y learning rate 5e-5. Se comparan contra lineas base: LoRA r=64 con PEFT mergeado a BF16, AdamW en FP32 (lr 2e-5), Muon en BF16 (lr 3e-5) y APOLLO r=64 (lr 1e-4).

Los datos de SFT son OpenThoughts-114k, orientado a razonamiento long chain-of-thought con datos matematicos, y allenai/tulu-3-sft-mixture, orientado a instrucciones generales. El protocolo comun es 1.000 pasos, batch global de 64 y secuencia de 2.048 tokens. En los checkpoints Qwen3 aparecen referencias a "Voc64/Voc16" y a estado asincrono del optimizador, que son la innovacion tecnica central: reducir el estado del optimizador y la VRAM pico (de 105,83 GB en AdamW a 23,15-23,48 GB con SubPolar r=8/r=64 en Qwen3-8B). No se especifica en la informacion disponible si hubo RLHF, DPO o etapas posteriores de RL; el repositorio indica que existen checkpoints separados de RLVR y de pretraining en otras colecciones del mismo autor.

## Capacidades

- Generacion de texto autoregresiva en ingles con transformers y vLLM.
- Razonamiento matematico de cadena larga (long-CoT): en Qwen3-8B con SubPolar r=8 alcanza 78,95 en MATH-500, 15,62 en AIME24, 17,50 en AIME25, 57,03 en AMC23 y 42,54 en Olympiad.
- Instrucciones generales y seguimiento estricto de formato: 60,34 de media General-3 en Qwen3-4B con SubPolar r=8 (MMLU 72,97, IFEval 30,50, GSM8K 77,56).
- Resolucion de problemas tipo GSM8K con evaluacion 5-shot.
- Capacidad de adaptacion por subespacio que permite entrenamiento de parametros completos con estado del optimizador reducido (hasta 167 veces menos que AdamW en Qwen3-8B).
- Compatibilidad con vLLM y endpoints compatibles, segun los tags del repositorio.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de investigacion en optimizacion de memoria: permite comparar SubPolar frente a AdamW, LoRA, Muon y APOLLO con checkpoints ya entrenados y metricas publicadas, sin necesidad de reentrenar.
- Ajuste fino de parametros completos en GPUs de 24 GB: el pico de VRAM registrado (15,89 GB en Qwen3-4B y 23,15-23,48 GB en Qwen3-8B con SubPolar) permite ejecutar SFT de 8B en una RTX 4090 o A6000, algo inviable con AdamW (105,83 GB pico).
- Despliegue de tutores matematicos: los checkpoints Qwen3-8B con SubPolar r=8 superan el 78% en MATH-500 y pueden servir como nucleo de un asistente de resolucion de problemas paso a paso con vLLM.
- Evaluacion de seguimiento de instrucciones en pipelines de datos sinteticos: el checkpoint qwen3-4b/tulu-3/subpolar/r8 obtiene 30,50 en IFEval estricto, util para generar y filtrar respuestas con formato controlado.
- Linea base para experimentos de eficiencia de optimizadores: los checkpoints AdamW, Muon y LoRA mergeados permiten establecer comparativas controladas con el mismo protocolo (1.000 pasos, batch 64, L=2048).
- Investigacion sobre estabilidad de seeds: hay tres seeds SubPolar r=64 para Qwen3-4B en OpenThoughts-114k (Math-5 entre 26,46 y 33,79), lo que permite estudiar varianza entre ejecuciones.
- Generacion de respuestas con razonamiento extenso en ingles: util para tareas donde se requiere una traza de razonamiento antes de la respuesta final, con max_tokens de 3.072 en evaluacion.

## Benchmarks y rendimiento

Resultados de la model card en evaluacion con vLLM (T=0,6, top_p=0,95, max_tokens=3072) para los checkpoints de OpenThoughts-114k:

| Checkpoint (subconjunto) | Base | Optimizador | Estado opt. (MiB) | VRAM pico (GB) | Math-5 (%) | MATH-500 | AIME24 | AIME25 | AMC23 | Olympiad |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| qwen3-4b/.../subpolar/r64/seed-1337 | Qwen3-4B-Base | SubPolar r=64 | 272,42 | 16,14 | 33,67 | 68,50 | 10,42 | 10,62 | 44,84 | 33,98 |
| qwen3-4b/.../subpolar/r64/seed-1338 | Qwen3-4B-Base | SubPolar r=64 | 272,42 | 16,14 | 26,46 | 59,60 | 5,63 | 6,46 | 35,47 | 25,15 |
| qwen3-4b/.../subpolar/r64/seed-1339 | Qwen3-4B-Base | SubPolar r=64 | 272,42 | 16,14 | 33,79 | 67,55 | 11,25 | 12,08 | 46,72 | 31,34 |
| qwen3-4b/.../lora/r64 | Qwen3-4B-Base | LoRA r=64 mergeado | 1.008,00 | 18,43 | 31,59 | 64,25 | 9,58 | 13,75 | 40,78 | 29,60 |
| qwen3-4b/.../adamw | Qwen3-4B-Base | AdamW FP32 | 30.689,00 | 55,95 | 27,70 | 55,65 | 8,75 | 5,00 | 41,88 | 27,23 |
| llama3.1-8b/.../subpolar/r64 | Llama-3.1-8B | SubPolar r=64 | 354,40 | 22,29 | 6,60 | 18,25 | 1,46 | 0,00 | 9,06 | 4,23 |
| qwen3-8b/.../apollo/r64 | Qwen3-8B-Base | APOLLO r=64 | 10.632,35 | 51,45 | 42,37 | 78,05 | 16,46 | 14,17 | 59,22 | 43,95 |
| qwen3-8b/.../subpolar/r8 | Qwen3-8B-Base | SubPolar r=8, Voc16 | 53,51 | 23,15 | 42,33 | 78,95 | 15,62 | 17,50 | 57,03 | 42,54 |
| qwen3-8b/.../subpolar/r64 | Qwen3-8B-Base | SubPolar r=64, Voc64 | 373,51 | 23,48 | 41,59 | 77,15 | 15,21 | 14,58 | 59,53 | 41,47 |
| qwen3-8b/.../adamw | Qwen3-8B-Base | AdamW FP32 | 62.490,35 | 105,83 | 36,60 | 66,40 | 17,29 | 15,00 | 48,28 | 36,02 |
| qwen3-8b/.../lora/r64 | Qwen3-8B-Base | LoRA r=64 mergeado | 1.332,00 | 25,05 | 26,41 | 49,50 | 10,42 | 10,62 | 33,75 | 27,78 |
| qwen3-8b/.../muon/bf16 | Qwen3-8B-Base | Muon BF16 | 22.746,35 | 64,15 | 23,17 | 44,00 | 8,33 | 8,75 | 30,94 | 23,81 |

Resultados de Tulu-3 (instrucciones generales, protocolo 1.000 pasos, batch 64, L=2048):

| Checkpoint | Base | Optimizador | Estado opt. (MiB) | VRAM pico (GB) | General-3 (%) | MMLU | IFEval | GSM8K |
|---|---|---|---:|---:|---:|---:|---:|---:|
| qwen3-4b/tulu-3/subpolar/r8 | Qwen3-4B-Base | SubPolar r=8, Voc16 | 37,72 | 15,89 | 60,34 | 72,97 | 30,50 | 77,56 |

El resto de la tabla B no estaba completa en la informacion proporcionada. No hay benchmarks de HumanEval ni de tareas de codigo en la model card.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explicita. Para pesos BF16 puros, el orden de magnitud es 8-9 GB para 4B y 16-17 GB para 8B, solo pesos, mas cache KV; los checkpoints son BF16 sin cuantizar.
- VRAM de entrenamiento reportada: Qwen3-4B con SubPolar r=64: 16,14 GB pico; Qwen3-4B con LoRA: 18,43 GB; Qwen3-4B con AdamW: 55,95 GB; Qwen3-8B con SubPolar r=8: 23,15 GB; Qwen3-8B con SubPolar r=64: 23,48 GB; Qwen3-8B con AdamW: 105,83 GB; Llama-3.1-8B con SubPolar r=64: 22,29 GB.
- GPUs recomendadas: no se especifican en la model card; por los picos de VRAM registrados, los checkpoints Qwen3-4B caben en placas de 24 GB y los Qwen3-8B/Llama-3.1-8B requieren 24 GB o mas para el protocolo de entrenamiento usado. No hay datos de despliegue en A100/H100.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (por ejemplo RTX 4090) para los Qwen3-4B y con margen ajustado para los Qwen3-8B/Llama-3.1-8B segun los picos declarados.
- Opciones de despliegue: transformers (pipeline text-generation, CausalLM) y vLLM (la model card indica que no hay config.json raiz en el repo multi-checkpoint y recomienda snapshot_download con allow_patterns sobre la subcarpeta). No se mencionan Ollama ni llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SubPolar-SFT Qwen3-8B (subpolar/r8) | 8B | L=2048 entrenamiento | MATH-500 78,95; AIME25 17,50; Math-5 42,33 | Apache-2.0 | Hugging Face (este repo) |
| SubPolar-SFT Qwen3-8B (apollo/r64) | 8B | L=2048 entrenamiento | MATH-500 78,05; AIME25 14,17; Math-5 42,37 | Apache-2.0 | Hugging Face (este repo) |
| SubPolar-SFT Qwen3-8B (adamw) | 8B | L=2048 entrenamiento | MATH-500 66,40; AIME25 15,00; Math-5 36,60 | Apache-2.0 | Hugging Face (este repo) |
| SubPolar-SFT Qwen3-4B (subpolar/r64, seed-1339) | 4B | L=2048 entrenamiento | MATH-500 67,55; Math-5 33,79 | Apache-2.0 | Hugging Face (este repo) |
| SubPolar-SFT Llama-3.1-8B (subpolar/r64) | 8B | L=2048 entrenamiento | MATH-500 18,25; Math-5 6,60 | Meta Llama 3.1 Community License | Hugging Face (este repo) |

Otros modelos de la misma categoria fuera del repositorio: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: la model card declara language: en y los datasets (OpenThoughts-114k, Tulu-3) son predominantemente en ingles; no hay evaluaciones en castellano.
- Riesgo de alucinacion inherente a modelos causales de 4B-8B entrenados con SFT; no se reportan metricas de fidelidad ni de calibracion.
- Alta varianza entre seeds: en Qwen3-4B SubPolar r=64 OpenThoughts, Math-5 oscila entre 26,46 y 33,79 y MATH-500 entre 59,60 y 68,50; no conviene asumir el mejor seed sin validar.
- El checkpoint Llama-3.1-8B con SubPolar r=64 obtiene resultados muy bajos en matematicas (MATH-500 18,25, AIME25 0,00) segun la propia model card; no es representativo de la calidad del optimizador y limita la comparativa entre familias.
- Restriccion de licencia: los tres checkpoints llama3.1-8b son obras derivadas y estan sujetos a la Meta Llama 3.1 Community License, no a Apache-2.0; hay que revisar condiciones para uso comercial y redistribucion.
- Los checkpoints son salidas de 1.000 pasos de SFT sobre modelos base; no se especifica si incluyen etapas de alineacion o seguridad, por lo que el filtrado de salidas en produccion es recomendable.
- El repositorio no tiene config.json raiz: cargar subcarpetas concretas (subfolder=...) o usar snapshot_download con allow_patterns; intentar apuntar vLLM o transformers a la raiz fallara.
- Tamano del repo: 243,9 GB en 108 archivos, lo que obliga a descargar solo la subcarpeta deseada y provisionar almacenamiento suficiente.
- No hay datos de cuantizacion, tool calling, funcion de contexto extendido ni evaluacion de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Coleccion SubPolar en Hugging Face: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- GitHub del proyecto: https://github.com/BellXP/subpolar
- Preprint SubPolar (PDF): https://github.com/BellXP/subpolar/blob/main/docs/assets/SubPolar_preprint.pdf
- Dataset de logs de la campana: https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints de pretraining (34 modelos): https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Checkpoints RLVR (16 modelos): https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo base Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo base Llama-3.1-8B: https://huggingface.co/meta-llama/Llama-3.1-8B
