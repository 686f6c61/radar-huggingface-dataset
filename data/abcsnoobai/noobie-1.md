# abcsnoobai/Noobie-1

## Resumen

Noobie-1 es un modelo de lenguaje de pequeno tamano (SLM, del ingles *small language model*) desarrollado por el autor independiente abcsnoobai bajo la marca "Abc's Noob AI". Se trata de un modelo experimental de aproximadamente 135 millones de parametros, con 125.264.640 parametros reales segun los pesos en safetensors, entrenado sobre un corpus de 4.000 millones de tokens y con una ventana de contexto de 1.024 tokens. Su arquitectura es de tipo transformer decoder-only basada en la familia Llama, segun la etiqueta `llama` del repositorio.

El modelo se publica con licencia Apache 2.0 y esta orientado a generacion de texto y conversacion, con soporte declarado para vietnamita e ingles. Su relevancia es limitada y de caracter fundamentalmente didactico o de investigacion: sirve como ejemplo de modelo de escala muy reducida, util para experimentar con pipelines de entrenamiento, cuantizacion y despliegue en hardware modesto, pero no como herramienta de produccion.

La model card es explicita al respecto: el propio autor lo describe como un modelo experimental y advierte de que no esta pensado para uso en produccion. Los resultados de evaluacion confirman esta naturaleza, con puntuaciones cercanas al azar en la mayoria de tareas de conocimiento y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun etiqueta del repo) |
| Parametros totales | 125.264.640 (~125 M; el autor indica ~135 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni otras) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Noobie-1 es un transformer decoder-only de escala reducida, coherente con la familia Llama por la etiqueta del repositorio. El autor no detalla en la model card la configuracion interna (numero de capas, dimension oculta, numero de cabezas de atencion ni tipo de normalizacion), por lo que estos datos deben considerarse no disponibles. El modelo se entreno sobre un dataset de 4.000 millones de tokens con una longitud de contexto de 1.024 tokens.

No se documenta en la informacion disponible si hubo fases de ajuste supervisado, RLHF, DPO u otras tecnicas de alineacion, ni la composicion del corpus de entrenamiento. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas. La evaluacion publicada se realizo con lm-evaluation-harness v0.4.13 en fp16, con tamano de lote 32 y longitud maxima de 1.024 tokens, en modo zero-shot sobre los conjuntos de test completos.

## Capacidades

- Generacion de texto autoregresiva basica, orientada a continuacion de texto y conversacion segun el pipeline declarado (`text-generation`, `conversational`).
- Capacidad multilingue limitada a vietnamita e ingles, segun los metadatos del modelo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (thinking mode), vision, audio ni otras modalidades.
- Rendimiento medido por encima del azar en tareas de sentido comun sencillo (HellaSwag, PIQA, COPA) y en conocimiento cientifico basico (SciQ, ARC-Easy), aunque con margenes estrechos.

## Casos de uso

- Experimentacion academica con modelos de escala reducida: sirve para estudiar el comportamiento de un transformer de ~125 M de parametros en tareas de evaluacion estandar con lm-evaluation-harness, comparando curvas de aprendizaje frente a modelos mayores.
- Pruebas de pipelines de entrenamiento y fine-tuning: por su tamano, permite iterar rapidamente sobre recetas de ajuste (SFT, LoRA) en una unica GPU de consumo, validando hiperparametros antes de escalar a modelos mayores.
- Validacion de infraestructura de despliegue: util para probar integraciones con vLLM, llama.cpp u Ollama y verificar el correcto funcionamiento de APIs de inferencia antes de migrar a modelos de produccion.
- Generacion de texto de relleno y prototipado de interfaces: permite construir demos de aplicaciones conversacionales sin coste de inferencia significativo, sustituyendo el modelo por uno mayor en fases posteriores.
- Investigacion sobre cuantizacion: su reducido tamano facilita medir el impacto de distintas precisiones (fp16, int8, int4) en calidad y latencia sobre hardware modesto.
- Docencia sobre modelos de lenguaje: adecuado para explicar de forma practica el ciclo completo de un LLM, desde los pesos en safetensors hasta la generacion token a token, sin requerir recursos de computo elevados.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor con lm-evaluation-harness v0.4.13, fp16, batch 32, longitud maxima 1.024.

