# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 es un ajuste fino (fine-tune) del modelo Qwen/Qwen4-35B-A3B realizado por el laboratorio independiente de una sola persona mr-andrey-isachenko. El modelo parte de una arquitectura MoE (mixture of experts) de Qwen y aplica sobre ella una combinacion de tecnicas de "de-refusal" (eliminacion de rechazos) y "de-slop" (limpieza de respuestas genericas) mediante el motor propio denominado Lancet, seguido de un entrenamiento GRPO (Group Relative Policy Optimization) con compuerta de unslop. El resultado se distribuye como checkpoint completo en BF16 safetensors, sin codigo personalizado ni necesidad de `trust_remote_code`.

El modelo declara 56.823.261.843 parametros totales en safetensors, aunque la nomenclatura "35B-A3B" sugiere un modelo MoE con aproximadamente 35B parametros totales y 3B activos por token; la discrepancia entre ambas cifras no queda aclarada en la informacion disponible. El repositorio ocupa 113,7 GB y esta pensado para despliegue directo en vLLM, proveedores de OpenRouter, GGUF y MLX.

Su relevancia actual radica en que propone una alternativa a la ablacion ingenua (naive abliteration), que suele degradar el razonamiento del modelo. Segun el autor, Lancet preserva la ortogonalidad del subespacio quirurgico y mantiene intactos el 96 % de los expertos y el router MoE sin deriva (drift 0.00). El modelo declara licencia Apache-2.0 y soporte para ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), fine-tune de Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8 E4M3, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, LoRA nativo GGUF (281 KB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) identificada en los tags como `qwen4_moe`. El proceso de ajuste combina tres piezas: el motor Lancet para de-refusal y de-slop quirurgico, un entrenamiento GRPO con compuerta de unslop y una exportacion final a BF16 safetensors. El autor reporta que el ajuste mantiene un factor de cresta maximo por fila (max row crest-factor) de 18,48 (por debajo del umbral de 25,0), una deriva de pesos del router MoE de 0,00 y una ratio de expertos no tocados de 0,96, tanto en BF16 como en FP8 E4M3.

Los datasets empleados en el proceso son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, todos publicados por el mismo autor. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion detallada del dataset. El modelo incluye soporte para MTP (multi-token prediction) y decodificacion especulativa, segun los tags. No se documenta el uso de RLHF/DPO mas alla del GRPO mencionado.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (resultados declarados en MATH-500, GSM8K y GPQA Diamond).
- Generacion de codigo y tareas de tipo coding.
- Tool calling y function calling (tag `tool-use`).
- Comportamiento agente y razonamiento multi-paso (tag `agentic`).
- Capacidades multilingues en ingles, chino y ruso.
- Capacidades de vision e imagen-a-texto (pipeline `image-text-to-text`).
- Modo de decodificacion especulativa mediante MTP.
- Comportamiento de de-refusal: el modelo evita rechazos innecesarios en consultas que un modelo base rechazaria.
- Comportamiento de "unslop": reduce respuestas genericas o de relleno.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto conversacional y tool calling para consultar sistemas de ticketing o CRM, aprovechando su entrenamiento en comportamiento agente.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion de errores, con despliegue via vLLM u OpenRouter.
- Analisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en tareas de diagnostico de incidentes y generacion de consultas SQL, util para equipos de SRE y data engineering.
- Asistencia matematica y cientifica: con resultados declarados de 0,868 en MATH-500 y 0,69697 en GPQA Diamond, puede emplearse como asistente en resolucion de problemas cuantitativos y preguntas de nivel graduado.
- Razonamiento agente multi-paso: para orquestacion de agentes que requieren planificacion, uso de herramientas y ejecucion de pasos encadenados.
- Despliegue en local con cuantizacion GGUF: mediante Ollama o LM Studio con Q4_K_M para equipos con VRAM limitada, gracias al repositorio GGUF companion con receta CKA-protegida.
- Evaluacion de seguridad y red-teaming: al ser un modelo "abliterated", puede usarse para estudiar comportamientos de rechazo y calibracion de filtros en pipelines de moderacion.
- Procesamiento de documentos con vision: el pipeline image-text-to-text permite extraccion de informacion de imagenes y documentos escaneados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), fuente Tenet OpenEvals (vLLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,785582 |
| IFEval | Instruction-level Strict Accuracy | 0,85012 |
| MATH-500 | Accuracy | 0,868 |
| GSM8K | Strict Match | 0,854435 |
| GSM8K | Accuracy | 0,949204 |
| GSM8K | Flexible Extract | 0,949204 |
| GPQA Diamond | Accuracy | 0,69697 |
| GPQA Diamond | Zero-shot Accuracy | 0,69697 |
| MMLU-Pro | Accuracy | 0,764881 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint completo ocupa 113,7 GB, por lo que requiere al menos 2 GPU de 80 GB (A100/H100) o 4 GPU de 40 GB en BF16.
- En FP8 E4M3: aproximadamente la mitad del peso, alrededor de 57 GB, lo que permite desplegarlo en una sola A100 80 GB o H100 80 GB.
- En GGUF Q4_K_M: el repositorio companion ofrece cuantizaciones que reducen el peso a una fraccion del original; el autor sugiere que la familia Tenet incluye variantes por debajo de 10 GiB para GPU de 6-16 GB, aunque para este modelo concreto de 56,8B parametros totales la cuantizacion Q4_K_M seguira requiriendo del orden de 30-35 GB de VRAM, por lo que no cabe en GPU consumer de 24 GB en su totalidad.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16/FP8; para cuantizaciones GGUF, RTX 4090 24 GB puede ejecutar el modelo con offload parcial a CPU, y Mac con memoria unificada de 64 GB o superior.
- Opciones de despliegue: vLLM (soporte nativo declarado), OpenRouter providers, llama.cpp, Ollama, LM Studio, MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 | 56,8B (MoE) | no disponible | Apache-2.0 | Hugging Face, GGUF companion, OpenRouter |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | Hugging Face |
| Naive abliteration de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible |

El autor compara su enfoque con la ablacion ingenua (naive abliteration) en tres metricas de preservacion estructural: max row crest-factor (18,48 frente al umbral de 25,0), deriva del router MoE (0,00) y ratio de expertos no tocados (0,96). No se dispone de comparativas de rendimiento en benchmarks frente a otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Al ser un modelo "abliterated", se ha eliminado el comportamiento de rechazo; esto puede producir respuestas a solicitudes que otros modelos rechazarian, con implicaciones de seguridad y cumplimiento normativo.
- El proceso de de-slop puede alterar el estilo de respuesta de formas no documentadas; conviene validar en el dominio de uso.
- La discrepancia entre la nomenclatura "35B" y los 56,8B parametros reales en safetensors no queda aclarada; verificar el numero de parametros activos antes de planificar el despliegue.
- La longitud de contexto no esta documentada en la informacion disponible.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no esta garantizado ni documentado.
- El autor advierte que las cuantizaciones automaticas de terceros degradan la ortogonalidad del subespacio Lancet y recomienda usar exclusivamente el repositorio GGUF oficial con receta CKA-protegida.
- Licencia Apache-2.0 permite uso comercial, pero el caracter abliterated puede entrar en conflicto con politicas de moderacion de plataformas de despliegue.
- Modelo desarrollado por un laboratorio independiente de una sola persona; el soporte y mantenimiento a largo plazo no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Repositorio GGUF companion: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoria FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Perfil tenet-lab: https://huggingface.co/tenet-lab
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
