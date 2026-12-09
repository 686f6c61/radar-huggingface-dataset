# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF es la cuantizacion oficial en formato GGUF del fine-tune Tenet-26B-A3B-Inkling2-Unslop-v3, un ajuste quirurgico de "de-refusal" y "de-slop" (eliminacion de rechazos y de respuestas de relleno) realizado por el laboratorio independiente Tenet (mr-andrey-isachenko) sobre el modelo base thinkingmachines/Inkling-2-Mini. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 26.070.385.152 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B del nombre.

La relevancia de esta publicacion reside en la receta de cuantizacion: en lugar de un paso uniforme de llama-quantize, emplea el esquema mixto protegido por CKA, que mantiene las matrices de enrutamiento de expertos (ffn_gate_inp) en F16 y ciertas capas quirurgicas en Q6_K o Q8_0 para preservar el subespacio de de-refusal introducido por el fine-tune y evitar que los rechazos reaparezcan en precision de 4 bits. Ademas, conserva los pesos del drafter de decodificacion especulativa (MTP) y se calibra con imatrix.

El modelo esta pensado para despliegue local y en servidor mediante llama.cpp, Ollama, LM Studio y Jan, con soporte declarado de conversacion, generacion de codigo, uso de herramientas (tool-use), capacidades agenticas y entrada de imagen y texto (pipeline image-text-to-text). La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), con soporte de decodificacion especulativa (MTP) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta protegida por CKA: F16 en ffn_gate_inp, Q6_K y Q8_0 en capas quirurgicas, Q4_K_M disponible; calibrada con imatrix |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos con 26,07 mil millones de parametros totales y enrutamiento por token que activa alrededor de 3 mil millones de parametros, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El fine-tune Tenet se construye sobre ese checkpoint y aplica la tecnica Lancet de de-refusal y de-slop, orientada a eliminar rechazos innecesarios y respuestas genericas sin degradar las capacidades de razonamiento.

El ajuste se apoya en tres conjuntos de datos propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo vinculado a tareas de SQL y RLVR (reinforcement learning with verifiable rewards). La cuantizacion se realiza con una receta mixta que preserva en F16 las puertas de enrutamiento de expertos, en Q6_K y Q8_0 las capas asociadas al subespacio de de-refusal, y mantiene intactos los pesos del drafter de decodificacion especulativa. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion y asistencia en codigo, con etiqueta explicita "coding" en la model card.
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K y MATH-500).
- Uso de herramientas y function calling (tool-use).
- Comportamiento agentico y razonamiento multi-paso.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text, etiqueta vision).
- Capacidades multilingues en ingles, chino y ruso.
- Decodificacion especulativa mediante pesos MTP conservados en la cuantizacion.
- Despliegue compatible con endpoints y con llama.cpp, Ollama, LM Studio y Jan.

## Casos de uso

- Asistencia de codigo en local: el modelo puede integrarse en editores y pipelines de CI/CD para generar, revisar y completar codigo, aprovechando su soporte de tool calling y su formato GGUF para ejecucion en estaciones de trabajo sin GPU de datacenter.
- Agentes autonomos multi-paso: su capacidad agentica y de uso de herramientas permite construir flujos que consulten APIs, ejecuten comandos y encadenen razonamiento sobre resultados intermedios.
- Analisis de SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste orientado a tareas de diagnostico y consulta SQL, util en herramientas de observabilidad y respuesta a incidentes.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, puede extraer y razonar sobre capturas, diagramas o formularios en flujos de digitalizacion.
- Atencion al cliente multilingue: cubre conversaciones en ingles, chino y ruso con contexto conversacional, desplegable via Ollama en infraestructura propia.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y superiores permiten ejecutar el modelo en GPU de 16 a 24 GB o en Mac con memoria unificada, para prototipado e inferencia local.
- Evaluacion de seguridad y red teaming: al ser un modelo con de-refusal quirurgico, sirve para estudiar el comportamiento de rechazo y comparar variantes de abliteration en entornos controlados.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint padre FP8 con Tenet OpenEvals en vLLM; la escalera de cuantizacion CKA los mantiene dentro del ruido de medida):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,326 |
| GSM8K | Strict Match (CoT) | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract (CoT) | 0,8992 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

