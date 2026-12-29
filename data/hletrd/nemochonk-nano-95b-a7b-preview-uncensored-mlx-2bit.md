# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit es una cuantizacion en 2 bits en formato MLX del modelo NemoChonk Nano Uncensored, una derivacion "abliterated" (sin censura) del checkpoint Mistral 5 Nano Preview de mistralai. El autor del repositorio, hletrd, publica los pesos adaptados a Apple Silicon para uso con la libreria MLX, manteniendo las capas de vision en BF16 y los pesos de lenguaje en 2 bits con combinaciones de 4 y 8 bits.

El modelo original es un mixto de expertos (MoE) desarrollado por Mistral AI en colaboracion con NVIDIA (Nemotron Coalition), con 95,2.000 millones de parametros totales y 6,7.000 millones activos, ventana de contexto de 1 millon de tokens y capacidades multimodales de entrada de imagen y texto. La version Uncensored elimina los rechazos de contenido mediante tecnicas de abliteration, lo que permite respuestas sin filtros a costa de una pequeña caida de rendimiento en benchmarks.

La relevancia de esta ficha radica en que combina una arquitectura de frontera con una cuantizacion agresiva de 2 bits (32,5 GB en disco) para ejecucion local en Apple Silicon, algo poco comun en modelos de este tamano. Incluye un script propio (`mlx_mistral_large5.py`) y el tokenizador Tekken para arrancar el modelo desde Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Mistral Large 5; arquitectura exacta de capas no disponible |
| Parametros totales | 95,2.000 millones (modelo base); recuento de este checkpoint sin verificar |
| Parametros activos | 6,7.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 2 bits + 4/8 bits (MLX); vision en BF16 |
| Idiomas soportados | Aproximadamente 50 segun el modelo base; lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | MLX safetensors (repo de 32,5 GB) |

## Arquitectura y entrenamiento
El modelo base es un Mixture of Experts que combina 95,2.000 millones de parametros totales con 6,7.000 millones activos por token, lo que permite ejecutar inferencia con un coste computacional equivalente al de un modelo denso mucho menor. Fue preentrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition, el primer lanzamiento conjunto con el fabricante de GPUs. El tokenizador es el n4-v6, con un vocabulario de aproximadamente 262.000 tokens.

