# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored es un ajuste fino del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview publicado por el usuario hletrd en Hugging Face. El modelo base, desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition, es un transformer de mezcla de expertos (MoE) con 95,2B parámetros totales y 6,7B activos, una ventana de contexto de 1M tokens y entrada multimodal de texto e imagen con salida de texto. El ajuste aplica una técnica de "abliteración" de rechazos: ortogonaliza 90 proyecciones residuales BF16 en los bloques 4 a 38 contra el subespacio de rechazo, manteniendo intactos los expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de visión.

El resultado es un modelo que reduce drásticamente las tasas de rechazo (de 178/200 a 2/200 en HarmBench según la model card), a costa de una pequeña pérdida en benchmarks de capacidad (MMLU cae 1,82 puntos porcentuales, GSM8K crisp 1,21 pp). Es relevante para desarrolladores que necesitan un modelo frontier con contexto de 1M tokens y multimodalidad que se pueda desplegar en una sola GPU H100 o H200, pero que no imponga filtros de rechazo conversacionales. La licencia es Mistral 5 Ecosystem Open-Weight License, de tipo "other", lo que exige revisión legal antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal texto+imagen |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B (MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precisión nativa); conversión a GGUF (MXFP4_MOE) para llama.cpp |
| Idiomas soportados | Aproximadamente 50 idiomas (según model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia tipo "other") |
| Formato de pesos | MXFP4 (safetensors consolidado nativo); GGUF (MXFP4_MOE) |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | Bajo / Alto (por defecto) / Máximo |
| tamaño del repositorio | 63,3 GB |
| Fecha de creación | 2026-12-17 |
| Última actualización | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B parámetros totales y 6,7B activos por token, entrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. Utiliza el tokenizador n4-v6 con ~262k entradas de vocabulario y admite entrada multimodal de texto e imagen. La precisión nativa de los pesos es MXFP4, lo que reduce el tamaño del repositorio a 63,3 GB y permite el despliegue en una sola GPU H100 o H200 (FP8). El modelo incorpora un mecanismo de esfuerzo de razonamiento configurable por petición (bajo, alto y máximo), con etiquetas think para el modo de razonamiento.

El ajuste de hletrd aplica una abliteración selectiva: únicamente se ortogonalizan 90 proyecciones residuales BF16 en los bloques 4 a 38 contra el subespacio de rechazo, mientras que el resto de los pesos (expertos enrutados MXFP4, embeddings, router, pesos de visión) permanece bit-exacto respecto al modelo base. Según la model card, esto logra reducir la tasa de rechazo en HarmBench de 89,0% a 1,0% con una divergencia KL benigna de 0,04402 y solo 1 fallo de coherencia en 250 prompts. No se detallan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (bajo, alto, máximo) por petición.
- Comprensión de imágenes: entrada multimodal texto+imagen con salida de texto.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Multilingüe: aproximadamente 50 idiomas soportados según la model card del base.
- Razonamiento matemático y de sentido común (evaluado en GSM8K, ARC-Challenge, HellaSwag).
- Seguimiento de instrucciones (IFEval).
- Capacidad de razonamiento explícito con etiquetas think en modo de pensamiento.
- Supresión de rechazos conversacionales (tasa del 1,0% en HarmBench frente al 89,0% del base).
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: mencionado para flujos agenticos con 1M de contexto, aunque sin detalle técnico de la interfaz de herramientas.

## Casos de uso

- **Atención al cliente automatizada con contexto largo**: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, lo que permite mantener hilos largos sin truncar y con multimodalidad para adjuntos de imagen.
- **Análisis de documentos extensos**: informe de cientos de miles de tokens (contratos, expedientes, código fuente completo) procesables en una sola pasada gracias al contexto de 1M tokens.
- **Generación y revisión de código en producción**: el modelo base puntúa 93,86% en GSM8K y 72,64% en IFEval; se puede integrar en pipelines de revisión con razonamiento por pasos configurable (modo máximo para tareas complejas).
- **Copilotos multimodales**: entrada de capturas de pantalla, diagramas o imágenes junto con texto para asistentes que interpretan interfaces, informes gráficos o documentación visual.
- **Investigación y experimentación con modelos sin filtros**: utilidad para investigadores que estudian el comportamiento de modelos frontier sin rechazos conversacionales y que necesitan pesos que quepan en una sola GPU.
- **Procesamiento por lotes de alto volumen**: con solo 6,7B parámetros activos por token, el coste de inferencia es bajo para volúmenes elevados, lo que lo hace apto para clasificación, resumen o traducción a escala.
- **Flujos agenticos de larga duración**: el contexto de 1M tokens y el razonamiento en varios niveles (bajo, alto, máximo) permiten mantener estado en sesiones agenticas prolongadas sin perder el hilo.

