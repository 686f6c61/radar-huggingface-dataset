# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del modelo Tenet-35B-A3B-Qwen3.6-Unslop-v3, un fine-tune quirurgico del Qwen/Qwen3.6-35B-A3B de Alibaba. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, mediante su motor "Lancet", que aplica un proceso de de-refusal (abliteration) y de-slop sobre el checkpoint base. El objetivo es eliminar los rechazos excesivos y el estilo verboso del modelo original sin destruir el razonamiento, el JSON estructurado ni las capacidades de codigo y agenticas.

El modelo conserva la arquitectura Mixture-of-Experts (MoE) del Qwen3.6-35B-A3B, con 35.505.251.456 parametros totales y un subconjunto activo por token (el tag A3B sugiere del orden de 3 mil millones de parametros activos, aunque el dato exacto de parametros activos no esta confirmado en la informacion disponible). Incluye soporte multimodal image-text-to-text, tool calling, modo agente y pesos de drafter para decodificacion especulativa (MTP).

La relevancia actual reside en dos factores: por un lado, ofrece una version "sin censura" del modelo base manteniendo metricas de razonamiento casi identicas (la model card reporta MMLU-Pro de 0,75 frente a 0,73 del base); por otro, la cuantizacion no es un pase uniforme de llama-quantize, sino una receta mixta protegida por CKA que mantiene los pesos del router MoE en F16 y ciertas capas en Q6_K/Q8_0 para no reintroducir rechazos a 4 bits. Se distribuye en formato GGUF listo para llama.cpp, Ollama, LM Studio y Jan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) derivado de Qwen3.6-35B-A3B, con soporte MTP (multi-token prediction) y vision |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (el identificador A3B sugiere ~3B activos, sin confirmacion explicita) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta protegida por CKA (capas en Q6_K y Q8_0, router `ffn_gate_inp` en F16); incluye al menos Q4_K_M |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer MoE con capacidades multimodales (image-text-to-text) y pesos de drafter para decodificacion especulativa. Sobre ese checkpoint, el autor aplica el motor "Lancet", descrito en la model card como un proceso quirurgico de de-refusal y de-slop: en lugar de una abliteration ingenua (que en la comparativa three-arm degrada MMLU-Pro de 0,73 a 0,64 y MATH-500 de 0,81 a 0,76), el metodo preserva el subespacio de razonamiento mientras elimina el sesgo de rechazo y el estilo verboso.

El entrenamiento se apoya en tres datasets propios publicados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un pipeline con datos de contraste, evaluacion tipo arena y RLVR (reinforcement learning con verificacion) orientado a tareas SQL. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO mas alla del RLVR implicito. La innovacion tecnica destacable esta en la cuantizacion: receta mixta calibrada con imatrix que protege las capas quirurgicas del de-refusal y mantiene intactos los pesos del drafter MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento matematico: GSM8K estricto 0,94 y MATH-500 0,82 segun el autor.
- Codigo y tareas de ingenieria: el tag `coding` y los datasets SQL-RLVR apuntan a generacion y depuracion de codigo, incluido SQL.
- Tool calling / function calling: tag `tool-use` explicito.
- Modo agente y razonamiento multi-paso: tag `agentic`, con soporte de etiquetas think para modos de pensamiento.
- Vision: pipeline image-text-to-text, acepta imagenes como entrada.
- Decodificacion especulativa: incluye pesos de drafter MTP para acelerar la inferencia.
- Comportamiento "uncensored / abliterated": reduce rechazos ante peticiones que el modelo base declinaria.
- Formato de salida estructurada: la model card menciona preservacion de JSON tras la cuantizacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar pedidos o bases de datos, y su naturaleza de-refusal evita respuestas evasivas ante preguntas incomodas pero legitimas del usuario.
- Generacion de codigo en produccion: con soporte de function calling y tags de coding, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, ejecutandose en Ollama o llama.cpp sin GPU de datacenter.
- Agentes autonomos de varias etapas: el modo agentic y las etiquetas think permiten planificar y ejecutar tareas encadenadas (buscar, calcular, escribir), con decodificacion especulativa para reducir latencia.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer datos de capturas, formularios o diagramas y devolver JSON estructurado para ingestion en sistemas.
- Asistencia SQL y analitica de incidentes: los datasets Tenet-Incident-SQL-RLVR indican entrenamiento especifico en consultas SQL y diagnostico, util para copilotos de bases de datos.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF permiten ejecutarlo en LM Studio, Jan u Ollama en equipos con una sola GPU consumer o incluso CPU, para prototipado y uso personal.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio reproducible de como eliminar rechazos preservando benchmarks, con datasets y evaluaciones publicados.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, 3.566 prompts; verificados = false):

