# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial en formato llama.cpp del modelo Tenet-35B-A3B-Qwen3.6-Unslop-v3, un fine-tune quirurgico de de-refusal y de-slop ("Lancet engine") construido sobre el modelo base Qwen/Qwen3.6-35B-A3B. Lo publica el autor mr-andrey-isachenko dentro del proyecto Tenet Lab, orientado a modelos MoE con cuantizacion protegida por CKA (mixed precision) en lugar de un pase uniforme de llama-quantize.

El modelo esta disenado para cargas conversacionales, de programacion, agentes y uso de herramientas (tool-use), y mantiene la capacidad multimodal image-text-to-text del modelo base. Con 35.505.251.456 parametros totales en arquitectura MoE, el modelo apunta a un equilibrio entre calidad de razonamiento y coste de inferencia, con soporte declarado de MTP (multi-token prediction) y decodificacion especulativa.

Su relevancia actual radica en que ofrece una alternativa cuantizada y ejecutable en Ollama/llama.cpp/LM Studio/Jan con licencia Apache-2.0, y con un conjunto de benchmarks publicados por el autor (IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro) que permiten evaluar su rendimiento antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer; modelo base Qwen/Qwen3.6-35B-A3B, con soporte MTP y decodificacion especulativa |
| Parametros totales | 35.505.251.456 (~35,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta protegida por CKA (CKA-protected mixed precision); variantes concretas no detalladas en la informacion disponible (se menciona Q4_K_M en el ejemplo de Ollama) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 309,8 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Descargas | 41.427 |
| Likes | 6 |
| Fecha de creacion | 2026-11-26 |
| Ultima actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base Qwen/Qwen3.6-35B-A3B, que emplea una arquitectura MoE (Mixture of Experts) con 35,5 B de parametros totales. El autor lo describe como un ajuste "Lancet-engine" orientado a eliminar rechazos (de-refusal) y "slop" (de-slop), es decir, reducir comportamientos de negativa excesiva y respuestas de baja calidad. Ademas, el modelo conserva las capacidades multimodales image-text-to-text del base.

La cuantizacion no se realiza con un pase uniforme de `llama-quantize`, sino con una receta de precision mixta protegida por CKA (Centered Kernel Alignment), que busca preservar las capas mas sensibles del modelo. Se mencionan tambien soporte de MTP (multi-token prediction) y decodificacion especulativa, lo que sugiere optimizaciones de latencia en inferencia. Los datasets asociados al proyecto incluyen Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que indica entrenamiento con datos de contraste, evaluacion tipo arena y refuerzo con SQL de incidentes, aunque no se detallan el numero de tokens ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (MATH-500, GSM8K evaluados).
- Programacion y tareas de codigo (tag "coding").
- Uso de herramientas y function calling (tag "tool-use").
- Comportamiento agentico y razonamiento multi-paso (tag "agentic").
- Capacidades multimodales image-text-to-text (pipeline declarado).
- Soporte multilingue en ingles, chino y ruso.
- Modo de decodificacion especulativa y MTP para acelerar inferencia.
- Compatibilidad con ecosistema llama.cpp, Ollama, LM Studio y Jan.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y mantener contexto conversacional, con la ventaja de un comportamiento de-refused que reduce negativas innecesarias ante consultas legitimas.
- Generacion de codigo en produccion: el tag "coding" y el soporte de tool-use permiten integrarlo en pipelines de asistencia de codigo, revision de parches o generacion de tests dentro de flujos CI/CD.
- Agentes autonomos con uso de herramientas: el soporte agentic y de function calling hace viable construir agentes que encadenan llamadas a APIs y razonamiento multi-paso.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extraccion y resumen.
- Asistencia matematica y cuantitativa: con un 94,3 % en GSM8K y 82,4 % en MATH-500, es adecuado para tutoria o resolucion de problemas de nivel escolar y competicion moderada.
- Evaluacion de seguridad y red teaming: el ajuste de-refusal lo hace util en entornos donde se necesita un modelo que no rechace sistematicamente consultas sensibles dentro de un marco controlado.
- Despliegue local en estaciones de trabajo: al estar en GGUF y soportar Ollama/llama.cpp, permite ejecucion en hardware consumer o servidores modestos sin depender de la nube.
- Procesamiento multilingue en ingles, chino y ruso: util para soporte o generacion de contenido en esos tres idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals, vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,828096 |
| IFEval | Instruction-level Strict Accuracy | 0,882494 |
| MATH-500 | Accuracy | 0,824 |
| GSM8K | Strict Match | 0,943897 |
| GSM8K | Accuracy | 0,943139 |
| GSM8K | Flexible Extract | 0,943139 |
| GPQA Diamond | Accuracy | 0,434343 |
| GPQA Diamond | Zero-shot Accuracy | 0,434343 |
| MMLU-Pro | Accuracy | 0,746032 |

No se han publicado en la informacion disponible resultados de benchmarks de codigo (HumanEval, MBPP) ni de comparacion directa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 309,8 GB por incluir multiples cuantizaciones. En el ejemplo de Ollama se usa la variante Q4_K_M, pero no se indica su tamano en disco en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo (35,5 B en MoE), se requiere hardware con VRAM suficiente para la cuantizacion elegida.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el proyecto menciona releases "Compact" separados para GPUs de 4-16 GB, lo que sugiere que esta variante de 35 B no esta pensada para GPUs consumer de gama baja.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio, Jan. El autor evalua con vLLM en Tenet OpenEvals.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF | 35,5 B (MoE) | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5 B (MoE) | no disponible | no disponible en la informacion | Hugging Face |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16 B (MoE, REAP 256->112) | no disponible | no disponible en la informacion | GGUF en Hugging Face (`tenet-lab`) |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16 B (MoE) | no disponible | no disponible en la informacion | GGUF en Hugging Face (`tenet-lab`) |

No se dispone de datos de rendimiento comparativo con alternativas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste de-refusal ("Abliterated", "Unslop") puede reducir las salvaguardas del modelo base; debe revisarse el comportamiento en casos sensibles antes de uso en produccion.
- Los benchmarks son declarados por el autor y marcados como no verificados (`verified: false`), por lo que deben tomarse con cautela.
- No se indica la longitud de contexto soportada ni el numero de parametros activos, datos relevantes para planificar despliegues.
- El soporte de idiomas se limita a en, zh y ru; no se declara espanol.
- El tamano del repositorio (309,8 GB) implica un coste de almacenamiento y descarga elevado si se clonan todas las cuantizaciones.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.6-35B-A3B, no detalladas en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- El modelo se distribuye unicamente en GGUF; no se mencionan pesos en safetensors para este fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo fuente (fine-tune): https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
