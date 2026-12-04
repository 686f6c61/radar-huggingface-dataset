# mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3 es un fine-tune del modelo `thinkingmachines/Inkling-2-Mini` realizado por el investigador independiente mr-andrey-isachenko. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26.388.646.440 parámetros totales y aproximadamente 3B parámetros activos por token (de ahí el sufijo A3B), orientado a generación de texto, uso de herramientas, código y conversación multi-turno. El checkpoint se distribuye en formato FP8 (E4M3) listo para vLLM y proveedores de tipo OpenRouter, además de contar con cuantizaciones oficiales GGUF y MLX-4bit en repositorios complementarios.

El modelo aplica el motor de intervención "Lancet", que el autor describe como una cirugía de subespacio bi-proyectada que preserva la norma: identifica la dirección de rechazo tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), elimina el componente de forma bidireccional y restaura exactamente la norma residual. El resultado es un modelo "abliterated" o "uncensored" que mantiene las magnitudes de activación y las distribuciones de tokens aguas abajo. Posteriormente se finaliza con un proceso de GRPO ("gated unslop GRPO") para reducir el estilo redundante o "slop" en las respuestas.

La relevancia actual del modelo reside en su enfoque de publicación listo para producción: sin código personalizado, sin `trust_remote_code` ni `auto_map`, con pesos FP8 compatibles directamente con vLLM y con una escalera completa de cuantizaciones GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) protegidas mediante CKA para preservar la ortogonalidad del subespacio Lancet. El modelo declara soporte para inglés, chino y ruso, y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer; fine-tune de thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26.388.646.440 |
| Parametros activos | Aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo; GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MLX-4bit (Strata-MLX mixto) |
| Idiomas soportados | Ingles, chino, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8 E4M3); GGUF en repositorio complementario; MLX-4bit en repositorio complementario |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, una arquitectura MoE con 26.388 millones de parámetros totales y aproximadamente 3B activos por token. Sobre esa base, el autor aplica el motor Lancet, descrito como una cirugía de subespacio bi-proyectada que preserva la norma: localiza la dirección de rechazo en las proyecciones de entrada y salida, elimina el componente en ambas direcciones y restaura exactamente la norma residual para conservar las magnitudes de activación y las distribuciones de tokens aguas abajo. Esto difiere de la abliteración ingenua, que puede degradar la coherencia al alterar las normas de activación.

