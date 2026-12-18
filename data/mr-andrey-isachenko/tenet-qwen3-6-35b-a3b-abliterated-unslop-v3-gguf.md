# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial, realizada por mr-andrey-isachenko, del modelo Tenet-35B-A3B-Qwen3.6-Unslop-v3, un fine-tune del Qwen/Qwen3.6-35B-A3B orientado a eliminar rechazos y "slop" (respuestas genericas o evasivas) mediante el motor Lancet del autor. El modelo base es una arquitectura MoE de 35.505.251.456 parametros totales, con 3B de parametros activos segun la nomenclatura A3B, y soporta entrada de imagen y texto (pipeline image-text-to-text).

La cuantizacion emplea una receta de precision mixta protegida por CKA en lugar de un paso uniforme de llama-quantize, lo que busca preservar capacidades criticas durante la compresion. El repositorio ofrece formatos listos para llama.cpp, Ollama, LM Studio y Jan, con un total de 309,8 GB en el repo y 38.339 descargas. La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y ruso.

Su relevancia actual radica en que combina un modelo MoE de gran tamano con cuantizaciones ligeras ejecutables en GPU de consumo, e incorpora vision, tool calling y decodificacion especulativa con MTP, lo que lo hace apto para despliegues agenticos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen/Qwen3.6-35B-A3B), con MTP y decodificacion especulativa |
| Parametros totales | 35.505.251.456 |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con receta de precision mixta CKA (p. ej. Q4_K_M, IQ3_M citados en la model card) |
| Idiomas soportados | Ingles, chino y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.505.251.456 parametros totales y 3B activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card menciona MTP (multi-token prediction) y decodificacion especulativa como mecanismos de aceleracion de inferencia, ademas de capacidades de vision (image-text-to-text).

Sobre esa base, el autor aplica un fine-tune denominado "Unslop v3" mediante el motor Lancet, descrito como una edicion quirurgica de de-rechazo y de-slop. Los datasets citados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere entrenamiento con datos de contraste, evaluacion tipo arena y RLVR (reinforcement learning with verifiable rewards) orientado a SQL. No se dispone del numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO. La cuantizacion GGUF emplea una receta de precision mixta protegida por CKA, que prioriza la preservacion de capas sensibles frente a una cuantizacion uniforme.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento y resolucion de problemas matematicos (resultados declarados en MATH-500 y GSM8K).
- Generacion de codigo y tareas de programacion, segun las etiquetas coding del repositorio.
- Capacidades agenticas y de razonamiento multi-paso (etiqueta agentic).
- Soporte de tool calling / function calling (etiqueta tool-use).
- Capacidades de vision e image-text-to-text (pipeline declarado image-text-to-text).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Modo de razonamiento con etiquetas think, segun la nomenclatura habitual de la familia Qwen3.6 y la referencia a MTP/speculative decoding en las etiquetas.

## Casos de uso

- Asistente conversacional local multilingue: el modelo puede mantener conversaciones multi-turno en ingles, chino y ruso, y su naturaleza MoE con 3B activos permite ejecutarlo en equipos de consumo mediante GGUF en Ollama o LM Studio.
- Agente de automatizacion con tool calling: al soportar function calling y razonamiento multi-paso, puede integrarse en flujos que consulten APIs, bases de datos o sistemas internos y encadenen llamadas a herramientas.
- Generacion de codigo en pipelines de desarrollo: las etiquetas coding y tool-use lo hacen adecuado para asistencia de programacion y revision automatizada dentro de entornos CI/CD, siempre que se valide la salida.
- Analisis de documentos con imagenes: gracias al pipeline image-text-to-text, puede extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos.
- Tareas de SQL y analisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en consultas SQL y diagnostico de incidentes tecnicos, util en herramientas de observabilidad o soporte de datos.
- Razonamiento matematico y cuantitativo: con un 82,4% declarado en MATH-500 y un 94,4% en GSM8K, es viable para tutoria, verificacion de calculos y resolucion de problemas paso a paso.
- Despliegue en entornos con recursos limitados: las cuantizaciones CKA de precision mixta permiten ejecutar un modelo de 35B totales en GPU de consumo, reduciendo el coste de infraestructura frente a modelos densos equivalentes.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals con vLLM), no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,828096 |
| IFEval | Instruction-level Strict Accuracy | 0,882494 |
| MATH-500 | Accuracy | 0,824 |
| GSM8K | Strict Match | 0,943897 |
| GSM8K | Accuracy | 0,943139 |
| GSM8K | Flexible Extract | 0,943139 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,434343 |
| MMLU-Pro | Accuracy | 0,746032 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo pesa 309,8 GB en total por incluir multiples cuantizaciones. La model card cita variantes como Q4_K_M e IQ3_M, cuyo tamano concreto no se detalla para este modelo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: el uso de GGUF y la existencia de cuantizaciones de precision mixta sugieren viabilidad en GPU de consumo, pero no se especifica que modelos concretos (RTX 4090, etc.) ni cuanta VRAM requieren.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y Jan (segun las etiquetas y la instruccion de ejecucion con Ollama incluida en la model card).
- Latencia y throughput: no disponibles; se menciona decodificacion especulativa con MTP como mecanismo de aceleracion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF | 35,5B totales / 3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face | Fine-tune de Qwen3.6-35B-A3B con cuantizacion CKA |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5B totales / 3B activos | No disponible | No disponible en la informacion | Hugging Face | Modelo base sin fine-tune Unslop; referencia directa |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B (MoE REAP, 256 a 112 expertos) | No disponible | No disponible | GGUF, 9,74 GiB en CKA-Q4_K_M | Version v4 mas ligera del mismo autor, con 96,5% de retencion declarada |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El fine-tune "de-rechazo" puede reducir las barreras de seguridad del modelo base; conviene evaluar el comportamiento en dominios sensibles antes de usarlo en produccion.
- El rendimiento en GPQA Diamond (0,434) y MMLU-Pro (0,746) sugiere limitaciones en conocimiento experto y razonamiento avanzado frente a modelos de mayor tamano.
- Solo se declaran tres idiomas (ingles, chino y ruso); el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta disponible, lo que dificulta planificar cargas de contexto largo.
- La cuantizacion GGUF introduce perdida de precision respecto al modelo original; aunque la receta CKA busca mitigarla, no se aportan metricas de degradacion.
- El repo ocupa 309,8 GB por alojar multiples cuantizaciones, lo que exige espacio en disco considerable.
- La model card incluye enlaces a un "AppSec Pro Pack" de pago y a una plataforma comercial del autor; conviene distinguir el modelo Apache 2.0 de esos servicios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo original sin cuantizar (Tenet-35B-A3B-Qwen3.6-Unslop-v3): https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Foundry: https://foundry.tenet-lab.org
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
