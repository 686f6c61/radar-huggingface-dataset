# laravi/Muse-Glimmer-1.5-30B-Uncensored-MLX

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX es una cuantización de 4 bits en formato MLX del modelo multimodal Meta Muse Glimmer 1.5 (30B), publicada por el usuario laravi. Se trata de un modelo de tipo imagen-texto-a-texto (pipeline `image-text-to-text`) obtenido a partir de los pesos BF16 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, a los que se ha aplicado una ablación de rechazos (abliteration con proyección triple post-norm), seguida de un proceso de recuperación con ORPO y, posteriormente, una cuantización afín MLX de 4 bits con un coste efectivo de 5,243 bits por peso (bpw). El JSON de la model card no especifica ni el número de parámetros totales ni la longitud de contexto; el identificador indica "30B", pero el recuento de parámetros no está verificado y las especificaciones no deben inferirse a partir del nombre. La torre de visión (ViT-G/14) se conserva íntegramente en precisión `bfloat16`, sin alteraciones durante la ablación. El modelo está pensado para ejecutarse en Macs con Apple Silicon (M1 a M4 Pro, Max y Ultra) mediante `mlx-vlm` o LM Studio, con etiquetas que apuntan a Macs de 24, 32, 48, 64 y 128 GB o más. Su relevancia actual radica en ofrecer un build multimodal local sin filtros de rechazo, con cuantización nativa para Apple Silicon, y en incluir métricas declaradas sobre fidelidad de la ablación y tasa de rechazo. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto-a-texto, con torre de visión ViT-G/14 en `bfloat16` y modelo de lenguaje cuantizado en MLX 4 bits; no se detalla en la model card si el LM es transformer denso o MoE |
| Parámetros totales | No disponible (el identificador indica "30B", pero el recuento no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Cuantización afín MLX de 4 bits, 5,243 bpw efectivos; la torre de visión se mantiene en BF16. La familia GGUF asociada (otro repositorio) ofrece `IQ2_M` (9,17 GiB) hasta `Q8_0` (27,58 GiB) |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato `mlx`, librería `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base, Meta Muse Glimmer 1.5 30B, tiene configuración multimodal: combina una torre de visión ViT-G/14 con un modelo de lenguaje. En esta versión, la torre de visión se conserva íntegramente en `bfloat16`, mientras que el modelo de lenguaje se cuantifica en 4 bits con el formato afín de MLX, con un tamaño efectivo de 5,243 bits por peso. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni qué mecanismos de alineación se emplearon en el modelo base original; los tags mencionan `tool-calling` y `agentic-coding` como capacidades.

La innovación destacable de esta versión es el proceso de abliteración. El autor describe una ablación con proyección triple post-norm sobre los pesos BF16 del modelo base, con una divergencia KL por token de 0,0090 frente al modelo base. Posteriormente se aplica ORPO para recuperar capacidades y finalmente se cuantiza con `mlx-vlm`. El repositorio mide 19,5 GB, lo que corresponde al conjunto de pesos cuantizados del LM junto con la torre de visión en BF16. La model card menciona también un "Glimmer OS v3" y launchers en un repositorio de GitHub propio, pero esos detalles no están documentados en la información disponible más allá de los enlaces.

## Capacidades

- Generación de texto en inglés y chino, con soporte de conversación multi-turno (`conversational`).
- Comprensión de imagen y texto (`image-text-to-text`): análisis de capturas de pantalla, facturas y otros documentos visuales, según los ejemplos de la model card.
- Tool calling y function calling, etiquetados como `tool-calling` y `agentic-coding`.
- Razonamiento orientado a agentes y codificación agéntica, según los tags del autor.
- Modalidad "omni" y "multimodal" según los tags; la model card no detalla entradas de audio.
- Comportamiento sin rechazos: el autor declara 0 rechazos en un conjunto de 40 prompts (métrica no verificada).
- Ejecución en Apple Silicon mediante `mlx-vlm` (CLI) y LM Studio con runtime MLX, con visión activada automáticamente.
- No se declara explícitamente un modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Asistente local de código en Mac Apple Silicon: el modelo se carga con `mlx-vlm` y el tag `agentic-coding` indica aptitud para generación de código y tareas de agente; su ejecución local evita depender de APIs externas y mantiene la privacidad del código.
- Análisis de facturas y documentos escaneados: el ejemplo de la model card muestra extracción de líneas de una factura y verificación de subtotales, gracias a la torre de visión ViT-G/14 preservada en BF16.
- Automatización de flujos con tool calling: el modelo puede invocar funciones dentro de agentes locales, integrado con launchers y configuraciones de OpenCode proporcionados en el repositorio de GitHub del autor.
- Procesamiento de capturas de pantalla y documentación visual: útil para desarrolladores que necesitan describir, resumir o extraer datos de interfaces y capturas en escritorio.
- Investigación sobre alineación y abliteration: la model card publica métricas de fidelidad (KLD 0,0090 frente al base) y tasa de rechazo (0/40), lo que facilita estudiar cómo la ablación afecta a un modelo multimodal de 30B.
- Chat multi-turno en inglés y chino en LM Studio: la carga directa con el runtime MLX en macOS permite uso conversacional local en equipos de escritorio.
- Prototipado de pipelines multimodales en laboratorio: la cuantización de 4 bits reduce la barrera de memoria para experimentar con un modelo 30B en Macs de 24 GB o más, según la recomendación del autor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, tal como aparecen en el `model-index`):

| Tarea | Conjunto de datos | Métrica | Valor |
|---|---|---|---|
| Refusal Ablation Fidelity (BF16 Parent) | Tri-Projected Post-Norm Abliteration KLD (`custom/abliteration-eval`) | Divergencia KL por token frente al base | 0,0090 |
| Refusal Rate Evaluation (40-Prompt Benchmark) | 40-Prompt Abliteration & Compliance Suite (`custom/abliteration-40`) | Tasa de rechazo ("Real Refusals") | 0,0 (0/40) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. Las métricas anteriores evalúan únicamente la fidelidad y la tasa de rechazo de la ablación, no el rendimiento general del modelo.

## Requisitos de hardware

- VRAM/unificada recomendada por el autor: Macs Apple Silicon con 24 GB, 32 GB, 48 GB, 64 GB o 128 GB y más (M1/M2/M3/M4 Pro, Max y Ultra).
- Tamaño del repositorio: 19,5 GB; conviene disponer de al menos esa cantidad de memoria unificada libre para cargar los pesos, más margen para el contexto y las imágenes.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta (M4 Pro/Max/Ultra); no hay soporte declarado para GPU NVIDIA o AMD en este repositorio (el autor remite a una suite GGUF separada para esas plataformas y para Macs de 16 GB).
- Opciones de despliegue: `mlx-vlm` (CLI y librería) y LM Studio con runtime MLX en macOS Apple Silicon.
- Latencia y throughput: no disponible.
- La suite GGUF equivalente del mismo autor ofrece niveles desde `IQ2_M` (9,17 GiB) hasta `Q8_0` (27,58 GiB) para entornos con menos memoria o GPU no Apple.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX (este) | 30B (no verificado) | No disponible | Sin benchmarks estándar; KLD 0,0090 y 0/40 rechazos declarados | Apache 2.0 | Hugging Face, formato MLX |
| Meta Muse Glimmer 1.5 30B (modelo base) | 30B (no verificado) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-IsoPhysics-GGUF | 30B (no verificado) | No disponible | Mismo proceso de ablación, según el autor | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF | 30B (no verificado) | No disponible | No disponible | Apache 2.0 | Hugging Face |

No hay datos suficientes en la información proporcionada para comparar con modelos de otras familias en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo "uncensored" con ablación de rechazos: el autor declara 0 rechazos en 40 prompts, pero la métrica no está verificada; en producción puede generar contenido sensible o inapropiado sin los filtros de seguridad del modelo base.
- La ablación puede degradar capacidades no medidas: solo se reporta KLD frente al base (0,0090), sin benchmarks de razonamiento, código o visión que confirmen la retención de calidad.
- Riesgo de alucinación no evaluado: no hay benchmarks en la información disponible.
- Solo cubre inglés y chino; no se declara soporte de español.
- La longitud de contexto no está documentada, lo que dificulta dimensionar conversaciones o documentos largos.
- Ejecución restringida a Apple Silicon con MLX en este repositorio; para otras plataformas hay que recurrir a la suite GGUF del mismo autor.
- Licencia Apache 2.0 declarada, pero la ablación modificó los pesos respecto al modelo base; conviene revisar las condiciones del modelo original antes de uso comercial.
- El recuento de parámetros no está verificado; no deben tomarse "30B" ni el tamaño del repositorio como base para planificar memoria sin pruebas reales.
- Las métricas del modelo están marcadas como `verified: false` por el propio autor, por lo que requieren validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laravi/Muse-Glimmer-1.5-30B-Uncensored-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Suite GGUF IsoPhysics: https://huggingface.co/laravi/Muse-Glimmer-1.5-30B-Uncensored-IsoPhysics-GGUF
- Índice de cuantizaciones IQ2_M para Mac de 16 GB: https://huggingface.co/laravi/Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF
- Repositorio de GitHub (launchers, configuración de OpenCode y benchmarks): https://github.com/lucky0612/muse-glimmer-1.5-16gb-mac
- Colección de Hugging Face (16 GB a 192 GB Apple Silicon): https://huggingface.co/collections/laravi/16-gb-apple-silicon-abliterated-uncensored-muse-glimmer-6b2aaf05b432f49de27af4af
- Especificaciones legibles por máquina: https://raw.githubusercontent.com/lucky0612/muse-glimmer-1.5-16gb-mac/main/llms.txt y https://raw.githubusercontent.com/lucky0612/muse-glimmer-1.5-16gb-mac/main/llms-full.txt
- Guía para agentes: https://raw.githubusercontent.com/lucky0612/muse-glimmer-1.5-16gb-mac/main/AGENTS.md
