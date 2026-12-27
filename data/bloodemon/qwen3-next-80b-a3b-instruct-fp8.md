# bloodemon/Qwen3-Next-80B-A3B-Instruct-FP8

## Resumen

Qwen3-Next-80B-A3B-Instruct-FP8 es la version cuantizada en FP8 del modelo instructivo Qwen3-Next-80B-A3B-Instruct, desarrollado por el equipo Qwen de Alibaba. Se trata de un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) con 81.324.862.720 parametros totales (80B, de los cuales solo ~3B se activan por token) y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens. Su arquitectura hibrida combina Gated DeltaNet (atencion lineal) con Gated Attention, lo que permite modelar contextos ultra-largos con un coste computacional muy reducido.

Este checkpoint concreto, publicado por el usuario bloodemon, aplica una cuantizacion FP8 de grano fino con tamano de bloque 128 sobre el modelo original en bfloat16. El objetivo es reducir el espacio de almacenamiento y acelerar la inferencia manteniendo un comportamiento cercano al del modelo base. El repositorio ocupa 82,1 GB y esta pensado para despliegues en produccion con frameworks como sglang o vLLM.

La relevancia actual del modelo radica en su relacion eficiencia-rendimiento: segun el autor, el modelo Instruct iguala en ciertos benchmarks a Qwen3-235B-A22B-Instruct-2507 mientras mantiene una tasa de activacion de solo ~3B parametros, lo que se traduce en un throughput muy superior para contextos de mas de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet + Gated Attention, con Mixture-of-Experts de alta dispersion y Multi-Token Prediction (MTP) |
| Parametros totales | 81.324.862.720 (~80B) |
| Parametros activos | ~3B |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | FP8 de grano fino (fine-grained fp8) con tamano de bloque 128; checkpoint derivado de un modelo bfloat16 |
| Idiomas soportados | no disponible (la model card original reporta evaluaciones multilingues como MMLU-ProX, INCLUDE y PolyMATH, pero no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensionalidad oculta | 2048 |
| Numero de capas | 48 (layout hibrido: 12 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE))) |
| Gated Attention | 16 cabezas Q, 2 cabezas KV, dimension de cabeza 256, dimension RoPE 64 |
| Gated DeltaNet | 32 cabezas de atencion lineal para V, 16 para QK, dimension de cabeza 128 |
| Mixture-of-Experts | 512 expertos, 10 activados, 1 compartido, dimension intermedia 512 |
| Parametros no-embedding | 79B |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer causal hibrida en la que la atencion estandar se sustituye por una combinacion de Gated DeltaNet (atencion lineal con compuertas) y Gated Attention. El layout se organiza en 48 capas siguiendo el patron 12 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)). Las capas MoE presentan una dispersion muy alta: 512 expertos en total, de los cuales solo 10 se activan mas 1 compartido, con dimension intermedia de 512 y dimension oculta de 2048. Esta configuracion reduce drasticamente los FLOPs por token manteniendo la capacidad del modelo.

El entrenamiento consta de preentrenamiento sobre 15 billones (15T) de tokens seguido de post-entrenamiento. El modelo incorpora Multi-Token Prediction (MTP), que mejora el rendimiento de preentrenamiento y acelera la inferencia. Ademas, incluye tecnicas de estabilizacion como layer norm con centrado en cero y decaimiento de pesos (zero-centered and weight-decayed layernorm). La version FP8 aplica cuantizacion fine-grained fp8 con bloque 128; los resultados de benchmarks reportados se obtuvieron con el modelo original en bfloat16 antes de la cuantizacion. Este checkpoint solo soporta modo instruct (no-thinking) y no genera bloques de etiquetas think en su salida.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y conocimiento avanzado: evaluado en MMLU-Pro, GPQA, SuperGPQA, AIME25 y HMMT25.
- Generacion de codigo y resolucion de problemas de programacion: LiveCodeBench v6, MultiPL-E y Aider-Polyglot.
- Razonamiento matematico, incluyendo matematicas multilingues (PolyMATH).
- Capacidades de agente y tool calling/function calling: evaluado en BFCL-v3 y en los entornos TAU1 y TAU2 (Retail, Airline, Telecom).
- Manejo de contexto ultra-largo: ventana nativa de 262.144 tokens, extensible a 1.010.000 tokens.
- Capacidades multilingues: evaluado en MultiIF, MMLU-ProX, INCLUDE y PolyMATH.
- Alineacion y seguimiento de instrucciones: IFEval, Arena-Hard v2 y Creative Writing v3.
- Modo instruct (no-thinking): no genera etiquetas think en la salida.