| Tarea | Metrica | Puntuacion | Error estandar | Baseline aleatorio |
|---|---|---:|---:|---:|
| HellaSwag | acc_norm | 28,79 % | ±0,45 | 25 % |
| HellaSwag | acc | 27,68 % | ±0,45 | 25 % |
| ARC-Easy | acc | 45,24 % | ±1,02 | 25 % |
| ARC-Easy | acc_norm | 41,71 % | ±1,01 | 25 % |
| ARC-Challenge | acc | 19,54 % | ±1,16 | 25 % |
| ARC-Challenge | acc_norm | 23,89 % | ±1,25 | 25 % |
| PIQA | acc | 58,43 % | ±1,15 | 50 % |
| WinoGrande | acc | 50,12 % | ±1,41 | 50 % |
| BoolQ | acc | 56,85 % | ±0,87 | ~62 % (clase mayoritaria) |
| COPA | acc | 59,00 % | ±4,94 | 50 % |
| OpenBookQA | acc | 18,00 % | ±1,72 | 25 % |
| OpenBookQA | acc_norm | 27,80 % | ±2,01 | 25 % |
| SciQ | acc | 68,00 % | ±1,48 | 25 % |
| SciQ | acc_norm | 59,00 % | ±1,56 | 25 % |
| LAMBADA (OpenAI) | acc | 21,75 % | ±0,57 | – |
| LAMBADA (OpenAI) | perplexity (menor es mejor) | 247,69 | ±13,37 | – |
| TruthfulQA (MC2) | acc | 44,71 % | ±1,54 | – |
| MMLU | acc | 23,09 % | ±0,36 | 25 % |

Desglose de MMLU:

| Categoria | acc | Error estandar |
|---|---:|---:|
| Humanities | 24,21 % | ±0,62 |
| Social sciences | 21,64 % | ±0,74 |
| STEM | 21,92 % | ±0,74 |
| Other | 24,01 % | ±0,76 |

Interpretacion: el modelo muestra senal real en ARC-Easy y SciQ y se situa modestamente por encima del azar en HellaSwag, PIQA y COPA. En WinoGrande, ARC-Challenge, OpenBookQA (acc_norm) y MMLU esta en el nivel del azar, algo tipico a esta escala. En BoolQ queda por debajo del baseline de clase mayoritaria, por lo que su resultado no debe interpretarse como rendimiento significativo. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,25 GB solo para pesos (125 M de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 1-2 GB libres.
- En cuantizacion int8 o int4 (si se generan pesos compatibles) el consumo de pesos baja a ~0,12 GB y ~0,06 GB respectivamente.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU y en GPUs integradas.
- Cabe en GPU de consumo: si, sin ninguna restriccion practica por memoria.
- Opciones de despliegue: el repositorio solo publica safetensors, por lo que el despliegue directo requiere frameworks que carguen pesos Hugging Face, como transformers, vLLM o TGI. Para llama.cpp u Ollama seria necesario convertir previamente los pesos a GGUF, conversion no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; a esta escala se espera una latencia muy baja por token en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| Noobie-1 | ~125 M | 1.024 | Apache 2.0 | vi, en | Experimental; benchmarks cercanos al azar en MMLU |
| SmolLM-135M (Hugging Face) | 135 M | 2.048 | Apache 2.0 | en (principalmente) | Referencia de la misma escala; no evaluado en esta ficha con datos comparables |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT (pesos) | en | Referencia historica de la misma escala |
| Qwen2.5-0.5B | ~500 M | 32.768 | Apache 2.0 | multilingue | Escala superior; no comparable directamente en coste |

No se dispone de resultados de benchmarks de Noobie-1 frente a estos modelos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda como no disponible. La comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica que no esta pensado para uso en produccion.
- Rendimiento cercano al azar en MMLU (23,09 %), WinoGrande (50,12 %), ARC-Challenge (23,89 % acc_norm) y OpenBookQA (27,80 % acc_norm); no es fiable para tareas de conocimiento o razonamiento.
- BoolQ por debajo del baseline de clase mayoritaria (~62 %), lo que indica un comportamiento peor que una heuristica trivial en esa tarea.
- Perplejidad elevada en LAMBADA (247,69), coherente con un modelo de muy baja capacidad.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para conversaciones largas, documentos o tareas de recuperacion.
- Cobertura linguistica limitada a vietnamita e ingles; no se declara soporte de castellano.
- Riesgo alto de alucinacion y de generar texto incoherente en temas especializados, dado el reducido numero de parametros y de tokens de entrenamiento.
- No se documentan sesgos especificos ni composicion del dataset, lo que impide evaluar riesgos de sesgo de forma rigurosa.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero la calidad del modelo hace desaconsejable su uso en productos reales.
- No se publican pesos en formato GGUF ni cuantizaciones listas para usar; el despliegue en llama.cpp u Ollama requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abcsnoobai/Noobie-1
- lm-evaluation-harness (herramienta de evaluacion citada por el autor): https://github.com/EleutherAI/lm-evaluation-harness
