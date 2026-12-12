# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF es una cuantizacion GGUF oficial de un fine-tune del modelo `mistralai/Mistral-Small-3.1-24B-Instruct-2503` de Mistral AI. El autor, mr-andrey-isachenko, aplica sobre el modelo base una tecnica propia denominada "Lancet" que describe como un ajuste quirurgico de "de-refusal" y "de-slop" (eliminacion de rechazos y de texto de relleno), y publica los pesos ya cuantizados con una receta de precision mixta protegida por CKA en lugar de un pase uniforme de `llama-quantize`.

El modelo conserva la arquitectura multimodal del Mistral Small 3.1 original (pipeline image-text-to-text), con 23.572.403.200 parametros totales y licencia Apache 2.0. Se distribuye exclusivamente en formato GGUF para su uso en llama.cpp, Ollama, LM Studio y Jan, lo que lo hace accesible en hardware de consumo mediante cuantizaciones de 4 bits.

Su relevancia practica reside en dos factores: por un lado, hereda las capacidades conversacionales, de codigo, agenticas, tool-use y vision del Mistral Small 3.1; por otro, el autor publica benchmarks propios (IFEval, GSM8K, MATH-500, GPQA Diamond y MMLU-Pro) medidos con su suite Tenet OpenEvals sobre vLLM. Conviene tomar estos numeros con cautela, ya que no estan verificados de forma independiente y el modelo incorpora modificaciones de alineacion no auditadas externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Mistral Small 3.1 |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (receta de precision mixta protegida por CKA); el ejemplo de la model card usa Q4_K_M |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Mistral Small 3.1 24B Instruct, un transformer denso de aproximadamente 23.600 millones de parametros con capacidad de procesamiento de imagen y texto. Sobre esa base, el autor aplica su pipeline "Lancet" de fine-tuning orientado a reducir comportamientos de rechazo y verbosidad excesiva ("unslop"), segun la descripcion de la model card. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La model card referencia tres datasets propios del autor: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`, lo que sugiere un entrenamiento con datos de contraste, evaluacion tipo arena y refuerzo sobre tareas SQL. La cuantizacion no es un pase uniforme: se emplea una receta de precision mixta "CKA-protected", una innovacion del autor que busca preservar las capas mas sensibles durante la compresion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (evaluado en GSM8K y MATH-500).
- Generacion de codigo y tareas de tipo agentic.
- Tool calling y function calling (etiqueta `tool-use`).
- Procesamiento de vision e imagen-texto (pipeline `image-text-to-text`).
- Capacidades multilingues en ingles, chino y ruso.
- Uso en llama.cpp, Ollama, LM Studio y Jan gracias al formato GGUF.
- Modo de razonamiento con etiquetas think segun la coleccion "thinking-safe" del autor.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno y, al estar disponible en GGUF, desplegarse en infraestructura propia sin depender de APIs externas.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para sugerencias de codigo o generacion de tests.
- Asistentes agenticos: la etiqueta `agentic` y el soporte de tool-use permiten construir flujos de multiples pasos con llamadas a herramientas.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, formularios o diagramas.
- Analisis de incidentes y SQL: el dataset `Tenet-Incident-SQL-RLVR` sugiere entrenamiento especifico para tareas de diagnostico y consultas SQL.
- Despliegue en hardware de consumo: las cuantizaciones GGUF permiten ejecutar el modelo en equipos con GPU de gama alta o Mac con memoria unificada.
- Evaluacion de instrucciones estrictas: su rendimiento en IFEval lo hace util para tareas que requieren seguir formatos y restricciones concretas.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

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

- VRAM estimada: depende de la cuantizacion. Una cuantizacion Q4_K_M de un modelo de 24B suele requerir del orden de 14-16 GB de VRAM, aunque la cifra exacta no se especifica en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; por tamano, tarjetas con 16-24 GB o mas (RTX 4090, A100, H100) son adecuadas para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM en cuantizaciones de 4 bits; en Mac con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y vLLM (usado por el autor para los benchmarks).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Unslop-v2-GGUF | 23,57B | no disponible | Apache 2.0 | GGUF |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 23,57B | no disponible | Apache 2.0 | safetensors |
| Tenet-24B-Mistral3.1-Unslop-v2 (original del autor) | 23,57B | no disponible | Apache 2.0 | safetensors |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El fine-tune "de-refusal" puede reducir los mecanismos de seguridad del modelo base, con el consiguiente riesgo en despliegues de produccion.
- Riesgo de alucinacion inherente a los modelos de 24B, especialmente en tareas de razonamiento complejo (GPQA Diamond en torno al 39 %).
- Idiomas limitados a ingles, chino y ruso; el castellano no figura como idioma soportado explicitamente.
- La longitud de contexto no se especifica en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del fine-tune.
- La model card incluye enlaces promocionales y de pago (AppSec Pro Pack, creditos Foundry) que conviene tratar como material comercial, no tecnico.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- Modelo original del fine-tune: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- DOI Systems Report: https://doi.org/10.5281/zenodo.24845085
- DOI Paper v4: https://doi.org/10.5281/zenodo.24945467
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Dataset: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
