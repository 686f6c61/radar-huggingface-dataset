# hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-8bit es una cuantizacion en 8 bits (formato MLX, `group_size=64`, pesos afines) del modelo hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" y sin censura de la familia Ling 3.0 en su version tiny. Lo publica el usuario hletrd en Hugging Face y esta pensado para ejecutarse con `mlx-lm` sobre hardware Apple Silicon (chips M de Apple), que es el ecosistema nativo de la libreria MLX.

El modelo emplea una arquitectura hibrida denominada `bailing_hybrid` con mezcla de expertos (MoE), segun las etiquetas del repositorio. El proceso de "abliteration" elimina o atenua los mecanismos de rechazo aprendidos durante el ajuste de alineamiento, de modo que el modelo responde a peticiones que otros modelos rechazarian. Es relevante porque ofrece una alternativa cuantizada de bajo peso (8,40 GB) para investigacion sobre alineamiento, evaluacion de sesgos y despliegue local en equipos Apple, con licencia MIT.

El repositorio ocupa 8,4 GB en disco y acumula 68 descargas y 0 likes en el momento de la consulta. No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados mas alla de lo que figura en las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`bailing_hybrid`, segun etiquetas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, MLX, `group_size=64`, cuantizacion afin |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 8,4 GB |
| Libreria de inferencia | `mlx-lm` (>= 0.32.2 para las metricas publicadas) |
| Modelo base | hletrd/Ling-3.0-tiny-Uncensored |
| Relacion con el modelo base | cuantizado |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card indica que el modelo pertenece a la arquitectura `bailing_hybrid` con mezcla de expertos (MoE). No se detalla el numero de expertos, la dimension oculta, el numero de capas ni el mecanismo de enrutamiento. Tampoco se especifican los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) del modelo base, mas alla de que se trata de una variante "abliterated" y "uncensored" derivada de Ling-3.0-tiny.

La innovacion tecnica documentada en esta publicacion es la propia cuantizacion: todos los pesos cuantizables se almacenan en 8 bits con `group_size=64` en formato afin de MLX, lo que reduce el peso a 8,40 GB manteniendo una fidelidad alta frente al modelo abliterated en BF16. La model card reporta metricas de divergencia KL sobre WikiText-2, conversacion y un conjunto held-out, con una media de KL de 0,008450 y una tasa de acierto top-1 del 95,60 % en WikiText-2 y del 96,87 % en el conjunto de chat.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones, con la particularidad de que el modelo ha sido abliterated: no aplica los filtros de rechazo habituales.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (thinking): no disponible.
- Ejecucion nativa en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como responde un LLM abliterated frente a un modelo alineado equivalente, comparando tasas de rechazo y calidad de respuesta en conjuntos de evaluacion controlados.
- Despliegue local en Mac: con 8,40 GB de pesos en 8 bits, puede ejecutarse en un Mac con chip M-series y 16 GB o mas de memoria unificada mediante `mlx-lm`, sin necesidad de GPU dedicada.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o dialogos donde los filtros de seguridad de modelos comerciales limitan el contenido, siempre que el usuario asuma la responsabilidad legal y etica.
- Evaluacion de cuantizacion: el repositorio incluye metricas KL frente al BF16, lo que lo convierte en un caso de estudio para medir el impacto de la cuantizacion 8-bit g64 en modelos MoE hibridos.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y el pipeline de generacion de texto permiten integrarlo en prototipos de chat local con `mlx-lm.generate`.
- Analisis de sesgos y contenido sensible: al no aplicar rechazos, puede emplearse en auditorias de seguridad para identificar respuestas problematicas que un modelo alineado ocultaria.
- Comparativa de cuantizaciones: la model card enlaza builds de 6, 4 y 3 bits del mismo modelo, lo que facilita experimentos de trade-off entre tamano y fidelidad en un mismo entorno MLX.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo abliterated en BF16, medidas con `mlx-lm 0.32.2`:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 | 6/7 |
| MLX 6-bit | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 | 6/7 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 | 6/7 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 | 6/7 |

Los builds de 4 y 3 bits estan marcados en la model card como inferiores a 4,5 bpw y destinados a entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 8,40 GB en 8 bits; con overhead de contexto y buffers de MLX, se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple M-series (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No es compatible de forma nativa con GPU NVIDIA o AMD, ya que MLX esta disenado para Apple Silicon.
- Cabe en GPU consumer: si, en Mac con memoria unificada de 16 GB o superior; no aplica a GPUs consumer NVIDIA/AMD en su formato MLX actual.
- Opciones de despliegue: `mlx-lm` (libreria oficial para cargar y generar con este formato). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este build concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-8bit (este) | no disponible | no disponible | 8-bit MLX g64, 8,40 GB | MIT | Hugging Face, 68 descargas |
| Ling-3.0-tiny-Uncensored-MLX-6bit | no disponible | no disponible | 6-bit MLX, 6,67 GB | MIT | Hugging Face (enlazado en la model card) |
| Ling-3.0-tiny-Uncensored-MLX-4bit | no disponible | no disponible | 4-bit MLX, 4,93 GB | MIT | Hugging Face (enlazado en la model card) |
| Ling-3.0-tiny-Uncensored-MLX-3bit | no disponible | no disponible | 3-bit MLX, 4,06 GB | MIT | Hugging Face (enlazado en la model card) |
| hletrd/Ling-3.0-tiny-Uncensored (BF16) | no disponible | no disponible | BF16 | MIT | Hugging Face (modelo base) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterated: no aplica filtros de rechazo, por lo que puede generar contenido sensible, danino o ilegal segun el prompt. El usuario asume la responsabilidad de su uso.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de benchmarks de razonamiento; el modelo base es de tamano "tiny", lo que suele implicar menor fiabilidad en tareas complejas.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del idioma o idiomas de entrenamiento del modelo base.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas sin verificar experimentalmente el limite efectivo.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de filtros de seguridad puede entrar en conflicto con politicas de plataformas o con legislacion sobre contenido generado.
- Dependencia de Apple Silicon: el formato MLX no se ejecuta de forma nativa en GPU NVIDIA/AMD ni en CPU x86 sin conversiones adicionales.
- Modelo con muy poca traccion (68 descargas, 0 likes) y sin validacion de la comunidad: no hay garantia de mantenimiento ni de soporte.
- La cuantizacion en 8 bits introduce una divergencia medible frente al BF16 (KL medio 0,008450), aceptable para la mayoria de usos pero no despreciable en tareas de alta precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Modelo base (BF16): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Build MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Benchmarks detallados: ./BENCHMARKS.md (referenciado en la model card)
- Licencia: ./LICENSE (MIT) y ./NOTICE (referenciados en la model card)
