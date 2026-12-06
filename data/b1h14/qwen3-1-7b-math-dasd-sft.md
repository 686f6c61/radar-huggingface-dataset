# B1h14/qwen3-1.7b-math-dasd-sft

## Resumen

B1h14/qwen3-1.7b-math-dasd-sft es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3-1.7B-Base, especializado en razonamiento matematico, publicado por el usuario B1h14 en Hugging Face. El modelo se obtiene mediante destilacion de conocimiento desde un profesor de mayor tamano, Qwen/Qwen3-8B-AWQ cuantizado a 4 bits, hacia el estudiante de 1.700 millones de parametros, usando 3.891 trazas de razonamiento matematico verificadas simbolicamente.

La propuesta central es conseguir un modelo pequeno (1,72 mil millones de parametros) capaz de resolver problemas de matematicas competitivas con un formato de respuesta conciso, sin cadenas de razonamiento excesivamente largas. Para ello emplea una tecnica denominada DASD (divergence-scored, con dos temperaturas T=0.6 y T=1.0) y una inicializacion de tokens de control semantico que resuelve una colision de embeddings de 95 tokens presente en el modelo base.

Es relevante para desarrolladores que necesitan desplegar razonamiento matematico en hardware modesto: el checkpoint completo ocupa 3,44 GB en BF16 y reporta un 67,0% de pass@1 greedy en MATH-500 y un 84,67% en una muestra de GSM8K, cifras notables para su tamano. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; compatible con cuantizacion AWQ/GGUF via herramientas externas (no confirmado por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only denso de 1,72 mil millones de parametros. Sobre el se aplica un ajuste fino completo (Full-FT) en precision BF16, no un adaptador LoRA. El profesor es Qwen/Qwen3-8B-AWQ, la variante de 8 mil millones de parametros cuantizada a 4 bits AWQ y compatible con GPU T4.

El conjunto de entrenamiento consta de 3.891 trazas de razonamiento matematico verificadas simbolicamente y decontaminadas mediante filtro de 13-gramas, agrupadas en el dataset B1h14/qwen3-math-distillation-training-data (configuracion ms3k_concise_dasd). La destilacion usa una perdida de divergencia puntuada con dos temperaturas (T=0.6 y T=1.0), lo que el autor denomina DASD (Two-Temp NLL). Ademas, se introduce una inicializacion de tokens de control semantico (Semantic Control-Token Init) para corregir una colision de embeddings de 95 tokens del modelo base, un problema que afectaria a la calidad del ajuste. El objetivo declarado es producir trazas concisas, con un promedio de 765 tokens por respuesta y un 13,4% de truncamientos en la evaluacion.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso con formato conciso.
- Resolucion de problemas de matematicas competitivas (MATH-500, AMC23) y de aritmetica escolar (GSM8K).
- Salida de respuesta final en formato LaTeX `\boxed{}` segun el prompt de sistema recomendado.
- Plantilla de chat compatible con `apply_chat_template` y modo `enable_thinking=False` para generacion directa.
- Generacion determinista (greedy) y muestreo con temperatura; soporta majority voting y pass@k.
- Soporte de tool calling / function calling: no disponible segun la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles.

## Casos de uso

- Tutoria matematica automatizada: el modelo resuelve problemas paso a paso con final en `\boxed{}`, adecuado para un asistente educativo que necesita explicaciones concisas y verificables en ingles.
- Generacion de soluciones en pipelines de evaluacion: su formato determinista y su soporte de majority@4 y pass@4 lo hacen util para generar candidatos y agregarlos por votacion en sistemas de correccion automatica.
- Preprocesado de problemas en plataformas de olimpiadas o concursos: con 67,0% en MATH-500, puede filtrar o preclasificar problemas y proponer soluciones candidatas para revision humana.
- Despliegue en hardware de gama media: al ocupar 3,44 GB en BF16, cabe en GPUs de consumo con 8 GB o mas, lo que permite servir el modelo en entornos con presupuesto limitado.
- Generacion de datos sinteticos de matematicas: sus trazas concisas y verificables pueden usarse para aumentar datasets de entrenamiento de modelos mayores o para destilacion adicional.
- Asistente integrado en herramientas de calculo simbolico: el modelo puede generar la traza de razonamiento y delegar la verificacion final a un motor CAS, aprovechando el formato de respuesta estructurado.
- Investigacion en destilacion: sirve como referencia reproducible de la tecnica DASD y de la inicializacion de tokens de control semantico para estudiar el efecto de la destilacion desde profesores cuantizados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| HuggingFaceH4/MATH-500 (n=500) | Greedy pass@1 | 67,0% (IC 95%: 62,8–71,0%) |
| HuggingFaceH4/MATH-500 (n=500) | Sampled@1 (T=0.6) | 66,25% |
| HuggingFaceH4/MATH-500 (n=500) | Majority@4 (T=0.6) | 74,2% |
| HuggingFaceH4/MATH-500 (n=500) | Pass@4 (T=0.6) | 80,8% |
| HuggingFaceH4/MATH-500 (n=500) | Truncamiento / tokens medios | 13,4% / 765 tokens |
| openai/gsm8k (muestra de 300, OOD) | Greedy pass@1 | 84,67% |
| math-ai/amc23 (n=40, OOD) | Greedy / Pass@4 | 37,5% / 62,5% |
| Val-Dev-200 (held-out) | Greedy pass@1 | 74,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,44 GB para los pesos mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB segun longitud de contexto y lote.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); en entornos de servidor, A100, H100 o L4 sin problemas.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas en BF16; con cuantizacion a 4 bits cabria en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles; vLLM, llama.cpp u Ollama no estan confirmados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-dasd-sft | 1,72 B | no disponible | 67,0% greedy | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-AWQ (profesor) | 8 B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos matematicos de ~1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- Especializado en matematicas; su rendimiento en tareas generales de lenguaje, codigo o dialogo puede degradarse respecto al modelo base.
- Riesgo de alucinacion en pasos intermedios: aunque las trazas de entrenamiento estan verificadas, el modelo puede producir razonamientos plausibles pero incorrectos, especialmente en problemas OOD.
- Tasa de truncamiento del 13,4% en MATH-500, lo que implica respuestas cortadas en una parte no despreciable de los casos.
- Rendimiento limitado en AMC23 (37,5% greedy), lo que sugiere dificultades con problemas de mayor dificultad.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni filtros de contenido.
- El autor no documenta soporte de tool calling, agentes ni contexto largo; no debe asumirse.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3 y del dataset de destilacion antes de un uso comercial a gran escala.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-dasd-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Benchmark AMC23: https://huggingface.co/datasets/math-ai/amc23