Tras la intervención, el modelo se finaliza con un proceso de GRPO ("gated unslop GRPO") orientado a reducir respuestas redundantes o de estilo vacío. Los datasets empleados incluyen `mr-andrey-isachenko/Tenet-Contrast-TriAnchor`, `mr-andrey-isachenko/Tenet-Unslop-Arena-Bench` y `mr-andrey-isachenko/Tenet-Incident-SQL-RLVR`. El checkpoint se exporta directamente en FP8 (E4M3) sin código personalizado, sin `trust_remote_code` y sin `auto_map`, de modo que encaja en vLLM y en proveedores de OpenRouter. El autor advierte que los cuantizadores uniformes genéricos comprimen las puertas del router MoE de forma homogénea y degradan la ortogonalidad del subespacio Lancet, por lo que recomienda usar las cuantizaciones oficiales protegidas con CKA.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (resultados declarados en GSM8K, MATH-500 y GPQA Diamond).
- Codificación y uso de herramientas (tags `coding`, `tool-use`, `agentic`).
- Soporte de tool calling / function calling según los tags del modelo.
- Capacidades agénticas y razonamiento multi-paso (tag `agentic`).
- Multilingüe: inglés, chino y ruso.
- Modo "uncensored" / "abliterated": se ha eliminado la dirección de rechazo mediante la cirugía Lancet.
- Entrada image-text-to-text según los tags de Hugging Face (el pipeline declarado es text-generation).
- Compatibilidad con vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX en Apple Silicon.
- Etiquetas think mencionadas en la model card como parte del formato de razonamiento del modelo base.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés, chino o ruso, con la ventaja de un checkpoint FP8 que se despliega directamente en vLLM sin código personalizado.
- Generación de código en producción: los tags `coding` y `tool-use` indican soporte para integrarse en pipelines de CI/CD y en asistentes de programación que requieran function calling.
- Agentes autónomos multi-paso: el tag `agentic` y el soporte de tool calling permiten construir flujos de razonamiento encadenado con llamadas a herramientas externas.
- Despliegue en proveedores tipo OpenRouter: el formato FP8 E4M3 y la ausencia de `trust_remote_code` facilitan la integración directa en plataformas de inferencia gestionada.
- Ejecución local en Apple Silicon: los pesos MLX-4bit con precisión mixta (routers y torre de visión congelados, capas quirúrgicas CKA a 6 bits) permiten usar el modelo en memoria unificada de Mac y en LM Studio.
- Ejecución en GPU de consumo: las cuantizaciones GGUF oficiales (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) permiten desplegar el modelo con llama.cpp u Ollama en equipos con VRAM limitada.
- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio de cirugía de subespacio que preserva la norma, con un inspector interactivo FP8 y abliteration disponible en Hugging Face Spaces.
- Análisis de SQL e incidentes: el dataset `Tenet-Incident-SQL-RLVR` sugiere un entrenamiento orientado a tareas de consulta SQL y resolución de incidentes, aprovechable en asistentes de operaciones.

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
| GPQA Diamond | Accuracy | 0,4192 |
| GPQA Diamond | Zero-shot Accuracy | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

No se han publicado en la información disponible resultados de benchmarks de otros modelos comparables ni cifras de HumanEval u otros conjuntos de código.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa aproximadamente 20,2 GB en el repositorio, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos en FP8 sin overhead adicional.
- Cuantizaciones GGUF: IQ4_XS y Q4_K_M reducen el peso a un rango aproximado de 13-15 GB, Q5_K_M a unos 16-18 GB, Q6_K a unos 19-20 GB y Q8_0 a unos 26-28 GB (estimaciones orientativas según el tamaño del repositorio; no confirmadas en la información disponible).
- GPU recomendadas: para FP8, GPUs con soporte nativo de FP8 como H100, H200 o L40S; para cuantizaciones GGUF, RTX 4090 (24 GB) puede ejecutar Q4_K_M y Q5_K_M, y GPUs con 16 GB pueden ejecutar IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: sí, mediante las cuantizaciones GGUF oficiales en llama.cpp u Ollama, y en Apple Silicon mediante los pesos MLX-4bit.
- Opciones de despliegue: vLLM (recomendado para FP8), llama.cpp, Ollama, LM Studio, MLX en Apple Silicon y proveedores de OpenRouter.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26,39B | ~3B | No disponible | Apache 2.0 | HF (FP8, GGUF, MLX) |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | No disponible | No disponible | HF |
| Alternativas MoE de ~26B con ~3B activos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo ha sido sometido a un proceso de abliteración ("uncensored") que elimina la dirección de rechazo; esto puede producir respuestas ante solicitudes que el modelo base rechazaría, con implicaciones éticas y de cumplimiento normativo.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento en MATH-500 es bajo (0,326), lo que sugiere limitaciones en matemáticas de competición frente a GSM8K (0,899).
- El autor advierte que los cuantizadores uniformes genéricos degradan la ortogonalidad del subespacio Lancet; deben usarse las cuantizaciones oficiales protegidas con CKA.
- Idiomas soportados limitados a inglés, chino y ruso; no se declara soporte de castellano.
- No se especifica la longitud de contexto en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede conllevar riesgos reputacionales y de cumplimiento según la jurisdicción.
- El modelo está publicado por un investigador individual, sin el respaldo de una organización con procesos de revisión formales.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- MLX-4bit oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab T4: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Space inspector FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
