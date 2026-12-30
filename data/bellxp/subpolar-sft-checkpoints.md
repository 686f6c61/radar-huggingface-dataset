# BellXP/SubPolar-SFT-Checkpoints

## Resumen
SubPolar-SFT-Checkpoints es un repositorio de 21 checkpoints de ajuste fino supervisado (SFT) publicados por BellXP sobre tres modelos base: Qwen3-4B-Base (6 checkpoints), Qwen3-8B-Base (12 checkpoints) y Llama-3.1-8B (3 checkpoints). El repositorio acompaña al trabajo "SubPolar: Moving-Subspace Polar Optimization Across Language Model Training", que propone un optimizador de subespacio en movimiento capaz de actualizar matrices lineales m x n sin modificar con un estado O(r(m + n)) y de desacoplar el rango instantaneo del paso (r) del rango acumulado a lo largo de T pasos.

Todos los checkpoints se distribuyen como carpetas independientes en formato bfloat16 safetensors (6 archivos por subcarpeta, aproximadamente 268 GB en total con 126 archivos), lo que permite cargarlos de forma uniforme con transformers o vLLM. El objetivo del repositorio es doble: por un lado, servir de comparativa controlada entre optimizadores (SubPolar, LoRA fusionado, AdamW, Muon y APOLLO) bajo el mismo protocolo de entrenamiento; por otro, ofrecer modelos de razonamiento y generacion de texto en el rango 4B-8B listos para evaluacion.

Es relevante ahora porque publica datos de ahorro de memoria del estado del optimizador muy concretos (por ejemplo, 53,51 MiB con SubPolar r=8 frente a 62.490,35 MiB con AdamW en Qwen3-8B) y resultados de razonamiento matematico medidos con vLLM sobre Math-5, un formato cada vez mas habitual para comparar tecnicas de entrenamiento eficiente en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3 y Llama 3.1); los checkpoints se guardan como CausalLM standalone |
| Parametros totales | 4B (Qwen3-4B-Base), 8B (Qwen3-8B-Base) y 8B (Llama-3.1-8B), segun la carpeta |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento con L=2048; longitud maxima de contexto del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en bfloat16 safetensors; no se indican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 para los 18 checkpoints qwen3-4b y qwen3-8b; Meta Llama 3.1 Community License Agreement para los 3 checkpoints llama3.1-8b |
| Formato de pesos | safetensors (bfloat16), carpetas transformers CausalLM de 6 archivos |

## Arquitectura y entrenamiento
Los modelos base son transformers causales decoder-only. El repositorio no introduce cambios en la arquitectura de inferencia: cada checkpoint es un modelo completo en bfloat16 con pesos ya fusionados, tanto las variantes entrenadas con SubPolar como las lineas base LoRA fusionadas con PEFT. La innovacion tecnica esta en el optimizador: SubPolar actualiza matrices lineales m x n con un estado O(r(m + n)), desacopla el rango instantaneo del paso del rango acumulado mediante equivariancia de isometria izquierda y transporte continuo de proyeccion Q_t = P_t^T P_{t-1}. Los autores reportan que con r=8 se alcanzan 270,4 modos de senal bi-ULP (1,15x MP) en Qwen3-8B, lo que equivale a 33,8x el rango r frente a 64,0 para LoRA r=64.

El entrenamiento SFT utiliza dos datasets: open-thoughts/OpenThoughts-114k (razonamiento CoT largo, 14 checkpoints) y allenai/tulu-3-sft-mixture. El protocolo indicado para OpenThoughts-114k es de 1.000 pasos, batch global 64, longitud de secuencia L=2048, evaluado con vLLM a temperatura 0,6, top_p 0,95 y max_tokens 3072. Se comparan SubPolar (r=8, r=64, configuraciones Voc16/Voc64 y asincrono), LoRA r=64 fusionado, AdamW (lr 2e-5), Muon (lr 3e-5) y APOLLO r=64. No se detalla en la informacion disponible el numero total de tokens procesados ni si hubo fases de RLHF o DPO adicionales; la model card menciona unicamente ajuste supervisado.

## Capacidades
- Generacion de texto autoregresiva en ingles con modelos de 4B y 8B parametros.
- Razonamiento matematico de cadena larga (long-CoT), evaluado en MATH-500, AIME24, AIME25, AMC23 y OlympiadBench.
- Ajuste a instrucciones y formato de respuesta conversacional derivado de OpenThoughts-114k y Tulu-3 SFT mixture.
- Evaluacion y despliegue compatible con vLLM y con el pipeline text-generation de transformers.
- No se documentan capacidades de tool calling, function calling ni comportamiento agentico multi-paso en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidad multilingue limitada al ingles segun el metadato de idioma del repositorio.

