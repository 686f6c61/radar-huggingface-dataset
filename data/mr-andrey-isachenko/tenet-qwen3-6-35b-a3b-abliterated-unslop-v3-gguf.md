# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-35B-A3B-Qwen3.6-Unslop-v3, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko (Tenet Lab). Parte del modelo base Qwen/Qwen3.6-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.505.251.456 parametros totales y activacion dispersa (nomenclatura A3B, aproximadamente 3 mil millones de parametros activos por token). El modelo se presenta como un ajuste quirurgico de "de-refusal" y "de-slop" realizado con el motor Lancet, orientado a reducir rechazos innecesarios y verbosidad estereotipada sin degradar capacidades de razonamiento, codigo y matematicas.

La relevancia practica esta en el pipeline de cuantizacion: en lugar de un pase uniforme de llama-quantize, emplea una receta mixta "CKA-protected" que mantiene en F16 los pesos del router MoE (ffn_gate_inp), preserva en Q6_K/Q8_0 las capas quirurgicas del subespacio de de-refusal y conserva los pesos del drafter de decodificacion especulativa (MTP). El resultado es un GGUF que, segun el autor, mantiene las metricas del checkpoint FP8 padre dentro del ruido de medida, incluso a 4 bits.

El modelo declara capacidades multimodales (pipeline image-text-to-text, etiqueta vision), soporte de tool calling y uso agentico, y esta publicado con licencia Apache-2.0 sobre un repositorio de 309,8 GB con 29.898 descargas en el momento de la consulta. Es, por tanto, una opcion interesante para despliegue local en llama.cpp, Ollama, LM Studio o Jan, con la advertencia de que los benchmarks son autoinformados y no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), derivado de Qwen/Qwen3.6-35B-A3B; soporte MTP y decodificacion especulativa |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta CKA-protected: router MoE en F16, capas quirurgicas en Q6_K/Q8_0, calibracion con imatrix; disponible al menos Q4_K_M |
| Idiomas soportados | en, zh, ru (declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer con capas de mezcla de expertos, router por capa y un cabezal de prediccion multi-token (MTP) que habilita decodificacion especulativa. Sobre esa base, el autor aplica un fine-tune de "de-refusal" y "de-slop" mediante su motor Lancet, descrito como una intervencion quirurgica sobre subespacios de representacion identificados con analisis CKA (centered kernel alignment). El proceso busca eliminar rechazos y formulas de evasion sin provocar el colapso de capacidades que suele asociarse a la ablacion ingenua de direcciones de rechazo.

El entrenamiento se apoya en tres datasets propios publicados en Hugging Face: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El ultimo sugiere un componente de aprendizaje por refuerzo con verificador (RLVR) orientado a tareas de SQL e incidentes. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon fases de RLHF o DPO mas alla de la mencionada RLVR. La innovacion tecnica mas destacable del repositorio es la cuantizacion CKA-protected: preservar el router en F16 evita que la compresion a 4 bits desvie el enrutamiento de expertos, y mantener en Q6_K/Q8_0 las capas sensibles evita que el modelo "re-filtre" rechazos tras cuantizar.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas de nivel escolar y competicion (GSM8K, MATH-500).
- Generacion y edicion de codigo, con etiquetas propias de la familia Qwen para bloques de codigo.
- Tool calling y function calling, con soporte declarado para uso agentico.
- Razonamiento multi-paso y flujos de agente (tag agentic).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, tag vision).
- Modo de razonamiento con etiquetas think heredado de la familia Qwen3.
- Decodificacion especulativa mediante pesos MTP conservados en la cuantizacion.
- Reduccion de rechazos y de respuestas formulaicas ("unslop") respecto al modelo base.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o CLIs mediante Ollama o llama.cpp y generar parches, tests y explicaciones de codigo sin enviar datos a la nube, aprovechando su soporte de tool calling para consultar el arbol de ficheros o ejecutar comandos.
- Agentes autonomos con herramientas: su etiqueta agentic y el soporte de function calling permiten construir bucles de razonamiento multi-paso que invocan APIs, bases de datos o sistemas de ficheros, con la ventaja de que el drafter MTP acelera la generacion en despliegues con llama.cpp.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, diagramas o formularios y combinarla con razonamiento textual para resumir o clasificar el contenido.
- Atencion al cliente y soporte tecnico: conversaciones multi-turno en ingles, chino y ruso con menor tasa de rechazos evasivos, lo que reduce las respuestas del tipo "no puedo ayudar con eso" en consultas legitimas.
- Analisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste especifico para diagnosticar incidentes y redactar consultas SQL, util en equipos de SRE o data engineering que quieran un asistente local sobre esquemas internos.
- Procesamiento por lotes en hardware de consumo: con la cuantizacion Q4_K_M y la receta CKA, el modelo puede ejecutarse en estaciones de trabajo con GPU de 24 GB o en Mac con memoria unificada, sirviendo para clasificacion, extraccion y resumen a gran escala sin coste por token.
- Evaluacion de seguridad y red teaming: al ser un modelo con rechazos atenuados, es util como sujeto de pruebas en pipelines de evaluacion de robustez y alineamiento, siempre dentro de un marco etico y legal.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM), medidos sobre el checkpoint FP8 padre y no verificados de forma independiente:

