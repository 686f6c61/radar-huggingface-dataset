# Keanualfahd/Kanata-S2-8B

## Resumen

Kanata S2-8B es un ajuste fino (fine-tuning) del modelo Qwen3-8B desarrollado por K-Ai (Kortex AI), orientado especificamente a tool calling, resolucion de problemas en multiples pasos y generacion de codigo en indonesio, japones e ingles. Se trata de la segunda iteracion de la familia Kanata, que sustituye el IBM Granite 4.1 3B Base de la primera version por un Qwen3-8B post-entrenado, con el objetivo de mejorar la validez del formato de llamada a herramientas, especialmente en japones.

El modelo parte de los 8.190.735.360 parametros de Qwen3-8B y se entrena mediante QLoRA (4 bits NF4, r=16, alpha=32) sobre todas las proyecciones de atencion y MLP, con un total de 2.400 muestras cuidadosamente auditadas, deduplicadas y verificadas contra fugas entre splits. El entrenamiento se realizo en una unica NVIDIA T4 (16 GB) en Google Colab durante 71,1 minutos y 150 pasos de optimizador, con una longitud de contexto de 1024 tokens.

Su relevancia actual radica en que aborda un nicho concreto: modelos pequenos (8B) con capacidad agentica multilingue (indonesio, japones, ingles) y soporte nativo del formato de tool calling de Qwen3/Hermes, bajo licencia Apache 2.0. No obstante, el propio autor advierte que no es un modelo de proposito general y que el comportamiento en contexto largo no fue ajustado ni evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado a 1024 tokens; el modelo base soporta contextos mayores, pero no se ajusto ni evaluo el comportamiento en contexto largo |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; pesos publicados en 16-bit (safetensors); cuantizaciones GGUF/AWQ/GPTQ no disponibles en la informacion |
| Idiomas soportados | Indonesio (id), japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-8B post-entrenado, un transformer decoder-only de 8.190 millones de parametros. Se eligio el checkpoint post-entrenado (y no Qwen3-8B-Base) porque los tokens especiales de chat y tool calling del modelo base no estaban entrenados, lo que impedia que un LoRA sobre atencion/MLP emitiera llamadas a herramientas de forma fiable. El ajuste se realizo con QLoRA en 4 bits NF4, con rango LoRA 16 y alpha 32, aplicado a todas las proyecciones de atencion y MLP, y posteriormente fusionado a 16 bits para la publicacion.

El conjunto de entrenamiento consta de 2.400 muestras seleccionadas mediante puntuacion de calidad por modulo y presupuesto de tokens, con sobremuestreo deliberado de indonesio y japones. Las fuentes incluyen NousResearch/hermes-function-calling-v1 (configuraciones en ingles), datos sinteticos generados por K-Ai en id/ja/en, m-a-p/CodeFeedback-Filtered-Instruction, ise-uiuc/Magicoder-OSS-Instruct-75K, kunishou/databricks-dolly-15k-ja y FreedomIntelligence/alpaca-gpt4-indonesian, ademas de datos de identidad. Todas las fuentes fueron validadas por esquema, las llamadas a herramientas se parsearon y reserializaron a JSON canonico, se eliminaron duplicados exactos y cercanos, y los splits se asignaron por hash del primer prompt de usuario, con cero solapamientos verificados. El entrenamiento se ejecuto en una sola T4 durante 71,1 minutos, 150 pasos de optimizador y una pasada sobre el subconjunto curado.

## Capacidades

- Generacion de texto conversacional en indonesio, japones e ingles.
- Tool calling y function calling con el formato nativo de Qwen3/Hermes (etiquetas tool_call), incluyendo seleccion de herramienta entre distractores y generacion de argumentos JSON validos.
- Solicitud de argumentos requeridos faltantes antes de ejecutar una llamada.
- Respuesta directa cuando no se necesita ninguna herramienta.
- Interpretacion de resultados devueltos por herramientas y recuperacion ante errores de las mismas.
- Generacion de codigo y resolucion de instrucciones de programacion (entrenado con CodeFeedback y Magicoder).
- Razonamiento en multiples pasos orientado a tareas agenticas.
- Modo thinking desactivable mediante el parametro enable_thinking del chat template (heredado de Qwen3).
- Capacidades multilingues limitadas a los tres idiomas entrenados; no se garantiza cobertura de otros idiomas.

## Casos de uso

