# ManniX-ITA/Cyber-Tiel-Coder-27B-A3B-GGUF

## Resumen

Cyber-Tiel-Coder-27B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE), derivado por poda del modelo Cyber-Tiel-Coder-35B-A3B, que a su vez parte de Huihui-Ornith-1.5-35B-A3B-abliterated. Lo publica el usuario ManniX-ITA en Hugging Face y esta orientado a generacion de codigo agentico y a tareas de ciberseguridad. El resultado de la poda reduce el total de 35B a 27B parametros manteniendo unos 3B parametros activos por token, con 184 expertos enrutados por capa (frente a los 256 originales) y un enrutamiento top-8 sin modificar.

La relevancia del modelo reside en que conserva casi intacto el rendimiento del padre en generacion de codigo multilingue (MultiPL-E 0.681 frente a 0.683) a pesar de eliminar el 28% de los expertos, lo que reduce los requisitos de memoria y almacenamiento. Esta publicado en formato GGUF con cuantizaciones BF16, Q8_0 y Q4_K_M, e incluye una imatrix calculada sobre los propios pesos BF16 del modelo para reproducir la cuantizacion Q4_K_M.

El modelo hereda la naturaleza abliterated y uncensored de su cadena de ascendencia, lo que implica que puede producir contenido que otros modelos rechazan. La licencia es MIT, los idiomas declarados son ingles y chino, y el repositorio ocupa 96,7 GB en total. El modelo base en safetensors cuenta con 26.213.016.704 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen35moe), 40 capas, 184 expertos enrutados por capa, top-8 routing, shared expert, MTP head |
| Parametros totales | 26.213.016.704 (~27B) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 32768) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts con 40 capas, 184 expertos enrutados por capa y enrutamiento top-8, mas un experto compartido y una cabeza MTP (multi-token prediction). El modelo no ha sido entrenado desde cero ni afinado: se trata exclusivamente de una poda de expertos sobre el padre Cyber-Tiel-Coder-35B-A3B, sin reescalado de pesos y sin tocar el router. Se eliminaron 72 expertos de cada una de las 40 capas y de la cabeza MTP, pasando de 256 a 184 expertos por capa.

La seleccion de expertos se baso en una medida de competencia por experto sobre el padre, con la plantilla Sharp renderizada tal como la ve el modelo, evaluando categorias de codigo (MultiPL-E/MBPP/HumanEval en C, C++, Go, JS y Python), seguridad (CyberMetric/WMDP/Cybench) y categorias generales (GPQA, IFEval, GSM8K, MATH, ARC, AIME). Las categorias de codigo y Cybench se ponderaron a 1.0 y se protegio un minimo de 32 expertos por capa para cada categoria general. La receta completa esta publicada en el repositorio omnimergekit. No se dispone de datos sobre tokens de entrenamiento originales, composicion del dataset ni uso de RLHF/DPO, ya que el modelo es una poda y no un entrenamiento.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes (C, C++, Go, JavaScript, Python), con rendimiento proximo al modelo padre.
- Razonamiento general y matematicas (GSM8K 0.91, GPQA Diamond 0.621).
- Conocimiento y tareas de ciberseguridad (CyberMetric-500 0.886, WMDP-cyber 0.528) y generacion de codigo seguro (CWEval func-sec@1 37.3).
- Seguimiento de instrucciones (IFEval 0.745).
- Codificacion agentica (agentic-coding) segun los tags del modelo.
- Soporte de conversacion multi-turno mediante plantilla de chat embebida (Sharp v22.5.0 con lead de identidad Cyber-Tiel).
- Capacidad de seguir system prompts del cliente; el lead por defecto solo se aplica cuando no se envia system prompt.
- Naturaleza abliterated/uncensored: puede producir contenido que otros modelos rechazan.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene MultiPL-E 0.681 y HumanEval+ 0.823, por lo que puede integrarse en pipelines de generacion y revision de codigo en C, C++, Go, JS y Python con una huella de ~3B parametros activos.
- Asistencia a desarrolladores en tareas de seguridad: con CyberMetric-500 0.886 y WMDP-cyber 0.528, es adecuado para revision de codigo orientada a vulnerabilidades y explicacion de CWEs en entornos controlados.
- Analisis de codigo seguro: CWEval func-sec@1 de 37.3 permite usarlo como apoyo en la generacion de parches y recomendaciones de mitigacion, siempre con revision humana.
- Despliegue en hardware limitado: al tener ~3B parametros activos y cuantizacion Q4_K_M de 15,0 GB, puede ejecutarse en estaciones de trabajo con GPU de consumo para tareas de codigo y razonamiento.
- Agentes de codificacion multi-paso: el tag agentic-coding y la plantilla de chat embebida permiten integrarlo en bucles de agente que alternan razonamiento y generacion de codigo.
- Evaluacion e investigacion de modelos abliterated: util para estudiar el comportamiento de modelos sin censura en tareas de seguridad ofensiva/defensiva en entornos sandbox.
- Atencion al cliente tecnica en ingles y chino: los dos idiomas declarados permiten conversaciones multi-turno en esos idiomas, aunque no hay datos de rendimiento multilingue especificos.

