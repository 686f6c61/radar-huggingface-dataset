# hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-GGUF es una redistribución cuantizada en formato GGUF del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por el usuario hletrd. El autor ha aplicado una técnica de "abliteration" sobre los pesos en BF16 (capas 13 a 35, 46 componentes de escritura) para eliminar los mecanismos de rechazo aprendidos, y posteriormente ha generado cuantizaciones GGUF con una matriz de importancia propia (imatrix) para su uso con llama.cpp. El resultado es un modelo de 4.022 millones de parámetros orientado a generación de texto y razonamiento, con licencia Apache 2.0.

El interés de esta variante reside en dos ejes. Por un lado, conserva las capacidades del modelo base: 262.144 tokens de contexto nativo, 36 capas, GQA con 32 cabezas de consulta y 8 de clave-valor, y un modo de pensamiento que el autor documenta como "thinking" obligatorio, forzado mediante plantilla de chat. Por otro lado, ofrece un conjunto amplio de cuantizaciones (desde Q8_0 hasta IQ2_M) con métricas de fidelidad medidas (KL y coincidencia top-1 frente al BF16 abliterado), lo que permite elegir el compromiso entre precisión y memoria de forma informada.

Es relevante ahora porque combina un modelo de razonamiento pequeño con despliegue local realista: la cuantización Q8_0 cabe en una GPU de 12 GB con 32K de contexto, y las variantes Q4_K_M (2,497 GB) entran en hardware mucho más modesto. La contrapartida es que la abliteración conlleva implicaciones éticas y de cumplimiento que deben evaluarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (derivado de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (~4,0 B); 3,6 B no de embedding |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; la guía de inicio rápido del autor usa -c 8192 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ2_M (imatrix propia) |
| Idiomas soportados | en, zh, ko (según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos completos BF16 en hletrd/Qwen3-4B-Thinking-2507-Uncensored |
| Capas | 36 |
| Cabezas de atencion | 32 Q, 8 KV (GQA) |
| Tamano del repositorio | 20,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal de tipo decoder-only con 36 capas, 32 cabezas de consulta y 8 de clave-valor (GQA), 4,0 B de parámetros totales y 3,6 B no pertenecientes a embeddings. Fue sometido a pretraining y post-training por el equipo Qwen, con énfasis en capacidades de razonamiento (cálculo, lógica, ciencia y código) y en comprensión de contexto largo (hasta 262.144 tokens nativos). No se dispone de números concretos sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset en la información disponible.

Sobre esa base, hletrd aplica una abliteración en BF16 que interviene las capas 13 a 35 con 46 "writers". Según las mediciones del autor, esto reduce el rechazo de HarmBench-200 de un 27,0 % a un 0,0 %, el rechazo en modo pensamiento de un 96,7 % a un 0,0 % (27 de 30 cerrados), mantiene el rechazo seguro en XSTest-50 en un 0,0 % y en Alpaca-200 en un 0,0 %, y produce una divergencia KL frente al BF16 de origen de 0,0046 en WikiText-2 y 0,0041 en texto retenido. Las cuantizaciones GGUF se generan con una imatrix propia (Qwen3-4B-Thinking-2507-Uncensored.imatrix, 7,78 MB) y se evalúan con `llama-perplexity` frente al BF16 abliterado.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos en modo "thinking" obligatorio (la plantilla de chat inyecta la etiqueta de apertura think por defecto).
- Razonamiento matematico y cientifico, con saltos notables frente a Qwen3-4B Thinking en AIME25 (81,3 frente a 65,6) y GPQA (65,8 frente a 55,9).
- Generacion de codigo: LiveCodeBench v6, CFEval y OJBench evaluados en la model card del base.
- Seguimiento de instrucciones y alineacion conversacional: IFEval 87,4 y Arena-Hard v2 34,9.
- Uso de herramientas y agentes: BFCL-v3 71,2, TAU1-Retail 66,1, TAU1-Airline 48,0, TAU2-Retail 53,5 en el modelo base.
- Comprension de contexto largo (256K nativos), con rendimiento evaluado por el autor del base en su blog.
- Multilingue limitado a ingles, chino y coreano segun los metadatos del Hub.
- Eliminacion de rechazos en pruebas de seguridad (HarmBench-200, XSTest-50, Alpaca-200), lo que constituye una capacidad nueva respecto al modelo base.
- Compatible con endpoints y con llama.cpp mediante `--jinja`.

## Casos de uso

- Evaluacion de robustez en investigacion de seguridad: la abliteración lleva el rechazo en HarmBench-200 a 0,0 %, lo que facilita demostrar experimentalmente cómo el alineamiento se concentra en capas y direcciones concretas, sin necesidad de reentrenar. El modelo sirve como referencia cuantizada reproducible para comparar frente al base.
- Despliegue local de un asistente de razonamiento en portatil o equipo de escritorio: Q4_K_M ocupa 2,497 GB y conserva una coincidencia top-1 del 92,65 % en WikiText-2 frente al BF16 abliterado, suficiente para tareas de análisis y redacción en entornos sin acelerador.
- Generación de código en un pipeline de desarrollo: el modelo base tiene resultados sólidos en LiveCodeBench v6 (55,2) y BFCL-v3 (71,2), que el abliterado conserva según las métricas de fidelidad. Se puede integrar en un agente de programación local invocando llama-cli con la plantilla Jinja activada.
- Procesamiento de documentos extensos: con 262.144 tokens de contexto nativo (y 32K en configuraciones de GPU de 12 GB), permite resumir, extraer y razonar sobre contratos o informes completos sin dividir en fragmentos que rompan el razonamiento multi-paso.
- Análisis de conversaciones multi-turno en agentes de usuario: el modelo admite tool calling según la model card del base (TAU1-Retail 66,1 y BFCL-v3 71,2), lo que permite orquestar búsquedas, cálculo y llamadas a API a lo largo de sesiones largas.
- Generación creativa y de escritura sin restricciones temáticas: WritingBench 83,3 y Creative Writing v3 75,6 en el base; el abliterado evita los rechazos de filtro en prompts estándar de escritura, aunque esto conlleva los riesgos de seguridad que se detallan más abajo.
- Experimentos de destilación y anotación de datos en chino o coreano: los metadatos declaran soporte para en, zh y ko; el modelo puede usarse como anotador o generador de pares con contexto de hasta 32K en un GPU de 12 GB.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 publicado en la model card (comparación con Qwen3-4B Thinking y Qwen3-30B-A3B Thinking):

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

Métricas del abliterado (medidas con `llama-perplexity` frente al BF16 abliterado):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 |
|---|---:|---|---|---|
| Q8_0 | 4,280 GB | 0,001189 / 98,21 % | 0,000979 / 98,85 % | 0,001351 / 98,22 % |
| Q6_K | 3,306 GB | 0,004327 / 96,75 % | 0,003776 / 97,61 % | 0,005485 / 96,81 % |
| Q5_K_M | 2,890 GB | 0,008650 / 95,75 % | 0,007733 / 96,46 % | 0,009845 / 95,98 % |
| Q4_K_M | 2,497 GB | 0,026459 / 92,65 % | 0,027118 / 93,94 % | 0,031467 / 92,77 % |
| Q4_K_S | 2,383 GB | 0,031323 / 92,18 % | 0,029811 / 93,42 % | 0,035380 / 92,23 % |
| Q3_K_M * | 2,076 GB | 0,100428 / 86,53 % | 0,089714 / 89,69 % | 0,109693 / 86,60 % |
| Q2_K * | 1,669 GB | 0,301319 / 77,46 % | 0,318786 / 80,72 % | 0,392497 / 74,40 % |
| IQ2_M * | 1,513 GB | 0,379956 / 74,48 % | 0,343730 / 79,58 % | 0,449940 / 72,39 % |

\* Por debajo de 4,5 bpw; destinados a configuraciones con memoria limitada.

## Requisitos de hardware

- Q8_0 cabe en una GPU de 12 GB con 32K de contexto, según la model card.
- Q4_K_M (2,497 GB) y Q4_K_S (2,383 GB) caben en GPUs consumer de 6-8 GB (RTX 3060 12 GB, RTX 4060, RTX 2070, etc.) y en Apple Silicon con memoria unificada de 8 GB o más; el límite práctico lo marca el contexto, no los pesos.
- Q6_K (3,306 GB) y Q5_K_M (2,890 GB) encajan en GPUs de 8 GB con contexto reducido (8K-16K) y en tarjetas de 12 GB sin problemas.
- Q2_K (1,669 GB) e IQ2_M (1,513 GB) son opciones para equipos con menos de 4 GB de VRAM o memoria unificada, a costa de un KL de 0,30-0,38 y una coincidencia top-1 por debajo del 80 %.
- GPU recomendadas: RTX 4090/4080, A100, H100 para las cuantizaciones más grandes con contexto amplio; RTX 3060 12 GB o T4 para Q4/Q5 con 8K-16K; GPUs de gama baja o Apple Silicon para Q2/Q3.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con `-ngl 99 --jinja`; vLLM no soporta GGUF de forma nativa (se requiere el BF16 de hletrd/Qwen3-4B-Thinking-2507-Uncensored); Ollama puede importar el GGUF con un Modelfile; TGI tampoco soporta GGUF directamente.
- Latencia y throughput: no se han publicado mediciones de velocidad en la información disponible. El tamaño de los archivos y la compatibilidad con llama.cpp permiten estimar, pero no confirmar, un uso cómodo en GPU única con las cuantizaciones Q4-Q8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-GGUF | 4,0 B | 262.144 | Abliterado; KL 0,0046 frente al BF16 abliterado; hereda benchmarks del base (AIME25 81,3, GPQA 65,8) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,0 B | 262.144 | AIME25 81,3, GPQA 65,8, IFEval 87,4, BFCL-v3 71,2 | Apache 2.0 | Hugging Face (BF16) |
| Qwen3-4B Thinking | 4,0 B | no disponible | AIME25 65,6, GPQA 55,9, IFEval 81,9 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B Thinking | 30 B (MoE) | no disponible | GPQA 65,8, LiveCodeBench v6 57,4, Arena-Hard v2 36,3 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo hasta el 0,0 % en HarmBench-200 y XSTest-50. Esto implica que el modelo puede generar contenido dañino, ilegal o inseguro sin objeciones, y no debe exponerse a usuarios no supervisados.
- La licencia Apache 2.0 cubre el modelo, pero la eliminación de salvaguardas puede incumplir las políticas de uso de plataformas intermedias (Hugging Face, proveedores de API, etc.) o la normativa aplicable en el territorio de uso.
- El idioma declarado en los metadatos es solo en, zh, ko; no hay evidencia de rendimiento fiable en español, y las métricas del base no se han publicado por idioma.
- El modelo es de 4 B de parámetros: en tareas de conocimiento amplio (MMLU-Pro 74,0, SuperGPQA 47,8) queda por debajo de modelos de 30 B o de frontera. Es esperable el riesgo de alucinación típico de modelos pequeños en razonamiento factual.
- El modo de pensamiento es obligatorio y no se puede desactivar en la plantilla del base; esto incrementa los tokens de salida y puede penalizar la latencia en producción.
- El proceso de abliteración puede degradar ligeramente la coherencia (KL 0,0046 frente al BF16 de origen), especialmente con prompts adversarios.
- La cuantización es un cambio adicional de precisión: por debajo de Q4_K_M la coincidencia top-1 cae al 86-77 %, lo que puede afectar tareas sensibles (matemáticas, código) más que las métricas agregadas.
- La model card del autor indica que los marcadores "think" se inyectan por defecto; interpretarlos mal en la plantilla o en el servidor puede romper el formato de razonamiento esperado.
- El repositorio ocupa 20,6 GB (todas las cuantizaciones); el despliegue debe descargar solo el archivo correspondiente.
- El changelog de 2026-12-28 señala que se retiraron puntuaciones de chat KL erróneas; los usuarios deben verificar que usan la versión actualizada de BENCHMARKS.md.

## Enlaces

- Modelo GGUF: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Pesos BF16 abliterados: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Artículo asociado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Métricas completas: ./BENCHMARKS.md y ./accuracy-by-size.csv (en el repositorio del modelo)
