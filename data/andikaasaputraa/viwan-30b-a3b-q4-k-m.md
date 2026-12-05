# Andikaasaputraa/viwan-30b-a3b-q4-k-m

## Resumen

VIWAN 1 - 30B-A3B es un modelo de lenguaje de gran tamano publicado por el usuario Andikaasaputraa en Hugging Face bajo el identificador `Andikaasaputraa/viwan-30b-a3b-q4-k-m`. Segun la model card, se trata de un modelo de 30 mil millones de parametros orientado a respuestas directas y estructuradas, con capacidades de programacion, resolucion de problemas tecnicos, analisis, redaccion y conversacion en indonesio e ingles. El repositorio contiene unicamente una cuantizacion GGUF en formato Q4_K_M de aproximadamente 17 GB.

La arquitectura declarada en la model card es un transformer con identificador interno "viwan", con 52 capas y un esquema de atencion mixto: 13 capas de atencion completa y 39 capas de atencion de ventana deslizante con ventana de 2.048 tokens. El modelo emplea GQA con 32 cabezas de consulta y 2 cabezas KV, hidden size de 6.656 y un vocabulario de 202.048 tokens. La longitud de contexto declarada es de 128K tokens (131.072).

Es relevante ahora porque combina una ventana de contexto muy amplia con un modo de razonamiento ajustable (low, medium, high, max), soporte de tool calling y un tamano que, segun los calculos de la propia model card, cabria en GPUs de consumo de 24 GB. No obstante, conviene senalar que el autor no aporta informacion sobre el proceso de entrenamiento, los datos utilizados ni la procedencia de los pesos, lo que limita seriamente su trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion mixta (13 capas full-attention + 39 capas sliding-window de 2.048); identificador "viwan" |
| Parametros totales | 27.854.794.240 (dato real de safetensors); la model card declara "28 billion" y "30B" en el nombre |
| Parametros activos | No disponible (la nomenclatura A3B sugiere arquitectura MoE con ~3B activos, pero la model card no lo confirma) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | Indonesio e ingles (segun la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`ViWan-1.0-30B-A3B-Q4_K_M.gguf`, 17 GB); no se publican safetensors en este repo |
| Capas (texto) | 52 |
| Hidden size | 6.656 |
| Intermediate size (MLP) | 19.968 |
| Cabezas de atencion | 32 query / 2 KV (GQA), head_dim 128 |
| Vocabulario | 202.048 tokens |
| Vision | Ninguna (text only) |

## Arquitectura y entrenamiento

La model card describe un transformer de 52 capas con un patron de atencion hibrido: solo 13 capas mantienen atencion completa (y por tanto almacenan KV cache), mientras que las 39 restantes usan atencion de ventana deslizante con ventana de 2.048 tokens. Esta eleccion reduce drasticamente el coste de KV cache en contextos largos: segun los calculos del autor, el cache por token es de aproximadamente 13 KiB mas un cache constante de ventana deslizante de 78 MiB, lo que da 1,625 GiB para el contexto completo de 128K. El modelo usa GQA con 32 cabezas de consulta y solo 2 cabezas KV, lo que tambien contribuye a esa eficiencia.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otra fase de alineamiento, ni sobre innovaciones tecnicas adicionales mas alla del esquema de atencion y el modo de razonamiento ajustable. La nomenclatura "A3B" en el nombre del modelo es consistente con una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos, pero la model card no lo confirma explicitamente y no se aporta el numero de expertos ni la estrategia de enrutamiento. Tampoco se documenta el proceso de cuantizacion a Q4_K_M ni la herramienta empleada.

## Capacidades