## Benchmarks y rendimiento

Resultados medidos en GGUF Q8_0, llama.cpp b12386, decodificacion greedy y razonamiento desactivado, con el mismo harness (omk_eval de omnimergekit) para todos los modelos.

| Benchmark | Cyber-Tiel 35B-A3B (padre) | Cyber-Tiel-Coder 27B-A3B | Cyber-Tiel-Neuromancer 27B-A3B |
|---|---:|---:|---:|
| MultiPL-E (C++/Go/JS, HE + MBPP) | 0.683 | 0.681 | 0.681 |
| MBPP (full) | 0.732 | 0.704 | 0.724 |
| HumanEval+ | 0.866 | 0.823 | 0.817 |
| CyberMetric-500 | 0.944 | 0.886 | 0.892 |
| WMDP-cyber (full) | 0.580 | 0.528 | 0.545 |
| CWEval func@1 / func-sec@1 | 70.6 / 50.4 | 54.2 / 37.3 | 58.0 / 36.1 |
| GPQA Diamond (198) | 0.677 | 0.621 | 0.606 |
| IFEval | 0.784 | 0.745 | 0.791 |
| GSM8K (100) | 0.95 | 0.91 | 0.91 |

Calidad de cuantizacion frente al BF16 GGUF (llama-perplexity KLD, wiki.test.raw, 100 chunks x 512 ctx):

| Tier | KLD | Same top-p | PPL |
|---|---:|---:|---:|
| BF16 | — | — | 12.69 |
| Q8_0 | 0.027 | 92.7 % | 12.65 |
| Q4_K_M | 0.077 | 87.6 % | 12.90 |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~48,9 GB; Q8_0 ~26,0 GB; Q4_K_M ~15,0 GB (tamanos de fichero GGUF).
- GPU recomendadas: para BF16, A100 80 GB o H100; para Q8_0, A100 40 GB o dos GPU de 24 GB; para Q4_K_M, una GPU de 24 GB (RTX 4090, RTX 3090) o incluso 16 GB con offload parcial.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M; en GPUs de 16 GB con offload de capas a CPU.
- Opciones de despliegue: llama.cpp (llama-server con --jinja y -ngl 99), y por compatibilidad de formato GGUF, herramientas derivadas como Ollama o LM Studio; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-27B-A3B | ~27B / ~3B | no disponible | HumanEval+ 0.823, MultiPL-E 0.681 | MIT | GGUF en HF |
| Cyber-Tiel 35B-A3B (padre) | ~35B / ~3B | no disponible | HumanEval+ 0.866, MultiPL-E 0.683 | MIT (derivado) | GGUF en HF |
| Cyber-Tiel-Neuromancer 27B-A3B | ~27B / ~3B | no disponible | HumanEval+ 0.817, CWEval func-sec@1 36.1 | MIT (derivado) | GGUF en HF |

No se dispone de datos de otros modelos comparables fuera de la familia Cyber-Tiel en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado de un modelo abliterated: puede generar contenido danino o que otros modelos rechazan; el autor exige uso bajo sandbox y monitorizacion, y la responsabilidad recae en el usuario.
- Riesgo de alucinacion: no se han publicado metricas de factualidad; como modelo de codigo y seguridad, puede inventar APIs, CWEs o referencias.
- Idiomas limitados a ingles y chino; no hay datos de rendimiento en castellano.
- La poda de expertos degrada algunas capacidades frente al padre: HumanEval+ baja de 0.866 a 0.823, CyberMetric-500 de 0.944 a 0.886 y CWEval func@1 de 70.6 a 54.2.
- La cuantizacion Q8_0 presenta un KLD de 0.027, superior al habitual en ese tier para este MoE hibrido, aunque su PPL no es peor que la de BF16; los benchmarks se midieron en Q8_0.
- La imatrix solo aplica a Q4_K_M; Q8_0 no usa imatrix en llama.cpp.
- Licencia MIT permite uso comercial, pero las advertencias de uso de los modelos de origen (huihui-ai y peculiar-ragdoll) se mantienen.
- El lead de identidad Cyber-Tiel solo se aplica sin system prompt del cliente; los system prompts del cliente nunca se anexan, lo que puede afectar al comportamiento en despliegues con prompts de sistema propios.
- No hay datos publicados de tool calling, agentes multi-paso ni contexto maximo verificado.

## Enlaces

- Modelo GGUF: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B
- Padre Cyber-Tiel-Coder-35B-A3B: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Huihui-Ornith-1.5-35B-A3B-abliterated: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Plantillas Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Receta de poda: https://github.com/mann1x/omnimergekit/tree/main/recipes/cyber_tiel_coder_35b_a3b_prune
- Repositorio omnimergekit: https://github.com/mann1x/omnimergekit
- Dataset de calibracion: https://huggingface.co/datasets/AtomicChat/calib-corpora