Sobre el entrenamiento concreto (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se ha publicado informacion detallada en los datos disponibles. El checkpoint publicado es una derivacion "abliterated" del modelo Mistral 5 Nano Preview, que elimina direcciones de activacion asociadas al rechazo de contenido; no se especifica el metodo exacto de abliteration. La cuantizacion MLX-2bit usa pesos de 2 bits con grupos de 4 y 8 bits, y mantiene las capas de vision en BF16. Se incluye un script de carga `mlx_mistral_large5.py` y el tokenizador `tekken.json`.

## Capacidades
- Generacion de texto y razonamiento de multiple paso, con niveles de esfuerzo de razonamiento ajustables (low, high, max).
- Entrada multimodal: acepta imagen y texto y devuelve texto.
- Razonamiento de codigo y capacidad de generacion de codigo segun el modelo base.
- Busqueda y procesamiento de documentos largos gracias a la ventana de 1 millon de tokens.
- Soporte multilingue (aproximadamente 50 idiomas en el modelo base).
- Capacidad de usar etiquetas think para separar el razonamiento interno de la respuesta visible.
- Modelo "uncensored" y "abliterated": no aplica rechazos de contenido tipicos, lo que permite respuestas sobre temas que otros modelos bloquean.
- Compatibilidad con flujos de agentes mediante el script incluido y la libreria MLX; no se detalla soporte nativo de tool calling en la model card.
- Compatibilidad con el tokenizador Tekken y el formato chat de Mistral (ChatCompletionRequest).

## Casos de uso
- Inferencia local en equipos Apple Silicon: el checkpoint de 32,5 GB en 2 bits permite cargar un modelo de 95,2.000 millones en memoria unificada de Mac con 64 GB o mas, usando MLX. Es su caso de uso principal.
- Investigacion en seguridad y alineacion: la version abliterated es util para estudiar como se comporta un modelo sin mecanismos de rechazo, analizar sesgos emergentes y medir el coste de eliminar direcciones de rechazo.
- Generacion de codigo en local: el modelo base esta orientado a tareas de codigo y agentes; la version MLX permite integrarlo en flujos de desarrollo en estaciones de trabajo Apple sin depender de la nube.
- Procesamiento de documentos extensos: la ventana de 1 millon de tokens permite resumir o consultar libros, contratos o bases de codigo completas.
- Sistemas multimodales de análisis de imagen y texto: con las capas de vision en BF16 se pueden hacer tareas de captioning, extraccion de informacion de imagenes o respuesta a preguntas sobre graficos.
- Creacion de copilotos internos sin restricciones de rechazo en dominios creativos (ficcion, guion, redaccion), donde la censura del modelo base puede ser un obstaculo.
- Experimentacion con agentes multi-turno: el esfuerzo de razonamiento configurable y el contexto de 1M tokens permiten sesiones largas con memoria persistente.
- Evaluacion comparativa de cuantizaciones: el repo publica tablas de divergencia KL y acuerdo Top-1 para analizar el impacto real de la cuantizacion 2 bits frente al modelo original.

## Benchmarks y rendimiento
La model card proporciona dos conjuntos de datos. El primero mide el impacto de la cuantizacion frente al checkpoint original de Mistral en WikiText-2, chat de Mistral v15 y texto reservado (160 x 512 tokens):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 32,48 GB | 0,26538 | 0,26702 | 0,21294 | 0,31618 | 80,22% |

El segundo compara capacidades del modelo Uncensored frente al base, evaluado con GGUF MXFP4_MOE en llama.cpp, decodificacion greedy (temperatura 0), esfuerzo de razonamiento low, etiquetas think cerradas y longitud maxima de 8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

No se han publicado resultados de benchmarks del checkpoint MLX-2bit concreto frente al modelo original en estas tareas; los datos anteriores corresponden al modelo base y a la version Uncensored sin cuantizar.

## Requisitos de hardware
- Tamano en disco: 32,5 GB para los pesos MLX-2bit, dentro de los 32,48 GB reportados para la cuantizacion.
- VRAM o memoria unificada estimada: al menos 36-40 GB libres para cargar los pesos, tokenizador y buffers de contexto; con contexto largo el consumo crece significativamente.
- GPU recomendadas para el modelo base original: 1x H100 o 1x H200 en FP8 segun la model card de Mistral.
- Equipos consumer compatibles: los pesos MLX estan pensados para Apple Silicon con memoria unificada de 64 GB o mas (Mac Studio, MacBook Pro M2/M3/M4 Max con 64-128 GB). No es un checkpoint utilizable en GPUs NVIDIA consumer sin conversion.
- Despliegue: libreria MLX, con los scripts incluidos `mlx_mistral_large5.py` y `tekken.json`. No se indica compatibilidad directa con vLLM, TGI, llama.cpp ni Ollama para este formato; la evaluacion de capacidades se realizo en llama.cpp con un GGUF separado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit (este) | 95,2B / 6,7B | 1M | MMLU 81,61%; GSM8K strict 92,65% | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX, 32,5 GB |
| Mistral 5 Nano Preview (original) | 95,2B / 6,7B | 1M | MMLU 83,43%; GSM8K strict 93,86% | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MXFP4, FP8 en H100/H200 |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (sin cuantizar) | 95,2B / 6,7B | 1M | MMLU 81,61%; GSM8K strict 92,65% | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La abliteration elimina los mecanismos de rechazo, lo que implica un mayor riesgo de generar contenido danino o inapropiado sin advertencia. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- La cuantizacion 2 bits introduce divergencia medible: 0,265 de KL medio y un 80,22% de acuerdo Top-1 frente al checkpoint original, lo que se traduce en degradacion en tareas sensibles a la precision.
- Caidas documentadas frente al base: MMLU -1,82 pp, GSM8K flex -9,78 pp y ARC-Challenge -0,68 pp. El impacto en matematicas es notable.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los casos de uso deben validar las respuestas.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones especificas de uso comercial; es necesario revisar LICENSE.md y NOTICE. No es una licencia de uso general como Apache 2.0.
- El repo tiene muy poca traccion (46 descargas, 0 likes) y el autor no ha verificado el recuento de parametros; la procedencia de esta derivacion concreta no esta auditada por Mistral.
- La lista concreta de idiomas soportados no se detalla en la ficha; solo se cita "aproximadamente 50" para el modelo base.
- El checkpoint solo es ejecutable en Apple Silicon con MLX; requiere conversion para otros aceleradores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo base Uncensored: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmark de precision: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/resolve/main/BENCHMARKS.md
- Grafica de divergencia KL: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo Top-1: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/resolve/main/LICENSE.md
- NOTICE: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/resolve/main/NOTICE
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
