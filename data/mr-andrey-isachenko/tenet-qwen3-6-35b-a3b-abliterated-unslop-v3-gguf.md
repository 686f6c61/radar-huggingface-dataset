# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-35B-A3B-Qwen3.6-Unslop-v3, construido sobre el modelo base Qwen/Qwen3.6-35B-A3B. Lo desarrolla mr-andrey-isachenko dentro del ecosistema Tenet Lab, y su proposito declarado es un ajuste quirurgico de "de-refusal" y "de-slop" (eliminacion de rechazos excesivos y de respuestas genericas o de relleno) mediante el motor Lancet. El modelo resuelve el problema de disponer de un MoE de gran tamano con capacidades conversacionales, de codigo y agenticas, pero sin el comportamiento excesivamente cauteloso o verboso tipico de los modelos alineados de forma estandar.

Arquitectura MoE con 35.505.251.456 parametros totales y aproximadamente 3B activos (la nomenclatura A3B del base lo indica). Incluye soporte multimodal image-text-to-text, etiquetas think para razonamiento, decodificacion especulativa con MTP y tool calling. La cuantizacion no es un pase uniforme de llama-quantize, sino una receta de precision mixta protegida por CKA, orientada a preservar la salud de los expertos del MoE.

Es relevante ahora porque ofrece una via practica para ejecutar localmente (Ollama, llama.cpp, LM Studio, Jan) un modelo de 35B con vision y agentes, con licencia Apache 2.0 y un volumen de descargas alto (32.881) en pocas semanas desde su publicacion. El repo ocupa 309,8 GB por incluir multiples niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision y MTP; base Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta protegida por CKA; se cita Q4_K_M en el ejemplo de Ollama; catalogo completo de niveles no disponible |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 309,8 GB con multiples cuantizaciones |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35,5B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Incorpora una torre de vision (pipeline image-text-to-text), etiquetas think para modos de razonamiento y soporte de decodificacion especulativa mediante MTP (multi-token prediction). El fine-tune se realiza con el motor Lancet del autor, descrito como un ajuste quirurgico de de-refusal y de-slop.

El entrenamiento se apoya en tres datasets propios citados en la model card: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a tareas de SQL e incidentes, lo que sugiere uso de RLVR (RL con recompensa verificable) en dominios tecnicos. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO mas alla de lo indicado. La innovacion destacable en esta publicacion es la cuantizacion CKA-protected de precision mixta, que sustituye al pase uniforme de llama-quantize para preservar mejor el comportamiento de los expertos del MoE.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento mediante etiquetas think.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion y asistencia de codigo, incluyendo escenarios de SQL e incidentes segun los datasets de entrenamiento.
- Vision: entrada image-text-to-text, con soporte de imagenes junto a texto.
- Tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso como agente.
- Multilingue en ingles, chino y ruso (no se declara castellano).
- Decodificacion especulativa con MTP para acelerar la inferencia.
- Comportamiento "unslop": respuestas menos genericas y menor tasa de rechazos, por diseno del fine-tune.

## Casos de uso

- Atencion al cliente automatizada: gestion de conversaciones multi-turno con capacidad de razonamiento y vision para adjuntos, desplegado en Ollama o llama.cpp sobre infraestructura propia; el ajuste de de-refusal reduce respuestas evasivas ante consultas legitimas.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling para tareas de refactorizacion, generacion de tests y consultas SQL, aprovechando el entrenamiento en Tenet-Incident-SQL-RLVR.
- Asistente agentico local: ejecucion en estaciones de trabajo con LM Studio o Jan para tareas multi-paso con llamadas a herramientas, sin dependencia de la nube.
- Analisis de documentos con imagenes: uso de la capacidad image-text-to-text para extraer y razonar sobre capturas, diagramas o formularios en flujos internos.
- Razonamiento matematico asistido: resolucion de problemas tipo MATH-500 y GSM8K en entornos educativos o de analisis, con modo think para desglosar el razonamiento.
- Despliegue air-gapped: al ser GGUF con licencia Apache 2.0, permite ejecucion en entornos aislados con llama.cpp, util para sectores con requisitos de confidencialidad.
- Prototipado rapido multilingue: pruebas en ingles, chino y ruso con un unico checkpoint cuantizado en hardware de consumo.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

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

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial por nivel; el ejemplo de Ollama usa Q4_K_M. Como referencia orientativa, un MoE de 35B con aproximadamente 3B activos requiere cargar todos los expertos en memoria, por lo que Q4_K_M no cabe en GPUs de consumo de 24 GB.
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones altas y contexto largo; GPUs de 48 GB o mas para Q4_K_M con margen. No confirmado por el autor.
- GPU de consumo: probablemente inviable en RTX 4090 (24 GB) para el modelo completo; el autor remite a sus variantes Compact v4 de menos de 10 GiB para GPUs de 4-16 GB y Mac.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio, Jan; la evaluacion se realizo con vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3 (este) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF con vision, tool calling, MTP |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | Modelo base sin fine-tune de de-refusal |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 | 16B (REAP Compact, 112 expertos) | no disponible | Apache 2.0 | Variante menor, ~9,74 GiB en CKA-Q4_K_M, 96,5% retencion coding/math |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4 | 14B / ~4B activos | no disponible | Apache 2.0 | Alternativa de otro linaje base, ~9,7 GiB |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El fine-tune de de-refusal puede aumentar el riesgo de generar contenido que el modelo base rechazaria; requiere revision y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks son autodeclarados y no verificados de forma independiente.
- Idiomas declarados solo en, zh y ru; no se garantiza calidad en castellano.
- Longitud de contexto no especificada en la informacion disponible.
- Los resultados de benchmarks proceden de Tenet OpenEvals (vLLM) y pueden no trasladarse a inferencia GGUF con llama.cpp.
- El tamano del repo (309,8 GB) y la necesidad de cargar todos los expertos limitan su uso en GPUs de consumo; el autor recomienda sus variantes Compact para ese caso.
- Licencia Apache 2.0 permite uso comercial, pero el autor comercializa packs y servicios (AppSec Pro Pack, Foundry) que no condicionan la licencia del modelo.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Fine-tune sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web oficial: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
