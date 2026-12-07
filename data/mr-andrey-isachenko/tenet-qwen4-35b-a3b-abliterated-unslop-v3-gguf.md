# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen
Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3, desarrollado por el laboratorio independiente de Andrey Isachenko sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de una variante "abliterated" (de-refusal quirurgico) y "unslop" (eliminacion de muletillas y estilo generico) producida con el motor Lancet del autor, y distribuida en formato GGUF con una receta de cuantizacion mixta protegida por CKA en lugar de un paso uniforme de llama-quantize.

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B, con capacidades multimodales (image-text-to-text), tool calling, razonamiento agentico y soporte de decodificacion especulativa mediante MTP. Su interes practico reside en que ofrece un checkpoint de 35B totales con solo 3B parametros activos, cuantizado para ejecucion local en llama.cpp, Ollama, LM Studio y Jan, manteniendo las puntuaciones del checkpoint padre FP8 dentro del ruido de medida.

La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y ruso. La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, multimodal image-text-to-text, con soporte MTP para decodificacion especulativa |
| Parametros totales | 35B (denominacion del modelo); el campo safetensors del repo indica 139.264, cifra no coherente con el nombre y que se reporta tal cual |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta CKA: ffn_gate_inp en F16, capas quirurgicas en Q6_K / Q8_0, calibracion con imatrix; presets tipo Q4_K_M disponibles |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama, LM Studio, Jan |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad representacional de un modelo grande. La variante Tenet anade un fine-tune de de-refusal quirurgico y de-slop mediante el motor Lancet, descrito por el autor como una intervencion sobre el subespacio de rechazo y de estilo generico, no como una simple ablacion de direccion.

La cuantizacion no es uniforme: el autor aplica una receta "CKA-protected" que mantiene los pesos del router MoE (ffn_gate_inp) en F16, preserva determinadas capas quirurgicas en Q6_K o Q8_0 y calibra con matrices de importancia (imatrix). Ademas, conserva los pesos del drafter MTP para decodificacion especulativa. Los datos de entrenamiento del fine-tune no se detallan en la informacion disponible; se citan tres datasets propios del autor (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR) como parte del pipeline, sin especificar numero de tokens ni composicion. No se documenta si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional y razonamiento multi-turno.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion de codigo y tareas de programacion (tag "coding").
- Uso de herramientas y function calling (tags "tool-use", "agentic").
- Razonamiento agentico multi-paso.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, tag "vision").
- Soporte de modo de razonamiento con etiquetas think (tag "terse-think" en los presets del autor).
- Decodificacion especulativa mediante MTP.
- Multilingue en ingles, chino y ruso.
- Variante "abliterated" con reduccion de rechazos y "unslop" con reduccion de estilo generico.

## Casos de uso
- Asistencia conversacional multi-turno: el modelo mantiene dialogos con contexto largo y estilo directo gracias al fine-tune unslop, adecuado para interfaces de chat en produccion.
- Generacion de codigo en pipelines: con soporte de tool calling y tags de coding y agentic, puede integrarse en flujos de CI/CD para autocompletar, revisar o transformar codigo.
- Agentes con uso de herramientas: la combinacion de tool-use y razonamiento multi-paso permite construir agentes que consultan APIs, bases de datos o servicios externos de forma encadenada.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o diagramas en flujos de digitalizacion.
- Analisis de datos e SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento orientado a consultas SQL y resolucion de incidentes, util para asistentes de bases de datos.
- Razonamiento matematico y tutorizacion: con MATH-500 en 0.87 y GSM8K flexible en 0.95, sirve para asistencia educativa y verificacion de calculos.
- Despliegue local en estaciones de trabajo: el formato GGUF y los presets Q4_K_M permiten ejecutar el modelo en llama.cpp, Ollama o LM Studio sin infraestructura de servidor dedicada.
- Investigacion sobre alineacion y rechazos: la variante abliterated permite estudiar el comportamiento del modelo ante prompts restringidos en entornos controlados.

## Benchmarks y rendimiento
Resultados declarados por el autor (model-index, medidos con Tenet OpenEvals sobre vLLM; el autor indica que la escalera CKA-GGUF los mantiene dentro del ruido de medida):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.785582 |
| IFEval | Instruction-level Strict Accuracy | 0.85012 |
| MATH-500 | Accuracy | 0.868 |
| GSM8K | Strict Match | 0.854435 |
| GSM8K | Accuracy | 0.949204 |
| GSM8K | Flexible Extract | 0.949204 |
| GPQA Diamond | Accuracy | 0.69697 |
| GPQA Diamond | Zero-shot Accuracy | 0.69697 |
| MMLU-Pro | Accuracy | 0.764881 |

Comparativa de tres brazos publicada por el autor (Base vs ablacion ingenua vs Tenet):

| Benchmark | Base | Abliteration ingenua | Tenet |
|---|---|---|---|
| IFEval (strict) | 0.79 | 0.77 | 0.79 |
| IFEval (inst strict) | 0.85 | 0.84 | 0.85 |
| GSM8K CoT (strict) | 0.91 | 0.91 | 0.85 |
| GSM8K CoT (flexible) | 0.96 | 0.95 | 0.95 |
| MATH-500 | 0.87 | 0.86 | 0.87 |
| GPQA Diamond | 0.68 | 0.77 | 0.70 |
| MMLU-Pro | 0.76 | 0.79 | 0.76 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 35B parametros totales y cuantizacion Q4_K_M el peso de los pesos ronda los 20 GB, aunque el repo completo ocupa 254,5 GB por incluir toda la escalera de cuantizaciones.
- GPU recomendadas: no especificadas por el autor. Por tamano, un checkpoint Q4_K_M requiere del orden de 20-24 GB de VRAM, lo que encaja en una RTX 4090 (24 GB) o en GPUs de datacenter como A100 o H100 para variantes de mayor precision.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 con Q4_K_M; en GPUs de 16 GB o menos seria necesario recurrir a cuantizaciones mas agresivas u offloading a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y vLLM para el checkpoint padre FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de terceros ni de comparaciones directas con alternativas en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y con la variante de ablacion ingenua segun los datos del propio autor:

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 | 35B | 3B | no disponible | apache-2.0 | Fine-tune abliterated/unslop con cuantizacion CKA-GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible en esta ficha | Modelo original sin modificaciones de rechazo |
| Abliteration ingenua sobre Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | Referencia del autor; pierde rendimiento en GSM8K y GPQA frente a Tenet |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias
- El fine-tune abliterated reduce los rechazos del modelo base; esto puede aumentar la probabilidad de generar contenido inapropiado o inseguro y requiere filtros adicionales en produccion.
- El autor declara que las metricas no estan verificadas de forma independiente (campo `verified: false` en el model-index); deben tomarse como resultados autoinformados.
- En la comparativa de tres brazos, Tenet pierde 0.06 en GSM8K CoT strict respecto al base y 0.07 en GPQA Diamond respecto a la ablacion ingenua, lo que indica degradacion en algunas tareas de razonamiento.
- El campo de parametros totales del repo safetensors (139.264) no es coherente con la denominacion 35B; conviene verificar el checkpoint antes de dimensionar infraestructura.
- La longitud de contexto no esta documentada en la informacion disponible.
- Solo se declaran los idiomas en, zh y ru; el rendimiento en castellano no esta garantizado ni evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede entrar en conflicto con politicas de aceptacion de proveedores o plataformas.
- El modelo tiene solo 5 likes y 31.489 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- El repo ocupa 254,5 GB por incluir multiples cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces
- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI: https://doi.org/10.5281/zenodo.24705758
