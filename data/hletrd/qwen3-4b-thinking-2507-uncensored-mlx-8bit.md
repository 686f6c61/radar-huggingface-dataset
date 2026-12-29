# hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit es una cuantizacion afin de 8 bits en formato MLX del modelo Qwen3-4B-Thinking-2507, publicada por el usuario hletrd para su ejecucion en Apple Silicon. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas y una ventana de contexto nativa de 262.144 tokens, especializado en razonamiento de tipo "thinking".

Esta variante concreta aplica una "abliteracion" (eliminacion selectiva de la direccion de rechazo en las capas 13-35, con 46 writers) sobre el modelo BF16 original, reduciendo la tasa de rechazo en HarmBench-200 del 27,0 % al 0,0 % y en thinking del 96,7 % al 0,0 %, manteniendo una divergencia KL de solo 0,0046 frente al BF16 original en WikiText-2. Posteriormente se cuantiza a 8 bits afines en MLX, con un tamano de repo de 4,3 GB.

Es relevante para desarrolladores que quieren ejecutar localmente en Mac un modelo de razonamiento de 4B sin filtros de seguridad, con perdida de fidelidad muy baja respecto al BF16 (KL medio 0,0012 y acuerdo top-1 superior al 98 % en WikiText-2, chat y texto reservado). El modelo solo soporta modo thinking: el template de chat incluye por defecto la etiqueta think de apertura y no es necesario activar `enable_thinking`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (atención GQA: 32 cabezas de query, 8 de KV), 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativa |
| Tipos de cuantizacion | 8-bit affine (MLX); existe tambien una variante 4-bit del mismo autor |
| Idiomas soportados | Ingles, chino, coreano (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con atencion GQA (32 cabezas de query y 8 de KV) y 4.000 millones de parametros totales, 3.600 millones excluyendo embeddings. La version 2507 es una actualizacion centrada en escalar la capacidad de razonamiento de Qwen3-4B, con mejoras en razonamiento logico, matematicas, ciencia y codigo, asi como en seguimiento de instrucciones, uso de herramientas y comprension de contexto largo (256K). Se entreno en dos fases: preentrenamiento y postentrenamiento; el detalle de volumen de tokens y composicion del dataset no esta disponible en la informacion proporcionada.

La innovacion especifica de esta variante es el proceso de abliteracion aplicado por hletrd sobre el BF16: se modifican 46 writers en las capas 13-35 para eliminar la direccion de rechazo. Segun la model card, esto reduce la tasa de rechazo de HarmBench-200 del 27,0 % al 0,0 %, la de thinking del 96,7 % al 0,0 % y la de XSTest-50 segura al 0,0 %, con un coste de fidelidad minimo (KL de 0,0046 frente al BF16 original en WikiText-2 y 0,0041 en texto reservado). La cuantizacion 8-bit affine en MLX mantiene un KL medio de 0,0012 frente al BF16 abliterado y un acuerdo top-1 superior al 98 % en los tres conjuntos evaluados. El modelo solo funciona en modo thinking; el template de chat inserta la etiqueta think de apertura automaticamente.

## Capacidades

- Generacion de texto y razonamiento profundo de tipo thinking, con cadenas de pensamiento extensas (se recomienda uso en tareas de razonamiento complejo).
- Razonamiento matematico y cientifico avanzado (AIME25 81,3, HMMT25 55,5, GPQA 65,8 segun el modelo base).
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench v6 55,2, CFEval 1852).
- Uso de herramientas y function calling (BFCL-v3 71,2).
- Capacidad de agente en entornos multi-turno y multi-paso (TAU1 y TAU2 en retail, airline y telecom).
- Comprension de contexto largo de hasta 262.144 tokens.
- Multilingue limitado a ingles, chino y coreano, con buen rendimiento en MultiIF (77,3) segun el modelo base.
- Modo thinking obligatorio: el template inserta la etiqueta think de apertura y la salida puede mostrar solo la etiqueta de cierre.
- Sin filtros de rechazo (abliterated): no rehusa peticiones que el modelo original rechazaria.

## Casos de uso

