# mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3

## Resumen

Tenet-125B-A6B-Qwen3.8-Unslop-v3 es un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-Flash-Next, publicado por el autor independiente mr-andrey-isachenko bajo el paraguas del proyecto Tenet Lab. Se distribuye con licencia Apache 2.0 y está orientado a cargas de trabajo de tipo agéntico: uso de herramientas (tool use), código, razonamiento multi-paso y conversación. El nombre comercial indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 125 000 millones de parámetros totales y unos 6 000 millones activos por token, aunque el recuento real de safetensors asciende a 179 999 981 459 parámetros, dato que conviene tener en cuenta frente a la denominación del repositorio.

El modelo se apoya en un pipeline de ajuste que el autor denomina "Unslop" (versión 3), con entrenamiento por GRPO y datasets propios como Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Incorpora además innovaciones declaradas como MTP (multi-token prediction) y decodificación especulativa, junto con pesos en FP8 pensados para despliegue en vLLM. Su relevancia actual radica en que ofrece una alternativa abierta, con licencia permisiva, para tareas de agentes y generación de código sobre una base Qwen de última generación, aunque con un rendimiento en benchmarks que debe interpretarse con cautela.

El repositorio acumula 3357 descargas y un único "like" en el momento de la consulta, lo que sugiere una adopción todavía incipiente. La documentación incluye enlaces a un paper en Zenodo, un informe de sistemas y una colección de modelos en Hugging Face, así como un ecosistema de herramientas CLI (tenet-lab) para dimensionar VRAM, inspeccionar la salud de la cuantización MoE y podar checkpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, según la denominación del autor; detalles de capas y atención no disponibles |
| Parámetros totales | 179 999 981 459 (según safetensors); el nombre comercial indica 125B |
| Parámetros activos | Aproximadamente 6B (según el sufijo A6B del nombre); no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (pesos publicados); GGUF en el repositorio complementario con IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal); GGUF (repo complementario) |

## Arquitectura y entrenamiento

La model card describe el modelo como una mezcla de expertos (MoE) derivada de Qwen/Qwen3.8-Flash-Next, con un ajuste fino que el autor etiqueta como "Unslop v3" y que se enmarca en una línea de trabajo denominada "Lancet" y "Strata and Tier-Aware MoE". No se detallan en la información disponible el número de capas, la dimensión oculta, el número de expertos por capa ni el mecanismo de enrutamiento. Tampoco se especifica la longitud de contexto nativa ni la composición exacta del dataset de preentrenamiento heredado del modelo base.

En cuanto al entrenamiento, la información proporcionada indica el uso de GRPO (Group Relative Policy Optimization) y hace referencia a tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último aparentemente orientado a tareas de SQL y respuesta a incidentes. Se mencionan también innovaciones técnicas como MTP (multi-token prediction) y decodificación especulativa, así como una receta de cuantización "CKA-protected surgical subspace" para preservar la ortogonalidad del subespacio Lancet al comprimir los pesos. El número de tokens de entrenamiento, la mezcla de datos y la presencia o no de RLHF/DPO adicional no están disponibles.

## Capacidades