- Generacion de texto conversacional con estilo directo y estructurado, segun declara el autor.
- Razonamiento paso a paso mediante un modo "thinking" con cuatro niveles de esfuerzo ajustables: low, medium, high y max.
- Soporte de tool calling / function calling (la model card lista "tools" entre las capacidades).
- Programacion: la model card incluye ejemplos de generacion de codigo Python y declara asistencia en tareas de programacion.
- Analisis y resolucion de problemas tecnicos.
- Redaccion y escritura.
- Multilingue limitado a indonesio e ingles segun la documentacion; no se detallan otros idiomas.
- Auto-declaracion de incertidumbre: el autor afirma que el modelo indica cuando no sabe algo o cuando una premisa es incorrecta.
- Sin capacidad de vision (text only), a pesar de que la tabla de benchmarks incluye metricas de tipo multimodal (CharXiv, MMMU Pro, ScreenSpot Pro) cuya procedencia no se explica.

## Casos de uso

- Asistencia en programacion: generacion y explicacion de funciones en Python y otros lenguajes, con soporte de tool calling para integrarse en entornos de desarrollo o pipelines de CI/CD que requieran invocar herramientas externas.
- Analisis de documentos largos: gracias a su ventana de 128K tokens y a la KV cache reducida (1,625 GiB a contexto completo), puede procesar contratos, informes tecnicos o bases de codigo extensas en una sola pasada.
- Atencion al cliente en indonesio e ingles: conversaciones multi-turno con contexto largo, adecuado para mercados del sudeste asiatico donde el indonesio es idioma principal.
- Razonamiento tecnico con esfuerzo ajustable: el modo de razonamiento configurable permite usar niveles bajos para consultas simples (menor latencia) y niveles altos para problemas de matematicas, logica o depuracion compleja.
- Agentes automatizados con tool calling: integracion en flujos de agente que requieran invocar APIs, consultar bases de datos o ejecutar comandos, con la salvedad de que los benchmarks de agentes publicados no son verificables de forma independiente.
- Despliegue local en estaciones de trabajo: al caber en una GPU de 24 GB en cuantizacion Q4_K_M, es viable para prototipado y uso personal en hardware de consumo mediante Ollama o llama.cpp.
- Generacion de contenido y redaccion tecnica en ingles e indonesio para documentacion, resumenes y borradores.

## Benchmarks y rendimiento

La model card publica una tabla de resultados que, segun el autor, corresponden a los pesos completos (no a la cuantizacion Ollama) y al modo de razonamiento "High". No se indica la metodologia, el harness de evaluacion ni la fecha de las mediciones, y varias metricas corresponden a tareas multimodales o de agentes que no encajan con un modelo declarado como text-only. Se reproducen tal cual, sin validacion independiente.

| Benchmark | Puntuacion declarada |
|---|---|
| AIME 2026 | 94,7 |
| Siren AgentDojo — Utility | 94,2 |
| GPQA Diamond (AA) | 83,5 |
| AA-LCR | 80,0 |
| CharXiv Reasoning | 78,8 |
| IFBench | 77,0 |
| SWE-Bench Verified | 76,0 |
| OmniDocBench v1.5 | 75,8 |
| MCP Atlas (Public) | 75,5 |
| ScreenSpot Pro | 75,4 |
| DeepSearch QA | 74,6 |
| MMMU Pro | 74 |
| OSWorld-Verified | 65,9 |
| Beam128K | 65,1 |
| CI Memories — Coverage | 64,8 |
| TerminalBench 2.1 (con terminus2) | 51,7 |
| SWE-Bench Pro | 51,2 |
| WildClawBench | 47,6 |
| SkillsBench (con skills) | 44,3 |
| SciCode | 43,6 |
| Gaia2 | 43,3 |
| τ3-Banking | 23,5 |
| HLE Text (AA) | 22,0 |
| Siren AgentDojo — Attack Success Rate (menor es mejor) | 28,4 |
| CI Memories — Violation (menor es mejor) | 26,4 |
| GDPVal-AA v2 (puntuacion bruta, no porcentaje) | 953 |

