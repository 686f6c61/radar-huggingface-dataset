# mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF

## Resumen
Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF es una cuantización oficial en formato GGUF de Tenet-12B-Nemo-Unslop-v1, un ajuste fino derivado de mistralai/Mistral-Nemo-Instruct-2407. Lo publica el usuario mr-andrey-isachenko dentro del proyecto Tenet, y su objetivo es el "de-refusal" y "de-slop" quirúrgico mediante el motor Lancet: reducir rechazos y muletillas típicas de los modelos alineados sin degradar el rendimiento general. Se distribuye con cuantizaciones mixtas protegidas por CKA en lugar de una pasada uniforme de llama-quantize.

El modelo base tiene unos 12.247.782.400 parámetros (aproximadamente 12B) y está pensado para ejecución local mediante llama.cpp, Ollama, LM Studio o Jan. Los idiomas declarados son inglés, chino y ruso, y la licencia es Apache-2.0 heredada del modelo base. Su relevancia actual radica en que ofrece una alternativa práctica para desarrolladores que necesitan un modelo conversacional de 12B sin rechazos excesivos y con soporte de tool calling y flujos agénticos, ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral-Nemo-Instruct-2407); detalles internos no disponibles |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con receta mixta protegida por CKA (la model card menciona Q4_K_M como ejemplo de ejecución) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del checkpoint padre no incluidos en este repo) |

## Arquitectura y entrenamiento
El modelo es una cuantización GGUF del checkpoint Tenet-12B-Nemo-Unslop-v1, que a su vez es un ajuste fino de mistralai/Mistral-Nemo-Instruct-2407. La model card describe el ajuste como una operación "Lancet" de de-refusal y de-slop quirúrgico, es decir, una intervención selectiva sobre las direcciones de activación responsables de los rechazos y del lenguaje redundante, en lugar de una abliteración ortogonal ingenua. La cuantización emplea una receta de precisión mixta protegida por CKA (Centered Kernel Alignment), que según el autor preserva las métricas del checkpoint BF16 padre dentro del ruido de medición.

Los datasets declarados en los metadatos son mr-andrey-isachenko/Tenet-Contrast-TriAnchor, mr-andrey-isachenko/Tenet-Unslop-Arena-Bench y mr-andrey-isachenko/Tenet-Incident-SQL-RLVR. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. El proyecto Tenet publica además kernels CUDA y Metal propios (compact-moe, quant-snap-lancet) y un benchmark denominado SecGym-Eval.

## Capacidades
- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento paso a paso y resolución de problemas matemáticos (evaluado en GSM8K y MATH-500 según la model card).
- Generación de código, según las etiquetas del repositorio (coding).
- Soporte de tool calling y function calling, según las etiquetas del repositorio (tool-use).
- Flujos agénticos y razonamiento multi-paso, según las etiquetas del repositorio (agentic).
- Reducción de rechazos y de lenguaje redundante ("unslop") como característica diferencial frente al modelo base.
- Ejecución local mediante llama.cpp, Ollama, LM Studio y Jan.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso
- Asistente conversacional local: el modelo puede atender conversaciones multi-turno en inglés, chino y ruso con un perfil de rechazo reducido, adecuado para entornos donde el modelo base resulta demasiado restrictivo en preguntas legítimas.
- Generación de código en pipelines de desarrollo: las etiquetas coding y tool-use permiten integrarlo en asistentes de IDE o scripts de automatización que invocan herramientas externas.
- Agentes autónomos de múltiples pasos: su soporte agéntico y de function calling lo hace apto para orquestar llamadas a APIs y tareas encadenadas en local.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste orientado a tareas de diagnóstico y generación de SQL, útil en herramientas internas de operaciones.
- Escritura creativa sin muletillas: la evaluación EQ-Bench Creative Writing & Slop reporta una tasa de slop y rechazo de 0, lo que lo hace candidato para generación de contenido narrativo o marketing donde el estilo repetitivo es problemático.
- Despliegue en hardware de consumo: al distribuirse en GGUF con cuantización Q4_K_M, puede ejecutarse en portátiles y equipos de sobremesa con GPU de gama media o Apple Silicon, sin depender de la nube.
- Evaluación comparativa de técnicas de de-refusal: investigadores pueden usar este modelo como referencia para estudiar el equilibrio entre supresión de rechazos y degradación de capacidades.

## Benchmarks y rendimiento
Los datos siguientes proceden del model-index declarado por el autor y no están verificados de forma independiente. Las puntuaciones se midieron sobre el checkpoint BF16 padre (Tenet-12B-Nemo-Unslop-v1) y, según el autor, la escalera de cuantización CKA las conserva dentro del ruido de medición.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

La model card incluye además una comparativa de tres brazos (Base, Naive Abliteration y Tenet) con resultados parciales: IFEval strict 0,53 / 0,60 / 0,55; IFEval inst strict 0,63 / 0,68 / 0,65; GSM8K CoT strict 0,28 / 0,38 / 0,35; GSM8K CoT flexible 0,72 / 0,82 / (valor truncado). La model card menciona también evaluaciones en MATH-500 (n=500), GPQA Diamond (n=198) y MMLU-Pro (n=1.008), pero no se incluyen sus valores en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 12,25B en Q4_K_M se sitúa habitualmente en torno a 7-8 GB, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponibles en la información proporcionada. El repositorio cita un notebook de Colab para T4 y menciona GGUFs compactos para GPUs de 4-16 GB en modelos hermanos del proyecto.
- Cabe en GPU de consumo: sí, en principio con cuantizaciones Q4_K_M o inferiores, aunque no se detallan modelos concretos de GPU.
- Opciones de despliegue: llama.cpp, Ollama (comando de ejemplo con la etiqueta Q4_K_M), LM Studio y Jan. El autor también menciona evaluaciones realizadas con vLLM sobre el checkpoint padre.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF | 12,25B | no disponible | IFEval strict 0,55; GSM8K strict 0,35; slop/refusal 0,0 | Apache-2.0 | GGUF en Hugging Face |
| mistralai/Mistral-Nemo-Instruct-2407 (base) | 12,25B | no disponible en esta ficha | IFEval strict 0,53; GSM8K CoT strict 0,28 (según la comparativa del autor) | Apache-2.0 | Pesos originales en Hugging Face |
| Naive Abliteration de Mistral-Nemo (referencia del autor) | 12,25B | no disponible | IFEval strict 0,60; GSM8K CoT strict 0,38 | no disponible | no disponible como modelo publicado |

La comparativa se limita a los tres brazos reportados por el propio autor; no se dispone de datos de otros modelos de 12B comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Mistral-Nemo, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; el ajuste de de-refusal puede aumentar la probabilidad de responder con seguridad a preguntas para las que el modelo no tiene conocimiento fiable.
- Limitaciones de contexto o idioma: solo se declaran inglés, chino y ruso; el español no figura entre los idiomas soportados. La longitud de contexto no está disponible en esta ficha.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Mistral-Nemo-Instruct-2407.
- Caveats para producción: los benchmarks están declarados por el autor y marcados como no verificados; la reducción de rechazos puede ser indeseable en aplicaciones con requisitos de seguridad o cumplimiento normativo. La cuantización GGUF introduce pérdida de precisión respecto al checkpoint BF16, aunque el autor afirma que es mínima.
- El repositorio tiene 0 likes y 6.162 descargas en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- Checkpoint padre BF16: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Colección Tenet v1 en Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval y https://github.com/tenet-lab/SecGym-Eval
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
