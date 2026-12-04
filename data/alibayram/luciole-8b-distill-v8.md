# alibayram/luciole-8b-distill-v8

## Resumen

Luciole-8b-distill-v8 es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario alibayram sobre el modelo base alibayram/Luciole-8B-Instruct-1.1-mlx-8bit, que a su vez deriva de la familia Luciole-8B. Se trata de un artefacto de destilación en formato MLX, la librería de Apple para ejecutar y entrenar modelos en silicio de la compañía (chips M1/M2/M3/M4). El repositorio ocupa 3,9 GB y está etiquetado con mlx, lora, luciole y distillation.

El modelo resuelve un problema muy concreto: permitir afinar y desplegar un modelo de 8B en hardware Apple mediante MLX, sin necesidad de GPUs NVIDIA, aplicando un adaptador LoRA de bajo rango sobre una versión ya cuantizada a 8 bits del modelo instruct. Es relevante para desarrolladores que trabajan en entornos macOS y quieren experimentar con destilación o ajuste fino local sin infraestructura de datacenter.

La información pública disponible es muy limitada: no se especifican parámetros exactos, longitud de contexto, idiomas ni resultados de benchmarks. El acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones. Todo lo que no consta en la información proporcionada se marca como "no disponible" en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Luciole-8B; detalles no disponibles) |
| Parámetros totales | 8B (según nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | base en 8 bits (MLX 8bit); el adaptador LoRA se distribuye en el formato del repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA sobre base MLX 8bit) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: se aplica sobre alibayram/Luciole-8B-Instruct-1.1-mlx-8bit, una versión en 8 bits para MLX del modelo instruct Luciole-8B. La técnica LoRA congela los pesos del modelo base e inserta matrices de bajo rango en determinadas capas, lo que reduce drásticamente el número de parámetros entrenables y el coste de ajuste. El nombre "distill" sugiere que el adaptador se obtuvo mediante destilación de conocimiento (probablemente de un modelo mayor o de un profesor), aunque la información proporcionada no detalla el profesor, el dataset ni el procedimiento exacto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El formato MLX implica que el entrenamiento y la inferencia están pensados para el framework de Apple, con soporte nativo para chips de la serie M.

## Capacidades

- Generación de texto instructiva, heredada del modelo base Luciole-8B-Instruct.
- Ajuste fino mediante LoRA, lo que permite especializar el comportamiento del modelo base con un coste reducido.
- Ejecución en hardware Apple mediante MLX (chips M1/M2/M3/M4).
- Destilación: el adaptador está orientado a transferir conocimiento de un modelo profesor, aunque no se detalla cuál.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Ajuste fino local en macOS: un desarrollador con un Mac equipado con chip M-series puede cargar el modelo base en 8 bits con MLX y aplicar este adaptador LoRA para especializar el modelo en un dominio concreto (por ejemplo, atención al cliente) sin GPU dedicada.
- Experimentación con destilación: investigadores que quieran reproducir o estudiar técnicas de destilación de conocimiento sobre un modelo de 8B pueden usar este adaptador como punto de partida y comparar con el modelo base sin destilar.
- Prototipado rápido de asistentes conversacionales: al ejecutarse en MLX sobre hardware de consumo, permite iterar en local sobre prompts y comportamientos antes de desplegar en producción.
- Evaluación de adaptadores LoRA: sirve como caso de estudio para medir el impacto de un adaptador de bajo rango sobre un modelo instruct cuantizado a 8 bits, comparando respuestas antes y después.
- Educación y formación: útil en cursos o talleres sobre MLX, LoRA y destilación, ya que el flujo completo (base + adaptador) cabe en un portátil Apple.
- Investigación sobre cuantización: al combinar un base en 8 bits con un adaptador LoRA, permite estudiar la interacción entre cuantización y ajuste fino en términos de calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 8B en 8 bits, se estima en torno a 8-9 GB de memoria unificada para cargar los pesos, más overhead del adaptador y del contexto (cifra orientativa; no confirmada en la información disponible).
- GPU recomendadas: no aplica GPU NVIDIA de forma nativa; el formato MLX está pensado para chips Apple (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- ¿Cabe en consumer GPU? En el ecosistema Apple, sí en equipos con al menos 16 GB de memoria unificada; en GPUs NVIDIA no es el formato nativo y requeriría conversión.
- Opciones de despliegue: MLX (librería mlx y mlx-lm de Apple). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| alibayram/luciole-8b-distill-v8 | 8B (aprox.) | no disponible | Apache 2.0 | MLX (LoRA) | Gated en HF |
| alibayram/Luciole-8B-Instruct-1.1-mlx-8bit (base) | 8B | no disponible | no disponible | MLX 8bit | HF |
| Modelos instruct de 8B en formato GGUF (p. ej., Llama 3.1 8B Instruct) | 8B | 128K (en el caso de Llama 3.1) | Llama 3.1 Community License | GGUF, safetensors | Público |

La comparación con alternativas está limitada por la falta de datos públicos sobre contexto y rendimiento del modelo Luciole. Los modelos de 8B en GGUF son la alternativa natural para despliegue en CPU/GPU, mientras que este artefacto está atado al ecosistema MLX.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Información pública muy escasa: no se documentan parámetros exactos, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su calidad antes de usarlo.
- Es un adaptador LoRA, no un modelo autónomo: requiere el modelo base alibayram/Luciole-8B-Instruct-1.1-mlx-8bit para funcionar.
- Dependencia del ecosistema Apple: el formato MLX limita su uso a hardware y software de Apple; no es directamente compatible con vLLM, llama.cpp ni servidores NVIDIA.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 8B; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de destilación, que no se detallan.
- Sin benchmarks ni validación publicada: no se recomienda su uso en producción sin una evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alibayram/luciole-8b-distill-v8
- Modelo base: https://huggingface.co/alibayram/Luciole-8B-Instruct-1.1-mlx-8bit
- Librería MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