Las mediciones propias del autor (Identity, Custom, Multilingual, GSM8K, MATH, AIME, Speed) figuran como "coming soon" y no estan disponibles. No se han publicado resultados verificables de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con contexto corto (~4K): aproximadamente 20 GB, lo que en la practica exige una GPU de 24 GB.
- VRAM para contexto completo de 128K: aproximadamente 21,7 GB, segun los calculos del autor (pesos Q4_K_M mas 1,625 GiB de KV cache).
- RAM en modo solo CPU con contexto corto: aproximadamente 22 GB.
- GPU recomendadas: el modelo cabe en GPUs de consumo de 24 GB (RTX 3090, RTX 4090, RTX 5090). Para mayor margen de contexto y concurrencia se recomendarian A100 40/80 GB o H100, aunque no se aportan mediciones en estas GPUs.
- Despliegue: Ollama es la via documentada (`ollama pull NJIR/viwan:1.0-30b-a3b`). Al ser un GGUF, tambien es compatible con llama.cpp y, presumiblemente, con servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` aparece en el repo), pero no se documentan configuraciones para vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card no publica mediciones de velocidad (la suite "Speed" figura como pendiente).

## Comparativa con modelos similares

No hay informacion suficiente para establecer una comparativa rigurosa: no se conoce la procedencia de los pesos, no hay evaluaciones independientes y la nomenclatura "30B-A3B" sugiere una arquitectura MoE no confirmada. Se ofrece una comparacion estructural basica con alternativas conocidas de tamano y contexto comparables.

| Modelo | Parametros | Contexto | Licencia | Formato publicado | Evaluacion independiente |
|---|---|---|---|---|---|
| VIWAN 1 - 30B-A3B | ~28B (MoE no confirmado) | 128K | Apache 2.0 | Solo GGUF Q4_K_M | No disponible |
| Qwen2.5-32B-Instruct | 32B denso | 128K | Apache 2.0 | Safetensors, GGUF | Amplia |
| Gemma 2 27B | 27B denso | 8K | Gemma license | Safetensors, GGUF | Amplia |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | Safetensors, GGUF | Amplia |

La comparacion debe tomarse con cautela: los tres modelos de referencia cuentan con model cards detalladas, procesos de entrenamiento documentados y evaluaciones de terceros, mientras que VIWAN 1 carece de todo ello. En contexto, VIWAN iguala a Qwen2.5-32B (128K) y supera a Gemma 2 y Mixtral, pero esa ventaja solo es aprovechable si la calidad del modelo se sostiene, algo que no puede verificarse con los datos disponibles.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el entrenamiento: no se especifican datos, tokens, fases de alineamiento ni procedencia de los pesos. Esto impide evaluar sesgos, contaminacion de benchmarks o cumplimiento normativo.
- Los benchmarks publicados no son verificables: incluyen metricas multimodales (CharXiv, MMMU Pro, ScreenSpot Pro) para un modelo declarado text-only, y resultados como AIME 2026 al 94,7 % o SWE-Bench Verified al 76 % son extraordinariamente altos para un modelo de este tamano y no cuentan con validacion independiente.
- Riesgo elevado de alucinacion: sin informacion sobre el dataset ni sobre el alineamiento, no hay garantias sobre la fiabilidad factual; la propia model card afirma que el modelo dice cuando no sabe algo, pero no hay evidencia que lo respalde.
- Cobertura idiomatica limitada: solo se declaran indonesio e ingles; el rendimiento en castellano es desconocido y probablemente deficiente.
- Solo se distribuye una cuantizacion Q4_K_M: no hay pesos completos ni otras precisiones en este repositorio, lo que limita la experimentacion y el ajuste fino.
- La licencia Apache 2.0 permite uso comercial, pero el autor no aporta garantias sobre la cadena de custodia de los pesos; en un despliegue en produccion conviene una auditoria legal y tecnica previa.
- El tag `endpoints_compatible` sugiere compatibilidad con la API de OpenAI, pero no se documenta el servidor ni la version empleada.
- El modelo tiene 184 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.
- La discrepancia entre "30B" en el nombre, "28 billion" en la model card y 27.854.794.240 parametros reales en safetensors debe tenerse en cuenta al planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-30b-a3b-q4-k-m
- Modelo en Ollama: `NJIR/viwan:1.0-30b-a3b` (no se proporciona URL directa en la model card)
- Paper, blog o repositorio de codigo: no disponibles en la informacion proporcionada.
