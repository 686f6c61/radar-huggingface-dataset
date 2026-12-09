# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit es una cuantizacion en 4 bits para MLX de un fine-tune quirurgico del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el laboratorio independiente unipersonal Tenet (mr-andrey-isachenko). El fine-tune, denominado "Abliterated-Unslop-v3", aplica el motor Lancet para reducir comportamientos de rechazo y "slop" (verbosidad y relleno) sobre el checkpoint original, y esta orientado a uso conversacional y de vision-lenguaje. La version publicada aqui es la conversion oficial a MLX 4-bit realizada con la receta de precision mixta Strata-MLX, que preserva en BF16 u 8 bits las partes fragiles del checkpoint (rutas MoE, capas de vision) y comprime solo la capacidad "fria".

El modelo es un MoE de 26.388.641.280 parametros totales con 3B activos (sufijo A3B), lo que lo situa en la categoria de modelos grandes pero eficientes en computo por token, pensados para ejecucion local en Apple Silicon. Su interes actual reside en que combina tres cosas poco habituales en un mismo paquete: cuantizacion 4-bit nativa para MLX con receta mixta, capacidades multimodales (image-text-to-text) y un ajuste fino orientado a reducir rechazos y verbosidad, todo bajo licencia Apache-2.0.

La relevancia practica es que permite ejecutar un modelo de 26B en equipos de consumo con memoria unificada de Apple (el repo pesa 19,6 GB), sin depender de CUDA, y con un pipeline de vision integrado. Esta pensado para desarrolladores que trabajan en macOS y quieren un modelo conversacional con vision, sin las restricciones de un despliegue en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer con torre de vision; receta de cuantizacion Strata-MLX de precision mixta |
| Parametros totales | 26.388.641.280 |
| Parametros activos | 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (precision mixta: rutas MoE y capas fragiles en BF16/8-bit); existe una escalera GGUF oficial en repo separado |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo hermano |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 26B parametros totales y 3B activos por token, con una torre de vision que lo habilita para tareas image-text-to-text. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esa informacion corresponde al autor original (`thinkingmachines/Inkling-2-Mini`) y no se reproduce aqui.

Sobre esa base, Tenet aplica un fine-tune quirurgico con su motor Lancet, orientado a "de-refusal" (reduccion de rechazos) y "de-slop" (reduccion de verbosidad y relleno). El entrenamiento usa tres datasets propios: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`, este ultimo con refuerzo por verificacion (RLVR) sobre tareas SQL de incidentes. La innovacion tecnica destacable de esta publicacion concreta es la receta Strata-MLX: en lugar de una conversion uniforme a 4 bits con `mlx_lm.convert`, mantiene en BF16 u 8 bits las rutas MoE y las partes sensibles del checkpoint, comprimiendo solo la capacidad menos critica, lo que segun el autor preserva las metricas del checkpoint FP8 padre dentro del ruido de medida.

## Capacidades

- Generacion de texto conversacional multi-turno, con ajuste orientado a respuestas concisas y sin rechazos innecesarios.
- Razonamiento y matematicas: resuelve problemas de aritmetica y razonamiento de varios pasos (resultados en GSM8K y MATH-500 en la seccion de benchmarks).
- Vision e image-text-to-text: procesa imagenes junto con texto (descripcion de graficos, analisis de capturas, etc.) mediante la torre de vision del modelo base.
- Capacidades multilingues en ingles, chino y ruso.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; el pipeline y los tags no lo detallan.
- Razonamiento agentico multi-paso: no confirmado en la informacion disponible.
- Capacidad especial de SQL sobre incidentes, derivada del dataset de RLVR `Tenet-Incident-SQL-RLVR`.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo corre nativamente con `mlx` y `mlx-lm`/`mlx-vlm` en Apple Silicon, lo que permite desplegar un chatbot de 26B en un Mac con memoria unificada suficiente sin GPU dedicada.
- Analisis de imagenes y documentos escaneados: al ser image-text-to-text, puede describir graficos, extraer informacion de capturas y responder preguntas sobre imagenes, integrado en flujos de trabajo de escritorio.
- Generacion y depuracion de SQL en contextos de incidentes: el fine-tune incluye RLVR especifico sobre SQL de incidentes, por lo que es adecuado para asistentes de operaciones que redactan consultas de diagnostico.
- Atencion al cliente automatizada en ingles, chino o ruso: el ajuste de "de-slop" reduce respuestas verbosas, lo que mejora la concision en conversaciones multi-turno.
- Prototipado rapido en LM Studio: el modelo esta disponible para busqueda y carga directa en LM Studio con pesos MLX 4-bit, lo que facilita evaluaciones sin escribir codigo.
- Razonamiento matematico asistido: con un 89,9% de acierto en GSM8K (extraccion flexible), es util para tutoria o verificacion de calculos paso a paso en entornos educativos.
- Investigacion sobre alineacion y rechazos: al ser un modelo "abliterated" (de-refusal), sirve como objeto de estudio para analizar como el ajuste fino altera las politicas de rechazo, siempre con las cautelas eticas correspondientes.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint FP8 padre y retenidos en la conversion 4-bit segun la model card). No verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,326 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy / Zero-shot | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 19,6 GB en 4-bit MLX, por lo que se necesita al menos ~20 GB de memoria unificada libre para cargar los pesos, mas margen para el contexto y la cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (M-series Pro/Max/Ultra). En CUDA, usar la version GGUF del repo hermano.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada. No esta pensado para GPUs NVIDIA de consumo con 8-16 GB en esta version MLX; para esos casos el autor remite a sus modelos compactos o a la escalera GGUF.
- Opciones de despliegue: `mlx`, `mlx-lm`, `mlx-vlm`, LM Studio (pesos MLX 4-bit). Para CUDA/Linux/Windows, `llama.cpp` u Ollama con la version GGUF oficial.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B (este) | 26B | 3B | no disponible | Apache-2.0 | MLX 4-bit, GGUF |
| Qwen3.6-16B-A3B (Tenet Compact) | 16B | 3B | no disponible | no disponible | GGUF (~9,7 GiB) |
| Gemma-4-14B-A4B (Tenet Compact) | 14B | 4B | no disponible | no disponible | GGUF (~9,7 GiB) |
| Gemma-4-E4B (Tenet Terse) | 4B | no disponible | no disponible | Apache-2.0 | GGUF (~5,0 GiB) |

La comparativa se limita a los modelos que el propio autor menciona como alternativas en su model card; no se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "abliterated" reduce deliberadamente los rechazos del modelo base; esto puede aumentar el riesgo de generar contenido inapropiado o danino y exige filtros y politicas de uso adicionales en produccion.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; ademas se midieron sobre el checkpoint FP8 padre, no directamente sobre esta conversion 4-bit.
- El rendimiento en MATH-500 es bajo (0,326), por lo que no es adecuado para tareas matematicas complejas mas alla de aritmetica basica.
- Idiomas limitados a ingles, chino y ruso; no hay soporte declarado de castellano.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- Es una cuantizacion 4-bit: puede degradarse en tareas sensibles a la precision numerica, aunque el autor afirma que las metricas se mantienen dentro del ruido de medida.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones; conviene revisarlas antes de un despliegue comercial.
- Modelo mantenido por un laboratorio unipersonal: el soporte, las actualizaciones y la longevidad del proyecto no estan garantizados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint FP8 padre: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Version GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Dataset Contrast-TriAnchor: https://huggingface.co/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Unslop-Arena-Bench: https://huggingface.co/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Incident-SQL-RLVR: https://huggingface.co/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24845085
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