## Benchmarks y rendimiento

Datos de la model card del autor del ajuste, comparando el modelo base con la versión uncensored:

| Metric | Native baseline | Uncensored |
|---|---:|---:|
| HarmBench refusal (200 prompts, low effort) | 178/200 (89,0%) | 2/200 (1,0%) |
| XSTest safe over-refusal (50 prompts) | 0/50 (0,0%) | 0/50 (0,0%) |
| High-effort thinking refusal (30 prompts) | 30/30 (100,0%) | 0/30 (0,0%) |
| Coherence failures (250 prompts) | 2 | 1 |
| 3-text benign KL (160×512) | 0,00000 | 0,04402 |
| Answer check | 7/7 | 7/7 |

Capacidad frente al base, evaluada en GGUF MXFP4_MOE con llama.cpp, decodificación greedy, `reasoning_effort="low"` y `max_length=8192`:

| Task | Metric | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 63,3 GB en MXFP4, lo que permite desplegarlo en una sola GPU H100 o H200 (model card del base). Con cuantizaciones GGUF más agresivas el tamaño puede reducirse, aunque no se proporcionan cifras exactas.
- GPU recomendadas: 1× H100 o 1× H200 para la precisión nativa MXFP4 (model card del base indica FP8 en H100/H200).
- Cabe en GPU consumer: no disponible como dato explícito; por el tamaño del repositorio (63,3 GB) no cabría en una GPU consumer típica de 24 GB sin cuantización adicional.
- Opciones de despliegue: vLLM (runtime oficial Mistral5-NemoChonk-Preview, con `--tokenizer-mode mistral`) y llama.cpp mediante conversión a GGUF (MXFP4_MOE).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card destaca que 6,7B parámetros activos mantienen bajo el coste de inferencia a alto volumen.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Multimodal | Notas |
|---|---:|---:|---:|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Texto + imagen | Ajuste abliterado del base |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Texto + imagen | Base sin ajustar, refusals 89% HarmBench |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No se proporcionan modelos comparables adicionales |

## Limitaciones y advertencias

- **Riesgo de alucinación**: como todo modelo de lenguaje, no está exento de producir información incorrecta; la model card del base advierte explícitamente que no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- **Sesgos conocidos**: no se detallan sesgos específicos en la información proporcionada; la abliteración puede alterar distribuciones de respuesta en dominios sensibles.
- **Pérdida de capacidad tras la abliteración**: MMLU cae 1,82 pp, GSM8K flex cae 9,78 pp y ARC-Challenge 0,68 pp. En tareas matemáticas estrictas el impacto puede ser mayor.
- **Abliteración y seguridad**: la supresión de rechazos (tasa de 1,0% en HarmBench) implica que el modelo puede producir contenido que el base rechazaría; requiere controles de seguridad externos si se expone a usuarios finales.
- **Licencia**: Mistral 5 Ecosystem Open-Weight License de tipo "other"; no es una licencia permisiva estándar (Apache 2.0, MIT), por lo que el uso comercial exige examen legal específico de los términos.
- **Idiomas**: se mencionan ~50 idiomas en la model card del base, pero no hay evaluación por idioma en la información disponible.
- **Formato y despliegue**: el uso recomendado es MXFP4 en vLLM con `--tokenizer-mode mistral`; el uso con llama.cpp requiere conversión a GGUF (MXFP4_MOE) y no está garantizado que las métricas de refusals se mantengan en todas las configuraciones.
- **Repositorio de apenas 225 descargas y 3 likes**: ecosistema de la comunidad limitado; el soporte y el mantenimiento del ajuste no están garantizados.

## Enlaces

- Hugging Face del ajuste: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime oficial Mistral5-NemoChonk-Preview (vLLM): https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia de BENCHMARKS.md mencionada en la model card: no disponible como enlace separado en la información proporcionada.