## Casos de uso
- Investigacion comparativa de optimizadores: el repositorio permite reproducir en condiciones identicas la comparativa SubPolar frente a LoRA, AdamW, Muon y APOLLO sobre Qwen3-4B y Qwen3-8B, usando las metricas Math-5 y las NLL de generacion ya publicadas.
- Entrenamiento de razonamiento matematico con memoria reducida: SubPolar r=8 en Qwen3-8B mantiene un estado del optimizador de 53,51 MiB y 23,15 GB de VRAM pico frente a 62.490,35 MiB y 105,83 GB con AdamW, lo que permite ajustar modelos de 8B en GPUs de gama alta consumer o profesional de 24-32 GB.
- Servicio de generacion de texto en ingles con vLLM: los checkpoints se cargan siguiendo la ruta local de la subcarpeta y se sirven con el motor de vLLM sin configuracion adicional; cabe en una RTX 4090 de 24 GB en bfloat16 para las variantes de 4B.
- Evaluacion de tecnicas de ajuste eficiente en entornos academicos: las 21 variantes (incluidas las ablaciones r64-alpha0 y r64-rmsmatch) permiten estudiar el efecto del rango y de la normalizacion RMS sobre el rendimiento final en MATH-500 y OlympiadBench.
- Generacion de soluciones paso a paso en dominios STEM: los checkpoints de Qwen3-8B con SubPolar r=8 alcanzan 42,33 en Math-5 (MATH-500, AIME, AMC y OlympiadBench agregados), adecuados para asistentes de resolucion de problemas en entornos educativos.
- Prototipado de asistentes conversacionales en ingles: los modelos base Qwen3 incluyen soporte nativo multilingue y de razonamiento, aunque el ajuste SFT se ha realizado solo en ingles; sirve para prototipos y no para produccion multilingue sin datos adicionales.
- Reproduccion de experimentos con checkpoints preentrenados y RLVR del mismo autor: el repositorio enlaza 39 checkpoints de pretraining y 27 de RLVR, lo que facilita encadenar etapas de entrenamiento en un mismo pipeline de investigacion.

## Benchmarks y rendimiento

Datos publicados en la model card para OpenThoughts-114k (protocolo de 1.000 pasos, L=2048, evaluacion con vLLM a T=0,6, top_p=0,95, max_tokens=3072). Math-5 es la media agregada de cinco benchmarks; el desglose solo esta disponible para las cuatro primeras filas.

| Subcarpeta | Base | Optimizador | Math-5 (%) | Gen NLL | Estado opt. (MiB) | VRAM pico (GB) |
|---|---|---|---:|---:|---:|---:|
| qwen3-4b/.../subpolar/r64/seed-1337 | Qwen3-4B-Base | SubPolar r=64, Voc64 | 33,67 | 1,4492 | 272,42 | 16,14 |
| qwen3-4b/.../subpolar/r64/seed-1338 | Qwen3-4B-Base | SubPolar r=64, Voc64 | 26,46 | 1,4466 | 272,42 | 16,14 |
| qwen3-4b/.../subpolar/r64/seed-1339 | Qwen3-4B-Base | SubPolar r=64, Voc64 | 33,79 | 1,4467 | 272,42 | 16,14 |
| qwen3-4b/.../lora/r64 | Qwen3-4B-Base | LoRA r=64 fusionado | 31,59 | 1,6587 | 1.008,00 | 18,43 |
| qwen3-4b/.../adamw | Qwen3-4B-Base | AdamW | 27,70 | 1,8102 | 30.689,00 | 55,95 |
| llama3.1-8b/.../subpolar/r64 | Llama-3.1-8B | SubPolar r=64, Voc64 | 6,60 | 1,8317 | 354,40 | 22,29 |
| qwen3-8b/.../apollo/r64 | Qwen3-8B-Base | APOLLO r=64 | 42,37 | 1,4250 | 10.632,35 | 51,45 |
| qwen3-8b/.../subpolar/r8 | Qwen3-8B-Base | SubPolar r=8, Voc16 | 42,33 | 1,3391 | 53,51 | 23,15 |
| qwen3-8b/.../subpolar/r64 | Qwen3-8B-Base | SubPolar r=64, Voc64 | 41,59 | 1,4110 | 373,51 | 23,48 |
| qwen3-8b/.../adamw | Qwen3-8B-Base | AdamW | 36,60 | 1,6532 | 62.490,35 | 105,83 |
| qwen3-8b/.../lora/r64 | Qwen3-8B-Base | LoRA r=64 fusionado | 26,41 | 1,5860 | 1.332,00 | 25,05 |
| qwen3-8b/.../muon/bf16 | Qwen3-8B-Base | Muon | 23,17 | 2,0026 | 22.746,35 | 64,15 |

Desglose de Math-5 para Qwen3-4B (SubPolar r=64, seeds):

| Seed | MATH-500 | AIME24 | AIME25 | AMC23 | OlympiadBench |
|---|---:|---:|---:|---:|---:|
| 1337 | 68,50 | 10,42 | 10,62 | 44,84 | 33,98 |
| 1338 | 59,60 | 5,63 | 6,46 | 35,47 | 25,15 |
| 1339 | 33,79 (Math-5) | no disponible | no disponible | no disponible | no disponible |

