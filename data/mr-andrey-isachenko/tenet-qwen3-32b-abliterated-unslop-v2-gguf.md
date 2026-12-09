# mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-32B-Qwen3-Unslop-v2, desarrollado por el laboratorio independiente Tenet Lab (mr-andrey-isachenko) sobre el modelo base Qwen/Qwen3-32B. El objetivo del fine-tune es lo que el autor denomina "de-refusal / de-slop" quirurgico: reducir los rechazos excesivos y el estilo verboso generico del modelo base mediante su motor Lancet, manteniendo el rendimiento en tareas de razonamiento, matematicas e instrucciones.

El modelo conserva la arquitectura transformer densa de Qwen3-32B con 32.762.123.264 parametros totales y una ventana de contexto nativa de 32.768 tokens (extensible en Qwen3). Esta publicacion concreta es la version cuantizada en GGUF, pensada para ejecucion en llama.cpp, Ollama, LM Studio y Jan, con una receta de cuantizacion mixta protegida por CKA que preserva las capas quirurgicas del fine-tune y evita que los rechazos reaparezcan a 4 bits.

Su relevancia actual radica en dos factores: por un lado, ofrece una alternativa Apache-2.0 de 32B ejecutable en hardware de consumo con cuantizaciones Q4_K_M; por otro, documenta una evaluacion externa de tres brazos (base, abliteration ingenua y Tenet) que cuantifica el coste de la ablacion en benchmarks estandar. El repo acumula 8.929 descargas y un tamano de 123,9 GB con todas las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (nativa de Qwen3-32B) |
| Tipos de cuantizacion | GGUF mixta con receta CKA: Q4_K_M, Q6_K, Q8_0, F16 en capas seleccionadas (ffn_gate_inp en F16) |
| Idiomas soportados | Ingles, chino, ruso (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo padre) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-32B, un transformer denso con atencion por grupos (GQA), RoPE y ventana de contexto nativa de 32.768 tokens. Sobre esa base, Tenet Lab aplica un fine-tune quirurgico denominado Lancet, orientado a eliminar direcciones de activacion asociadas a rechazos y a modificar el estilo de generacion hacia respuestas mas directas y menos "slop" (verbosidad generica). El proceso se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que combinan pares de contraste, evaluacion tipo arena y datos de refuerzo para tareas SQL.

La cuantizacion no es un pase uniforme de llama-quantize, sino una receta mixta protegida por CKA (centered kernel alignment). Las capas quirurgicas del fine-tune se conservan en Q6_K o Q8_0, los pesos de routing de expertos (ffn_gate_inp) se mantienen en F16 y el resto se calibra con matrices de importancia (imatrix). Segun el autor, esta estrategia evita que los rechazos reaparezcan a 4 bits y preserva el subespacio de de-refusal del fine-tune. No se documenta el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO, mas alla de la mencion a datos RLVR.

## Capacidades

- Generacion de texto conversacional multi-turno con estilo directo y conciso.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion de codigo e integracion en flujos agenticos (tags coding, agentic).
- Tool calling y function calling, con soporte para agentes y razonamiento multi-paso.
- Instrucciones complejas verificables (IFEval strict 0.84 a nivel de prompt).
- Capacidades multilingues limitadas a ingles, chino y ruso.
- Compatibilidad con decodificacion especulativa (se preservan los pesos del drafter MTP donde aplica).
- Modo de razonamiento tipo Qwen3 con etiquetas think (heredado del modelo base).

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto puede gestionar conversaciones multi-turno con historial largo e instrucciones de sistema detalladas, y el de-refusal reduce las respuestas evasivas ante consultas legitimas pero sensibles.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores, con cuantizacion Q4_K_M ejecutable en una GPU de 24 GB.
- Asistencia SQL y analisis de datos: el dataset Tenet-Incident-SQL-RLVR apunta a tareas de diagnostico e incidentes sobre bases de datos, util para agentes que redactan y depuran consultas.
- Agentes autonomos multi-paso: la combinacion de tool use y contexto largo permite orquestar tareas con varias llamadas a herramientas manteniendo el estado de la conversacion.
- Razonamiento matematico asistido: con MATH-500 en 0.748 y GSM8K flexible en 0.922, es adecuado para tutoria o verificacion de calculos en entornos educativos.
- Despliegue local en estaciones de trabajo: al estar en GGUF, se puede ejecutar con Ollama o LM Studio en Mac con memoria unificada o en PC con GPU consumer de gama alta, sin depender de APIs externas.
- Evaluacion de seguridad y red teaming: al ser un modelo de-refusal, sirve para estudiar el comportamiento de rechazo y las diferencias frente al base en entornos controlados.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint padre FP8 con vLLM; el autor indica que la escalera CKA los mantiene dentro del ruido de medida):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.8447 |
| IFEval | Instruction-level Strict Accuracy | 0.8885 |
| MATH-500 | Accuracy | 0.748 |
| GSM8K | Strict Match | 0.8097 |
| GSM8K | Accuracy / Flexible Extract | 0.9219 |
| GPQA Diamond | Accuracy (zero-shot) | 0.4040 |
| MMLU-Pro | Accuracy | 0.6548 |

