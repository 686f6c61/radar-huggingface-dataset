# mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-i1-GGUF

## Resumen

Inkling-2-Mini-20B-A4.20B-Uncensored-i1-GGUF es una cuantización en formato GGUF realizada por mradermacher sobre el modelo base Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored. El modelo original es un transformer de tipo mixture-of-experts (MoE) con aproximadamente 19.950 millones de parametros totales y unos 4.200 millones de parametros activos por token, segun indica el propio nombre del modelo. Incorpora capacidades de vision y ha sido sometido a un proceso de poda de expertos (expert pruning) mediante la tecnica REAP, segun las etiquetas de la model card.

Este repositorio concreto no contiene los pesos originales en safetensors, sino cuantizaciones GGUF generadas con el metodo i1 (imatrix) de mradermacher, pensadas para su uso con llama.cpp y herramientas compatibles. La licencia declarada es Apache 2.0 y el unico idioma oficialmente soportado es el ingles.

El modelo es relevante para desarrolladores que quieran ejecutar un MoE de ~20B con capacidades multimodales en hardware mas modesto gracias a la cuantizacion, y para quienes busquen una variante "uncensored" (sin el alineamiento restrictivo habitual) del modelo original. No se dispone de informacion publica sobre datos de entrenamiento, benchmarks ni detalles de arquitectura mas alla de lo indicado en las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con poda de expertos (REAP); soporte de vision |
| Parametros totales | 19.953.319.680 (~20B) |
| Parametros activos | ~4.200 millones (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M (publicadas); la model card lista ademas Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_XS, IQ3_S (muchas de ellas en el repo estatico) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con aproximadamente 20B de parametros totales y unos 4.2B activos por token, lo que permite un coste de inferencia por token mucho menor que un modelo denso del mismo tamano. Segun las etiquetas de la model card, se ha aplicado poda de expertos mediante REAP (Router-weighted Expert Activation Pruning), una tecnica que elimina expertos poco utilizados para reducir el tamano del modelo manteniendo el rendimiento. Tambien se indica soporte de vision, aunque no se detalla la arquitectura del codificador visual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF/DPO o post-entrenamiento mas alla del calificativo "uncensored" que sugiere la ausencia de alineamiento restrictivo. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El prefijo "loop" en la etiqueta inkling2_loop sugiere algun tipo de mecanismo recurrente o de bucle, pero no se aporta detalle.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (modelo de tipo chat, etiqueta conversational).
- Capacidades de vision (procesamiento de imagenes), segun la etiqueta vision y la mencion a archivos mmproj.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Multilingue: limitado a ingles segun la model card.
- Variante "uncensored": menor rechazo a contenido sensible, sin garantia de calidad en esos dominios.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue local en GGUF: gracias a las cuantizaciones i1-IQ3_M (~10 GB) e i1-Q2_K (~8.5 GB), el modelo puede ejecutarse con llama.cpp en equipos con 12-16 GB de VRAM o RAM, algo inviable con los pesos originales en precision completa.
- Prototipado de asistentes conversacionales en ingles: el modelo esta orientado a conversacion y puede integrarse en interfaces de chat mediante llama.cpp o servidores compatibles con la API de OpenAI.
- Experimentacion con modelos MoE podados: util para investigadores que quieran estudiar el efecto de la poda REAP comparando el modelo original con esta variante.
- Tareas de vision-lenguaje en local: si se descargan los archivos mmproj del repositorio estatico, puede emplearse para describir imagenes o responder preguntas sobre ellas en entornos sin conexion.
- Generacion de contenido sin filtros restrictivos: para casos donde el alineamiento estandar resulta limitado (escritura creativa, roleplay), asumiendo los riesgos de la variante uncensored.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece varias cuantizaciones para medir el impacto de la compresion en calidad, util en pipelines de seleccion de modelo.
- Fine-tuning ligero o LoRA sobre el modelo base: el repositorio apunta al modelo original en safetensors para quien necesite entrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8.5 GB para i1-Q2_K y ~10 GB para i1-IQ3_M (mas overhead de contexto y, si se usa vision, del mmproj).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) o H100 para despliegues de mayor throughput; tambien valido en GPUs de 12-16 GB con cuantizaciones bajas.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas con cuantizaciones i1-Q2_K o i1-IQ3_M; en 8 GB seria muy ajustado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con la API de OpenAI (endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa general.
- Latencia y throughput: no disponibles; al ser un MoE con ~4.2B parametros activos, el throughput por token deberia ser superior al de un denso de 20B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-20B-A4.20B-Uncensored (este) | ~20B totales / ~4.2B activos | no disponible | Apache 2.0 | GGUF | MoE podado con vision, solo ingles |
| Modelo base (Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored) | ~20B totales / ~4.2B activos | no disponible | Apache 2.0 | safetensors | Mismo modelo sin cuantizar |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles de forma oficial; el rendimiento en castellano no esta garantizado.
- La variante "uncensored" puede generar contenido sensible, ofensivo o inapropiado; requiere moderacion adicional en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- La cuantizacion a 2-3 bits (i1-Q2_K, i1-IQ3_M) degrada la calidad respecto a los pesos originales; para produccion conviene usar cuantizaciones mayores del repositorio estatico.
- No hay informacion sobre la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- El proceso de poda REAP puede haber eliminado capacidades especializadas; no se documenta el impacto.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Inkling-2-Mini-20B-A4.20B-Uncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
