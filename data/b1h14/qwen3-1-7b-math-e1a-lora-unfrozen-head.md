# B1h14/qwen3-1.7b-math-e1a-lora-unfrozen-head

## Resumen

B1h14/qwen3-1.7b-math-e1a-lora-unfrozen-head es un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base orientado a razonamiento matematico, publicado por el usuario B1h14 como parte de un experimento de ablacion controlado (identificador `e1a_lora_unfrozen_head_1k`). El modelo se obtiene mediante destilacion de trazas de razonamiento generadas por un profesor de mayor tamano, Qwen/Qwen3-8B-AWQ cuantizado a 4 bits, sobre un conjunto de 843 trazas del dataset B1h14/qwen3-math-distillation-training-data.

La relevancia de esta publicacion es metodologica: no se presenta como un modelo de produccion, sino como una verificacion causal del denominado "cuello de botella de tokens de control". En concreto, el autor sostiene que aplicar LoRA con rango 32 y descongelar las capas `embed_tokens` y `lm_head` sobre exactamente las mismas 843 trazas reduce la truncacion en MATH-500 del 72,2% al 15,2% y eleva el pass@1 greedy en 7,8 puntos porcentuales (del 56,6% al 64,4%, con McNemar p=7,80e-5).

El modelo tiene 2.031.739.904 parametros en formato safetensors (aproximadamente 2,03 mil millones), un repositorio de 4,1 GB y se distribuye bajo licencia Apache 2.0. Esta pensado para ejecutarse en GPUs de gama consumer y media, con requisitos declarados de menos de 11 GB de VRAM en configuracion T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B-Base); ajuste fino con LoRA r=32 y capas `embed_tokens`/`lm_head` descongeladas |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el modelo se publica en safetensors; el profesor Qwen3-8B-AWQ usa cuantizacion AWQ de 4 bits, pero no se documentan cuantizaciones del estudiante) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only de aproximadamente 2.000 millones de parametros, y se ajusta mediante LoRA con rango 32 aplicado sobre las capas de atencion y feed-forward, ademas de descongelar explicitamente las capas de embeddings de tokens (`embed_tokens`) y la cabeza de lenguaje (`lm_head`). Este ultimo detalle es el nucleo del experimento: el autor hipotetiza que mantener congeladas esas capas impide al modelo aprender los tokens de control necesarios para estructurar el razonamiento, lo que provoca truncaciones prematuras en problemas largos.

El entrenamiento se realiza por destilacion sobre 843 trazas de razonamiento matematico generadas por el profesor Qwen/Qwen3-8B-AWQ (cuantizado a 4 bits AWQ, 5,78 GiB). El dataset utilizado es B1h14/qwen3-math-distillation-training-data. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. El experimento se enmarca en una "Phase 2A Causal Fix" que compara el resultado contra un control previo sobre las mismas 843 trazas, aislando el efecto del descongelado de cabeza y embeddings.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con cadenas de razonamiento destiladas del profesor Qwen3-8B-AWQ.
- Resolucion de problemas de matematicas de competicion (MATH-500) y de aritmetica escolar (GSM8K).
- Razonamiento multi-paso con trazas de longitud variable (media de 803 tokens en MATH-500 y 1.347,8 en AMC23).
- Generacion conversacional (etiqueta `conversational` en la model card).
- Capacidad de producir multiples muestras para seleccion por mayoria (maj@4) y por verificacion (pass@4).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada (el razonamiento multi-paso se limita al dominio matematico).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de metodos de destilacion: el modelo sirve como referencia reproducible para investigadores que quieran medir el efecto de descongelar `embed_tokens` y `lm_head` en un ajuste LoRA, ya que el autor publica el identificador del experimento y las metricas de control.
- Generacion de soluciones matematicas paso a paso en entornos educativos: el modelo produce trazas de razonamiento de unos 800 tokens de media en MATH-500, adecuadas para mostrar el procedimiento completo a un estudiante.
- Filtrado y aumentacion de datasets matematicos: dado su bajo coste de inferencia (2.000 millones de parametros, menos de 11 GB de VRAM), puede generar candidatos de solucion que luego se validan con un verificador simbolico o con un modelo mayor.
- Prototipado en GPUs consumer: al caber en una T4 o en una RTX 4090 con cuantizacion adecuada, permite iterar sobre pipelines de razonamiento matematico sin acceso a hardware de centro de datos.
- Benchmarking de truncacion y longitud de contexto: el modelo es util para estudiar como el descongelado de capas de control afecta a la tasa de truncacion (15,2% en MATH-500 frente al 72,2% del control), un aspecto critico en sistemas de razonamiento largo.
- Seleccion por mayoria en produccion de bajo coste: con maj@4 alcanza el 72,0% en MATH-500, por lo que puede integrarse en un servicio de resolucion de problemas donde se generan cuatro muestras y se elige la respuesta mas frecuente.
- Investigacion sobre sesgos de destilacion: al provenir de un profesor cuantizado a 4 bits, permite analizar como la cuantizacion del profesor afecta a la calidad de las trazas destiladas en el estudiante.

