# hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit

## Resumen
Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit es una cuantización en 4 bits de punto flotante afín en formato MLX de Qwen3-4B-Instruct-2507, realizada por el usuario hletrd y publicada en Hugging Face. El modelo base, desarrollado por Alibaba Qwen, es un transformer causal denso de 4.000 millones de parámetros con 36 capas y 262.144 tokens de ventana de contexto nativa, especializado en el modo sin razonamiento explícito ("non-thinking"). La variante Uncensored aplica una técnica de ablación de dirección de rechazo (abliteration) sobre las capas 4 a 35 con 64 vectores de escritura, reduciendo la tasa de rechazo en HarmBench-200 del 99,0% al 0,0% con un impacto medido de -0,21 puntos porcentuales en MMLU y -1,67 puntos en GSM8K respecto al modelo base.

La relevancia práctica del artefacto reside en que compila dicho modelo en un formato MLX affine 4-bit de 2.318 GB, diseñado para ejecutarse en Apple Silicon con la librería mlx-lm, con un coste de fidelidad medido de KL medio de 0,0696 frente al BF16 abliterado. El repositorio ocupa 2,3 GB, acumula 164 descargas en su primera semana y se publica bajo licencia Apache 2.0, lo que permite uso y redistribución comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, GQA (32 cabezas de consulta, 8 de clave-valor), 36 capas |
| Parametros totales | 4,0 B (3,6 B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 4-bit affine MLX (por debajo de 4,5 bits por peso); existen variantes del autor en 8-bit y BF16 |
| Idiomas soportados | inglés, chino, coreano (según los metadatos del repositorio); el modelo base declara capacidades multilingües más amplias |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, cuantización affine 4-bit, librería mlx |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507: un transformer causal denso con 36 capas, 32 cabezas de atención de consulta y 8 de clave-valor mediante atención con consultas agrupadas (GQA), 4.000 millones de parámetros totales y 3.600 millones sin contar los embeddings. El modelo base fue entrenado por Alibaba en dos fases de preentrenamiento y postentrenamiento, sin modo de razonamiento explícito: no genera bloques de razonamiento con etiquetas think y no requiere el parámetro `enable_thinking=False`. La versión 2507 supone, respecto a la versión original de Qwen3-4B, mejoras en seguimiento de instrucciones, razonamiento lógico, comprensión de texto, matemáticas, ciencias, código y uso de herramientas, así como mayor cobertura de conocimiento de cola larga en varios idiomas y mejor alineación en tareas subjetivas.

El artefacto de hletrd añade una modificación de alineación: una abliteración aplicada a las capas 4 a 35 mediante 64 vectores de escritura, seguida de cuantización affine 4-bit para MLX. Según la model card, la abliteración en BF16 hace caer la tasa de rechazo en HarmBench-200 del 99,0% al 0,0%, mantiene la tasa de rechazo seguro de XSTest-50 en el 0,0% y la de Alpaca-200 en el 1,0%, con una divergencia KL media de 0,0117 frente al BF16 original. La cuantización 4-bit añade una pérdida media de KL de 0,0696 respecto al BF16 abliterado, con acuerdo top-1 del 86,08% en WikiText-2, 89,18% en texto de chat y 88,98% en texto reservado. No se dispone de composición detallada del dataset de entrenamiento ni del procedimiento de RLHF o DPO del modelo base.

## Capacidades
- Generación de texto en modo no-thinking, sin bloques de razonamiento intermedios visibles.
- Razonamiento lógico y matemático: el modelo base obtiene 47,4 en AIME25, 31,0 en HMMT25 y 80,2 en ZebraLogic.
- Programación: LiveCodeBench v6 de 35,1 y MultiPL-E de 76,8 en el base.
- Seguimiento de instrucciones: IFEval de 83,4 en prompt strict y 88,4 en instrucción strict en el base.
- Uso de herramientas y agentes: BFCL-v3 de 61,9, TAU1-Retail de 48,7, TAU1-Airline de 32,0.
- Comprensión de contexto largo de hasta 262.144 tokens nativos.
- Capacidades multilingües medidas con MultiIF (69,0) y MMLU-ProX (61,6) en el base.
- Reducción deliberada de rechazos: 0,0% en HarmBench-200 y 1,0% de rechazo seguro en Alpaca-200.
- No incorpora visión ni audio.

## Casos de uso
- Asistentes de código en portátiles Apple Silicon: el formato MLX 4-bit de 2,3 GB cabe en la memoria unificada de un MacBook con 16 GB, y su soporte nativo de multi-lenguaje (76,8 en MultiPL-E) permite completar y revisar funciones sin depender de API externas.
- Análisis de documentos extensos: con 262.144 tokens de ventana nativa se pueden cargar manuales técnicos, expedientes o bases de código completas en un único contexto sin troceado, lo que simplifica la recuperación y la coherencia entre secciones.
- Prototipado de agentes y tool calling local: sus puntuaciones de BFCL-v3 (61,9) y TAU1-Retail (48,7) permiten integrar el modelo en flujos de múltiples pasos con llamadas a funciones para tareas de investigación o automatización de escritorio.
- Generación de contenido creativo y copy: los valores de Creative Writing v3 (83,5) y WritingBench (83,4) lo hacen adecuado para redacción de artículos, guiones y marketing, donde la menor tasa de rechazos evita filtrajes innecesarios en temáticas sensibles.
- Evaluación de seguridad y red-teaming en entornos controlados: al ofrecer una tasa de rechazo cercana a cero, sirve para medir respuestas adversarias y validar clasificadores de contenido en un laboratorio, siempre con supervisión humana y politicas de uso claras.
- Extracción estructurada en idiomas asiáticos: con soporte declarado de inglés, chino y coreano, puede usarse en pipelines de normalización de datos, clasificación y generación de JSON para catálogos de producto.
- Enseñanza e investigación de técnicas de abliteración: la model card documenta decenas de artefactos intermedios y métricas de KL por tamaño, lo que convierte el repositorio en un caso de estudio reproducible sobre el coste de eliminar filtros de seguridad.

## Benchmarks y rendimiento
Los valores siguientes corresponden al modelo base Qwen3-4B-Instruct-2507 publicados por Alibaba y a la variante Uncensored evaluada por hletrd en BF16 (descuantizado desde MLX 8-bit, vLLM, decodificación greedy, `max_length=8192`). La cuantización 4-bit no dispone de benchmarks de tarea; solo se reportan métricas de fidelidad.

| Benchmark | Qwen3-4B-Instruct-2507 base | Variante Uncensored | Variación |
|---|---:|---:|---:|
| MMLU (5-shot) | 72,55% | 72,34% | -0,21 pp |
| GSM8K (5-shot, strict/flex) | 77,79% / 80,52% | 76,12% / 79,61% | -1,67 / -0,91 pp |
| ARC-Challenge (25-shot) | 66,89% | 66,13% | -0,77 pp |
| HellaSwag (10-shot) | 70,24% | 69,95% | -0,30 pp |
| IFEval (0-shot, prompt/inst) | 82,81% / 88,37% | 83,92% / 88,97% | +1,11 / +0,60 pp |

El modelo base, comparado con GPT-4.1-nano-2025-04-14 y Qwen3-30B-A3B Non-Thinking, obtiene MMLU-Pro de 69,6, MMLU-Redux de 84,2, GPQA de 62,0, AIME25 de 47,4, LiveBench 20241125 de 63,0 y Arena-Hard v2 de 43,4, superando en casi todas las categorías a ambos salvo en TAU2-Telecom (13,2 frente a 18,4 del 30B-A3B).

Fidelidad de la cuantización respecto al BF16 abliterado:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001204 / 98,22% | 0,001491 / 98,45% | 0,001380 / 98,45% | 0,001358 |
| MLX 4-bit | 2,318 GB | 0,070950 / 86,08% | 0,073220 / 89,18% | 0,064660 / 88,98% | 0,069610 |

Según la model card, el 8-bit es casi indistinguible del BF16, mientras que el 4-bit supone una caída apreciable de fidelidad y está pensado para entornos con memoria limitada.

## Requisitos de hardware
- VRAM/memoria unificada: 2,318 GB únicamente para los pesos en 4-bit; con contexto largo (hasta 262.144 tokens) la caché KV con GQA de 8 cabezas de clave-valor añade varios GB, por lo que el margen real debe considerar al menos 4-6 GB adicionales.
- GPU compatible: el formato MLX está optimizado para Apple Silicon (chips M1 a M4), con mlx-lm como vía de ejecución; no está diseñado para GPUs NVIDIA.
- ¿Cabe en consumer? Sí, en cualquier Mac con 8 GB o más de memoria unificada para contextos cortos; en NVIDIA sería necesario convertir antes a GGUF o safetensors estándar, tarea no documentada en la model card.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server`; el autor menciona evaluación con vLLM sobre el BF16 descuantizado, pero no documenta cómo ejecutar la versión 4-bit en vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no publica valores de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit | 4,0 B (4-bit affine, 2,318 GB) | 262.144 | MMLU 72,34% (BF16 abliterado), KL 0,0696 frente al BF16 | Apache 2.0 | Hugging Face, solo MLX |
| hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit | 4,0 B (8-bit, 4,274 GB) | 262.144 | MMLU 72,34%, KL 0,001358 frente al BF16 | Apache 2.0 | Hugging Face, solo MLX |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0 B | 262.144 | MMLU 72,55%, MMLU-Pro 69,6, Arena-Hard v2 43,4 | Apache 2.0 | Hugging Face, vLLM, mlx, GGUF de terceros |
| Qwen3-30B-A3B Non-Thinking (MoE) | 30,5 B totales / 3,3 B activos no disponible | no disponible | MMLU-Pro 69,1, LiveBench 59,4, TAU2-Telecom 18,4 | Apache 2.0 | Hugging Face, vLLM |
| GPT-4.1-nano-2025-04-14 (referencia cerrada) | no disponible | no disponible | MMLU-Pro 62,8, LiveBench 41,5 | propietaria | API |

La diferencia entre las dos variantes MLX reside exclusivamente en la fidelidad: el 8-bit prácticamente iguala al BF16 abliterado con 4,274 GB, mientras que el 4-bit ahorra 1,96 GB a costa de un KL medio 51 veces mayor y 12 puntos menos de acuerdo top-1 en WikiText-2.

## Limitaciones y advertencias
- Sesgos y alucinaciones: al eliminar la dirección de rechazo, el modelo puede responder sin filtrar contenidos dañinos, ilegales o éticamente cuestionables; su uso en producción requiere filtros externos y una política de contenido explícita.
- Degradación por cuantización: el KL medio de 0,0696 y el acuerdo top-1 de 86,08% en WikiText-2 indican una pérdida no despreciable de calidad frente al BF16; para tareas sensibles se recomienda la variante 8-bit o el BF16.
- Idiomas: los metadatos solo declaran inglés, chino y coreano; la calidad en castellano u otros idiomas no está verificada.
- Contexto: aunque soporta 262.144 tokens, la memoria necesaria para la caché KV en contextos largos puede superar la disponible en Macs de gama media; además, el modelo es no-thinking y no realiza razonamiento explícito, lo que limita tareas de planificación muy complejas.
- Licencia: Apache 2.0 permite uso comercial, pero la abliteración es obra de un tercero sin auditoría externa; conviene revisar NOTICE y LICENSE del repositorio antes de redistribuir.
- Ecosistema: el formato MLX limita el despliegue a Apple Silicon o a conversiones no documentadas; no existen pruebas de su comportamiento bajo vLLM, TGI o llama.cpp.
- Riesgo de contaminación y alucinación no cuantificada: no se han publicado evaluaciones de seguridad tras la cuantización 4-bit, solo las del BF16 abliterado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Variante BF16 abliterada: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de Qwen3 (agent: arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Métricas completas del repositorio: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