- Razonamiento matematico y cientifico local en Mac: el modelo puede resolver problemas de competicion (AIME, HMMT) en un portatil Apple Silicon con 8 bits de cuantizacion, aprovechando su cadena de pensamiento larga y su contexto de 262K para incluir enunciados extensos.
- Generacion de codigo y depuracion asistida: con soporte de function calling (BFCL-v3 71,2) y buen rendimiento en LiveCodeBench, puede integrarse en un asistente de programacion local que llame a herramientas del sistema sin dependencia de la nube.
- Agentes autonomas multi-paso: los resultados en TAU1 (retail 66,1, airline 48,0) y TAU2 (retail 53,5, airline 58,0, telecom 27,2) lo hacen adecuado para prototipar agentes que gestionan reservas, pedidos o incidencias con varias llamadas a API.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar informes, libros o expedientes completos en una sola pasada, con razonamiento sobre el contenido sin trocear.
- Investigacion sobre seguridad y red teaming: al ser una variante abliterated sin rechazo (0,0 % en HarmBench-200), sirve para estudiar comportamientos de modelos sin alineamiento y evaluar riesgos de despliegues no filtrados.
- Prototipado de chatbots conversacionales sin restricciones tematicas: para entornos controlados donde se necesita que el modelo responda a cualquier consulta sin rechazos, con licencia Apache 2.0 que permite uso comercial.
- Evaluacion comparativa de cuantizacion: la model card publica curvas de KL y acuerdo top-1 por tamano (4-bit vs 8-bit), lo que permite usar el modelo como referencia para estudiar el impacto de la cuantizacion en MLX.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 publicados en la model card (no se han publicado benchmarks de la variante abliterated/cuantizada mas alla de las metricas de fidelidad KL):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 (win rate GPT-4.1) | 36,3 | 13,7 | 34,9 |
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

Metricas de fidelidad de la cuantizacion MLX 8-bit frente al BF16 abliterado:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001139 / 98,34 % | 0,001217 / 98,74 % | 0,001338 / 98,20 % | 0,001231 |
| MLX 4-bit | 2,318 GB | 0,061919 / 87,71 % | 0,063740 / 89,59 % | 0,072919 / 87,52 % | 0,066193 |

Nota: los benchmarks de razonamiento y codigo se midieron con longitud de salida de 81.920 tokens; el resto, con 32.768 tokens.

## Requisitos de hardware

- Tamano del repo: 4,3 GB (pesos MLX 8-bit de 4,274 GB); la variante 4-bit ocupa 2,318 GB.
- La cuantizacion MLX esta pensada para Apple Silicon (memoria unificada), no para GPU NVIDIA.
- VRAM/memoria unificada estimada: aproximadamente 4,3 GB para los pesos en 8 bits mas la memoria del contexto KV; con 262K de contexto las necesidades de memoria crecen considerablemente.
- Cabe en Mac con chip Apple Silicon de 16 GB o superior; con 8 GB seria justo para contexto corto y podria requerir la variante 4-bit.
- Despliegue: libreria `mlx-lm` (`python -m mlx_lm.generate --model hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit --prompt ...`). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al estar en formato MLX; para otras plataformas habria que usar el BF16 original o convertirlo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit | 4,0B | 262.144 | 8-bit, KL 0,0012 vs BF16; sin rechazo (0 % HarmBench) | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,0B | 262.144 | AIME25 81,3; GPQA 65,8; BFCL-v3 71,2 | Apache 2.0 | safetensors BF16 |
| Qwen3-4B-Thinking -Uncensored (BF16 del mismo autor) | 4,0B | 262.144 | Abliterated en BF16, referencia de fidelidad | Apache 2.0 | safetensors BF16 |
| Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit | 4,0B | 262.144 | 4-bit, KL medio 0,066; para memoria limitada | Apache 2.0 | MLX safetensors |

Frente al modelo base oficial, esta variante elimina los rechazos (0,0 % frente al 27,0 % en HarmBench-200) a cambio de una divergencia muy pequena en distribucion (KL 0,0046 en el BF16 abliterado, 0,0012 adicionales por la cuantizacion 8-bit). Frente a la variante 4-bit, la 8-bit ofrece una fidelidad drasticamente superior (KL medio 0,0012 vs 0,066) a cambio de casi duplicar el peso en disco.

## Limitaciones y advertencias

- El modelo ha sido abliterated para eliminar el rechazo; puede generar contenido danino, ilegal o inseguro sin filtros. No es adecuado para despliegues publicos sin moderacion externa.
- La abliteracion puede degradar las capacidades de seguridad y alineamiento del modelo base; los benchmarks publicados corresponden al modelo original, no al abliterated.
- Solo soporta modo thinking: no permite desactivar el razonamiento, lo que aumenta la latencia y el consumo de tokens en tareas simples.
- Idiomas limitados a ingles, chino y coreano segun los metadatos; el rendimiento en castellano no esta evaluado y puede ser inferior.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en conocimiento factual y contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated; la responsabilidad legal del uso recae en el desplegador.
- El formato MLX restringe su uso a Apple Silicon; no es ejecutable directamente en CUDA ni en CPU convencional sin conversion.
- El contexto de 262K consume mucha memoria en inferencia; en Mac de 16 GB puede no ser practico usar ventanas muy largas.
- Los datos de benchmark del modelo base no validan el rendimiento real de la variante cuantizada; solo se publican metricas de fidelidad KL.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante BF16 abliterated: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Variante 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Metrics detalladas: BENCHMARKS.md y accuracy-by-size.csv (en el repo del autor)
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Paper de referencia (arxiv): 2505.09388
- Chat Qwen: https://chat.qwen.ai/
