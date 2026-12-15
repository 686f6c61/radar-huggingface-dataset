# mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x. El modelo base es un finetune de tipo Mixture of Experts (MoE) derivado de la familia Qwen4, con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token segun la nomenclatura A3B. El repositorio publica 12 variantes GGUF (desde Q2_K hasta Q8_0) mas dos ficheros mmproj para complemento multimodal, con tamanos que van de 25,7 GB a 60,4 GB.

El modelo base incorpora un finetune "uncensored/abliterated" orientado a eliminar rechazos de contenido, junto con un sistema propietario denominado Turbo-Brilliance V 2.0 que anade 54 modos de instruccion, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, ademas de "AI Constructs" especializados (Brainstorm, Business, Teacher, Agent, Coder). Esta orientado a casos de uso conversacionales, agentes, generacion de codigo y escritura creativa sin filtros de contenido.

La relevancia practica de este repositorio es que permite desplegar el modelo en hardware de consumo mediante cuantizacion GGUF (por ejemplo Q4_K_M a 36,7 GB), algo inviable con los pesos en bfloat16 (56,4 mil millones de parametros segun metadatos del Hub, ~413 GB de repo completo). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (qwen4_moe) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B segun nombre comercial |
| Parametros activos | ~3B (segun nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16, x-f16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base en safetensors/bfloat16 |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de la familia Qwen4 (tag qwen4_moe), con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token segun la nomenclatura. El finetune procede de DavidAU y se etiqueta como "uncensored" y "abliterated", lo que indica que se ha aplicado una tecnica de abliteracion (modificacion de direcciones de rechazo en los pesos) para reducir la negativa a responder a determinadas peticiones. Ademas se ha realizado un finetune con Unsloth (tag unsloth) y se ha anadido un sistema propietario llamado Turbo-Brilliance V 2.0 que expone 54 modos de instruccion, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, junto con "AI Constructs" especializados (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs, Brainstorm, Business, Teacher, Agent, Coder).

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base (por ejemplo, atencion lineal o decodificacion especulativa). El repositorio de mradermacher es exclusivamente de cuantizacion: aplica cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) para producir los ficheros GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational, tags conversational y endpoints_compatible).
- Razonamiento en varios niveles: modos instruct, low reasoning, high reasoning y Xhigh reasoning (54 modos cada uno segun la model card).
- Modo thinking y razonamiento explicito (etiquetas think).
- Generacion de codigo y asistencia de programacion (tag coder, Coder AI Construct).
- Soporte de tool calling y function calling (tags tools, agents, harness).
- Uso en agentes y razonamiento multi-paso (tags agents, Agent AI Construct, AGI Constructs).
- Escritura creativa, ficcion, narrativa y roleplaying sin filtros de contenido (tags creative, creative writing, story, fiction, roleplaying, uncensored).
- Capacidades multimodales: el repositorio incluye ficheros mmproj (mmproj-Q8_0, mmproj-f16) como complemento multimodal, aunque no se detallan las modalidades concretas.
- Multilingue: 16 idiomas declarados (ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi).
- Constructs especializados: Brainstorm, Brainstorm Business, Universal Teacher, Agent y Coder.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con 16 idiomas declarados y modos de razonamiento configurables; la cuantizacion Q4_K_M (36,7 GB) permite desplegarlo en una unica GPU de 48 GB o en dos de 24 GB para entornos de produccion con baja latencia.
- Generacion de codigo en produccion: soporta tool calling y function calling (tags tools/agents), por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE mediante el modo Coder AI Construct y el modo instruct.
- Agentes autonomos y multi-paso: los tags agents, harness y AGI Constructs indican soporte para razonamiento multi-paso y uso de herramientas, adecuado para orquestacion de tareas con bucles de planificacion-ejecucion.
- Escritura creativa y narrativa sin filtros: el finetune uncensored/abliterated y los modos creative/roleplaying lo hacen adecuado para generacion de ficcion, guiones y contenido editorial donde otros modelos aplican rechazos.
- Asistencia educativa: el Universal Teacher AI Construct y los modos de razonamiento alto/Xhigh permiten usarlo como tutor con explicaciones paso a paso en cualquiera de los 16 idiomas soportados.
- Analisis multimodal: los ficheros mmproj permiten combinar el modelo con un proyector multimodal para tareas de vision-lenguaje, aunque las modalidades concretas no estan detalladas en la informacion disponible.
- Despliegue en hardware de consumo: la variante Q4_K_S (35,3 GB) o Q5_K_S (40,8 GB) cabe en GPUs de 48 GB (A6000, RTX 6000 Ada) o en configuraciones multi-GPU de 24 GB; las variantes Q2_K (25,7 GB) y Q3_K_S (27,9 GB) permiten ejecucion en una unica RTX 4090 de 24 GB con offload parcial a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB, Q3_K_S ~27,9 GB, Q3_K_M ~29,6 GB, Q3_K_L ~31,0 GB, IQ4_XS ~31,8 GB, Q4_K_S ~35,3 GB, Q4_K_M ~36,7 GB, Q5_K_S ~40,8 GB, Q5_K_M ~41,6 GB, Q6_K ~51,8 GB, Q8_0 ~60,4 GB. A estos valores hay que anadir el overhead de contexto KV cache.
- GPU recomendadas: para Q4_K_M o superiores, GPU de 48 GB (A6000, RTX 6000 Ada, L40S) o configuraciones multi-GPU de 24 GB (2x RTX 4090). Para Q8_0, GPU de 80 GB (A100 80GB, H100).
- Cabe en consumer GPU: las variantes Q2_K y Q3_K_S caben en una RTX 4090 (24 GB) con offload parcial a CPU; Q4_K_S y Q4_K_M requieren dos RTX 4090 o una GPU de 48 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en safetensors/bfloat16 puede servirse con vLLM o TGI si se dispone de ~112 GB de VRAM (o multi-GPU).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x (GGUF) | ~35B totales / ~3B activos (MoE) | no disponible | apache-2.0 | GGUF | Finetune uncensored con 54 modos de razonamiento y constructs |
| Modelo base DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | ~35B totales / ~3B activos | no disponible | apache-2.0 | safetensors/bfloat16 | Version sin cuantizar del mismo modelo |
| Qwen4-35B-A3B (familia base) | ~35B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo original de la familia Qwen4 MoE |
| Cuantizaciones i1-GGUF de mradermacher | ~35B totales / ~3B activos | no disponible | apache-2.0 | GGUF imatrix | Variantes con cuantizacion ponderada/imatrix, disponibles en repositorio separado |

## Limitaciones y advertencias

- El finetune es "uncensored/abliterated": se ha reducido deliberadamente la negativa a responder, lo que incrementa el riesgo de generar contenido sensible, ofensivo o potencialmente danino. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks; al ser un finetune sobre un modelo MoE, la alucinacion puede ser significativa en tareas factuales.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en contextos largos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) degradan notablemente la calidad; la model card recomienda Q4_K_S o Q4_K_M como equilibrio calidad/velocidad.
- La licencia Apache 2.0 cubre el repositorio de cuantizacion, pero el modelo base es un finetune de terceros (DavidAU) sobre Qwen4; conviene verificar las condiciones de la familia Qwen4 original antes de uso comercial.
- El sistema Turbo-Brilliance V 2.0 con 54 modos de razonamiento y constructs especializados no esta documentado en detalle en la informacion disponible; su comportamiento real en produccion no esta verificado.
- Los ficheros mmproj sugieren capacidades multimodales, pero las modalidades concretas (vision, audio) no estan confirmadas en la informacion proporcionada.
- El repositorio ocupa 413 GB; descargar todas las variantes no es necesario, solo la cuantizacion elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Cuantizaciones i1-GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
