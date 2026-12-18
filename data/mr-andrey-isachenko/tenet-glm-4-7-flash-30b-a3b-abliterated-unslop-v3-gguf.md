# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF es la cuantizacion oficial en formato GGUF para llama.cpp de Tenet-30B-A3B-GLM4.7-Unslop-v3, un ajuste fino del modelo zai-org/GLM-4.7-Flash realizado por mr-andrey-isachenko. El ajuste aplica lo que el autor denomina "Lancet engine", una tecnica quirurgica de de-refusal y de-slop, es decir, eliminar comportamientos de rechazo excesivo y verbosidad innecesaria del modelo base. La cuantizacion emplea una receta de precision mixta protegida con CKA (Centered Kernel Alignment) en lugar de un pase uniforme de llama-quantize.

El modelo base GLM-4.7-Flash es una arquitectura Mixture-of-Experts (MoE) de aproximadamente 31.221 millones de parametros totales, con 3 mil millones de parametros activos por token (denotado por 30B-A3B). Esta disenado para generacion de texto conversacional, programacion, uso de herramientas y cargas agenticas. El repositorio GGUF incluye etiquetas que indican soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP), lo que reduce la latencia de inferencia en llama.cpp.

La relevancia actual del modelo radica en que ofrece una alternativa cuantizada y ejecutable en hardware de consumo (Ollama, LM Studio, Jan, llama.cpp) de un MoE de 30B con capacidades agenticas y de tool-use, bajo licencia Apache-2.0. El repositorio acumula 19.669 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, con Multi-Token Prediction (MTP) |
| Parametros totales | 31.221.488.576 (~31,2B) |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA; se referencia Q4_K_M como ejemplo de ejecucion en Ollama; catalogo completo de niveles no disponible |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 252,2 GB |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.7-Flash es un transformer MoE con 31,2B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B manteniendo la capacidad de representacion de un modelo de 30B. La model card menciona soporte de MTP (Multi-Token Prediction) y decodificacion especulativa, tecnicas que predicen varios tokens por paso para aumentar el throughput.

El ajuste fino Tenet-Unslop-v3 se entrena sobre el modelo base con tres datasets declarados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La model card describe el proceso como "Lancet-engine surgical de-refusal / de-slop", orientado a reducir rechazos y verbosidad. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset. La cuantizacion GGUF se realiza con una receta de precision mixta protegida por CKA, que segun el autor preserva mejor las activaciones del modelo respecto a un pase uniforme de llama-quantize. No hay informacion disponible sobre RLHF o DPO en el ajuste.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento y matematicas (evaluado en MATH-500, GSM8K y GPQA Diamond).
- Programacion y generacion de codigo (etiqueta "coding").
- Tool calling y function calling (etiqueta "tool-use").
- Uso agentico y razonamiento multi-paso (etiqueta "agentic").
- Decodificacion especulativa mediante MTP para acelerar la inferencia en llama.cpp.
- Comportamiento de de-refusal y de-slop: el ajuste reduce rechazos y respuestas verbosas respecto al modelo base.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, y su ajuste de de-refusal reduce respuestas evasivas ante consultas legitimas; la longitud de contexto exacta no esta disponible, por lo que conviene validarla antes de desplegar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, explicar errores o invocar herramientas de compilacion y test.
- Agentes autonomos multi-paso: la etiqueta "agentic" y el soporte de tool-use permiten construir agentes que planifican, invocan APIs y verifican resultados en varios pasos.
- Analisis de incidencias y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL para diagnostico de incidentes, util en herramientas de observabilidad y SRE.
- Despliegue local en estaciones de trabajo: al ser GGUF con cuantizacion Q4_K_M, puede ejecutarse con Ollama, LM Studio o Jan en equipos con GPU de consumo, sin depender de la nube.
- Razonamiento matematico asistido: con un 84,99% de accuracy en GSM8K y 72,2% en MATH-500, es adecuado para tutoria o resolucion de problemas de nivel escolar y preuniversitario.
- Evaluacion de instrucciones y cumplimiento de formatos: con 84,29% de instruction-level strict accuracy en IFEval, sirve para tareas que exigen seguir formatos estrictos (JSON, plantillas, restricciones de longitud).

## Benchmarks y rendimiento

Resultados declarados por el autor (source: Tenet OpenEvals, vLLM; no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GSM8K | Flexible Extract | 0,849886 |
| GPQA Diamond | Accuracy | 0,313131 |
| GPQA Diamond | Zero-shot Accuracy | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 252,2 GB en total por incluir multiples niveles de cuantizacion. Un MoE de 31,2B con 3B activos en Q4_K_M suele requerir del orden de 18-20 GB de VRAM, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible en la model card; por tamano, cabria esperar ejecucion en RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores, y en A100/H100 para cuantizaciones mayores.
- Cabe en GPU de consumo: si, segun el autor, que promociona ejecucion en Ollama y menciona modelos compactos de 4-16 GB en su catalogo; para este modelo concreto no se detalla el umbral minimo.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio, Jan y vLLM (usado por el autor para las evaluaciones).
- Latencia y throughput estimados: no disponible; se menciona decodificacion especulativa via MTP como mecanismo de aceleracion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base zai-org/GLM-4.7-Flash comparte arquitectura MoE de ~30B con 3B activos, pero no se han publicado cifras comparativas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF | 31,2B totales / ~3B activos | no disponible | apache-2.0 | GGUF en Hugging Face |
| zai-org/GLM-4.7-Flash (base) | 31,2B totales / ~3B activos | no disponible | no disponible | Hugging Face |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un ajuste de de-refusal, puede aumentar la probabilidad de respuestas a consultas sensibles que el modelo base rechazaria, lo que exige filtros adicionales en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el rendimiento en GPQA Diamond (31,3%) y MMLU-Pro (58,3%) sugiere precision limitada en conocimiento cientifico y de dominio amplio.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; los idiomas declarados son en, zh y ru, sin soporte explicito de espanol.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor ofrece un "AppSec Pro Pack" de pago y servicios B2B; conviene revisar si el ajuste o los datasets asociados imponen condiciones adicionales.
- Caveats para produccion: los benchmarks estan declarados por el autor y marcados como no verificados; la cuantizacion GGUF puede degradar ligeramente el rendimiento respecto al modelo en precision completa; el tamano del repo (252,2 GB) implica descargas grandes si se quieren multiples niveles de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Modelo fuente del ajuste: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
