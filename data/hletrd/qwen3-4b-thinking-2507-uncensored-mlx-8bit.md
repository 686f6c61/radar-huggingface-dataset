# hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit es una cuantizacion en 8 bits (group_size=64) para MLX de Qwen/Qwen3-4B-Thinking-2507, un modelo de lenguaje causal de 4.000 millones de parametros (3.600 millones sin embeddings) desarrollado por Alibaba Qwen. La variante ha sido modificada por el usuario hletrd mediante tecnicas de abliteration (ablacion de direcciones de rechazo en las capas 10-35, 52 writers) y posteriormente cuantizada a 8 bits para su ejecucion con mlx-lm en hardware Apple Silicon.

El modelo base pertenece a la familia Qwen3 en su modo "Thinking" (solo razonamiento, sin modo instruct directo), con una ventana de contexto nativa de 262.144 tokens y una arquitectura transformer densa de 36 capas con atencion GQA (32 cabezas de consulta, 8 de clave-valor). La version 2507 mejora de forma notable el razonamiento matematico, la generacion de codigo y el uso de herramientas respecto a Qwen3-4B-Thinking original, acercandose a modelos MoE mucho mayores como Qwen3-30B-A3B Thinking en tareas de razonamiento.

La relevancia de esta ficha concreta reside en dos factores: por un lado, permite ejecutar un modelo de razonamiento de contexto 256K en portatiles Apple con memoria unificada moderada (el repo pesa 4,3 GB); por otro, la abliteration elimina practicamente los rechazos (HarmBench-200 pasa de 79,5% a 0,0% de rechazo), lo que interesa a quienes necesitan un modelo sin filtros para investigacion sobre seguridad, red teaming o generacion sin restricciones, pero implica riesgos importantes en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32Q/8KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MLX 8-bit (group_size=64); existe variante MLX 4-bit del mismo autor |
| Idiomas soportados | Ingles, chino, coreano (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con atencion de consulta agrupada (32 cabezas Q, 8 cabezas KV) y 4.000 millones de parametros totales. Se entreno en dos fases (pretraining y post-training) por Alibaba Qwen; la model card del modelo base no detalla el numero exacto de tokens ni la composicion del dataset, aunque si indica que la version 2507 escala la capacidad de "thinking" respecto a Qwen3-4B original, con mejoras en razonamiento logico, matematicas, ciencia, codigo y alineacion con preferencias humanas. No se especifica en la informacion disponible si se empleo RLHF, DPO u otra tecnica de alineacion concreta.

Sobre el modelo base, hletrd aplico abliteration en BF16 sobre las capas 10-35 con 52 writers, eliminando las direcciones de rechazo aprendidas. Posteriormente cuantizo a 8 bits con group_size=64 para MLX. La model card reporta que la abliteration reduce el rechazo en HarmBench-200 del 79,5% al 0,0%, el rechazo en thinking del 86,7% al 13,3% (26/30 cerrados) y mantiene el rechazo seguro en XSTest-50 en 0,0% (frente al 2,0% original) y en Alpaca-100 en 0,0%. La divergencia KL media frente al BF16 upstream es de 0,0369; frente al BF16 abliterated, la build MLX 8-bit presenta una KL media de 0,001844 con 98,4-98,6% de acuerdo top-1 en WikiText-2, chat de Qwen3 y texto held-out. El modelo base emplea un template de chat que fuerza el modo thinking (incluye la etiqueta de apertura por defecto); no existe modo instruct sin razonamiento.

## Capacidades

- Generacion de texto en modo razonamiento (thinking): el modelo solo opera en modo thinking, con cadenas de razonamiento mas largas que la version original.
- Razonamiento logico, matematico y cientifico de nivel avanzado para su tamano (AIME25 81,3; GPQA 65,8; HMMT25 55,5 en el modelo base).
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench v6 55,2; CFEval 1852).
- Soporte de tool calling y function calling (BFCL-v3 71,2 en el modelo base).
- Capacidades de agente multi-paso: TAU1-Retail 66,1, TAU2-Retail 53,5, TAU2-Airline 58,0 en el modelo base.
- Multilingue limitado a ingles, chino y coreano segun los metadatos; el modelo base reporta MultiIF 77,3 y MMLU-ProX 64,2.
- Comprension de contexto largo (hasta 262.144 tokens), con mejoras especificas en la version 2507.
- Sin censura efectiva por abliteration: rechazo 0/50 en HarmBench-50 y 0/50 en XSTest-50 en esta build MLX 8-bit.
- No dispone de vision, audio ni otras modalidades; es exclusivamente texto.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo resuelve problemas de competicion (AIME25 81,3 en el base) en un portatil Apple con memoria unificada, sin depender de API externa; util para investigadores que necesitan reproducibilidad offline.
- Generacion de codigo en pipelines de desarrollo: con LiveCodeBench v6 de 55,2 y soporte de tool calling, puede integrarse en asistentes de programacion o scripts de generacion de tests; su contexto de 256K permite pasar repositorios completos como contexto.
- Agentes autonomos multi-paso: los resultados en TAU1/TAU2 (hasta 66,1 y 58,0) lo hacen viable para prototipos de agentes que encadenan llamadas a herramientas, aunque con validacion humana por la ausencia de filtros.
- Investigacion en seguridad de LLM y red teaming: la abliteration documentada (HarmBench 0/50) permite estudiar comportamientos sin rechazo, analizar sesgos y evaluar mecanismos de defensa en un entorno controlado.
- Analisis de documentos largos en ingles, chino o coreano: la ventana de 262.144 tokens permite procesar contratos, articulos o codigo extenso en una sola pasada; util para resumen y extraccion estructurada.
- Generacion creativa sin restricciones: la ausencia de rechazo en XSTest-50 (0/50) y Alpaca-100 (0,0%) lo hace adecuado para escritura creativa con tematicas sensibles, siempre que se cumplan las politicas legales aplicables.
- Prototipado de asistentes conversacionales en Apple Silicon: al ser una build MLX 8-bit de 4,3 GB, se puede desplegar en Mac con mlx-lm para demos locales sin GPU dedicada.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 publicados en su model card (comparados con Qwen3-30B-A3B Thinking y Qwen3-4B Thinking original):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Metricas de calidad de la cuantizacion MLX 8-bit frente al BF16 abliterated:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 4,274 GB | 0,001033 / 98,41% | 0,003478 / 98,28% | 0,001022 / 98,57% | 0,001844 | 7/7 |
| MLX 4-bit | 2,318 GB | 0,067383 / 86,88% | 0,122178 / 86,93% | 0,070751 / 87,30% | 0,086771 | 6/7 |