- Agentes de atencion al cliente en indonesio o japones: el modelo puede seleccionar entre herramientas de consulta (estado de pedido, cambio de direccion, devoluciones) y emitir argumentos JSON validos, integrándose en un runtime de agente que ejecute las llamadas y devuelva resultados en mensajes tool.
- Automatizacion de soporte tecnico multi-turno: gracias al entrenamiento en interpretacion de resultados de herramientas y recuperacion de errores, puede gestionar conversaciones donde una primera llamada falla y es necesario reintentar con parametros corregidos.
- Asistente de programacion en produccion: con las capacidades de codigo heredadas de Qwen3-8B y reforzadas con CodeFeedback y Magicoder, puede integrarse en pipelines de CI/CD para generar parches, explicar errores de compilacion o proponer tests, invocando herramientas de ejecucion de comandos.
- Orquestacion de flujos agenticos con multiples herramientas: seleccion entre funciones distractoras y serializacion canonica de argumentos lo hacen adecuado para entornos con catalogos amplios de herramientas donde la precision del formato es critica.
- Localizacion de asistentes para el sudeste asiatico y Japon: al cubrir indonesio, japones e ingles en un mismo modelo, simplifica despliegues regionales que de otro modo requeririan varios modelos especializados.
- Prototipado rapido en hardware modesto: al ser un modelo de 8B con licencia Apache 2.0 y pesos en safetensors, puede desplegarse en una unica GPU de 16 GB en cuantizacion de 4 bits para pruebas de concepto de agentes antes de escalar a modelos mayores.
- Investigacion sobre formatos de tool calling: su dataset auditado y su evaluacion de regresion publica lo convierten en una referencia util para estudiar como el ajuste fino afecta la validez del formato de llamada en distintos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona una comprobacion de regresion sobre benchmarks publicos y una suite interna de tool calling, pero no proporciona cifras concretas (MMLU, HumanEval, GSM8K ni equivalentes). El autor indica explicitamente que discute en la seccion de benchmarks si el ajuste fino mejora al modelo base, sin que se hayan reproducido aqui los valores.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 16,4 GB de pesos, por lo que se recomienda al menos 20-24 GB de VRAM para margen de activaciones y cache KV.
- VRAM estimada en cuantizacion 4 bits (si se generan pesos GGUF/AWQ, no publicados): en torno a 5-6 GB de pesos, viable en GPUs de consumo con 8 GB o mas.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para precision 16 bits; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en GPUs de 8 GB o mas; en 16 bits requiere 24 GB o mas (RTX 3090/4090).
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (etiqueta text-generation-inference en el repo), vLLM, llama.cpp y Ollama previa conversion a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizo en una T4, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanata S2-8B | 8,19B | Entrenado a 1024 tokens (base con contexto mayor) | Tool calling y codigo en id/ja/en | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8,19B | Contexto nativo de Qwen3-8B (no detallado en la informacion) | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| Kanata S1-3B | 3B (base IBM Granite 4.1 3B) | No disponible | Primer experimento agentico | No disponible en la informacion | Hugging Face |

Frente a Qwen3-8B, Kanata S2-8B anade especializacion en tool calling y cobertura reforzada de indonesio y japones, a costa de perder generalidad y de no haber ajustado contexto largo. Frente a Kanata S1-3B, duplica aproximadamente el tamano, usa un base post-entrenado con tokens de tool calling ya entrenados y sustituye el formato experimental por el nativo de Qwen3/Hermes. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estos modelos.

## Limitaciones y advertencias

- No es un modelo de proposito general: el autor recomienda usar K-Oss-9-Mini para asistencia general.
- Riesgo de alucinacion inherente a los modelos de 8B y acentuado por el ajuste con datos sinteticos en id/ja/en.
- El contexto de entrenamiento fue de solo 1024 tokens; el comportamiento en ventanas largas no se ajusto ni evaluo, por lo que no se debe asumir estabilidad mas alla de ese rango.
- Cobertura linguistica limitada a indonesio, japones e ingles; el rendimiento en otros idiomas no esta garantizado.
- El modelo solo genera llamadas a herramientas; no las ejecuta. Requiere un runtime de agente que ejecute las funciones y devuelva resultados en mensajes tool.
- Dataset de entrenamiento pequeno (2.400 muestras) y en parte sintetico, lo que puede limitar la generalizacion frente a modelos con ajuste a mayor escala.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3-8B y los de los datasets utilizados (Hermes, CodeFeedback, Magicoder, dolly-ja, alpaca-gpt4-indonesian).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (por ejemplo, dolly-ja es CC-BY-SA-3.0) antes de redistribuir derivados.
- El repositorio tiene un volumen de descargas bajo (281) y un solo like en el momento de la consulta, lo que sugiere poca validacion externa.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, por lo que el despliegue en GPUs de consumo requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Keanualfahd/Kanata-S2-8B
- Adaptador LoRA: https://huggingface.co/Keanualfahd/Kanata-S2-8B-LoRA
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Kanata S1-3B (iteracion anterior): https://huggingface.co/K-Ai-Official/Kanata-S1-3B
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset m-a-p/CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset ise-uiuc/Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset kunishou/databricks-dolly-15k-ja: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- Dataset FreedomIntelligence/alpaca-gpt4-indonesian: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-indonesian
