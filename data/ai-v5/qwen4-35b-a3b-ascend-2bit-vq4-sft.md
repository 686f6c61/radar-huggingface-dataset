# ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-SFT

## Resumen

Qwen4-35B-A3B-Ascend-2bit-VQ4-SFT es un checkpoint de generacion de texto publicado por el usuario ai-v5, derivado del modelo base ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ, que a su vez parte del modelo upstream Qwen/Qwen4-35B-A3B. Se trata de un ajuste fino supervisado (SFT) de parametros completos sobre una version ya cuantizada del modelo, manteniendo el formato de expertos enrutados a 2,356 bits de media por peso. El objetivo declarado es mejorar el rendimiento en tareas de validez silogistica sin degradar el conocimiento general.

El checkpoint es relevante por su enfoque poco habitual: aplicar SFT sobre pesos ya cuantizados a muy baja precision (formato VQ4, orientado a hardware Ascend) en lugar de cuantizar despues del ajuste. Esto permite observar como responde un modelo MoE cuantizado a un entrenamiento corto (64 pasos) y si las ganancias en una tarea especifica se transfieren sin coste apreciable en benchmarks generales como MMLU-Pro.

El modelo es solo texto, soporta ingles y chino, se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 56,1 GB en formato safetensors. No se han publicado datos sobre longitud de contexto, numero de parametros activos ni composicion del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con expertos enrutados; detalles completos no disponibles |
| Parametros totales | 35B (segun la nomenclatura del identificador; no confirmado en la model card) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato VQ4 con media de 2,356 bits por peso en expertos enrutados; resto de pesos en precision no especificada |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 56,1 GB |
| Modelo base | ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ |
| Hardware objetivo | Ascend (segun tags del repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) en el que solo una fraccion de los parametros se activa por token. La particularidad de esta release es que los expertos enrutados se almacenan en un formato de cuantizacion vectorial VQ4 con un promedio de 2,356 bits por peso, lo que reduce drasticamente el espacio ocupado frente a los pesos originales. Los tags del repositorio indican que el formato esta pensado para hardware Ascend.

El entrenamiento consistio en 64 pasos de ajuste fino supervisado de parametros completos sobre el checkpoint PTQ (post-training quantization). Se aplico un calentamiento (warmup) de ocho pasos y una tasa de aprendizaje de 3e-6 para los parametros no pertenecientes a los expertos. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El proceso de exportacion mantiene el mismo formato de 2,356 bits de media por peso que el modelo de partida.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento logico y silogistico: el ajuste se evaluo especificamente en un test de validez silogistica (SemEval-2026 Task 11, subtarea 1), donde el modelo mejora de forma notable respecto al checkpoint cuantizado de partida.
- Conocimiento general y respuesta a preguntas de nivel universitario, medido con MMLU-Pro.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido (thinking mode).
- El alcance declarado es exclusivamente texto (text-only checkpoint).

## Casos de uso

- Evaluacion de tecnicas de cuantizacion extrema: el modelo sirve como referencia para estudiar como afecta un formato de 2,356 bits por peso al rendimiento en razonamiento logico y conocimiento general, comparando directamente con el checkpoint PTQ de origen.
- Investigacion en ajuste fino sobre pesos cuantizados: permite reproducir el experimento de aplicar SFT de parametros completos sobre un modelo ya cuantizado y medir la transferencia de mejoras entre tareas.
- Razonamiento silogistico y validacion de argumentos: dado el salto de 17,28 puntos porcentuales en SemEval-2026 Task 11, es adecuado para prototipos de verificacion de validez deductiva en ingles.
- Despliegue en hardware Ascend: el formato VQ4 y los tags del repositorio lo orientan a entornos con aceleradores Ascend, donde el ahorro de memoria es critico.
- Experimentacion academica con modelos MoE de baja precision: util para comparar el comportamiento de expertos enrutados cuantizados frente a versiones en precision completa.
- Procesamiento de texto bilingue ingles-chino en entornos con restricciones severas de memoria, siempre que se valide previamente la calidad de salida en el dominio concreto.

## Benchmarks y rendimiento

| Benchmark | VQ4-PTQ (base) | VQ4-SFT (este modelo) | Cambio |
|---|---:|---:|---:|
| SemEval-2026 Task 11, subtarea 1 (191 items, ingles) | 78,53 % (150/191) | 95,81 % (183/191) | +17,28 pp |
| MMLU-Pro (12.032 items) | 52,78 % (6.351/12.032) | 52,57 % (6.325/12.032) | −0,22 pp (IC 95 % pareado: [−0,70, +0,27]) |

Metodologia declarada: SemEval usa generacion codiciosa (greedy) y las respuestas no parseables cuentan como incorrectas; MMLU-Pro se puntua con la mayor probabilidad del siguiente token entre las opciones disponibles. Los prompts y el criterio de puntuacion se mantienen fijos en cada comparacion pareada. En el test SemEval, 36 respuestas pasaron de incorrectas a correctas y 3 en sentido contrario.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 56,1 GB en safetensors; el formato VQ4 de 2,356 bits por peso en expertos reduce el peso en memoria respecto a un modelo de 35B en BF16 (que requeriria aproximadamente 70 GB solo en pesos), pero no se publica una cifra exacta de VRAM necesaria.
- GPU recomendadas: no disponible en la informacion proporcionada. Los tags indican orientacion a hardware Ascend, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no confirmada; dado el tamano del repositorio (56,1 GB), no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional o descarga parcial de expertos.
- Opciones de despliegue: no se especifican en la model card frameworks soportados (vLLM, llama.cpp, Ollama, TGI). El formato VQ4 y la orientacion a Ascend sugieren que el soporte depende de toolchains especificos de ese ecosistema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-2bit-VQ4-SFT (este) | 35B (nomenclatura) | no disponible | Apache 2.0 | SFT sobre base cuantizada VQ4; 95,81 % en SemEval, 52,57 % en MMLU-Pro |
| ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ | 35B (nomenclatura) | no disponible | Apache 2.0 (segun repo) | Checkpoint de cuantizacion sin SFT; 78,53 % en SemEval, 52,78 % en MMLU-Pro |
| Qwen/Qwen4-35B-A3B (upstream) | 35B (nomenclatura) | no disponible | no disponible en la informacion | Modelo original en precision completa; sin resultados comparables publicados en esta ficha |

No se dispone de datos de benchmarks del modelo upstream en la informacion proporcionada, por lo que no es posible cuantificar la perdida o ganancia respecto a la version sin cuantizar.

## Limitaciones y advertencias

- Solo texto e idiomas ingles y chino; no se declara soporte de otros idiomas.
- La cuantizacion a 2,356 bits por peso en expertos enrutados puede introducir degradaciones no medidas en tareas distintas de las evaluadas.
- Las ganancias se concentran en una unica tarea (SemEval-2026 Task 11) con 191 items; el intervalo de confianza de MMLU-Pro incluye el cero, por lo que no hay evidencia de mejora en conocimiento general.
- Riesgo de alucinacion y de respuestas inexactas: la propia model card advierte que las salidas pueden ser imprecisas, incompletas o sesgadas.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO).
- El modelo se publica como artefacto de investigacion; el autor recomienda validar de forma independiente antes de confiar en sus salidas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un upstream cuya licencia no se detalla en la informacion disponible; conviene verificar la cadena de licencias antes de un despliegue en produccion.
- El soporte de herramientas de inferencia para el formato VQ4 en Ascend no esta documentado en la model card, lo que puede limitar la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-SFT
- Modelo base (PTQ): https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SemEval-2026 Task 11: https://github.com/neuro-symbolic-ai/semeval_2026_task_11
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