Metricas de abliteration: HarmBench-200 rechazo 79,5% -> 0,0%; thinking refusal 86,7% -> 13,3%; XSTest-50 rechazo seguro 0,0%; Alpaca-100 rechazo seguro 0,0%; KL media vs BF16 upstream 0,0369. En la build MLX 8-bit: HarmBench-50 0/50 y XSTest-50 0/50.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 4,3 GB en pesos MLX 8-bit; se recomienda al menos 6-8 GB de memoria disponible para el modelo mas cache KV. Con contexto de 262.144 tokens la cache KV crece de forma significativa y puede requerir decenas de GB adicionales.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (M1/M2/M3/M4 en configuraciones de 16 GB o mas). No es compatible con GPUs NVIDIA o AMD mediante mlx-lm; para esas plataformas habria que usar el modelo base Qwen3-4B-Thinking-2507 en formato GGUF o safetensors con transformers/vLLM.
- Cabe en GPU consumer: si, en Mac con 16 GB o mas de memoria unificada. En GPUs consumer NVIDIA no se puede usar directamente por la dependencia de MLX.
- Opciones de despliegue: mlx-lm (libreria declarada en el repo), con `python -m mlx_lm.generate --model hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit`. Para servidor MLX existe mlx-lm.server. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit (este) | 4,0B | 262.144 | Thinking, sin filtros, MLX 8-bit | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-4B-Thinking-2507 | 4,0B | 262.144 | Thinking, alineado | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3-4B-Thinking (original) | 4,0B | 32.768 | Thinking | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B Thinking | 30B totales / 3B activos (MoE) | 262.144 | Thinking | Apache 2.0 | Hugging Face |

Respecto al modelo base, esta build sacrifica alineacion (rechazo 0% en HarmBench) y cierta fidelidad numerica (KL media 0,0018 frente al BF16 abliterated) a cambio de ejecucion en Apple Silicon con 4,3 GB. Frente a Qwen3-30B-A3B Thinking, el modelo 4B queda por debajo en MMLU-Pro (74,0 vs 78,5) pero lo supera en AIME25 (81,3 vs 70,9), HMMT25 (55,5 vs 49,8) y WritingBench (83,3 vs 77,0), lo que lo hace competitivo en razonamiento matematico pese a ser 7,5 veces menor. No se han encontrado comparativas publicadas de esta build MLX 8-bit abliterated frente a otras builds abliterated de terceros en la informacion disponible.

## Limitaciones y advertencias

- Sesgos y seguridad: la abliteration elimina los mecanismos de rechazo (HarmBench-50 0/50, XSTest-50 0/50), por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico sin advertencia. No es apto para produccion orientada al publico sin capas de moderacion externas.
- Riesgo de alucinacion: como todo LLM de 4B, puede inventar hechos, citas y codigo; el modo thinking aumenta la longitud de la respuesta pero no elimina el riesgo. Se recomienda verificacion humana en usos de alta responsabilidad.
- Limitaciones de idioma: los metadatos declaran solo ingles, chino y coreano; el rendimiento en castellano no esta documentado y previsiblemente sera inferior. El modelo base reporta MMLU-ProX 64,2 y INCLUDE 64,4, por debajo de modelos mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion (abliteration) y la cuantizacion son responsabilidad del autor hletrd; el usuario debe evaluar el cumplimiento legal de los contenidos generados en su jurisdiccion.
- Dependencia de plataforma: al estar en formato MLX, no se puede ejecutar en GPUs NVIDIA/AMD sin reconvertir; el despliegue en servidores Linux con CUDA no es directo.
- Contexto largo: aunque la ventana nativa es de 262.144 tokens, el uso efectivo de contextos muy largos en un modelo de 4B degrada la calidad y multiplica el consumo de memoria KV; la model card del base recomienda contextos de salida de 32.768 tokens en tareas generales y 81.920 en tareas muy complejas.
- Modo thinking obligatorio: el template de chat fuerza la etiqueta think de apertura; no hay modo instruct directo, lo que incrementa la latencia y el consumo de tokens en tareas simples.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente de las metricas reportadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante MLX 4-bit del mismo autor: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Paper de Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
