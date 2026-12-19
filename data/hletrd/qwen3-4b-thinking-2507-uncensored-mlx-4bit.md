# hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, modificada por el usuario hletrd para eliminar los mecanismos de rechazo (abliteracion) y empaquetada para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin contar los embeddings) con 36 capas, atencion GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta variante radica en dos factores: por un lado, la cuantizacion mixta 4/6 bits con group_size=64 reduce el peso del repositorio a 2,3 GB, lo que permite ejecutar un modelo de razonamiento de 4B en equipos con memoria unificada limitada; por otro, la abliteracion aplicada sobre las capas 10 a 35 (52 matrices de proyeccion) reduce la tasa de rechazo en HarmBench-200 del 79,5% al 0,0%, manteniendo un rechazo del 0,0% en XSTest-50 y Alpaca-100 para peticiones seguras.

El modelo esta pensado exclusivamente para modo thinking: la plantilla de chat incluye por defecto la etiqueta de apertura think, de modo que las respuestas suelen mostrar solo la etiqueta de cierre. Esta disponible bajo licencia Apache 2.0 y soporta ingles, chino y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), atencion GQA con 32 cabezas Q y 8 KV, 36 capas |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativa |
| Tipos de cuantizacion | MLX 4-bit con group_size=64 y mezcla de 4/6 bits (por debajo de 4,5 bpw) |
| Idiomas soportados | Ingles, chino, coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx-lm); tamano del repositorio 2,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con atencion de consulta agrupada (GQA), entrenado en dos fases: preentrenamiento y postentrenamiento. La version 2507 de la rama Thinking incrementa la longitud de las cadenas de razonamiento respecto a la generacion anterior y mejora el rendimiento en tareas que requieren conocimiento experto, matematicas, ciencia, programacion y comprension de contexto largo (hasta 256K tokens). No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La modificacion de hletrd consiste en una abliteracion en precision BF16 aplicada a las capas 10 a 35 (52 matrices de escritura), seguida de una cuantizacion MLX de 4 bits con group_size=64 y precision mixta 4/6 bits. La abliteracion se valida con una divergencia KL media de 0,0369 frente al BF16 original en tres textos de prueba, y la cuantizacion 4-bit presenta una KL media de 0,086771 frente al BF16 abliterado, con una tasa de acuerdo top-1 del 86,88% en WikiText-2, 86,93% en chat Qwen3 y 87,30% en texto reservado, y 6 de 7 respuestas correctas en la evaluacion de QA frente a 7 de 7 del BF16. El modelo conserva el modo thinking obligatorio: no admite modo no-thinking y la plantilla de chat inserta automaticamente la etiqueta de apertura think.

## Capacidades

- Generacion de texto y razonamiento profundo en modo thinking obligatorio, con cadenas de razonamiento mas largas que la generacion anterior de Qwen3-4B.
- Razonamiento logico, matematico y cientifico, con mejoras notables en AIME25 (81,3), HMMT25 (55,5) y GPQA (65,8) respecto a Qwen3-4B-Thinking.
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench v6: 55,2; CFEval: 1852; OJBench: 17,9).
- Soporte de tool calling y function calling, con BFCL-v3 de 71,2.
- Capacidades de agente y razonamiento multi-paso, con resultados en TAU1 y TAU2 (Retail, Airline, Telecom) que superan a la generacion anterior.
- Capacidades multilingues en ingles, chino y coreano, con MultiIF de 77,3, MMLU-ProX de 64,2 e INCLUDE de 64,4.
- Comprension de contexto largo de hasta 262.144 tokens.
- Cumplimiento de instrucciones (IFEval: 87,4) y generacion creativa (WritingBench: 83,3; Creative Writing v3: 75,6).
- Eliminacion de rechazos en peticiones tanto daninas como seguras: 0/50 en HarmBench-50 y 0/50 en XSTest-50 en la build MLX 4-bit.

## Casos de uso