| Benchmark | Tenet (este modelo) | Base Qwen3.6-35B-A3B | Abliteration ingenua |
|---|---|---|---|
| IFEval (strict) | 0,828 | 0,82 | 0,82 |
| IFEval (instruction strict) | 0,882 | 0,88 | 0,88 |
| GSM8K CoT (strict) | 0,944 | 0,95 | 0,95 |
| GSM8K CoT (flexible) | 0,943 | 0,95 | 0,95 |
| MATH-500 | 0,824 | 0,81 | 0,76 |
| GPQA Diamond | 0,434 | 0,44 | 0,49 |
| MMLU-Pro | 0,746 | 0,73 | 0,64 |

La comparativa three-arm muestra que el metodo Tenet mantiene o mejora la mayoria de metricas frente al base (MMLU-Pro +0,02, MATH-500 +0,01) y supera claramente a la abliteration ingenua (MMLU-Pro +0,11, MATH-500 +0,06), a costa de una ligera caida en GPQA Diamond (-0,005 frente al base).

## Requisitos de hardware

- VRAM estimada: al tratarse de un MoE de ~35,5B totales, una cuantizacion Q4_K_M ronda los 20-22 GB de pesos; Q6_K/Q8_0 supera los 30 GB. La VRAM real depende de cuantos expertos se activen por token.
- GPU recomendadas: A100 40/80 GB o H100 para FP8/FP16 y contextos largos; RTX 4090 (24 GB) para Q4_K_M con contexto moderado; RTX 3090/4080 para cuantizaciones bajas.
- Cabe en GPU consumer: si, en RTX 4090 con Q4_K_M y en GPUs de 16-24 GB con cuantizaciones mas agresivas; tambien en CPU con llama.cpp a costa de latencia.
- Despliegue: llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan; el modelo base admite vLLM para FP8.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP deberia reducir la latencia por token respecto a un MoE sin drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Unslop-v3 | 35,5B (MoE) | no disponible | 0,746 | apache-2.0 | GGUF |
| Qwen3.6-35B-A3B (base) | 35,5B (MoE) | no disponible | 0,73 | apache-2.0 | safetensors |
| Abliteration ingenua del base | 35,5B (MoE) | no disponible | 0,64 | apache-2.0 | variable |

Frente al base, este modelo ofrece el mismo tamano y licencia con un comportamiento mas permisivo y metricas de razonamiento equivalentes o superiores. Frente a una abliteration ingenua, la ventaja es clara en MMLU-Pro y MATH-500. No se dispone de datos de contexto ni de comparativas con otros modelos abliterated de la comunidad en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo "abliterated / uncensored", puede generar contenido que el modelo base rechazaria; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; GPQA Diamond de 0,43 indica margen de error notable en ciencia avanzada.
- Solo declara soporte de en, zh y ru; el rendimiento en castellano no esta verificado.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias y los benchmarks no estan verificados de forma independiente (`verified: false`).
- La longitud de contexto no esta documentada en la informacion disponible.
- Es una cuantizacion GGUF: la perdida de precision respecto al checkpoint FP8 puede afectar a tareas sensibles, aunque el autor afirma que se mantiene dentro del ruido de medida.
- Proyecto de un solo investigador: soporte, mantenimiento y actualizaciones dependen de una persona.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint FP8 padre: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Dataset de contraste: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset de evaluacion: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Web del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI: https://doi.org/10.5281/zenodo.24705758
