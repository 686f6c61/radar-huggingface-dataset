# HLDKNotFound/SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-custom-recovered

## Resumen

SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-custom-recovered es un checkpoint de investigacion de tipo image-text-to-text derivado mediante fine-tuning de Qwen/Qwen3-VL-4B-Instruct. Lo publica el usuario HLDKNotFound en Hugging Face y corresponde a la "Stage 6: adaptation" de un experimento de adaptacion de tokenizer denominado SMART-Med, con pesos fusionados completos orientados a fine-tuning posterior. El autor lo describe explicitamente como un checkpoint de investigacion y no como un sistema clinico validado.

El modelo resuelve el problema de adaptar el vocabulario y los embeddings de un modelo vision-lenguaje de 4.171.816.448 parametros al dominio medico, empleando anclas relativas GloVe y recuperacion progresiva con LoRA, segun la referencia metodologica al paper ACL 2025 (aclanthology.org/2025.acl-long.207/). El autor advierte de que no se trata de una reproduccion exacta del metodo. El entrenamiento con PMC-VQA utiliza unicamente train_2.csv; el fine-tuning sobre PathVQA, VQA-RAD y SLAKE queda para una fase posterior.

Su relevancia es limitada y acotada al ambito de investigacion: se trata de un experimento de adaptacion de tokenizer con 0 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 y pesos en safetensors. No se dispone de datos de evaluacion medidos en la informacion proporcionada; el autor remite a los manifiestos de ejecucion del dataset de artefactos para la procedencia de datos, exclusiones y resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-lenguaje, tipo transformer multimodal; detalles internos no disponibles) |
| Parametros totales | 4.171.816.448 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de la familia Qwen3-VL con 4.171.816.448 parametros, y se distribuye como checkpoint fusionado ("full merged weights") para fine-tuning posterior. La arquitectura concreta (atencion, capas, mecanismos de vision) no se detalla en la informacion disponible; los tags del Hub indican transformers, safetensors y qwen3_vl, con pipeline image-text-to-text.

El entrenamiento corresponde a la etapa 6 ("adaptation") del experimento SMART-Med de adaptacion de tokenizer. Segun la model card, el metodo utiliza anclas relativas GloVe y recuperacion progresiva con LoRA, con referencia al paper ACL 2025 (aclanthology.org/2025.acl-long.207/), y el autor aclara que no es una reproduccion exacta. El entrenamiento con PMC-VQA emplea solo train_2.csv; el fine-tuning sobre PathVQA, VQA-RAD y SLAKE se pospone a una fase posterior. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO. El modelo incluye su tokenizer, plantilla de chat y procesador de imagen correspondientes, y se carga con AutoProcessor y Qwen3VLForConditionalGeneration.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text (entrada de imagen y texto, salida de texto), heredada de Qwen3-VL-4B-Instruct.
- Conversacion multimodal en formato conversacional segun la plantilla de chat incluida.
- Capacidad de vision para tareas de pregunta-respuesta sobre imagenes, orientada en este checkpoint al dominio medico (PMC-VQA en la fase actual del experimento).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no indicados en el Hub).
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue tipo API.

## Casos de uso

- Investigacion en adaptacion de tokenizer medico: el checkpoint sirve como punto de partida para experimentos de extension o reentrenamiento del vocabulario en dominios clinicos, ya que incorpora tokenizer y procesador de imagen coincidentes.
- Fine-tuning posterior en tareas VQA medica: el autor indica que PathVQA, VQA-RAD y SLAKE se entrenan en una fase posterior; este checkpoint fusionado esta pensado para ese downstream fine-tuning.
- Reproduccion y comparacion de metodos de adaptacion: permite contrastar el enfoque de anclas GloVe con recuperacion progresiva LoRA frente a otras tecnicas de adaptacion de vocabulario, usando los manifiestos del dataset de artefactos.
- Evaluacion de pipelines image-text-to-text en dominio medico: util para montar pruebas de inferencia con AutoProcessor y Qwen3VLForConditionalGeneration en entornos de investigacion.
- Extraccion de informacion de figuras y tablas de articulos biomedicos: al derivar de un modelo vision-lenguaje entrenado parcialmente con PMC-VQA, es adecuado para prototipos sobre literatura cientifica.
- Base para estudios de sesgo y robustez en modelos medicos multimodales: un checkpoint de investigacion con procedencia documentada en manifiestos permite analizar el efecto de la adaptacion de tokenizer en respuestas clinicas, siempre fuera de produccion clinica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a los manifiestos de ejecucion del dataset de artefactos (https://huggingface.co/datasets/HLDKNotFound/smart-med-base-model-tokalign-10gb-balanced-v2-full) para las metricas de evaluacion medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano, 4.171.816.448 parametros en safetensors (8,3 GB de repo, pesos en precision de 16 bits) requieren del orden de 8-9 GB solo para pesos, a lo que se suma la memoria del procesador de vision y la cache KV.
- GPU recomendadas: no indicadas en la informacion proporcionada. Por tamano, cabria en GPU de consumo de 16-24 GB (por ejemplo, RTX 4090) en precision nativa, y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en consumer GPU: previsiblemente en GPUs de 16 GB o mas en precision de 16 bits; no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (AutoProcessor y Qwen3VLForConditionalGeneration), con tag endpoints_compatible para despliegue gestionado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-custom-recovered | 4.171.816.448 | no disponible | no disponible (sin benchmarks publicados) | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor lo declara explicitamente como checkpoint de investigacion y no como sistema clinico validado; no debe usarse en decisiones clinicas ni en produccion sanitaria.
- Procedencia de datos parcial: el entrenamiento con PMC-VQA usa solo train_2.csv, y PathVQA, VQA-RAD y SLAKE aun no se han entrenado en esta etapa.
- El metodo no es una reproduccion exacta de la referencia ACL 2025 (anclas GloVe y recuperacion progresiva LoRA), por lo que los resultados no son directamente comparables con el paper.
- Riesgo de alucinacion: no se han publicado evaluaciones que lo cuantifiquen; en dominio medico el riesgo es relevante y debe asumirse.
- Idiomas soportados no declarados: no hay garantia de cobertura multilingue mas alla del comportamiento del modelo base.
- Longitud de contexto no disponible: no puede planificarse el uso con entradas largas sin verificacion previa.
- Sesgos conocidos: no disponibles; al derivar de un modelo generalista y entrenarse parcialmente con datos biomedicos, pueden persistir sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero la condicion de checkpoint de investigacion no validado limita su idoneidad en produccion.
- Repositorio recien creado (2026-12-26) con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HLDKNotFound/SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-custom-recovered
- Dataset de artefactos de ejecucion: https://huggingface.co/datasets/HLDKNotFound/smart-med-base-model-tokalign-10gb-balanced-v2-full
- Referencia metodologica (ACL 2025): https://aclanthology.org/2025.acl-long.207/
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
