# dreamhunter02/gemma4-e4b-proseflow-sft-dpo

## Resumen

Gemma-4 E4B-IT ProseFlow SFT+DPO es un ajuste fino del modelo google/gemma-4-E4B-it, desarrollado por el usuario dreamhunter02 para la competicion White Circle Halo (pista ft-gemma). El modelo esta especializado en reescritura de prosa (prose rewriting), es decir, la transformacion de texto existente para mejorar su claridad, estilo o correccion sin alterar el contenido factual. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors.

El entrenamiento se realizo en dos etapas sobre una unica GPU Modal B200: primero un ajuste supervisado (SFT) mediante LoRA y despues un ajuste por preferencias (DPO) tambien con LoRA, con posterior fusion de los adaptadores a BF16. Los conjuntos de datos empleados son proseflow-train-v2 para la fase SFT y proseflow-dpo-v1 para la fase DPO, ambos del autor saivineethks.

El modelo cuenta con 7.941.100.874 parametros totales (aproximadamente 7,9 mil millones) y un repositorio de 47,7 GB. Es relevante para tareas de edicion y reescritura de documentos donde se requiere precision numerica y control de estilo, segun los resultados reportados por el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it) |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer de la familia Gemma 4 en su variante E4B-IT. Sobre esa base se aplico un post-entrenamiento en dos fases: una fase de ajuste supervisado (SFT) con LoRA sobre el dataset proseflow-train-v2, seguida de una fase de optimizacion por preferencias (DPO) con LoRA sobre proseflow-dpo-v1. Ambos adaptadores se fusionaron posteriormente en los pesos base en precision BF16. Todo el proceso se ejecuto en una sola GPU Modal B200.

La innovacion principal no reside en la arquitectura, sino en el pipeline de datos y en el objetivo de la especializacion: la reescritura de prosa orientada a benchmarks de edicion de texto (IteraTeR y CoEdIT). El autor reporta control explicito de estilo, incluyendo la eliminacion de guiones largos (em-dashes) y la preservacion de cifras durante la reescritura. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni hiperparametros del ajuste.

## Capacidades

- Reescritura de prosa: transformacion de texto para mejorar claridad y estilo preservando el contenido.
- Correccion y edicion de documentos con control de estilo (por ejemplo, ausencia de em-dashes).
- Preservacion de informacion numerica durante la reescritura (100% de recall de cifras segun el autor).
- Generacion de texto general heredada del modelo base Gemma 4 E4B-IT.
- Capacidades conversacionales e instruccionales del modelo base (variante IT).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Edicion de articulos y notas de prensa: el modelo reescribe borradores mejorando fluidez y claridad manteniendo intactas las cifras y datos citados, gracias al control de recall numerico reportado.
- Correccion de documentacion tecnica: reescritura de manuales y guias para eliminar ambiguedades y unificar el tono, apoyandose en su especializacion en prose rewriting.
- Armonizacion de estilo en corpus editoriales: normalizacion de voz y registro en textos de multiples autores antes de publicacion.
- Limpieza de transcripciones y textos generados por ASR: reescritura para convertir texto crudo en prosa legible sin alterar hechos.
- Adaptacion de contenido para distintos publicos: reformulacion de un mismo texto a un registro mas formal o divulgativo segun el canal.
- Preprocesado en pipelines de datos: mejora de calidad de textos antes de indexarlos en sistemas de busqueda o RAG, reduciendo ruido estilistico.
- Evaluacion comparativa de sistemas de edicion: uso como referencia en experimentos de reescritura sobre benchmarks tipo IteraTeR o CoEdIT.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card frente al baseline de referencia:

| Metrica | Baseline | Modelo ajustado | Delta |
|---|---|---|---|
| Win-rate ciego por pares (vs. openai/gpt-5.4-mini) | no disponible | 82,3% (79–17) | no disponible |
| SARI en IteraTeR_human_doc | 29,78 | 41,39 | +11,61 |
| SARI en CoEdIT | 38,48 | 39,71 | +1,23 |
| Em-dashes por 100 palabras | no disponible | 0,00 | no disponible |
| Recall numerico en pistas de tono | no disponible | 100% | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: aproximadamente 8 GB de pesos; a 4 bits: aproximadamente 4-5 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o B200 para despliegue en BF16 a escala; RTX 4090 (24 GB) viable en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y potencialmente en RTX 3090 (24 GB); en GPUs de 12-16 GB sera necesario cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), o transformers con safetensors.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| gemma4-e4b-proseflow-sft-dpo | 7,94 B | no disponible | Reescritura de prosa (SFT+DPO) | Apache 2.0 |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Uso general instruccional | Gemma (terminos propios) |
| Modelos de edicion tipo CoEdIT/IteraTeR | no disponible | no disponible | Edicion de texto | variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a reescritura de prosa; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede introducir contenido no presente en el texto original durante la reescritura, aunque el autor reporta preservacion de cifras.
- Idiomas soportados no documentados: no se especifica que lenguas cubre el ajuste, por lo que su uso fuera del ingles (idioma probable de los datasets) es incierto.
- Longitud de contexto no documentada: se desconoce la ventana efectiva tras el ajuste.
- Sesgos: no se documentan analisis de sesgo; hereda los del modelo base Gemma 4.
- Licencia Apache 2.0 declarada, pero conviene verificar la compatibilidad con los terminos del modelo base google/gemma-4-E4B-it antes de uso comercial.
- Modelo con muy baja adopcion (2 descargas, 0 likes) y sin validacion independiente de los resultados reportados.
- Pesos en BF16 y repositorio de 47,7 GB: requiere almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/dreamhunter02/gemma4-e4b-proseflow-sft-dpo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset SFT: https://huggingface.co/datasets/saivineethks/proseflow-train-v2
- Dataset DPO: https://huggingface.co/datasets/saivineethks/proseflow-dpo-v1
- Benchmark de evaluacion: https://huggingface.co/datasets/saivineethks/proseflow-bench-v1
