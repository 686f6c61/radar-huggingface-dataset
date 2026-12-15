# chengpingan/ParamMute-8B-SFT

## Resumen

ParamMute-8B-SFT es un checkpoint de ajuste supervisado (SFT) publicado junto al articulo de investigacion "ParamMute: Suppressing Knowledge-Critical FFNs for Faithful Retrieval-Augmented Generation" (NeurIPS 2025). Lo desarrolla un equipo academico encabezado por Pengcheng Huang, Zhenghao Liu y colaboradores de varias instituciones chinas, y se construye sobre meta-llama/Meta-Llama-3-8B-Instruct.

El modelo aborda un problema concreto de la generacion aumentada por recuperacion (RAG): cuando el contexto recuperado contradice el conocimiento memorizado en los parametros del modelo, este tiende a responder con su respuesta interna en lugar de seguir la evidencia proporcionada. ParamMute mitiga este comportamiento suprimiendo la activacion de las capas FFN criticas para el conocimiento en las capas 19 a 26 de Llama 3 8B Instruct.

Es relevante porque propone una intervencion mecanistica y ligera (sin reentrenar el modelo completo) para mejorar la fidelidad a la evidencia recuperada, un requisito habitual en sistemas RAG en produccion. Se publica con licencia MIT, pesos en safetensors y datos de entrenamiento y evaluacion abiertos. El checkpoint tiene un tamano de repositorio de 0,7 GB, lo que sugiere pesos en cuantizacion reducida o un subconjunto de parametros modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), con supresion de activaciones en FFN de capas 19-26 |
| Parametros totales | 8B (heredados de Llama 3 8B Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3 8B Instruct) |
| Tipos de cuantizacion | no disponible (pesos safetensors; el repo ocupa 0,7 GB) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3 8B Instruct, un transformer decoder-only denso de 8.000 millones de parametros. Sobre esa base se aplica el ajuste ParamMute: un SFT que combina la supresion de activaciones en las FFN de las capas 19 a 26 (identificadas como criticas para el conocimiento parametrico) con el entrenamiento supervisado orientado a fidelidad contextual.

El objetivo del entrenamiento es que el modelo siga la evidencia recuperada cuando entra en conflicto con su conocimiento memorizado. El articulo asocia esta intervencion a un conjunto de datos de entrenamiento publicado (ParamMute-Training-Data) y a un benchmark de evaluacion especifico (CoFaithfulQA). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion aumentada por recuperacion (RAG) con mayor fidelidad a la evidencia proporcionada en contexto.
- Resistencia a la interferencia del conocimiento parametrico cuando el contexto recuperado lo contradice.
- Capacidades heredadas de Llama 3 8B Instruct (codigo, matematicas y seguimiento de instrucciones), aunque no se documentan explicitamente en la model card.
- Soporte de tool calling y comportamiento de agente: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Sistemas RAG de atencion al cliente: el modelo prioriza la documentacion recuperada frente a respuestas memorizadas, reduciendo respuestas obsoletas o incorrectas cuando la base de conocimiento se actualiza.
- Asistentes sobre documentacion interna actualizada: en escenarios donde las politicas o precios cambian con frecuencia, la supresion de FFN criticas ayuda a que el modelo no revierta a su conocimiento previo.
- Verificacion de hechos con fuentes: integrado en pipelines que recuperan articulos o registros y requieren que la respuesta se ciña a las fuentes citadas.
- Investigacion academica en fidelidad de RAG: el checkpoint sirve como referencia reproducible junto a CoFaithfulQA y las instrucciones de evaluacion del repositorio.
- Generacion de respuestas sobre normativa o legislacion: util cuando el texto recuperado debe prevalecer sobre el conocimiento general del modelo.
- Evaluacion comparativa de tecnicas de mitigacion de alucinacion: permite medir el efecto de la supresion de activaciones frente a la linea base Llama 3 8B Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las metricas de normalizacion y recall definidas en la seccion 5 del articulo (arXiv:2502.15543) para evaluar la fidelidad contextual sobre CoFaithfulQA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo denso de 8B, la inferencia en fp16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, en torno a 8-9 GB, y en 4 bits, unos 5-6 GB (estimaciones generales para modelos de este tamano, no cifras publicadas para este checkpoint).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; por tamano de parametros, un modelo 8B cabe en GPUs de consumo con cuantizacion (p. ej. RTX 3090/4090 en 8 o 4 bits), pero el checkpoint se distribuye en safetensors y no se documentan variantes GGUF.
- Opciones de despliegue: transformers (libreria declarada en la model card). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParamMute-8B-SFT | 8B | no disponible | RAG fiel con supresion de FFN | MIT | Hugging Face (chengpingan/ParamMute-8B-SFT) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | no disponible | Base instructiva general | Llama 3 Community License | Hugging Face |
| Otros modelos 8B orientados a RAG | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que en la informacion proporcionada no se identifican alternativas directas de la misma categoria tecnica (mitigacion de conflicto entre conocimiento parametrico y contexto recuperado).

## Limitaciones y advertencias

- El modelo esta entrenado y documentado solo para ingles.
- La supresion de activaciones en capas 19-26 puede degradar el conocimiento parametrico en dominios donde el contexto recuperado es irrelevante o inexistente; no se documentan evaluaciones de ese escenario.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible.
- El checkpoint ocupa 0,7 GB en el repositorio, lo que sugiere que no contiene los pesos completos en precision estandar; conviene revisar el repositorio antes de asumir el formato exacto de carga.
- No se documentan cuantizaciones oficiales ni compatibilidad con motores de inferencia de alto rendimiento.
- Uso comercial permitido por la licencia MIT del checkpoint, aunque el modelo base Llama 3 tiene su propia licencia comunitaria cuyas condiciones deben respetarse.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/chengpingan/ParamMute-8B-SFT
- arXiv: https://arxiv.org/abs/2502.15543
- Proceedings NeurIPS 2025: https://doi.org/10.52202/085713-3356
- Codigo y evaluacion: https://github.com/OpenBMB/ParamMute
- Pagina del proyecto: https://passionate11.github.io/ParamMute-project-page/
- Datos de entrenamiento: https://huggingface.co/datasets/chengpingan/ParamMute-Training-Data
- Benchmark CoFaithfulQA: https://huggingface.co/datasets/chengpingan/CoFaithfulQA
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