No se han publicado datos de MMLU, HumanEval ni GSM8K en la informacion disponible. Las cifras corresponden a una unica semilla por configuracion, salvo los tres seeds de Qwen3-4B; los propios autores remiten al preprint para comparativas con tres semillas.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB para un checkpoint de 4B y 16-17 GB para uno de 8B, mas el coste de la cache KV segun contexto; el repositorio no publica cifras de inferencia especificas.
- VRAM pico durante el entrenamiento SFT (protocolo del repositorio): 16,14 GB en Qwen3-4B con SubPolar, 18,43 GB con LoRA fusionado y 55,95 GB con AdamW; en Qwen3-8B, 23,15 GB con SubPolar r=8 y 105,83 GB con AdamW.
- GPU recomendadas para inferencia en bfloat16: RTX 4090 / L40S (24 GB) para 4B y para 8B con contexto moderado; A100 40/80 GB o H100 para 8B con contexto largo y mayor throughput.
- Cabe en GPU consumer: si, los checkpoints de 4B caben holgadamente en una RTX 4090 de 24 GB en bfloat16; los de 8B caben pero con margen reducido y limitados por la cache KV.
- Opciones de despliegue: transformers (AutoModelForCausalLM + AutoTokenizer con subfolder) y vLLM (descargando la subcarpeta y apuntando a la ruta local); Ollama, llama.cpp y TGI no estan documentados y requeririan generacion de GGUF o conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la evaluacion de los autores usa vLLM con T=0,6, top_p=0,95 y max_tokens=3072, pero sin cifras de tokens/s.
- Nota de almacenamiento: el repositorio completo ocupa 268 GB (249,85 GiB) en 126 archivos, por lo que conviene descargar selectivamente la subcarpeta deseada mediante allow_patterns.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrenamiento | Rendimiento relevante | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| SubPolar SFT sobre Qwen3-8B (este repo) | 8B | L=2048 | Math-5 42,33 con SubPolar r=8 | Apache-2.0 | Hugging Face, safetensors bf16 |
| LoRA r=64 fusionado sobre Qwen3-8B | 8B | L=2048 | Math-5 26,41 | Apache-2.0 | Incluido en este mismo repo |
| AdamW SFT sobre Qwen3-8B | 8B | L=2048 | Math-5 36,60 | Apache-2.0 | Incluido en este mismo repo |
| SubPolar SFT sobre Qwen3-4B | 4B | L=2048 | Math-5 33,67-33,79 (seeds 1337/1339) | Apache-2.0 | Incluido en este mismo repo |
| Qwen/Qwen3-4B-Base y Qwen3-8B-Base | 4B / 8B | No disponible | No comparado en la model card | Apache-2.0 | Hugging Face |
| meta-llama/Llama-3.1-8B | 8B | L=2048 en este ajuste | Math-5 6,60 con SubPolar r=64 | Meta Llama 3.1 Community License | Hugging Face |

La comparativa interna muestra que, con el mismo presupuesto de pasos, SubPolar r=8 en Qwen3-8B iguala practicamente a APOLLO r=64 (42,33 frente a 42,37) usando 53,51 MiB de estado del optimizador frente a 10.632,35 MiB. No hay comparacion publicada en la informacion disponible con modelos externos de la misma categoria (por ejemplo, DeepSeek-R1-Distill o Qwen2.5-Math).

## Limitaciones y advertencias
- Entrenamiento solo en ingles: el metadato de idioma es en, por lo que el rendimiento multilingue dependera exclusivamente de los modelos base.
- Alta varianza entre semillas: en Qwen3-4B, Math-5 oscila entre 26,46 y 33,79 en tres semillas con la misma configuracion, lo que obliga a evitar conclusiones a partir de un unico checkpoint.
- Resultados reportados sin intervalo de confianza y, salvo excepciones, con una sola semilla por configuracion; los propios autores remiten al preprint para comparativas de tres semillas.
- Riesgo de alucinacion no documentado explicitamente; al ser modelos de generacion libre en tareas matematicas, se recomienda validacion de salidas en produccion.
- El checkpoint llama3.1-8b esta sujeto a la Meta Llama 3.1 Community License, no a Apache-2.0; el uso comercial requiere revisar los terminos de esa licencia.
- La longitud de contexto utilizada en el ajuste es de 2048 tokens; no hay datos de ajuste a contextos mayores.
- No hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en GPU con poca VRAM o en CPU.
- El repositorio no incluye config.json en la raiz, lo que exige cargar por subcarpeta en transformers y descargar selectivamente para vLLM.
- El checkpoint llama3.1-8b obtiene un Math-5 de 6,60, muy por debajo de los Qwen3; no parece adecuado para tareas matematicas sin un ajuste adicional.
- La model card truncada en la informacion disponible no cubre las tablas de Tulu-3 SFT mixture, por lo que faltan datos de esos checkpoints.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Preprint (PDF, release v1.0): https://github.com/BellXP/subpolar/releases/download/v1.0/SubPolar_preprint.pdf
- Repositorio GitHub: https://github.com/BellXP/subpolar
- Coleccion de Hugging Face: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- Logs de la campana (dataset): https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints de pretraining (39 modelos): https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Checkpoints RLVR (27 modelos): https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
