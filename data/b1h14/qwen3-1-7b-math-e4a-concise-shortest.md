# B1h14/qwen3-1.7b-math-e4a-concise-shortest

## Resumen

B1h14/qwen3-1.7b-math-e4a-concise-shortest es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-1.7B-Base, publicado por el usuario B1h14 en Hugging Face. Se trata de un experimento de destilacion de razonamiento matematico orientado a la ablacion de datos: el autor lo enmarca como el brazo E4a de una comparacion controlada frente a una seleccion DASD de dos temperaturas (E4b) sobre un mismo pool multi-fuente de 3.000 problemas. El modelo no es un lanzamiento oficial de Alibaba o Qwen, sino un artefacto de investigacion reproducible.

El objetivo del modelo es resolver problemas matematicos con trazas de razonamiento concisas, aprendidas por destilacion desde un profesor mayor, Qwen/Qwen3-8B-AWQ cuantizado en 4 bits. El alumno conserva la arquitectura densa de Qwen3-1.7B (1.720.574.976 parametros segun safetensors) y se entrena con ajuste fino completo en BF16 sobre 2.171 trazas verificadas mas cortas seleccionadas de un pool de 3.000 problemas.

Su relevancia es metodologica mas que de producto: sirve para estudiar como la seleccion de datos (longitud de traza, verificacion, criterio de dificultad ZPD) afecta al rendimiento en MATH-500, GSM8K y AMC23. La licencia es Apache 2.0, el idioma declarado es ingles y el checkpoint ocupa 3,5 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajuste fino del base Qwen/Qwen3-1.7B-Base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | el checkpoint se distribuye en BF16; no se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer denso de 1.720 millones de parametros. Sobre el se aplica un ajuste fino completo (Full-FT) en precision BF16, sin LoRA ni otras tecnicas de adaptacion de bajo rango, segun indica la model card. El profesor de destilacion es Qwen/Qwen3-8B-AWQ, cuantizado en 4 bits AWQ con un tamano de 5,78 GiB; las trazas generadas por el profesor constituyen la senal de entrenamiento.

La seleccion de datos es el nucleo del experimento: de un pool multi-fuente de 3.000 problemas se extraen 2.171 trazas verificadas mas cortas (criterio "shortest-verified") dentro de una zona de desarrollo proximo (ZPD). El entrenamiento usa una perdida de verosimilitud negativa (NLL) sobre esas trazas concisas. El experimento E4a se compara contra E4b (seleccion DASD de dos temperaturas) sobre el mismo pool, lo que permite aislar el efecto del criterio de seleccion. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso con trazas concisas.
- Resolucion de problemas de competicion (MATH-500) y aritmetica de nivel escolar (GSM8K).
- Generacion de multiples muestras y agregacion por mayoria (maj@4) y pass@4, segun la evaluacion reportada.
- Conversacional: la model card incluye la etiqueta "conversational", aunque el entrenamiento se centra en matematicas.
- Idioma: unicamente ingles declarado.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el formato de traza concisa es compatible con cadenas de razonamiento, pero no se detalla un modo de agente.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de destilacion: usar el modelo como brazo de control E4a frente a E4b para medir el impacto de la seleccion de trazas (longitud y verificacion) en MATH-500, replicando la comparacion reportada (64,4% greedy frente a la variante DASD).
- Generacion de soluciones matematicas concisas: el sesgo hacia trazas cortas (785,4 tokens de media en MATH-500) lo hace adecuado para entornos donde se prima la brevedad sobre la exploracion extensa.
- Prototipado de tutores de matematicas en ingles: con 1,7B de parametros puede desplegarse en una sola GPU consumer para demos de resolucion de problemas de nivel secundaria y competicion.
- Investigacion sobre truncamiento de contexto: el 14,2% de truncamiento en MATH-500 y el 47,5% en AMC23 lo convierten en un caso de estudio util para analizar el efecto de la longitud de contexto en problemas largos.
- Filtrado y anotacion de datasets matematicos: puede generar trazas candidatas que luego se verifican y se usan como material de destilacion en pipelines de datos.
- Benchmarking de infraestructura de inferencia: al ser un checkpoint BF16 de 3,5 GB, sirve para medir throughput y latencia de vLLM, TGI o transformers en GPUs de gama media antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Benchmark | Greedy | S@1 | maj@4 | pass@4 | Tokens medios | Truncamiento |
|---|---|---|---|---|---|---|
| MATH-500 (n=500) | 64,4% | 65,35% | 70,8% | 81,0% | 785,4 | 14,2% |
| GSM8K (300, OOD) | 82,67% | no disponible | no disponible | no disponible | 295,2 | 0,67% |
| AMC23 (n=40, OOD) | 32,5% | 36,25% | 47,5% | 60,0% | 1382,0 | 47,5% |
| Val-Dev-200 (n=200) | 73,5% | no disponible | no disponible | no disponible | 691,9 | 11,0% |

El autor indica que E4a queda 2,6 puntos porcentuales por debajo en greedy y 3,4 puntos por debajo en maj@4 respecto a la variante DASD NLL (E4b) sobre el mismo pool.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para inferencia con contexto moderado. En cuantizacion de 8 bits, en torno a 2 GB; en 4 bits, cerca de 1 GB, aunque no se distribuyen cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070). Para mayor throughput, A10G, L4, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas en BF16; en 4-6 GB con cuantizacion no oficial.
- Opciones de despliegue: transformers (carga reproducible documentada con `AutoModelForCausalLM` y `torch_dtype=torch.bfloat16`), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp si se generan pesos GGUF (no disponibles oficialmente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-e4a-concise-shortest | 1,72B | no disponible | 64,4% greedy | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-AWQ (profesor) | 8B | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos matematicos de 1-2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un experimento de ablacion, no un modelo de produccion: el autor lo presenta como brazo de control, con rendimiento inferior a la variante DASD (E4b).
- Truncamiento significativo en problemas largos: 14,2% en MATH-500 y 47,5% en AMC23, lo que sugiere limitaciones de contexto o de longitud de generacion para problemas extensos.
- Solo ingles declarado; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinacion en pasos intermedios de razonamiento, especialmente en problemas fuera de distribucion (AMC23 al 32,5% greedy).
- Sesgos: no documentados en la informacion disponible; al derivar de Qwen3-Base, hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido evaluado para produccion ni para dominios ajenos a las matematicas.
- Sin datos sobre contexto maximo, tool calling ni robustez conversacional; no recomendable como asistente general.
- Cero descargas y cero likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-e4a-concise-shortest
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Dataset de entrenamiento: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Benchmark AMC23: https://huggingface.co/datasets/math-ai/amc23
