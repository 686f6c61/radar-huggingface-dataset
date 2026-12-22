# mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3 es un ajuste fino (finetune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario mr-andrey-isachenko dentro del proyecto Tenet Lab. Se trata de un modelo de tipo MoE (Mixture of Experts) con 26B parametros totales y 3B parametros activos, orientado a generacion de texto, razonamiento agentico, uso de herramientas (tool calling) y codigo. El autor lo distribuye con pesos en safetensors en formato FP8 (8 bits) y lo empaqueta para su uso con transformers y vLLM.

El modelo forma parte de una familia mas amplia de variantes "Unslop" del proyecto Tenet, que aplica tecnicas de ajuste fino sobre modelos abiertos para mejorar el seguimiento de instrucciones y reducir respuestas genericas o "slop". La model card menciona entrenamiento con GRPO (Group Relative Policy Optimization) y datasets propios como Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un enfasis en tareas de agente, SQL y evaluacion comparativa.

Es relevante ahora porque combina una arquitectura MoE de activacion dispersa (3B activos sobre 26B totales) con cuantizacion FP8 y soporte declarado para vLLM y OpenRouter, lo que facilita su despliegue en entornos de produccion con requisitos de latencia y coste moderados. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo transformer con capas de atencion looped segun el tag inkling2_loop |
| Parametros totales | 26B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8 bits), con cuantizaciones GGUF disponibles en repositorio complementario (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX-4bit |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF y MLX en repositorios complementarios |

## Arquitectura y entrenamiento

El modelo se basa en thinkingmachines/Inkling-2-Mini, un modelo MoE con 26B parametros totales y 3B activos. El tag `inkling2_loop` indica el uso de capas de atencion con mecanismo de bucle (looped attention), una innovacion que permite reutilizar bloques de atencion para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. La arquitectura concreta (numero de capas, dimensiones, numero de expertos, top-k de enrutamiento) no esta detallada en la informacion disponible.

El entrenamiento incluye una fase de ajuste fino supervisado seguida de GRPO (Group Relative Policy Optimization), una variante de RLHF/RLVR que optimiza recompensas verificables. Los datasets propios citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que indica un enfoque en contraste de respuestas, evaluacion tipo arena y tareas de SQL con recompensa verificable. El autor menciona tambien una receta quirurgica de subespacio protegida por CKA (Centered Kernel Alignment) para las cuantizaciones GGUF, orientada a preservar capacidades tras la compresion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento agentico y multi-step reasoning, con soporte declarado para agentes.
- Tool calling / function calling, con tags especificos de agentic y tool-use.
- Generacion y analisis de codigo, incluyendo tareas de SQL (dataset Tenet-Incident-SQL-RLVR).
- Capacidades de vision por imagen: el tag `image-text-to-text` sugiere soporte multimodal, aunque no se detalla el alcance.
- Modo de razonamiento con etiquetas think (mencionado en la model card).
- Seguimiento de instrucciones estrictas (evaluado con IFEval).
- Capacidades matematicas y de resolucion de problemas (evaluado con GSM8K y MATH-500).
- Despliegue compatible con vLLM y OpenRouter, y endpoints compatibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con soporte de tool calling para consultar sistemas internos (pedidos, tickets, estado de cuenta) y mantener contexto conversacional.
- Generacion de codigo en produccion: su soporte de tool calling y su entrenamiento en tareas SQL lo hacen adecuado para pipelines de CI/CD que generen consultas, migraciones o revisiones de codigo asistidas.
- Agentes autonomos de multiple paso: el modelo esta ajustado con GRPO y tags agentic, por lo que puede encadenar llamadas a herramientas y razonar sobre resultados intermedios en flujos de automatizacion.
- Analisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere uso en diagnostico de incidentes tecnicos y generacion de consultas SQL correctas en entornos de observabilidad.
- Asistente de razonamiento matematico: con un 89,9% de accuracy en GSM8K, es util para tutoria o resolucion de problemas aritmeticos de varios pasos en entornos educativos o de soporte tecnico.
- Evaluacion comparativa y benchmarking interno: el modelo forma parte de la familia Tenet Unslop y se evalua con Tenet-Unslop-Arena-Bench, por lo que puede usarse como referencia en experimentos de ajuste fino y comparacion de variantes.
- Despliegue en entornos con GPU consumer: al tener 3B parametros activos y cuantizaciones GGUF y MLX-4bit, puede ejecutarse en equipos con 8-16 GB de VRAM o Apple Silicon para prototipado y demos.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals, ejecutados con vLLM; no verificados):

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

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU estandar, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 26B parametros totales en FP8, la huella de pesos ronda los 26 GB, por lo que se necesita al menos una GPU de 32 GB o superior para cargar el modelo completo en FP8. Con cuantizaciones GGUF Q4_K_M o IQ4_XS el requisito baja sustancialmente (orientativamente 15-18 GB), y con MLX-4bit en Apple Silicon puede ejecutarse en equipos con 16-24 GB de memoria unificada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP8; RTX 4090 (24 GB) puede ser insuficiente para FP8 completo pero viable con cuantizaciones GGUF de 4-5 bits.
- Cabe en consumer GPU: si, con cuantizaciones GGUF (Q4_K_M, IQ4_XS) en GPUs de 16-24 GB como RTX 4080/4090, y en Apple Silicon con MLX-4bit.
- Opciones de despliegue: vLLM (soporte declarado), transformers, llama.cpp / Ollama / LM Studio mediante los GGUF del repositorio complementario, MLX en Apple Silicon, y OpenRouter como endpoint gestionado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de la misma categoria (MoE de ~26B con ~3B activos). Se indica "no disponible". Como referencia estructural, el modelo base es thinkingmachines/Inkling-2-Mini, pero no se han publicado sus benchmarks en esta ficha.

## Limitaciones y advertencias

- Los benchmarks declarados no estan verificados (`verified: false` en el model-index); deben tomarse como indicativos del autor.
- El rendimiento en MATH-500 (32,6%) es bajo en comparacion con GSM8K (89,9%), lo que sugiere limitaciones en razonamiento matematico avanzado.
- GPQA Diamond (41,9%) y MMLU-Pro (61,9%) indican un rendimiento moderado en conocimiento cientifico y de dominio amplio.
- El modelo solo declara soporte para ingles, chino y ruso; el rendimiento en castellano no esta evaluado.
- La longitud de contexto no esta especificada, lo que limita la planificacion de casos de uso con documentos largos.
- El recuento de parametros (26B totales, 3B activos) proviene del nombre del modelo y no ha sido verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) puede tener condiciones adicionales que deben revisarse antes de produccion.
- El tag `image-text-to-text` sugiere capacidades multimodales, pero no se detalla el alcance ni la calidad de la vision.
- El modelo es un finetune de terceros sobre un base model; la procedencia y las tecnicas de "unslop" no estan documentadas en detalle en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Repositorio GGUF complementario: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Repositorio MLX-4bit: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval en GitHub: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Foundry: https://foundry.tenet-lab.org
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
