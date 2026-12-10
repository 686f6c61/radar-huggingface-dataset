# mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3 es un ajuste fino (fine-tune) del modelo thinkingmachines/Inkling-2-Mini desarrollado por un laboratorio de investigacion independiente de una sola persona, mr-andrey-isachenko, bajo la marca Tenet. Se distribuye como un checkpoint en FP8 (E4M3) listo para proveedores de inferencia, con pesos en safetensors y sin codigo personalizado ni trust_remote_code, de modo que se carga directamente en vLLM, OpenRouter, llama.cpp y MLX.

El modelo parte de una arquitectura MoE (mixture of experts) con 26.388.646.440 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B del nombre. El trabajo del autor se centra en lo que denomina "cirugia Lancet": una eliminacion quirurgica de rechazos (de-refusal) y de "slop" (texto generico de relleno) mediante proyecciones bi-proyectadas que preservan la norma del subespacio, seguida de un entrenamiento GRPO con compuertas (gated unslop GRPO). El resultado se presenta como un modelo orientado a uso agentico, tool use y codificacion.

Es relevante ahora porque ofrece un punto de partida de 26B con activacion dispersa (~3B activos), exportado en FP8 para despliegue economico, con cuantizaciones oficiales GGUF y MLX-4bit en repositorios acompanantes, y con un conjunto de evaluaciones publicadas (IFEval, GSM8K, MATH-500, GPQA Diamond, MMLU-Pro) generadas con vLLM. La licencia es Apache-2.0, lo que facilita su adopcion comercial, aunque conviene tratar con cautela las afirmaciones del autor sobre la eliminacion de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), fine-tune de thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | ~3B (inferido del sufijo A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo; GGUF oficial (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0); MLX-4bit (Strata-MLX mixto con capas CKA de 6 bits) |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint FP8); GGUF y MLX en repositorios acompanantes |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) heredado del modelo base Inkling-2-Mini, con 26,4B parametros totales y activacion dispersa de aproximadamente 3B parametros por token. El autor no detalla en la informacion disponible el numero de expertos, la estrategia de enrutamiento ni la longitud de contexto original del modelo base. El checkpoint se exporta en FP8 (E4M3) y no incluye codigo personalizado, auto_map ni trust_remote_code, lo que simplifica su integracion en motores estandar.

El entrenamiento combina tres fases segun la model card: primero una "cirugia Lancet" de de-refusal y de-slop basada en proyecciones bi-proyectadas que preservan la norma del subespacio (no es una abliteration ingenua); despues un ajuste con GRPO con compuertas orientado a eliminar slop; y finalmente la exportacion a FP8. Los datasets citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF/DPO adicionales. El autor advierte que los cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet y recomienda usar sus GGUF protegidos con CKA.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas: resultados publicados en GSM8K (89,9% de precision con extraccion flexible) y MATH-500 (32,6%).
- Codificacion y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en tareas de SQL e incidentes; las etiquetas incluyen coding.
- Tool calling / function calling: etiquetado explicitamente como agentic y tool-use.
- Razonamiento multi-paso y uso en agentes.
- Capacidades multimodales de entrada imagen-texto: la pipeline tag es image-text-to-text y la model card menciona un vision tower congelado en la receta MLX, aunque no se detallan las capacidades de vision en la informacion disponible.
- Multilinguee en ingles, chino y ruso.
- Modo de razonamiento con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno en ingles, chino o ruso; su tamano de 26B con ~3B activos permite servir varias sesiones concurrentes en una sola GPU con FP8.
- Generacion de codigo en produccion: las etiquetas coding y tool-use, junto con el entrenamiento en SQL, lo hacen adecuado para asistentes de programacion integrados en pipelines de CI/CD que invocan herramientas externas.
- Agentes de operaciones e incidentes: el dataset Tenet-Incident-SQL-RLVR apunta a un uso en diagnostico de incidentes y consultas SQL, por ejemplo en un agente que consulta bases de datos y propone remediaciones.
- Despliegue en hardware de consumo: las cuantizaciones GGUF Q4_K_M y MLX-4bit permiten ejecutarlo en Mac con memoria unificada y en GPUs de 16-24 GB, util para prototipado local y entornos sin GPU de datacenter.
- Proveedores de inferencia y OpenRouter: al ser un checkpoint FP8 sin codigo personalizado, se puede publicar como endpoint compatible con la API de OpenAI sin adaptaciones.
- Evaluacion de seguridad y red teaming: su naturaleza de-refusal lo convierte en una referencia util para estudiar como se comportan modelos sin rechazos ante prompts sensibles, siempre en entornos controlados.
- Procesamiento de documentos con imagen: la pipeline image-text-to-text permite experimentar con entrada multimodal, aunque las capacidades de vision no estan documentadas en detalle.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals con vLLM), no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 62,29% |
| IFEval | Instruction-level Strict Accuracy | 61,51% |
| GSM8K | Strict Match | 79,76% |
| GSM8K | Accuracy (math_acc) | 89,92% |
| GSM8K | Flexible Extract | 89,92% |
| MATH-500 | Accuracy | 32,60% |
| GPQA Diamond | Accuracy (zero-shot) | 41,92% |
| MMLU-Pro | Accuracy | 61,90% |

No se han publicado en la informacion disponible resultados de HumanEval ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada en FP8: aproximadamente 26-28 GB para pesos, mas overhead de KV cache; se recomienda una GPU de 40-48 GB para contexto largo.
- VRAM estimada en GGUF Q4_K_M: en torno a 15-17 GB; Q5_K_M aproximadamente 18-20 GB; Q8_0 cerca de 27-29 GB.
- MLX-4bit: pensado para memoria unificada de Apple Silicon, con un consumo estimado de 14-16 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP8; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4/Q5, y en Mac con MLX-4bit.
- Opciones de despliegue: vLLM (recomendado por el autor), llama.cpp, Ollama, LM Studio, MLX y proveedores tipo OpenRouter.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26,4B | ~3B | no disponible | Apache-2.0 | Fine-tune de-refusal con GRPO, FP8 y GGUF oficiales |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del fine-tune |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B | ~3B | no disponible | no disponible | Variante mas pequena del mismo autor, GGUF de 9,7 GiB |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | 14B | ~4B | no disponible | no disponible | Alternativa del mismo autor para GPUs de 6-16 GB |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- La eliminacion de rechazos (de-refusal) puede hacer que el modelo responda a solicitudes que otros modelos rechazarian; requiere filtros de seguridad externos en produccion.
- Riesgo de alucinacion no cuantificado; el rendimiento en MATH-500 (32,6%) es bajo en comparacion con GSM8K, lo que sugiere dificultades en matematicas de nivel avanzado.
- El contexto maximo no esta documentado en la informacion disponible.
- Soporte multilinguee limitado a ingles, chino y ruso; el castellano no figura entre los idiomas declarados.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El autor advierte que los cuantizadores uniformes de terceros degradan el modelo; conviene usar los GGUF oficiales protegidos con CKA.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Inkling-2-Mini podria tener condiciones adicionales no detalladas en la informacion disponible.
- Proyecto de un solo investigador: menor garantia de mantenimiento y soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Pesos MLX-4bit: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Space de auditoria FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
- DOI: https://doi.org/10.5281/zenodo.24845085
