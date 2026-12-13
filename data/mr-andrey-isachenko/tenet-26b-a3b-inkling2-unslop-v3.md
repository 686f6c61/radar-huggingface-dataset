# mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3 es un ajuste fino (finetune) del modelo thinkingmachines/Inkling-2-Mini, publicado por el desarrollador independiente mr-andrey-isachenko dentro de la familia "Tenet". Se trata de un modelo de mezcla de expertos (MoE) con 26.388.646.440 parámetros totales (aproximadamente 26,4 mil millones) y unos 3 mil millones de parámetros activos por token (la designación A3B), orientado a generación de texto, uso de herramientas (tool-use), razonamiento agéntico y código, con soporte declarado para image-text-to-text.

El modelo parte de una base multimodal y se ha refinado mediante un pipeline propio del autor que incluye las recetas "Unslop", "Lancet" y "Basalt", con entrenamiento GRPO y datasets propios como Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Se distribuye en safetensors con pesos en fp8 y está pensado para servir con vLLM y para su publicación en OpenRouter, además de contar con cuantizaciones GGUF y MLX en repositorios complementarios.

Su relevancia práctica radica en que ofrece un modelo MoE de 26B con solo 3B activos, lo que reduce el coste de inferencia frente a modelos densos del mismo tamaño, y en que su licencia Apache-2.0 permite uso comercial sin restricciones adicionales. La información pública sobre arquitectura interna, composición exacta del dataset y contexto máximo es limitada, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, derivada de thinkingmachines/Inkling-2-Mini; pipeline Tenet (Lancet, Unslop, Basalt) |
| Parametros totales | 26.388.646.440 (26,4 B) |
| Parametros activos | Aproximadamente 3 B (designación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (pesos publicados); GGUF IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 en repo complementario; MLX 4-bit en repo complementario |
| Idiomas soportados | en, zh, ru (declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF y MLX en repositorios complementarios |

## Arquitectura y entrenamiento

El modelo es un finetune de thinkingmachines/Inkling-2-Mini, un MoE multimodal (image-text-to-text) del que no se detallan públicamente el número de expertos, la dimensión oculta ni la ventana de contexto. La designación 26B-A3B indica 26,4 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, lo que sitúa el coste de cómputo por token en el rango de un modelo denso de 3B. Los pesos se publican en fp8, probablemente mediante modelopt (etiqueta presente en el repo), lo que reduce el tamaño del repo a 20,2 GB.

El entrenamiento combina ajuste supervisado sobre datasets propios (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) con refuerzo mediante GRPO, según las etiquetas del repositorio. Las recetas "Unslop", "Lancet" y "Basalt" son específicas del autor y no están documentadas en detalle en la información disponible; la model card menciona además una receta de subespacio quirúrgico protegido por CKA aplicada a las versiones GGUF y MLX. No se dispone de datos sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO más allá de la mención a GRPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento y matemáticas: resultados declarados en GSM8K, MATH-500 y GPQA Diamond (ver sección de benchmarks).
- Codificación y tareas de ingeniería, con etiquetas explícitas de coding y agentic.
- Uso de herramientas y function calling (tool-use), con compatibilidad declarada con endpoints y vLLM.
- Razonamiento agéntico multi-paso y flujos de agente.
- Procesamiento image-text-to-text (visión) heredado del modelo base Inkling-2-Mini.
- Modo de instrucciones estrictas, evaluado con IFEval.
- Capacidad SQL y de análisis de incidentes, según el dataset Tenet-Incident-SQL-RLVR.
- No se documenta soporte de audio ni modo thinking explícito más allá de las etiquetas think del modelo base.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno en inglés, chino y ruso con un coste de inferencia bajo gracias a sus 3B parámetros activos, adecuado para despliegues de alto volumen donde un modelo denso de 26B sería prohibitivo.
- Generación de código en producción: sus etiquetas de coding y tool-use permiten integrarlo en pipelines de CI/CD para autocompletar, revisar parches o generar tests, con la ventaja de que el throughput por GPU es superior al de un denso equivalente.
- Agentes con uso de herramientas: la combinación de razonamiento agéntico y function calling lo hace apto para orquestadores que consultan APIs, bases de datos o servicios externos en varios pasos.
- Análisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste específico para diagnosticar incidentes y generar consultas SQL, útil en herramientas de observabilidad y SRE.
- Asistente multimodal de documentos: al heredar image-text-to-text del modelo base, puede extraer y razonar sobre texto en imágenes dentro de flujos de digitalización.
- Razonamiento matemático asistido: con un 89,9 % de accuracy en GSM8K, es utilizable para tutoría o verificación de cálculos en aplicaciones educativas, aunque no para matemáticas de competición (32,6 % en MATH-500).
- Despliegue en Apple Silicon: la disponibilidad de pesos MLX 4-bit permite ejecutar el modelo en Macs con memoria unificada, útil para prototipado local y entornos sin GPU NVIDIA.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,3260 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU estándar, etc.) en la información disponible, ni comparaciones verificadas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp8: en torno a 26-28 GB solo para pesos, más overhead de KV cache; requiere GPU de 40 GB o superior (A100 40/80 GB, H100, L40S).
- Cuantizaciones GGUF del repo complementario: IQ4_XS y Q4_K_M permiten ajustar el modelo en GPUs de 16-24 GB (RTX 4090, RTX 3090, A10G), con pérdida de calidad asociada.
- MLX 4-bit para Apple Silicon: viable en Macs con memoria unificada de 32 GB o más.
- Despliegue recomendado: vLLM (soporte declarado y usado en las evaluaciones), llama.cpp / Ollama / LM Studio para GGUF, y MLX para Apple Silicon.
- Latencia y throughput: no disponibles de forma oficial; por la relación 3B activos / 26B totales, el throughput esperado es sustancialmente mayor que el de un denso de 26B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26,4 B | ~3 B | no disponible | Apache-2.0 | Finetune de Inkling-2-Mini, fp8, GGUF y MLX disponibles |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo base multimodal del que deriva este finetune |
| Modelos MoE de ~30B con ~3B activos (familia Qwen, etc.) | ~30 B | ~3 B | variable | variable | Categoría comparable por coste de inferencia; no se dispone de comparación verificada con este modelo |

No se dispone de datos suficientes para establecer una comparativa cuantitativa fiable con alternativas concretas; la comparación con el modelo base y con otros MoE de activación similar queda pendiente de evaluaciones independientes.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tomarse con cautela.
- El rendimiento en matemáticas avanzadas es limitado: 32,6 % en MATH-500, muy por debajo de modelos especializados.
- GPQA Diamond en 41,9 % indica capacidad de razonamiento científico moderada, no de nivel frontera.
- Cobertura de idiomas declarada solo para inglés, chino y ruso; el rendimiento en castellano no está documentado.
- No se especifica la longitud de contexto, lo que dificulta planificar despliegues con documentos largos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero las recetas propietarias del autor (Lancet, Unslop, Basalt) y los servicios asociados (Foundry, Pro Pack) tienen condiciones propias ajenas a la licencia del modelo.
- El ecosistema alrededor del modelo incluye enlaces promocionales y de pago; conviene evaluar el modelo de forma independiente antes de adoptarlo en producción.
- El modelo base es de un proveedor (thinkingmachines) cuya licencia y condiciones de uso originales conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Pesos MLX 4-bit: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
