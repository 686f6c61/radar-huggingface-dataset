# flintglass/PrismDiff-9B-GGUF

## Resumen

PrismDiff-9B-GGUF es la distribucion en formato GGUF del modelo PrismDiff-9B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje especializado en la revision automatica de diferencias de codigo (git diffs) y en la deteccion de errores en pull requests, empaquetado para su ejecucion local mediante llama.cpp, Ollama, LM Studio y Jan. El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 9B) y se distribuye bajo licencia Apache-2.0.

El modelo resuelve un problema concreto: la revision de PRs requiere distinguir cambios benignos de cambios que introducen defectos, una tarea en la que los modelos genericos sin ajuste rinden cerca del azar. Segun la model card, PrismDiff-9B alcanza un 85,20% de precision por pares en el benchmark PrismDiff-Hard, frente al 45,00% de Qwen3.5-9B sin ajustar, lo que supone una mejora de 40,20 puntos.

La relevancia de esta publicacion radica en que ofrece esa capacidad especializada en cuantizaciones que caben en hardware de consumo (desde 5,29 GB en Q4_K_M), permitiendo integrar revision de codigo asistida por IA en flujos locales sin depender de APIs externas. La informacion disponible sobre arquitectura interna, datos de entrenamiento y contexto es limitada: la model card solo detalla el proceso de cuantizacion y los resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no publicados) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors/BF16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base PrismDiff-9B. Por el tag `base_model` y el tamano (aproximadamente 9B parametros), se trata de un transformer de alrededor de 9.000 millones de parametros, pero no se especifica la familia arquitectonica, el numero de capas ni la dimension de las cabezas de atencion. Tampoco se indica la longitud de contexto soportada.

Respecto al entrenamiento, la unica informacion disponible es que el modelo se ajusto sobre el corpus `flintglass/PrismDiff-Hard-Corpus` y que la evaluacion se realizo sobre el modelo fusionado en BF16 con LoRA, lo que sugiere un ajuste fino mediante LoRA sobre una base preentrenada (probablemente Qwen3.5-9B, usada como referencia en los benchmarks). No se publican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona que las metricas se midieron sobre el modelo BF16 fusionado y que las cuantizaciones GGUF solo se probaron con `llama-cli` (smoke test), sin evaluacion completa.

## Capacidades

- Revision de diferencias de codigo (git diff) y deteccion de defectos en pull requests.
- Clasificacion de cambios en 8 categorias (segun la metrica "8-Class Cat Acc" del benchmark).
- Distincion entre cambios benignos y cambios que introducen errores (evaluacion por pares contrafactuales).
- Generacion de texto conversacional (tag `conversational`, pipeline `text-generation`).
- Salidas concisas: el modelo genera de media 57,3 tokens por evaluacion, un 49,0% menos que la base sin ajustar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Revision automatizada de pull requests en local: el modelo analiza el diff de un PR y senala lineas o hunks que probablemente introducen defectos, ejecutandose con llama.cpp u Ollama sin enviar codigo a servicios externos, lo que encaja en equipos con requisitos de confidencialidad.
- Pre-filtro en pipelines de CI/CD: integrado como paso previo a la revision humana, clasifica cada PR en benigno o sospechoso y reduce el volumen de revisiones manuales gracias a su alta sensibilidad (87,60% de recall de bugs).
- Deteccion de regresiones en cambios pequenos: los pares contrafactuales del benchmark PrismDiff-Hard simulan cambios minimos entre versiones; el modelo esta ajustado para detectar ese tipo de defectos sutiles que los revisores humanos o los modelos genericos pasan por alto.
- Asistente para revisores junior: dado un diff, el modelo puede generar una evaluacion breve (media de 57,3 tokens) que sirva como segunda opinion antes de aprobar un cambio.
- Analisis de historial de commits: aplicado a diffs historicos de un repositorio, permite localizar commits que introdujeron bugs y construir una base de conocimiento de patrones de error del proyecto.
- Despliegue en estaciones de trabajo de desarrollo: con la cuantizacion Q4_K_M (5,29 GB) cabe en GPU de consumo, permitiendo revision de codigo integrada en el IDE o en hooks de git sin infraestructura dedicada.
- Clasificacion de cambios por categoria: la metrica de 8 clases (84,00% de precision) sugiere uso en herramientas que etiquetan automaticamente PRs (refactor, bugfix, feature, etc.) para enrutar la revision.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismDiff-Hard (n = 500 pares contrafactuales / 1.000 PR diffs, evaluacion en BF16):

| Modelo | Precision por pares | F1 de bugs | FPR en benignos dificiles | Recall de bugs | Precision 8 clases | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| PrismDiff-9B (BF16) | 85,20% (+40,20 pts) | 92,11% | 2,60% | 87,60% | 84,00% | 57,3 (-49,0%) |
| Qwen3.5-9B (base sin ajustar) | 45,00% | 72,29% | 37,80% | 78,00% | 60,40% | 112,3 |

Las metricas corresponden al modelo BF16 fusionado; las cuantizaciones GGUF solo se probaron con `llama-cli` y no cuentan con evaluacion completa publicada. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con Q4_K_M (5,29 GB de pesos), 7-8 GB con Q5_K_M (6,05 GB) y 10-11 GB con Q8_0 (8,87 GB), anadiendo margen para el contexto KV.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores para Q8_0; RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas de VRAM usando Q4_K_M; con Q8_0 se recomienda 12 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio y Jan, segun la model card; tambien compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles. La unica referencia es la longitud media de salida (57,3 tokens), que reduce el coste de generacion frente a la base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismDiff-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDiff-9B-GGUF | ~9B | no disponible | 85,20% precision por pares; 92,11% F1 de bugs | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base sin ajustar) | ~9B | no disponible | 45,00% precision por pares; 72,29% F1 de bugs | no disponible en esta ficha | Hugging Face |
| Modelos genericos de revision de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion publicada por el autor es frente a Qwen3.5-9B sin ajustar, que sirve como referencia de linea base. No se aportan datos frente a otros modelos especializados en revision de codigo.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Ambito restringido: esta ajustado para revision de diffs y deteccion de bugs; su comportamiento en tareas genericas de texto puede ser inferior al de un modelo base sin especializar.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad de las explicaciones generadas; las salidas deben tratarse como senales, no como veredictos definitivos.
- Cuantizaciones sin evaluar: las metricas corresponden al modelo BF16; las versiones GGUF solo pasaron una prueba de humo, por lo que la degradacion por cuantizacion es desconocida.
- Sesgos: no se publica informacion sobre sesgos del corpus de entrenamiento ni sobre su composicion.
- Contexto: la longitud de contexto no esta disponible, lo que impide garantizar el manejo de diffs o repositorios grandes en una sola pasada.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y el corpus de entrenamiento no detallan sus condiciones de procedencia mas alla de lo indicado.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye informacion sobre validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismDiff-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismDiff-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