- Generación de texto conversacional multi-turno, con etiquetas think para modos de razonamiento explícito según la model card.
- Razonamiento matemático y resolución de problemas aritméticos y de competición (resultados declarados en GSM8K y MATH-500).
- Generación y asistencia en código, con soporte declarado para tool calling y function calling.
- Uso de agentes y razonamiento multi-paso (tags "agentic" y "tool-use").
- Capacidades multilingües limitadas a inglés, chino y ruso.
- Soporte de decodificación especulativa y MTP para acelerar la inferencia.
- Compatibilidad con endpoints (tag "endpoints_compatible") y despliegue en vLLM y OpenRouter.
- Capacidad declarada de procesamiento image-text-to-text en los tags, aunque la model card no detalla el soporte de visión.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, incidencias, estado de cuenta), aprovechando su orientación agéntica y su soporte de function calling para encadenar llamadas a APIs.
- Generación de código en producción: integrable en pipelines de CI/CD para autocompletar, revisar o generar tests, con soporte de tool calling para invocar linters, compiladores o ejecutores de tests dentro del bucle del agente.
- Asistentes de agentes autónomos: su entrenamiento con GRPO y su etiqueta "agentic" lo hacen adecuado para tareas de planificación multi-paso donde el modelo debe decidir qué herramienta invocar en cada iteración.
- Análisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste específico para generar consultas SQL y diagnosticar incidentes a partir de logs o descripciones, útil en equipos de SRE y operaciones.
- Razonamiento matemático asistido: con un 96,9 % declarado en GSM8K, puede emplearse en herramientas educativas o de validación de cálculos paso a paso, aunque con verificación humana en contextos críticos.
- Despliegue en infraestructura propia con FP8: los pesos en FP8 y el soporte de vLLM permiten servir el modelo en clústeres con GPU Hopper, reduciendo el coste de memoria frente a FP16.
- Evaluación comparativa interna: dado que el autor publica sus propios benchmarks y datasets de arena, puede usarse como referencia en pruebas A/B de calidad conversacional frente a otros modelos Qwen ajustados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6654 |
| IFEval | Instruction-level Strict Accuracy | 0,6499 |
| MATH-500 | Accuracy | 0,5320 |
| GSM8K | Strict Match | 0,9689 |
| GSM8K | Accuracy | 0,9697 |
| GSM8K | Flexible Extract | 0,9697 |
| GPQA Diamond | Accuracy (zero-shot) | 0,3485 |
| MMLU-Pro | Accuracy | 0,5129 |

No se han publicado en la información disponible resultados de HumanEval, MBPP ni otros benchmarks de código, a pesar de la orientación del modelo hacia tool use y programación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 180 000 millones de parámetros, en FP8 se necesitan aproximadamente 180 GB solo para pesos, más overhead de activaciones y KV cache; en cuantizaciones GGUF de 4 bits el peso ronda los 90-100 GB, y en IQ2_XS podría situarse en torno a 50-60 GB, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: para FP8, GPU Hopper como H100 (80 GB) en configuración multi-GPU (al menos 3-4 unidades) o H200; para GGUF de baja cuantización, configuraciones multi-GPU con A100 80 GB o RTX 6000 Ada.
- ¿Cabe en GPU de consumo? No de forma completa en una sola GPU de consumo. Con cuantizaciones IQ2_XS o IQ3_M podría intentarse en configuraciones multi-GPU con RTX 4090 (24 GB) x 3 o x 4, pero el rendimiento y la calidad se verían comprometidos.
- Opciones de despliegue: vLLM (soporte nativo de FP8 y decodificación especulativa), llama.cpp, Ollama y LM Studio mediante los GGUF del repositorio complementario, y OpenRouter como servicio gestionado.
- Latencia y throughput: no disponibles. La decodificación especulativa y MTP deberían mejorar el throughput respecto a un MoE sin estas técnicas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | 180B totales / ~6B activos | No disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible en la información | No disponible | No disponible en la información | Hugging Face |
| Otros finetunes Qwen de gran tamaño | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tomarse como indicativos.
- El recuento real de parámetros (180B) difiere del nombre comercial (125B), lo que puede generar confusión al dimensionar infraestructura.
- Cobertura lingüística limitada a inglés, chino y ruso; no hay soporte declarado de español.
- No se detalla la longitud de contexto, lo que impide planificar cargas con ventanas largas.
- El modelo base Qwen3.8-Flash-Next no está identificado con detalle en la información disponible, lo que dificulta evaluar la procedencia de los datos de preentrenamiento y los sesgos heredados.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dominios factuales (GPQA Diamond con 34,8 % sugiere un rendimiento limitado en ciencia avanzada).
- La model card advierte de que las cuantizaciones automáticas de terceros degradan la ortogonalidad del subespacio Lancet; se recomienda usar los GGUF oficiales.
- La licencia Apache 2.0 permite uso comercial, pero el ecosistema del autor incluye productos de pago (AppSec Pro Pack) y créditos de GPU, lo que conviene separar de la licencia del modelo.
- El bajo número de "likes" y la naturaleza independiente del autor aconsejan validación propia antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Repositorio GGUF complementario: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección Tenet v3 en Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
