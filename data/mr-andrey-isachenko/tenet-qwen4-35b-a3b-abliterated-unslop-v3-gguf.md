# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF es la distribucion en formato GGUF (cuantizacion de llama.cpp) del fine-tune Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3, derivado de Qwen/Qwen4-35B-A3B. Lo publica el usuario mr-andrey-isachenko dentro del proyecto Tenet Lab, que aplica un proceso propio denominado Lancet (de-refusal / de-slop quirurgico) sobre el modelo base y lo cuantiza con una receta de precision mixta protegida por CKA en lugar de un pase uniforme de llama-quantize.

El modelo es un MoE (Mixture of Experts) de 35B parametros totales con 3B activos, orientado a conversacion, generacion de codigo, uso de herramientas y flujos agenticos, con soporte multimodal image-text-to-text y etiquetas think. Se distribuye bajo licencia Apache-2.0, cubre ingles, chino y ruso, y esta pensado para ejecutarse en llama.cpp, Ollama, LM Studio y Jan.

Su relevancia practica reside en que combina un MoE de activacion baja (3B activos) con cuantizacion GGUF, lo que permite inferencia en GPU de consumo con un coste por token reducido, manteniendo un rendimiento declarado alto en IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro. El repositorio acumula 52.190 descargas y 8 likes, con un tamano total de 254,5 GB (conjunto de todas las variantes GGUF publicadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con MTP (multi-token prediction) y decodificacion especulativa; multimodal image-text-to-text |
| Parametros totales | 35B (según denominacion del modelo; recuento no verificado) |
| Parametros activos | 3B (según denominacion del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (receta de precision mixta protegida por CKA); se menciona Q4_K_M en el ejemplo de Ollama; resto de variantes no detalladas |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos: 35B parametros totales de los que 3B se activan por token. La model card anade las etiquetas moe, mtp y speculative-decoding, lo que indica soporte de multi-token prediction y decodificacion especulativa para acelerar la generacion. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad de vision.

El fine-tune se presenta como una variante "Abliterated-Unslop" producida con el motor Lancet del proyecto Tenet Lab, descrito como un proceso quirurgico de de-refusal y de-slop. Se citan tres datasets propios del autor: mr-andrey-isachenko/Tenet-Contrast-TriAnchor, mr-andrey-isachenko/Tenet-Unslop-Arena-Bench y mr-andrey-isachenko/Tenet-Incident-SQL-RLVR (este ultimo sugiere entrenamiento con RLVR sobre tareas de SQL e incidentes). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion GGUF se realizo con una receta de precision mixta protegida por CKA en lugar de un pase uniforme de llama-quantize, con el objetivo declarado de preservar mejor el comportamiento del modelo al comprimirlo.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas: los benchmarks declarados incluyen MATH-500, GSM8K y GPQA Diamond.
- Generacion de codigo (etiqueta coding).
- Uso de herramientas y function calling (etiquetas tool-use y agentic).
- Razonamiento agentico multi-paso.
- Capacidad multimodal image-text-to-text (etiquetas vision e image-text-to-text).
- Modo de razonamiento con etiquetas think.
- Multilinguee en ingles, chino y ruso.
- Decodificacion especulativa y multi-token prediction para reducir latencia.
- Ejecucion en llama.cpp, Ollama, LM Studio y Jan mediante GGUF.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o pipelines de CI/CD mediante llama.cpp u Ollama, aprovechando el MoE de 3B activos para mantener latencia baja en GPU de consumo.
- Agente con uso de herramientas: las etiquetas tool-use y agentic permiten construir flujos de function calling y razonamiento multi-paso, por ejemplo agentes que consultan bases de datos o APIs.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto.
- Atencion al cliente automatizada: conversacion multi-turno en ingles, chino o ruso; la longitud de contexto no esta disponible, por lo que el diseno de la ventana debe validarse antes de produccion.
- Tareas de SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en consultas SQL y resolucion de incidentes, util en asistentes de operaciones.
- Razonamiento matematico asistido: con un 86,8 % en MATH-500 y un 94,9 % en GSM8K (metricas declaradas por el autor), es adecuado para tutoria o resolucion de problemas paso a paso.
- Despliegue air-gapped: el formato GGUF y las herramientas del proyecto (tenet audit) apuntan a entornos sin conexion.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados; fuente: Tenet OpenEvals sobre vLLM):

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

No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros modelos, ni datos de HumanEval u otras tareas de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 254,5 GB en total, lo que corresponde al conjunto de todas las variantes GGUF y no a una sola.
- La model card menciona que las builds v4 del proyecto (no esta v3) apuntan a 16-24 GB de VRAM con un reparto GPU Backbone + CPU PLE/Engram, y que existen variantes Compact por debajo de 10 GiB; para esta v3 no se detalla el reparto.
- GPU recomendadas: no disponible. Por el tamano del modelo base (35B totales, 3B activos) es razonable esperar ejecucion en GPU de consumo con cuantizaciones bajas, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: llama.cpp, Ollama (ejemplo: `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio y Jan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF | 35B totales / 3B activos (no verificado) | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Hugging Face |
| Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF | 35B / 3B (segun nombre) | no disponible | no disponible | GGUF en Hugging Face (tenet-lab) |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B / 3B (segun nombre) | no disponible | no disponible | GGUF en Hugging Face (tenet-lab) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; deben tratarse con cautela.
- El proceso Lancet de de-refusal elimina filtros de rechazo del modelo base, lo que puede aumentar el riesgo de generar contenido inapropiado o no seguro en produccion.
- El recuento de parametros (35B totales / 3B activos) no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La longitud de contexto no esta disponible, lo que impide planificar aplicaciones de contexto largo sin validacion previa.
- Cobertura linguistica limitada a ingles, chino y ruso; no se declara soporte de castellano.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o hallucination en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B y conviene verificar las condiciones del modelo base.
- El repositorio incluye enlaces y promociones a productos de pago (AppSec Pro Pack) y a builds v4 mas recientes; esta ficha describe unicamente la v3 GGUF.
- No se detallan sesgos conocidos ni datos de composicion del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo no cuantizado (v3): https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Foundry: https://foundry.tenet-lab.org
- Build v4 Qwen4-35B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
- Build v4 Qwen4-16B-A3B Compact: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