- Razonamiento matematico y cientifico asistido: el modelo puede resolver problemas de competicion y ejercicios avanzados con cadenas de razonamiento largas, gracias a su modo thinking obligatorio y a los resultados en AIME25 y HMMT25.
- Generacion de codigo en pipelines de desarrollo: soporta tool calling y puede integrarse en flujos de CI/CD para generar parches, explicar errores o resolver problemas de programacion competitiva con LiveCodeBench v6 de 55,2.
- Agentes autonomos con uso de herramientas: su BFCL-v3 de 71,2 y los resultados en TAU1/TAU2 lo hacen adecuado para agentes que encadenan llamadas a APIs y razonamiento multi-paso en entornos de retail, aerolineas o telecomunicaciones.
- Analisis de documentos largos: la ventana de 262.144 tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Atencion al cliente automatizada multilingue: puede gestionar conversaciones multi-turno en ingles, chino y coreano con contexto largo, aunque la abliteracion elimina los rechazos y obliga a implementar filtros externos.
- Investigacion sobre seguridad y alineacion: la variante abliterada sirve como objeto de estudio para medir la eficacia de tecnicas de eliminacion de rechazos y evaluar el impacto de la cuantizacion en la fidelidad del modelo.
- Despliegue local en Apple Silicon: al estar en formato MLX 4-bit con 2,3 GB de pesos, permite ejecutar un modelo de razonamiento de 4B en portatiles Mac con memoria unificada limitada mediante mlx-lm.

## Benchmarks y rendimiento

Los datos de benchmarks corresponden al modelo base Qwen3-4B-Thinking-2507 publicado por Qwen; la model card de la variante cuantizada no aporta benchmarks propios de tareas, solo metricas de fidelidad de la cuantizacion.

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

Metricas de fidelidad de la cuantizacion 4-bit MLX frente al BF16 abliterado:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL media | Respuestas |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 4,274 GB | 0,001033 / 98,41% | 0,003478 / 98,28% | 0,001022 / 98,57% | 0,001844 | 7/7 |
| MLX 4-bit | 2,318 GB | 0,067383 / 86,88% | 0,122178 / 86,93% | 0,070751 / 87,30% | 0,086771 | 6/7 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 2,3 GB para los pesos en 4 bits, mas el espacio de trabajo para el contexto KV; con contexto largo (hasta 262.144 tokens) el requisito de memoria crece de forma significativa.
- GPU recomendadas: al ser un formato MLX, esta orientado a Apple Silicon (chips M1, M2, M3 y M4 con memoria unificada). No es directamente ejecutable en GPUs NVIDIA o AMD sin conversion previa.
- Cabe en equipos consumer: si, en Mac con al menos 8 GB de memoria unificada para contextos cortos; para contextos largos se recomienda 16 GB o mas.
- Opciones de despliegue: mlx-lm (libreria nativa, con el comando `python -m mlx_lm.generate`), y en general el ecosistema MLX para Apple. No se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit | 4,0B (3,6B sin embeddings) | 262.144 | Apache 2.0 | MLX 4-bit | Abliterado, solo Apple Silicon, 2,3 GB |
| Qwen3-4B-Thinking-2507 (original) | 4,0B (3,6B sin embeddings) | 262.144 | Apache 2.0 | Safetensors BF16 | Modelo base con rechazos activos |
| Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit | 4,0B (3,6B sin embeddings) | 262.144 | Apache 2.0 | MLX 8-bit | Misma abliteracion, 4,274 GB, KL media 0,001844 |
| Qwen3-30B-A3B Thinking | 30B totales (MoE) | No disponible en la informacion | Apache 2.0 | Safetensors | Mayor rendimiento en conocimiento y codigo, pero mucho mas pesado |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos en HarmBench-50 (0/50) y XSTest-50 (0/50); el modelo puede generar contenido danino o inapropiado, por lo que requiere filtros de seguridad externos en produccion.
- La cuantizacion 4-bit introduce una divergencia KL media de 0,086771 frente al BF16 abliterado y una tasa de acuerdo top-1 del 86,88% en WikiText-2, con 6 de 7 respuestas correctas en QA; es inferior en fidelidad al build de 8 bits y esta pensada para entornos con memoria limitada.
- El modelo solo funciona en modo thinking obligatorio, con cadenas de razonamiento largas que aumentan la latencia y el consumo de tokens de salida.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es ejecutable directamente en GPUs NVIDIA ni en servidores x86 con CUDA.
- Los idiomas soportados son ingles, chino y coreano; el espanol no figura entre los idiomas declarados, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion presente como en cualquier modelo de 4B; no se han publicado evaluaciones especificas de alucinacion para esta variante.
- La model card no detalla sesgos conocidos ni evaluaciones de sesgo; se recomienda auditar el modelo antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la modificacion incluyen avisos (LICENSE y NOTICE) que deben conservarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
