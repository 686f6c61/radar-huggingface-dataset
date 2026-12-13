# mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2

## Resumen

Tenet-24B-Mistral3.1-Unslop-v2 es un ajuste fino del modelo Mistral-Small-3.1-24B-Instruct-2503 de Mistral AI, desarrollado por el autor independiente mr-andrey-isachenko dentro de su familia de modelos Tenet. El modelo parte de una base multimodal de 24.011.361.280 parametros y aplica un proceso de "de-refusal" y "de-slop" quirurgico mediante el motor Lancet, finalizado con un entrenamiento GRPO (Group Relative Policy Optimization) con puertas de control ("gated unslop"). El resultado se exporta como un checkpoint listo para proveedores en FP8 (E4M3).

La propuesta del modelo es reducir las respuestas evasivas o excesivamente verbosas del modelo base, manteniendo a la vez un comportamiento seguro, y empaquetarlo en un formato que se puede desplegar directamente en vLLM u OpenRouter sin codigo personalizado ni `trust_remote_code`. El repositorio pesa 62,5 GB e incluye pesos en safetensors compatibles con la libreria transformers.

Por su tamano, contexto y licencia Apache-2.0, se posiciona como una alternativa practica para despliegues de agentes, uso de herramientas y generacion de codigo en entornos donde se necesita un modelo de 24B con capacidad de vision y bajo coste de integracion. La model card declara resultados propios en IFEval, GSM8K, MATH-500, GPQA Diamond y MMLU-Pro, aunque no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Mistral-Small-3.1-24B-Instruct-2503) |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | FP8 (E4M3) como formato principal; se mencionan GGUF y MLX como opciones de despliegue |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 62,5 GB), FP8, GGUF y MLX mencionados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Mistral-Small-3.1-24B-Instruct-2503, un transformer multimodal (image-text-to-text) de 24B parametros. Sobre esa base, el autor aplica el motor Lancet para un trabajo de "de-refusal" quirurgico y de "de-slop", es decir, reduccion de rechazos innecesarios y de respuestas excesivamente genericas o verbosas. Posteriormente se finaliza con un entrenamiento GRPO con puertas de control ("gated unslop GRPO"), orientado a preservar la seguridad mientras se mejora la utilidad.

El proceso de entrenamiento utiliza tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El autor no detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset. El resultado se exporta como checkpoint FP8 (E4M3) listo para proveedores, sin codigo personalizado, sin `trust_remote_code` y sin `auto_map`, de forma que el repositorio se puede cargar directamente en vLLM, OpenRouter, GGUF y MLX.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Procesamiento de imagen y texto (image-text-to-text) heredado del modelo base.
- Generacion de codigo y tareas de programacion (etiqueta "coding").
- Uso de herramientas y function calling (etiquetas "tool-use" y "agentic").
- Razonamiento multi-paso orientado a agentes.
- Capacidades matematicas, con resultados declarados en GSM8K y MATH-500.
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Modo "thinking" mencionado en la coleccion de la familia Tenet v2 (etiquetas think), no confirmado de forma explicita para este checkpoint concreto.
- Despliegue directo en vLLM y proveedores compatibles con OpenRouter.

## Casos de uso

- Agentes con uso de herramientas: el modelo soporta tool calling y etiquetas agentic, por lo que puede integrarse en bucles de agente que consultan APIs, bases de datos o servicios externos y encadenan varias llamadas.
- Generacion de codigo en produccion: con la etiqueta "coding" y soporte de function calling, puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o autocompletado contextual.
- Analisis de documentos con imagen: al ser image-text-to-text, permite procesar capturas, diagramas o formularios junto con texto, util para extraccion de datos estructurados.
- Atencion al cliente automatizada: su naturaleza conversacional y multilingue (en, zh, ru) permite gestionar conversaciones multi-turno, aunque el contexto maximo debe confirmarse contra el modelo base.
- Asistencia en tareas de SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL y respuesta a incidentes, adecuado para asistentes de operaciones.
- Razonamiento matematico asistido: con un 89,8% de accuracy declarada en GSM8K, es util para tutoria o resolucion de problemas aritmeticos paso a paso.
- Despliegue en proveedores cloud: al exportarse en FP8 (E4M3) y ser compatible con vLLM y OpenRouter, se puede servir en infraestructura existente sin adaptaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals con vLLM); no verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy | 0,393939 |
| GPQA Diamond | Zero-shot Accuracy | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP8 (E4M3): aproximadamente 24 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 32-40 GB para contexto moderado.
- En BF16 el modelo completo requiere alrededor de 48 GB solo para pesos, por lo que no cabe en GPUs de consumo de 24 GB sin cuantizacion.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para FP8; en consumer, RTX 4090 24 GB solo con cuantizaciones mas agresivas (GGUF Q4/Q5) y contexto reducido.
- Cabe en consumer GPU solo mediante GGUF o MLX con cuantizacion de 4-8 bits, asumiendo perdida de calidad y menor contexto.
- Opciones de despliegue: vLLM (soporte nativo FP8), llama.cpp para GGUF, MLX en Apple Silicon, y proveedores compatibles con OpenRouter. El autor indica que no requiere `trust_remote_code`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-24B-Mistral3.1-Unslop-v2 | 24,0B | no disponible | Apache-2.0 | Fine-tune de Mistral-Small-3.1-24B con de-refusal y GRPO; FP8 listo para vLLM |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 24B | no disponible | Apache-2.0 | Modelo base multimodal; comportamiento mas conservador en rechazos |
| Mistral-Small-3.1-24B-Base-2503 | 24B | no disponible | Apache-2.0 | Version sin instrucciones del mismo backbone |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El proceso de "de-refusal" puede reducir los rechazos ante solicitudes sensibles; es necesario auditar el comportamiento en produccion antes de exponerlo a usuarios finales.
- Riesgo de alucinacion inherente a los modelos de 24B, especialmente en GPQA Diamond (39,4% de accuracy) y MATH-500 (51,2%).
- Idiomas soportados limitados a en, zh y ru segun la model card; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible; debe confirmarse contra el modelo base antes de disenar aplicaciones con contexto largo.
- Aunque la licencia es Apache-2.0, el autor comercializa un "AppSec Pro Pack" y ofrece creditos de Foundry; conviene revisar los terminos del ecosistema Tenet si se integra en productos comerciales.
- El repositorio de 62,5 GB incluye pesos FP8 y posiblemente otros formatos; verificar el subdirectorio correcto antes de cargar en vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Coleccion Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web oficial: https://tenet-lab.org
- Space de auditoria FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Foundry: https://foundry.tenet-lab.org