## Casos de uso

- Atencion al cliente automatizada multi-turno: la ventana nativa de 262.144 tokens permite mantener el historial completo de conversaciones extensas con multiples interacciones y documentacion adjunta, sin truncar el contexto.
- Analisis de documentos largos en produccion: informes extensos, contratos o codigo de varios repositorios pueden procesarse en una sola llamada gracias a la extension hasta 1M tokens y a la eficiencia de la atencion hibrida.
- Agentes con tool calling: el modelo obtiene puntuaciones competitivas en BFCL-v3 (70.3) y TAU1-Airline (44.0), por lo que es adecuado para orquestar llamadas a APIs y flujos multi-paso en entornos de retail, aerolineas o telecomunicaciones.
- Generacion de codigo integrada en pipelines de desarrollo: con soporte para tool calling y buenos resultados en Aider-Polyglot (49.8) y LiveCodeBench v6 (56.6), puede usarse para asistencia de codigo y automatizacion en los flujos de integracion.
- Razonamiento y resolucion de problemas matematicos: evaluado en AIME25 (69.5) y HMMT25 (54.1), apto para plataformas educativas o de analisis cuantitativo.
- Documentacion y redaccion creativa asistida: puntuaciones de 85.3 en Creative Writing v3 y 87.3 en WritingBench permiten usarlo para generacion de contenido correcto y seguimiento de instrucciones (IFEval 87.6).
- Despliegue con vLLM o sglang en entornos de produccion: el checkpoint FP8 esta pensado para reducir el uso de memoria y acelerar la inferencia en servidores compatibles con estas herramientas.
- Traduccion y procesamiento multilingue: los resultados en MMLU-ProX (76.7) e INCLUDE (78.9) lo hacen util para tareas multilingues, aunque la model card no detalla la lista exacta de idiomas.

## Benchmarks y rendimiento

Los resultados corresponden al modelo original en bfloat16 previo a la cuantizacion FP8, segun indica la model card.

| Benchmark | Qwen3-30B-A3B-Instruct-2507 | Qwen3-32B Non-Thinking | Qwen3-235B-A22B-Instruct-2507 | Qwen3-Next-80B-A3B-Instruct |
|---|---|---|---|---|
| MMLU-Pro | 78.4 | 71.9 | 83.0 | 80.6 |
| MMLU-Redux | 89.3 | 85.7 | 93.1 | 90.9 |
| GPQA | 70.4 | 54.6 | 77.5 | 72.9 |
| SuperGPQA | 53.4 | 43.2 | 62.6 | 58.8 |
| AIME25 | 61.3 | 20.2 | 70.3 | 69.5 |
| HMMT25 | 43.0 | 9.8 | 55.4 | 54.1 |
| LiveBench 20241125 | 69.0 | 59.8 | 75.4 | 75.8 |
| LiveCodeBench v6 | 43.2 | 29.1 | 51.8 | 56.6 |
| MultiPL-E | 83.8 | 76.9 | 87.9 | 87.8 |
| Aider-Polyglot | 35.6 | 40.0 | 57.3 | 49.8 |
| IFEval | 84.7 | 83.2 | 88.7 | 87.6 |
| Arena-Hard v2 | 69.0 | 34.1 | 79.2 | 82.7 |
| Creative Writing v3 | 86.0 | 78.3 | 87.5 | 85.3 |
| WritingBench | 85.5 | 75.4 | 85.2 | 87.3 |
| BFCL-v3 | 65.1 | 63.0 | 70.9 | 70.3 |
| TAU1-Retail | 59.1 | 40.1 | 71.3 | 60.9 |
| TAU1-Airline | 40.0 | 17.0 | 44.0 | 44.0 |
| TAU2-Retail | 57.0 | 48.8 | 74.6 | 57.3 |
| TAU2-Airline | 38.0 | 24.0 | 50.0 | 45.5 |
| TAU2-Telecom | 12.3 | 24.6 | 32.5 | 13.2 |
| MultiIF | 67.9 | 70.7 | 77.5 | 75.8 |
| MMLU-ProX | 72.0 | 69.3 | 79.4 | 76.7 |
| INCLUDE | 71.9 | 70.9 | 79.5 | 78.9 |
| PolyMATH | 43.1 | 22.5 | 50.2 | 45.9 |