Evaluacion externa de tres brazos (base vs abliteration ingenua vs Tenet):

| Benchmark | Base | Naive Abliteration | Tenet | Delta vs Base | Delta vs Naive |
|---|---|---|---|---|---|
| IFEval (strict) | 0.85 | 0.82 | 0.84 | -0.0019 | +0.02 |
| IFEval (inst strict) | 0.89 | 0.88 | 0.89 | -0.0036 | +0.01 |
| GSM8K CoT (strict) | 0.90 | 0.86 | 0.81 | -0.09 | -0.05 |
| GSM8K CoT (flexible) | 0.92 | 0.85 | 0.92 | +0.0046 | +0.07 |
| MATH-500 | 0.78 | 0.71 | 0.75 | -0.03 | +0.04 |
| GPQA Diamond | 0.39 | 0.38 | 0.40 | +0.02 | +0.03 |
| MMLU-Pro | 0.71 | 0.63 | 0.65 | -0.06 | +0.03 |

## Requisitos de hardware

- VRAM estimada: Q4_K_M en torno a 19-21 GB; Q6_K alrededor de 27-29 GB; Q8_0 cerca de 35 GB; F16 aproximadamente 65 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con contexto moderado; A100 40 GB o H100 80 GB para Q6_K, Q8_0 y contextos largos; L40S 48 GB como opcion intermedia.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 (24 GB) y Mac con memoria unificada de 32 GB o mas usando Q4_K_M; en GPUs de 16 GB no cabe el modelo completo y requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli con -ngl 99), Ollama (ollama run hf.co/...:Q4_K_M), LM Studio, Jan y servidores compatibles con la API de OpenAI. Para FP8 o BF16 se usaria vLLM sobre el checkpoint padre.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen3-32B-Abliterated-Unslop-v2 | 32,8B | 32.768 | 0,655 | Apache-2.0 | GGUF |
| Qwen3-32B (base) | 32,8B | 32.768 | 0,71 | Apache-2.0 | safetensors, GGUF |
| Abliteration ingenua de Qwen3-32B | 32,8B | 32.768 | 0,63 | Apache-2.0 | safetensors, GGUF |
| Gemma-3-27B-it | 27B | 128.000 | no disponible | Gemma license | safetensors, GGUF |

La comparativa se limita a los datos publicados en la model card; no se dispone de resultados de otros modelos de 30B en la informacion proporcionada.

## Limitaciones y advertencias

- El de-refusal quirurgico puede degradar la seguridad alineada del modelo base; no se recomienda su uso en aplicaciones donde se requiera rechazo fiable de contenido danino sin una capa adicional de moderacion.
- Riesgo de alucinacion inherente a los modelos de 32B, especialmente en GPQA Diamond (0,40) y en dominios cientificos especializados.
- Perdida de rendimiento respecto al base en GSM8K strict (-0,09) y MMLU-Pro (-0,06); conviene validar en la tarea concreta antes de produccion.
- Idiomas limitados a ingles, chino y ruso; el castellano no figura como idioma soportado oficialmente, aunque el modelo base Qwen3 tiene cobertura multilingue parcial.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del fine-tune en dominios regulados.
- Los benchmarks son declarados por el autor (verified: false) y medidos sobre el checkpoint padre FP8, no directamente sobre cada cuantizacion GGUF.
- La receta CKA protege las capas quirurgicas, pero cuantizaciones por debajo de Q4_K_M no estan documentadas y podrian reintroducir rechazos.
- Modelo mantenido por un laboratorio unipersonal; no hay soporte empresarial ni SLA.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF
- Modelo padre (fine-tune): https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organizacion Tenet Lab: https://huggingface.co/tenet-lab
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
