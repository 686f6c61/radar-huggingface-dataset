# mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3 es un ajuste fino (finetune) del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `mr-andrey-isachenko` dentro del proyecto Tenet. Se trata de un modelo de tipo Mixture-of-Experts (MoE) con aproximadamente 26.000 millones de parametros totales y unos 3.000 millones activos por token (segun la nomenclatura "26B-A3B"), disenado para generacion de texto conversacional, uso de herramientas (tool calling), razonamiento agente y codigo. El autor lo presenta con cuantizacion FP8 y compatibilidad con vLLM, ademas de pesos en safetensors.

La propuesta del modelo se centra en el "unslop" (reduccion de respuestas genericas o infladas) y en el ajuste mediante RL (GRPO) sobre datasets propios como Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El modelo declara soporte para ingles, chino y ruso, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su relevancia actual reside en ser una alternativa abierta y ligera en activacion (A3B) para despliegues agente y de codigo en infraestructura moderada, con pesos FP8 y cuantizaciones GGUF publicadas en un repositorio complementario.

La informacion disponible es limitada en cuanto a arquitectura interna detallada, datos exactos de entrenamiento y contexto maximo; aquellos datos no confirmados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) tipo transformer, segun nomenclatura "26B-A3B" y tag `inkling2_loop` |
| Parametros totales | ~26B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun nombre "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (tag `fp8`, `8-bit`, `modelopt`); GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en repo complementario; MLX-4bit anunciado |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF y MLX en repos complementarios |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base `thinkingmachines/Inkling-2-Mini`, con arquitectura MoE y un tag `inkling2_loop` que sugiere un diseno con capas recurrentes o "looped". El nombre "26B-A3B" indica 26.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamano. No se dispone de detalles publicados sobre numero de capas, dimensiones de atencion, numero de expertos ni funcion de activacion de expertos.

El entrenamiento incluye ajuste mediante GRPO (Group Relative Policy Optimization) y el uso de datasets propios del autor: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. El tag `unslop` indica un proceso orientado a reducir respuestas genericas o excesivamente verbosas, y `lancet` aparece como tag del proyecto. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de SFT, DPO o RLHF adicionales. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento y resolucion de problemas matematicos (evaluado en GSM8K y MATH-500).
- Generacion de codigo y tareas de programacion (tag `coding`).
- Tool calling y function calling (tags `tool-use`, `agentic`).
- Razonamiento agente y multi-paso (tag `agentic`).
- Capacidades de vision texto-imagen (pipeline `image-text-to-text` en los tags), aunque no se detalla el soporte efectivo.
- Cuantizacion FP8 para despliegue en vLLM y variantes GGUF para llama.cpp/Ollama/LM Studio.
- Modo conversacional y compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con soporte de tool calling para consultar sistemas internos (pedidos, tickets) y con un ajuste orientado a respuestas concisas ("unslop") que reduce verbosidad innecesaria.
- Agentes de codigo en pipelines CI/CD: gracias a los tags `coding` y `agentic`, puede integrarse en flujos que generan parches, revisan codigo o ejecutan pasos multi-paso con llamadas a herramientas.
- Asistentes de analisis SQL: el dataset `Tenet-Incident-SQL-RLVR` sugiere entrenamiento especifico en consultas SQL y respuesta a incidentes, util para asistentes de bases de datos y diagnostico de incidentes.
- Despliegue en infraestructura moderada: al ser MoE con ~3B activos y pesos FP8, permite servir el modelo en GPUs de gama media o en configuraciones multi-GPU consumer, reduciendo coste frente a modelos densos de 26B.
- Razonamiento matematico asistido: con un 89,9% de accuracy en GSM8K, es adecuado para tutoria matematica o resolucion de problemas de aritmetica de varios pasos.
- Evaluacion de instrucciones y generacion controlada: con ~62% de strict accuracy en IFEval, puede emplearse en tareas que requieren seguir formatos e instrucciones estrictas, como generacion de informes estructurados.
- Uso en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales sin restricciones copyleft.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, fuente: Tenet OpenEvals sobre vLLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,326 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy | 0,4192 |
| GPQA Diamond | Zero-shot Accuracy | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni datos de HumanEval u otros benchmarks de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo principal ocupa 20,2 GB en safetensors (FP8), lo que sugiere un minimo practico en torno a 24 GB de VRAM para FP8 con overhead, y menos con cuantizaciones GGUF (Q4/Q5) del repo complementario.
- GPU recomendadas: no especificadas por el autor; por tamano, GPUs de 24 GB o superiores (RTX 4090, A6000, L40S) para FP8, y A100/H100 para mayor throughput y contexto.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con FP8 o cuantizaciones GGUF; en GPUs de 16 GB probablemente solo con cuantizaciones de 4 bits.
- Opciones de despliegue: vLLM (tag `vllm`), llama.cpp/Ollama/LM Studio mediante los GGUF del repo complementario, MLX-4bit para Apple Silicon, y transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-26B-A3B-Inkling2-Unslop-v3 | ~26B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, FP8 y GGUF |
| Base: thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; la informacion proporcionada solo identifica el modelo base `thinkingmachines/Inkling-2-Mini`.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`), por lo que deben tomarse con cautela.
- El rendimiento en MATH-500 (32,6%) es bajo, lo que limita su uso en matematicas avanzadas.
- El rendimiento en GPQA Diamond (41,9%) indica capacidades limitadas en razonamiento cientifico de nivel experto.
- Solo se declaran tres idiomas (en, zh, ru); no hay soporte confirmado para castellano.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- El modelo es un finetune de terceros con datasets propios del autor; no hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, el modelo base puede tener condiciones adicionales no reflejadas en la informacion disponible; conviene revisar la licencia del base antes de uso comercial.
- El autor promociona productos y servicios de pago en la model card (packs, creditos, auditorias); esto no afecta a la licencia pero conviene tenerlo en cuenta al evaluar el proyecto.
- Riesgo de alucinacion no cuantificado; no hay datos de evaluacion de fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Repo GGUF complementario: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 DOI: https://doi.org/10.5281/zenodo.24945467
- Systems Report DOI: https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
