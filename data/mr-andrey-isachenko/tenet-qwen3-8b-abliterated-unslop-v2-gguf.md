# mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-8B-Qwen3-Unslop-v2, construido sobre el modelo base Qwen/Qwen3-8B (8.190.735.360 parametros). Lo desarrolla el autor independiente mr-andrey-isachenko dentro del proyecto Tenet Lab, y su proposito declarado es aplicar un proceso quirurgico de "de-refusal" y "de-slop" (eliminacion de rechazos y de respuestas de relleno) mediante el motor Lancet, preservando las capacidades originales del modelo base.

El modelo se distribuye exclusivamente en formato GGUF, pensado para inferencia local con llama.cpp, Ollama, LM Studio y Jan, con una receta de cuantizacion mixta de precision protegida por CKA (no un `llama-quantize` uniforme). Esta orientado a uso conversacional, generacion de codigo, flujos agenticos y tool calling, y declara soporte de los idiomas ingles, chino y ruso.

Su relevancia actual radica en que ofrece un checkpoint de 8B ejecutable en hardware de consumo con licencia Apache 2.0, acompanado de un conjunto de evaluaciones propias (Tenet OpenEvals sobre vLLM) y de un ecosistema de herramientas (tenet-lab) para dimensionar VRAM e inspeccionar la salud de la cuantizacion. No obstante, conviene tratar las afirmaciones de "abliteration" y los resultados declarados con cautela, ya que no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B); detalles especificos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta de precision protegida por CKA; variantes concretas no detalladas (la model card menciona Q4_K_M como ejemplo de ejecucion) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo padre FP8) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer denso de aproximadamente 8.190 millones de parametros. Sobre ese checkpoint, el autor aplica un proceso de fine-tune denominado Lancet, descrito como "de-refusal / de-slop quirurgico", cuyo objetivo es reducir los rechazos y las respuestas genericas sin destruir las capacidades del modelo original. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; unicamente referencia tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento orientado a contraste, evaluacion de estilo y consultas SQL sobre incidentes.

La innovacion tecnica destacable en esta ficha no esta en la arquitectura del modelo, sino en el proceso de cuantizacion: se emplea una receta mixta de precision protegida por CKA en lugar de una cuantizacion uniforme, con el objetivo declarado de preservar mejor el comportamiento del checkpoint FP8 padre. El repositorio incluye ademas utilidades del proyecto tenet-lab (`tenet fit`, `tenet inspect`, `tenet compact`) para estimar VRAM, inspeccionar la salud de la cuantizacion y podar checkpoints. No se documentan mecanismos como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion de codigo, segun los tags del repositorio (coding).
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K y MATH-500).
- Soporte de tool calling / function calling (tag tool-use).
- Flujos agenticos y razonamiento multi-paso (tag agentic).
- Capacidades multilingues en ingles, chino y ruso.
- Ejecucion local en llama.cpp, Ollama, LM Studio y Jan gracias al formato GGUF.
- No se declara soporte de vision ni de audio.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con Ollama en una maquina de sobremesa y gestionar dialogos multi-turno sin depender de APIs externas, gracias a su formato GGUF y a su tamano de 8B.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local, permite autocompletar y generar codigo sin enviar el codigo fuente a terceros; encaja en editores con integracion de llama.cpp.
- Agentes con tool calling: sus tags agentic y tool-use lo hacen apto para orquestar llamadas a funciones en pipelines automatizados, como consultas a bases de datos o APIs internas.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste orientado a la generacion de consultas SQL en contextos de diagnostico, util para herramientas internas de operaciones.
- Razonamiento matematico asistido: con resultados declarados de 0,909 de exactitud en GSM8K, puede emplearse en tutoria o verificacion de calculos paso a paso.
- Evaluacion de instrucciones y formato: su rendimiento declarado en IFEval (0,808 a nivel de prompt) lo hace util para tareas que exigen seguir formatos estrictos, como la generacion de informes estructurados.
- Prototipado e investigacion: sirve como banco de pruebas para estudiar los efectos de tecnicas de de-refusal sobre el comportamiento de un modelo 8B, con licencia permisiva.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, medidos sobre el checkpoint padre FP8). No estan verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,807763 |
| IFEval | Instruction-level Strict Accuracy | 0,868106 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,893101 |
| GSM8K | Accuracy | 0,909022 |
| GSM8K | Flexible Extract | 0,909022 |
| GPQA Diamond | Accuracy (zero-shot) | 0,40404 |
| MMLU-Pro | Accuracy | 0,597222 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial por variante. Como referencia orientativa para un modelo de 8.190 millones de parametros en GGUF, una cuantizacion de 4 bits ocupa del orden de 4,5 a 5 GB de pesos, y una de 8 bits en torno a 8,5 a 9 GB, a lo que hay que sumar la memoria para el contexto KV.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPUs de consumo con 8 GB o mas de VRAM en cuantizaciones de 4 bits, y en GPUs profesionales (A100, H100) para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 bits en tarjetas de 8 GB o superiores; el autor menciona un notebook de Colab con T4 en su repositorio.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan y vLLM (usado para las evaluaciones).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF | 8,19B | no disponible | Apache 2.0 | GGUF | Fine-tune de-refusal sobre Qwen3-8B |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original sin modificaciones de rechazo |
| Otros fine-tunes "abliterated" de 8B | ~8B | variable | variable | variable | No disponible en la informacion proporcionada |

La comparacion cuantitativa con alternativas no puede establecerse con rigor porque la informacion disponible no incluye resultados de benchmarks de los modelos comparables medidos en las mismas condiciones.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El proceso de "de-refusal" o "abliteration" reduce deliberadamente los rechazos del modelo, lo que puede aumentar el riesgo de generar contenido inapropiado, danino o inseguro; requiere filtros y politicas de uso adicionales en produccion.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en dominios especializados; el resultado de 0,404 en GPQA Diamond sugiere un conocimiento cientifico avanzado limitado.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- La model card incluye enlaces promocionales y de venta (Pro Pack, creditos de GPU); deben tratarse como material comercial, no como documentacion tecnica.
- El repositorio ocupa 31,6 GB, lo que implica descargar varias variantes de cuantizacion si se clona completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
