# mradermacher/Qwen3.8-27B-humanizer-sft-i1-GGUF

## Resumen

Qwen3.8-27B-humanizer-sft-i1-GGUF es una cuantizacion GGUF del modelo Aizk/Qwen3.8-27B-humanizer-sft, un ajuste fino (SFT) orientado a generar texto que suene mas humano, especialmente en el registro de escritura de Twitter. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de cuantizaciones GGUF con metodo imatrix, mientras que el modelo base deriva de la familia Qwen3, con 27.320.697.856 parametros totales segun los safetensors del repo.

El modelo resuelve un nicho concreto: reducir el tono artificial y formulaico de las respuestas generadas por IA en tareas de escritura corta y conversacional. Para ello se entreno sobre el dataset poseljacob/tweet-human-vs-ai-v5, que contrasta tuits humanos frente a tuits generados por IA. Esto lo hace util para tareas de "humanizacion" de texto, no como modelo generalista de razonamiento o codigo.

La relevancia practica de esta ficha esta en el formato: al distribuirse en GGUF con cuantizaciones desde Q2_K hasta Q6_K, permite ejecutar un modelo de 27B en hardware de consumo con llama.cpp u Ollama, algo inviable con los pesos completos en safetensors. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizacion no documenta la arquitectura interna del modelo base. Por el nombre y el tamano (27,3B parametros) se infiere una familia Qwen3, pero no se confirma en la informacion disponible si es un transformer denso o una variante MoE. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO.

Lo que si consta es el ajuste fino supervisado (SFT) sobre el dataset poseljacob/tweet-human-vs-ai-v5, orientado a la tarea de distinguir y reproducir escritura humana frente a escritura generada por IA en el dominio de Twitter. La cuantizacion se realizo con el metodo i1 de mradermacher, que combina cuantizacion por tensor de salida (output_tensor_quantised) con una matriz de importancia (imatrix) generada para este modelo concreto, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas. Existe tambien un repositorio hermano con cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional en ingles con estilo mas natural y menos formulaico.
- Escritura corta orientada a redes sociales (tuits, respuestas, comentarios).
- Reescritura y "humanizacion" de texto generado por IA.
- Conversacion multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de vision: la model card menciona que es un modelo de vision y remite a los ficheros mmproj del repositorio estatico, aunque no se detalla el soporte real.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de contenido para redes sociales: el modelo se entreno especificamente sobre pares humano/IA de tuits, por lo que es adecuado para redactar publicaciones y respuestas con un registro que evite el tono estereotipado de los asistentes genericos.
- Humanizacion de borradores generados por IA: se puede usar como segunda pasada sobre textos producidos por otro modelo para reducir muletillas y estructuras repetitivas antes de publicarlos.
- Prototipado de asistentes conversacionales en ingles: con cuantizaciones Q4_K_M (17,1 GB) se puede desplegar en una estacion de trabajo con GPU de consumo para pruebas de UX sin depender de APIs externas.
- Generacion de variantes de copy para marketing: dado su enfoque en escritura breve, sirve para producir multiples alternativas de un mensaje corto y seleccionar la mas natural.
- Investigacion sobre deteccion de texto generado por IA: al estar entrenado sobre un dataset etiquetado humano vs. IA, es un candidato para experimentos de estilo y evaluacion de naturalidad.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones i1-Q4_K_S (15,9 GB) e i1-Q5_K_M (19,7 GB) permiten ejecucion en equipos con 24 GB de VRAM, util para entornos con requisitos de privacidad.
- Fine-tuning posterior o experimentacion con LoRA: el modelo base en safetensors esta disponible para quien necesite adaptarlo a otro dominio de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Referencia por cuantizacion: i1-Q2_K 11,3 GB; i1-IQ3_M 13,1 GB; i1-Q4_K_S 15,9 GB; i1-Q4_K_M 17,1 GB; i1-Q5_K_M 19,7 GB; i1-Q6_K 22,5 GB.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para cuantizaciones Q4 y Q5 con contexto moderado; A100 40/80 GB o H100 para Q6_K con contexto largo o para servir varias peticiones concurrentes.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q2_K o IQ3 y contexto reducido; en 12 GB no es viable con calidad aceptable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp). vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que requeririan los pesos safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-humanizer-sft (este, cuantizado) | 27,3B | no disponible | Humanizacion de escritura en ingles | Apache 2.0 | GGUF |
| mradermacher/Qwen3.8-27B-humanizer-sft-GGUF | 27,3B | no disponible | Mismo modelo, cuantizaciones estaticas | Apache 2.0 | GGUF |
| Aizk/Qwen3.8-27B-humanizer-sft | 27,3B | no disponible | Modelo base en safetensors | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en escritura estilo Twitter en ingles; su rendimiento en otros registros o dominios no esta documentado.
- Solo declara soporte de ingles; el uso en castellano puede degradar la calidad de forma significativa.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad factual.
- La model card no documenta sesgos conocidos; al entrenarse sobre datos de Twitter, es probable que herede sesgos de ese corpus, pero no se confirma.
- La longitud de contexto no esta declarada, lo que impide planificar casos de uso con documentos largos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de un despliegue en produccion.
- Las cuantizaciones de baja precision (Q2_K, IQ2, IQ1) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 220,5 GB en total por incluir todas las cuantizaciones; la descarga debe hacerse fichero a fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-humanizer-sft-i1-GGUF
- Modelo base: https://huggingface.co/Aizk/Qwen3.8-27B-humanizer-sft
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-27B-humanizer-sft-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-humanizer-sft-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
