# mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3

## Resumen

Tenet-125B-A6B-Qwen3.8-Unslop-v3 es un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-Flash-Next, publicado por mr-andrey-isachenko dentro de su familia de modelos Tenet. Se trata de un modelo de mezcla de expertos (MoE) con aproximadamente 180.000 millones de parametros totales, etiquetado por el autor como 125B-A6B (lo que sugiere unos 6.000 millones de parametros activos por token, aunque este dato no aparece de forma explicita en los metadatos). El modelo esta orientado a generacion de texto conversacional, uso de herramientas (tool calling), agentes, codigo y decodificacion especulativa mediante MTP.

El ajuste incorpora tecnicas propias del autor etiquetadas como "lancet", "unslop" y "contrast-trianchor", entrenadas con GRPO sobre datasets especificos (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR). El repositorio ocupa 360 GB y los pesos se distribuyen en formato safetensors, con una variante GGUF publicada en un repositorio complementario. La licencia es Apache-2.0 y los idiomas declarados son ingles, chino y ruso.

La relevancia actual del modelo radica en su enfoque en agentes y tool use con decodificacion especulativa y cuantizacion FP8, pensado para despliegue en vLLM y plataformas compatibles con endpoints tipo OpenRouter. No obstante, los resultados de benchmarks declarados por el autor son modestos en tareas de razonamiento y matematicas avanzadas, lo que conviene tener en cuenta antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen/Qwen3.8-Flash-Next; el autor la etiqueta como "tenet / lancet" |
| Parametros totales | 179.999.981.459 (~180B) segun metadatos del Hub |
| Parametros activos | ~6B (deducido de la nomenclatura "A6B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (etiqueta), GGUF (IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en repositorio complementario |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo complementario) |

## Arquitectura y entrenamiento

El modelo es un finetune del base Qwen/Qwen3.8-Flash-Next, que el autor describe con etiquetas propias ("tenet", "lancet", "unslop"). La nomenclatura "125B-A6B" indica una arquitectura MoE con aproximadamente 180B de parametros totales y del orden de 6B activos por token, aunque la model card no detalla el numero exacto de expertos ni la configuracion de enrutamiento. El autor menciona "MTP" (multi-token prediction) y decodificacion especulativa como parte del diseno, orientados a reducir latencia en inferencia.

El entrenamiento combina ajuste supervisado con refuerzo mediante GRPO, segun las etiquetas y los datasets declarados: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El autor advierte que los cuantizadores uniformes de terceros "comprimen las puertas del router MoE de forma uniforme y degradan la ortogonalidad del subespacio Lancet", y recomienda usar su GGUF "CKA-protected". No se especifican el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas basicas (buen resultado en GSM8K).
- Generacion de codigo y tareas de programacion (etiqueta "coding").
- Tool calling / function calling (etiqueta "tool-use").
- Uso en agentes y razonamiento multi-paso (etiqueta "agentic").
- Decodificacion especulativa mediante MTP.
- Capacidades multilingues limitadas a ingles, chino y ruso.
- El tag "image-text-to-text" aparece en los metadatos del Hub, pero la model card no detalla capacidades de vision; no se puede confirmar su alcance multimodal.
- Modo de razonamiento con etiquetas think (mencionado de forma implicita por la etiqueta "conversational" y el ecosistema Qwen; no confirmado en la model card).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets), gracias a su soporte de function calling y a los idiomas en, zh y ru.
- Agentes de automatizacion de tareas: su etiqueta "agentic" y el entrenamiento con GRPO lo hacen adecuado para pipelines donde el modelo planifica y ejecuta pasos con herramientas, aunque requiere validacion por los resultados modestos en razonamiento.
- Generacion de codigo asistida: integrable en editores o pipelines de CI/CD mediante endpoints compatibles con vLLM, usando tool calling para ejecutar tests o consultar documentacion.
- Analisis de incidencias con SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico para generar consultas SQL en contextos de incidentes, util en herramientas de observabilidad.
- Evaluacion de instrucciones estrictas: con un 66,5 % de precision estricta en IFEval, puede usarse en tareas donde el formato de salida deba cumplirse, siempre con validacion posterior.
- Despliegue en entornos con cuantizacion GGUF: la variante GGUF permite ejecutar el modelo en llama.cpp, Ollama o LM Studio en equipos con VRAM limitada, usando la escalera IQ2_XS a Q8_0.
- Traduccion y asistencia multilingue en ingles, chino y ruso: util en soporte tecnico o documentacion para esos tres idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,665434 |
| IFEval | Instruction-level Strict Accuracy | 0,64988 |
| MATH-500 | Accuracy | 0,532 |
| GSM8K | Strict Match | 0,968916 |
| GSM8K | Accuracy | 0,969674 |
| GSM8K | Flexible Extract | 0,969674 |
| GPQA Diamond | Accuracy | 0,348485 |
| GPQA Diamond | Zero-shot Accuracy | 0,348485 |
| MMLU-Pro | Accuracy | 0,512897 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni datos de HumanEval, MMLU clasico u otros benchmarks de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: del orden de 180 GB de pesos, por lo que se necesita al menos una GPU con 192 GB (H200, B200) o varias GPUs en tensor parallel.
- VRAM en cuantizacion GGUF: desde aproximadamente 45-50 GB en IQ2_XS hasta unos 190 GB en Q8_0; Q4_K_M ronda los 100 GB.
- GPU recomendadas: H100/H200/B200 para FP8 en vLLM; A100 80 GB en configuracion multi-GPU; en consumer GPU solo caben las cuantizaciones mas agresivas (IQ2_XS/IQ3_M) y aun asi requieren 2-3 GPUs de 24 GB o mas.
- Despliegue: vLLM (soporte FP8 y endpoints compatibles con OpenRouter), llama.cpp, Ollama y LM Studio mediante el repositorio GGUF complementario.
- Latencia y throughput: no disponibles; el autor menciona MTP y decodificacion especulativa como mecanismos para reducir latencia, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | ~180B totales / ~6B activos | no disponible | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para contrastar rendimiento frente a modelos de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks declarados son del propio autor y no estan verificados de forma independiente; los valores en GPQA Diamond (34,8 %) y MMLU-Pro (51,3 %) son bajos para un modelo de este tamano, lo que sugiere riesgo de alucinacion en razonamiento cientifico y conocimiento general.
- El modelo solo declara soporte para ingles, chino y ruso; no hay garantia de calidad en castellano.
- El autor advierte que los cuantizadores uniformes de terceros degradan el rendimiento del router MoE; se recomienda usar exclusivamente su GGUF "CKA-protected".
- La etiqueta "image-text-to-text" en los metadatos no esta respaldada por documentacion en la model card; no asumir capacidades de vision.
- El repositorio ocupa 360 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables.
- Aunque la licencia es Apache-2.0, el modelo base Qwen/Qwen3.8-Flash-Next puede tener condiciones adicionales; conviene revisar la licencia del base antes de uso comercial.
- El numero de parametros activos (~6B) es una deduccion de la nomenclatura y no esta confirmado explicitamente.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de evaluacion de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Repositorio GGUF complementario: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
