# mradermacher/revenant-e4b-thinking-GGUF

## Resumen

`revenant-e4b-thinking-GGUF` es la version cuantizada en formato GGUF del modelo `johmaru/revenant-e4b-thinking`, un fine-tuning especializado de la familia Gemma 4 (etiqueta `gemma4`) orientado a descompilacion de codigo C11, generado en el contexto de la competicion Halo (`halo-competition`, `whitecircle-halo`). El modelo base tiene 7.518.069.290 parametros en pesos completos y ha sido entrenado mediante GRPO y RLVR (reinforcement learning con recompensa verificable) sobre los datasets `johmaru/gemma-decompile-halo` y `johmaru/gemma-decompile-eval`.

La relevancia de esta ficha radica en que ofrece una via practica de despliegue local (via GGUF y llama.cpp) de un modelo de ~7.500 millones de parametros especializado en una tarea muy concreta: reconstruir codigo fuente legible a partir de binarios o representaciones de bajo nivel. La cuantizacion la ha realizado `mradermacher`, que publica un abanico de 12 variantes GGUF estaticas (desde Q2_K de 4,5 GB hasta f16 de 15,1 GB) mas dos ficheros `mmproj` multimodales.

El modelo conserva la licencia Gemma de Google, lo que condiciona su uso comercial, y no dispone de informacion publicada sobre contexto, idiomas adicionales ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun etiquetas `gemma4`); detalles internos no disponibles |
| Parametros totales | 7.518.069.290 (~7,5 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | ingles y codigo (`en`, `code`) |
| Licencia | Gemma (terminos en https://ai.google.dev/gemma/terms) |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo base en transformers |
| Tamano del repo | 76,7 GB |
| Modelo base | johmaru/revenant-e4b-thinking |
| Cuantizado por | mradermacher |
| Descargas / likes | 1.283 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 (etiquetado `gemma4` en la model card), aunque la informacion disponible no detalla numero de capas, dimensiones ocultas ni mecanismo de atencion. El ajuste fino se ha realizado con tecnicas de aprendizaje por refuerzo: GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), lo que sugiere un entrenamiento orientado a tareas con recompensa objetiva, coherente con la descompilacion de codigo.

Los datos de entrenamiento provienen de dos datasets publicados por el autor `johmaru`: `johmaru/gemma-decompile-halo` (entrenamiento) y `johmaru/gemma-decompile-eval` (evaluacion). Ambos estan orientados a tareas de descompilacion y al contexto de la competicion Halo. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de SFT o DPO. La etiqueta `gptq-bf16` sugiere que el modelo base se publico en formato GPTQ/bf16 antes de la conversion a GGUF.

Las cuantizaciones publicadas son estaticas (no ponderadas ni imatrix), segun indica el propio autor de la cuantizacion. El proceso de conversion sigue el flujo estandar `convert_type: hf` hacia GGUF.

## Capacidades

- Generacion de texto y razonamiento en ingles, con soporte de modo "thinking" (etiquetas think) segun el nombre del modelo.
- Descompilacion de codigo C11: reconstruccion de codigo fuente legible a partir de binarios o representaciones de bajo nivel.
- Generacion y analisis de codigo en C11.
- Capacidades multimodales: la presencia de ficheros `mmproj-Q8_0` y `mmproj-f16` indica soporte de entrada de imagenes en el modelo base, aunque la model card no detalla el alcance.
- Conversacional: etiqueta `conversational` en el Hub.
- Compatible con endpoints (`endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingues limitadas a ingles y codigo segun los metadatos.

## Casos de uso

- Analisis de seguridad y reversing asistido: el modelo puede tomar una representacion de bajo nivel de un binario C11 y producir codigo fuente legible, acelerando la revision de malware o la auditoria de software propietario.
- Recuperacion de codigo fuente en proyectos legacy: cuando se ha perdido el codigo original de un binario compilado, el modelo puede generar una reconstruccion aproximada que sirva como punto de partida para la reingenieria.
- Educacion en compiladores y sistemas: util para generar ejemplos de descompilacion en clases o talleres, ya que el modelo esta afinado especificamente en la tarea y responde en ingles.
- Evaluacion de pipelines de descompilacion: el dataset `johmaru/gemma-decompile-eval` permite usar el modelo como referencia o generador en experimentos comparativos de tecnicas de decompilacion.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (5,4 GB) y Q5_K_M (5,9 GB), puede ejecutarse en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) con llama.cpp u Ollama sin depender de la nube.
- Integracion en pipelines de CI para analisis estatico asistido: el modelo puede generar explicaciones o reconstrucciones de funciones criticas en revisiones de codigo, siempre con supervision humana.
- Prototipado de asistentes especializados en C11: al ser un modelo pequeno (~7,5B) y cuantizable, sirve como base para fine-tunings adicionales o para pruebas de concepto en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de descompilacion, pese a existir un dataset de evaluacion (`johmaru/gemma-decompile-eval`).

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,5 GB
  - Q3_K_M: ~5,0 GB
  - Q4_K_M: ~5,4 GB (recomendado por el autor: "fast, recommended")
  - Q5_K_M: ~5,9 GB
  - Q6_K: ~6,3 GB
  - Q8_0: ~8,1 GB
  - f16: ~15,1 GB
  - Añadir ~0,7-1,1 GB si se usa el modulo multimodal `mmproj`.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 solo si se necesita f16 o mucho contexto.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con Q4_K_S o Q4_K_M ajustando el contexto; 12 GB permiten Q5_K_M o Q6_K con margen.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base (no GGUF) se puede servir con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| revenant-e4b-thinking-GGUF | ~7,5B | no disponible | Descompilacion C11, thinking, multimodal | Gemma | GGUF en HF |
| Gemma 4 base (familia) | ~7-8B (segun variante) | no disponible | Generalista | Gemma | HF |
| CodeLlama-7B | 7B | 16K (hasta 100K en variantes) | Codigo general | Llama | HF |
| Qwen2.5-Coder-7B | 7B | 32K-128K | Codigo general | Apache 2.0 | HF |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo revenant frente a estas alternativas, y los modelos generalistas de codigo no estan especializados en descompilacion. La principal ventaja diferencial de revenant-e4b-thinking es su ajuste especifico en descompilacion C11 con RLVR; su principal desventaja frente a Qwen2.5-Coder es la licencia Gemma (mas restrictiva) y la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Licencia Gemma: restringe usos comerciales y exige cumplir los terminos de Google (https://ai.google.dev/gemma/terms). Revisar antes de cualquier despliegue en produccion.
- Sesgos conocidos: no documentados; al estar entrenado principalmente en ingles y codigo C11, el rendimiento fuera de ese dominio sera limitado.
- Riesgo de alucinacion: alto en tareas de descompilacion, donde el modelo puede generar codigo fuente plausible pero incorrecto. Requiere validacion humana y, si es posible, comparacion con el binario original.
- Limitaciones de contexto e idioma: el contexto maximo no esta publicado; el soporte multilingue se limita a ingles y codigo.
- Cuantizaciones estaticas: no hay versiones ponderadas ni imatrix; las cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en una tarea sensible como la descompilacion.
- El modelo esta disenado para la competicion Halo; su generalizacion fuera de ese dominio no esta verificada.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos agenticos sin adaptaciones.
- Repo de 76,7 GB: descargar solo la cuantizacion necesaria para evitar consumos innecesarios de disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/revenant-e4b-thinking-GGUF
- Modelo base: https://huggingface.co/johmaru/revenant-e4b-thinking
- Dataset de entrenamiento: https://huggingface.co/datasets/johmaru/gemma-decompile-halo
- Dataset de evaluacion: https://huggingface.co/datasets/johmaru/gemma-decompile-eval
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#revenant-e4b-thinking-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
