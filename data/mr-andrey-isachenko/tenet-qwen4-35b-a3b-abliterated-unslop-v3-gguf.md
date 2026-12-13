# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet v3 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen a texto. El trabajo lo firma el desarrollador independiente mr-andrey-isachenko dentro de su proyecto Tenet Lab, que aplica una receta propia de "de-refusal" y "de-slop" (eliminacion de rechazos excesivos y de respuestas genericas) mediante un motor quirurgico denominado Lancet, seguida de una cuantizacion de precision mixta protegida por CKA en lugar de un pase uniforme de `llama-quantize`.

El modelo resuelve el problema de obtener un MoE de gran tamano con comportamiento conversacional mas directo, orientado a codigo, uso de herramientas y flujos agenticos, manteniendo el pipeline multimodal del modelo base. Se distribuye ya cuantizado en formato GGUF para su uso inmediato en llama.cpp, Ollama, LM Studio y Jan, con un repositorio de 254,5 GB que cubre varios niveles de cuantizacion.

Es relevante ahora porque combina tres tendencias: la adopcion masiva de MoE con pocos parametros activos, la decodificacion especulativa con cabezas MTP y la demanda de modelos ejecutables en hardware de consumo. La licencia Apache 2.0 y la disponibilidad de GGUFs listos para Ollama reducen la barrera de entrada, aunque los benchmarks publicados proceden del propio autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, con cabezas MTP para decodificacion especulativa |
| Parametros totales | 139.264 (segun safetensors del modelo base); la nomenclatura comercial indica 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA (niveles concretos no detallados en la informacion disponible; se menciona Q4_K_M en el ejemplo de Ollama) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 139.264 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. Incorpora cabezas de prediccion multi-token (MTP) que habilitan decodificacion especulativa, y conserva el pipeline de imagen a texto del modelo original, por lo que acepta entradas multimodales ademas de texto.

Sobre esa base, el autor aplica el pipeline Tenet v3: un fine-tune quirurgico con el motor Lancet orientado a reducir rechazos y respuestas de relleno ("unslop"), apoyado en tres conjuntos de datos propios citados en la model card (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR). El conjunto Incident-SQL-RLVR sugiere entrenamiento con refuerzo verificable sobre tareas de SQL, y el tag `agentic` junto con `tool-use` indica enfasis en flujos con llamadas a herramientas. La cuantizacion final no usa un pase uniforme de `llama-quantize`, sino una receta de precision mixta que protege determinadas capas segun su sensibilidad medida con CKA (analisis de similitud de representaciones). No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno con enfasis en respuestas directas y sin rechazos excesivos.
- Razonamiento matematico y resolucion de problemas de varios pasos (resultados declarados en MATH-500 y GSM8K).
- Generacion y analisis de codigo, con soporte declarado para tareas de SQL e ingenieria de datos.
- Uso de herramientas y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y planificacion para agentes.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Decodificacion especulativa mediante cabezas MTP para acelerar la generacion.
- Soporte multilingue en ingles, chino y ruso.
- Etiquetas think para modos de razonamiento explicito, segun la nomenclatura habitual del modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con un tono directo y sin rechazos innecesarios, adecuado para entornos donde el modelo base tiende a ser demasiado conservador; su naturaleza MoE con 3B activos mantiene el coste por consulta bajo.
- Generacion de codigo en produccion: con soporte de tool calling y entrenamiento orientado a SQL, encaja en pipelines de CI/CD para revision de parches, generacion de migraciones o analisis de consultas.
- Agentes autonomos con herramientas: la combinacion de razonamiento multi-paso, function calling y decodificacion especulativa permite bucles agenticos con latencia reducida en comparacion con modelos densos equivalentes.
- Analisis de documentos con imagenes: al conservar el pipeline de imagen a texto, sirve para extraer informacion de capturas, diagramas o formularios combinados con texto.
- Asistencia tecnica en ruso y chino: el soporte nativo de estos idiomas junto con el ingles lo hace util para equipos distribuidos o documentacion multilingue.
- Prototipado local en estaciones de trabajo: los GGUFs permiten ejecutar el modelo en llama.cpp, Ollama o LM Studio sin infraestructura de servidor, util para pruebas de concepto y evaluacion interna.
- Generacion de consultas y diagnostico de incidentes: el dataset Incident-SQL-RLVR sugiere un ajuste especifico para tareas de diagnostico y consultas sobre datos operativos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (fuente: Tenet OpenEvals sobre vLLM; no verificados de forma independiente).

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

No se han publicado en la informacion disponible resultados de benchmarks de codigo (HumanEval, MBPP) ni comparaciones directas con el modelo base o con alternativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial por nivel de cuantizacion. Como referencia orientativa, un MoE de 139.264 millones de parametros totales requiere cargar todos los pesos en memoria, por lo que las cuantizaciones de 4 bits rondarian decenas de GB y las de mayor precision superarian ampliamente los 100 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repositorio (254,5 GB) y el numero de parametros, el modelo completo exige GPUs de centro de datos con memoria agregada (A100 80 GB, H100 80 GB en configuracion multi-GPU) o bien el uso de offloading a CPU.
- GPU de consumo: no se confirma que ninguna cuantizacion quepa en una RTX 4090 (24 GB) o similar; la informacion disponible no lo especifica.
- Opciones de despliegue: llama.cpp, Ollama (ejemplo oficial con `ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y vLLM (usado por el autor para las evaluaciones).
- Latencia y throughput: no disponibles. La presencia de cabezas MTP y decodificacion especulativa deberia reducir la latencia por token respecto a un modelo denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF | 139.264 M totales / 3B activos | no disponible | Apache 2.0 | GGUF | Fine-tune de-refusal sobre Qwen4-35B-A3B, multimodal |
| Qwen/Qwen4-35B-A3B (modelo base) | 139.264 M totales / 3B activos | no disponible | Apache 2.0 | safetensors | Comportamiento original, sin ajuste de rechazos |
| Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF | no disponible | no disponible | no disponible | GGUF | Version posterior del mismo autor, con split GPU/CPU para 16-24 GB de VRAM |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | no disponible | no disponible | no disponible | GGUF | Variante compacta de 10,1 GiB para GPUs pequenas |

No se dispone de datos de rendimiento del modelo base ni de las variantes v4 en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Los benchmarks proceden del autor y no estan verificados de forma independiente; deben tomarse como orientativos.
- El ajuste de "de-refusal" puede aumentar la probabilidad de respuestas a solicitudes que el modelo base rechazaria; requiere moderacion adicional en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin evaluaciones especificas de factualidad en la informacion disponible.
- Soporte de idiomas limitado a ingles, chino y ruso; el castellano no figura entre los idiomas declarados.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de contexto largo con garantias.
- El repositorio ocupa 254,5 GB, lo que exige planificacion de almacenamiento y descarga selectiva del nivel de cuantizacion deseado.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen4-35B-A3B y de los datasets empleados antes de un uso comercial.
- El autor promociona productos de pago (AppSec Pro Pack) en la model card; no afecta a la licencia del modelo, pero conviene separar el material promocional de la documentacion tecnica.
- No hay informacion sobre sesgos especificos ni sobre evaluaciones de seguridad del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Sitio web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Variante v4 GPU/CPU split: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
- Variante v4 compacta 16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