## Benchmarks y rendimiento

| Benchmark | Greedy | S@1 | maj@4 | pass@4 | Tokens medios | Truncacion |
|---|---|---|---|---|---|---|
| HuggingFaceH4/MATH-500 (n=500) | 64,4% | 64,1% | 72,0% | 79,6% | 803,0 | 15,2% |
| openai/gsm8k (slice de 300, OOD) | 82,33% | no disponible | no disponible | no disponible | 323,7 | 1,67% |
| math-ai/amc23 (n=40, OOD) | 30,0% | 36,88% | 47,5% | 57,5% | 1.347,8 | 35,0% |
| Val-Dev-200 held-out (n=200) | 71,5% | no disponible | no disponible | no disponible | 716,7 | 13,5% |

El autor reporta ademas que el descongelado de cabeza y embeddings reduce la truncacion en MATH-500 del 72,2% al 15,2% y mejora el pass@1 greedy del 56,6% al 64,4% (+7,8 pp), con prueba de McNemar p=7,80e-5 sobre las mismas 843 trazas. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor declara compatibilidad con T4 (<11 GB de VRAM). Con pesos en bfloat16 (aproximadamente 4,07 GB de checkpoint) la inferencia cabe en GPUs de 8-12 GB; con cuantizacion a 8 bits o 4 bits el consumo baja adicionalmente, aunque no se documentan ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: NVIDIA T4 (declarada compatible), RTX 3090, RTX 4090, A10, L4. Para entrenamiento o ajuste fino adicional se recomienda A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en bfloat16, y en tarjetas de 6-8 GB con cuantizacion.
- Opciones de despliegue: transformers (carga reproducible documentada con `AutoModelForCausalLM` y `torch_dtype=torch.bfloat16`), text-generation-inference (la model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-e1a-lora-unfrozen-head | 2,03 B | no disponible | 64,4% | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,7 B (aproximado) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-AWQ (profesor) | 8 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparacion con Qwen3-1.7B-Base es la mas directa, ya que es el modelo base del ajuste; sin embargo, no se dispone de resultados de MATH-500 para el base en la informacion proporcionada, por lo que no puede cuantificarse la mejora frente a el mas alla del control interno del experimento (56,6% frente a 64,4%). No se dispone de datos de otros modelos matematicos de tamano similar (por ejemplo, variantes especializadas de 1-3 mil millones de parametros) en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: se publica como ablacion controlada, no como modelo listo para produccion; el autor lo enmarca en una fase experimental ("Phase 2A Causal Fix").
- Riesgo de alucinacion: como todo modelo de razonamiento destilado, puede producir cadenas de razonamiento plausibles con resultados incorrectos, especialmente en problemas de competicion (AMC23 greedy solo alcanza el 30,0%).
- Truncacion persistente: aunque reducida, la truncacion sigue siendo del 15,2% en MATH-500 y del 35,0% en AMC23, lo que implica que una fraccion relevante de problemas largos no se completa.
- Limitacion de idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen3, hereda los sesgos del modelo base y del profesor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen3-1.7B-Base conviene verificar las condiciones de la licencia del modelo base y del dataset de destilacion.
- Dependencia del profesor cuantizado: las trazas provienen de Qwen3-8B-AWQ en 4 bits, por lo que la calidad del estudiante esta acotada por la calidad del profesor cuantizado.
- Sin datos de contexto maximo ni de cuantizaciones oficiales: no se documenta la longitud de contexto soportada ni ficheros GGUF, lo que limita el despliegue en entornos con llama.cpp u Ollama.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-e1a-lora-unfrozen-head
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Profesor utilizado en la destilacion: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Dataset de destilacion: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Benchmark AMC23: https://huggingface.co/datasets/math-ai/amc23