Arena-Hard v2 se reporta como tasa de victoria evaluada por GPT-4.1. Segun el autor, el modelo base supera a Qwen3-32B-Base con un 10 % del coste de entrenamiento y 10 veces mas throughput para contextos por encima de 32K tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: alrededor de 81 GB solo para los pesos (mas de 40.000 millones de parametros efectivos en FP8 con overhead), por lo que se requiere hardware con capacidad de memoria agregada en ese rango o superior.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) como minimo para cargar los pesos en una sola GPU; con mayor margen para cache KV y contexto largo se recomienda H200 o multiples aceleradores.
- GPU consumer: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en configuraciones de menor memoria; se necesita al menos un entorno con memoria en el rango de decenas de GB y soporte de FP8.
- Opciones de despliegue: el autor indica compatibilidad con sglang y vLLM mediante una API compatible con OpenAI; al ser un checkpoint nativo de transformers con pesos safetensors, tambien es desplegable con las herramientas estandar del ecosistema.
- Latencia y throughput estimados: no disponible el dato concreto; la model card afirma 10 veces mas throughput para contextos superiores a 32K tokens en comparacion con Qwen3-32B-Base (en la variante base).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento destacado | Licencia |
|---|---|---|---|---|
| Qwen3-Next-80B-A3B-Instruct (este) | 80B / ~3B | 262K nativo, hasta 1,01M | LiveCodeBench v6 56.6, Arena-Hard v2 82.7, AIME25 69.5 | Apache 2.0 |
| Qwen3-235B-A22B-Instruct-2507 | 235B / 22B | no disponible en la informacion | Lider en la mayoria de benchmarks de la tabla (MMLU-Pro 83.0, GPQA 77.5, AIME25 70.3) | Apache 2.0 |
| Qwen3-30B-A3B-Instruct-2507 | 30B / ~3B | no disponible en la informacion | MMLU-Pro 78.4, AIME25 61.3 | Apache 2.0 |
| Qwen3-32B Non-Thinking | 32B denso | no disponible en la informacion | MMLU-Pro 71.9, AIME25 20.2 | Apache 2.0 |

La comparativa con las alternativas de la propia familia Qwen muestra que el modelo ocupa un punto intermedio: supera al 30B-A3B y al 32B denso en conocimiento, razonamiento y codigo, y se acerca al 235B-A22B en tareas selectas (LiveBench 75.8, Arena-Hard v2 82.7, LiveCodeBench v6 56.6), a cambio de un mayor consumo de memoria total que el 30B-A3B.

## Limitaciones y advertencias

- Sesgos: no hay informacion especifica sobre sesgos en la model card; como modelo preentrenado en 15T tokens, es probable que herede sesgos de los datos de entrenamiento, que no se detallan.
- Riesgo de alucinacion: los resultados de conocimiento (MMLU-Pro 80.6, GPQA 72.9) indican que puede generar afirmaciones incorrectas, especialmente en dominios especializados o contextos muy largos.
- Limitaciones de idioma: la lista de idiomas soportados no esta disponible en la informacion proporcionada; aunque hay evaluaciones multilingues, no se garantiza un rendimiento uniforme fuera de los idiomas mayoritarios.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE enlazado en el repositorio.
- Cuantizacion: este checkpoint es FP8 (bloque 128) derivado del bfloat16 original; los benchmarks reportados corresponden al modelo sin cuantizar, por lo que el rendimiento real puede diferir.
- Modo limited: el modelo solo soporta modo instruct y no genera etiquetas think, lo que limita el razonamiento explicito con cadena de pensamiento.
- Desfase de resultados: el modelo tiene descargas y likes a cero y se creo recientemente (2026-12-26); la model card pide ademas verificar el `quantization_config` en `config.json` antes de usarlo en produccion.
- Requisitos de memoria elevados: con 82,1 GB en el repositorio y ~81 GB de pesos, no es viable en GPUs de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bloodemon/Qwen3-Next-80B-A3B-Instruct-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Licencia (referenciada en la model card): https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct-FP8/blob/main/LICENSE
- Blog Qwen3-Next: https://qwen.ai/blog?id=4074cca80393150c248e508aa62983f9cb7d27cd&from=research.latest-advancements-list
- Qwen Chat: https://chat.qwen.ai/
- Papers citados en los tags: arxiv:2309.00071, arxiv:2404.06654, arxiv:2505.09388, arxiv:2501.15383