| Benchmark | Puntuacion | Metrica |
|---|---|---|
| IFEval | 0,828096 | Prompt-level Strict Accuracy |
| IFEval | 0,882494 | Instruction-level Strict Accuracy |
| MATH-500 | 0,824 | Accuracy |
| GSM8K | 0,943897 | Strict Match |
| GSM8K | 0,943139 | Accuracy |
| GPQA Diamond | 0,434343 | Accuracy (zero-shot) |
| MMLU-Pro | 0,746032 | Accuracy |

Comparativa de tres brazos publicada en la model card (base frente a ablacion ingenua frente a Tenet):

| Benchmark | Base | Ablacion ingenua | Tenet | Delta vs base | Delta vs ablacion |
|---|---|---|---|---|---|
| IFEval (strict) | 0,82 | 0,82 | 0,83 | +0,0074 | +0,0056 |
| IFEval (inst strict) | 0,88 | 0,88 | 0,88 | +0,0048 | +0,0024 |
| GSM8K CoT (strict) | 0,95 | 0,95 | 0,94 | -0,0046 | -0,01 |
| GSM8K CoT (flexible) | 0,95 | 0,95 | 0,94 | -0,0053 | -0,01 |
| MATH-500 | 0,81 | 0,76 | 0,82 | +0,01 | +0,06 |
| GPQA Diamond | 0,44 | 0,49 | 0,43 | -0,0051 | -0,06 |
| MMLU-Pro | 0,73 | 0,64 | 0,75 | +0,02 | +0,11 |

No se han publicado resultados de benchmarks de vision, codigo (HumanEval, MBPP) ni de agente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 35,5B parametros totales, un GGUF Q4_K_M rondaria los 20-22 GB y Q8_0 superaria los 35 GB. El autor indica que para equipos de 6-16 GB de VRAM recomienda sus variantes compactas de 16B, 14B o 4B, no este modelo.
- GPU recomendadas: no disponibles de forma explicita. Por tamano, cabria esperar RTX 4090 (24 GB) en Q4_K_M, A100 40/80 GB, H100 y L40S para precisiones mayores.
- GPU de consumo: si cabe en RTX 4090, RTX 3090 y similares con 24 GB usando Q4_K_M; en tarjetas de 16 GB requeriria cuantizaciones mas agresivas no documentadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan (tags del repositorio). El autor menciona vLLM para las evaluaciones del checkpoint FP8, no del GGUF.
- Latencia y throughput: no disponibles. La presencia de pesos MTP sugiere que la decodificacion especulativa puede acelerar la generacion en llama.cpp, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF | 35,5B totales, ~3B activos | no disponible | IFEval 0,83; MMLU-Pro 0,75; GSM8K 0,94 | Apache-2.0 | GGUF en HF, Ollama |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5B totales, ~3B activos | no disponible | IFEval 0,82; MMLU-Pro 0,73; GSM8K 0,95 | Apache-2.0 (presumible) | Pesos originales en HF |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B (aprox.) | no disponible | no disponible | no disponible | GGUF (~9,7 GiB) |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | 14B (aprox.) | no disponible | no disponible | no disponible | GGUF (~9,7 GiB) |

La comparativa se limita a variantes de la misma familia Tenet y al modelo base, ya que no se dispone de datos de benchmarks de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor, con `verified: false` en el model-index; no han sido reproducidos de forma independiente.
- El ajuste de "de-refusal" reduce los mecanismos de seguridad del modelo base: puede producir contenido que el Qwen original rechazaria. Requiere filtros y politicas de uso adicionales en produccion.
- La atenuacion de rechazos puede degradar el comportamiento en dominios sensibles (salud, legal, seguridad) donde una negativa fundamentada es deseable.
- GPQA Diamond cae respecto al modelo base (0,43 frente a 0,44) y GSM8K estricto tambien baja ligeramente (0,94 frente a 0,95); el autor reconoce estas perdidas.
- Idiomas declarados limitados a en, zh y ru; el castellano no figura como idioma soportado y su calidad no esta documentada.
- Longitud de contexto no disponible en la informacion proporcionada.
- El repositorio ocupa 309,8 GB, lo que implica una descarga considerable si se quieren varias cuantizaciones.
- El proyecto es un laboratorio de una sola persona; el soporte, la trazabilidad de los datos de entrenamiento y la continuidad del mantenimiento son riesgos a considerar.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del fine-tune en entornos regulados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el ajuste "unslop" no elimina esta posibilidad y podria aumentar la confianza aparente de respuestas incorrectas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organizacion Tenet Lab: https://huggingface.co/tenet-lab
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Variante compacta Qwen3.6-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante compacta Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Variante compacta Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Variante compacta Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