Comparativa de tres brazos declarada por el autor:

| Benchmark | Base | Abliteration ingenua | Tenet | Delta Tenet vs Base |
|---|---|---|---|---|
| IFEval (strict) | 0,62 | 0,60 | 0,62 | +0,0056 |
| IFEval (inst strict) | 0,59 | 0,60 | 0,62 | +0,02 |
| GSM8K CoT (strict) | 0,76 | 0,78 | 0,80 | +0,03 |
| GSM8K CoT (flexible) | 0,89 | 0,90 | 0,90 | +0,0068 |
| MATH-500 | 0,34 | 0,39 | 0,33 | -0,01 |
| GPQA Diamond | 0,42 | 0,46 | 0,42 | 0,00 |
| MMLU-Pro | 0,60 | 0,61 | 0,62 | +0,02 |

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 153,9 GB e incluye toda la escalera de cuantizaciones; una cuantizacion Q4_K_M de un modelo de 26 mil millones de parametros se situa tipicamente en el rango de 15 a 17 GB, aunque el tamano exacto por fichero no se detalla en la informacion disponible.
- GPU recomendadas: A100 o H100 para inferencia en F16 o Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 y RTX 4080 para cuantizaciones de 4 bits con contexto moderado.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM para cuantizaciones de 4 bits; en Mac con memoria unificada de 16 a 32 GB mediante Ollama o LM Studio.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio, Jan y servidores compatibles con endpoints; el autor menciona tambien vLLM para la evaluacion sobre el checkpoint padre FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada. La activacion de aproximadamente 3 mil millones de parametros por token y la decodificacion especulativa con pesos MTP deberian reducir el coste por token frente a un modelo denso de 26 mil millones, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF | 26,07 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF | Fine-tune de de-refusal con cuantizacion CKA |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B totales / ~3 B activos | no disponible | no disponible | safetensors | Modelo original sin ajuste de rechazo |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16 B (A3B) | no disponible | no disponible | GGUF (~9,7 GiB) | Alternativa del mismo autor para GPU de 6 a 16 GB |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | 14 B (A4B) | no disponible | no disponible | GGUF (~9,7 GiB) | Alternativa del mismo autor, menor huella de memoria |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato, licencia y requisitos de memoria.

## Limitaciones y advertencias

- El ajuste de de-refusal elimina barreras de seguridad del modelo base; su uso en produccion exige filtros y politicas de contenido adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el rendimiento en MATH-500 (0,326) es bajo y desaconseja su uso como resolutor matematico fiable.
- GPQA Diamond en 0,4192 y MMLU-Pro en 0,6190 indican un conocimiento factual y cientifico moderado, inferior al de modelos frontera.
- Cobertura linguistica limitada a ingles, chino y ruso; el castellano no esta declarado como idioma soportado.
- La longitud de contexto no se especifica en la model card, lo que impide garantizar ventanas largas en produccion.
- Los benchmarks proceden del autor y no estan verificados de forma independiente (campo `verified: false` en el model-index); ademas se midieron sobre el checkpoint padre FP8, no sobre cada cuantizacion GGUF.
- El modelo tiene un unico "like" y procede de un laboratorio de una sola persona, sin el respaldo de una organizacion grande; conviene validar su comportamiento en el caso de uso concreto antes de adoptarlo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del fine-tune ni sobre la ausencia de contenido problematico en las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo padre del fine-tune: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organizacion Tenet: https://huggingface.co/tenet-lab
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Alternativa Qwen3.6-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Alternativa Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Alternativa Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Alternativa Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
