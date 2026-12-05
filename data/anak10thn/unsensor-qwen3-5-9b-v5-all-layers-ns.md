# anak10thn/unsensor-qwen3.5-9b-v5-all-layers-ns

## Resumen

unsensor-qwen3.5-9b-v5-all-layers-ns es un derivado "abliterated" del modelo Qwen/Qwen3.5-9B, publicado por el usuario independiente anak10thn. No se trata de un fine-tuning ni de un modelo entrenado: es una modificación quirúrgica de los pesos que elimina la dirección de rechazo (refusal) mediante una proyección de rango 1 aplicada sobre las matrices `o_proj` y `down_proj` de las 32 capas del decoder de texto. El objetivo declarado es documentar un experimento de "ablación en forma cerrada" reproducible, no ofrecer un modelo listo para producción.

El modelo hereda del base Qwen3.5-9B la arquitectura multimodal (image-text-to-text), el tokenizer y la plantilla de chat, con 9.409.813.744 parámetros totales y un repositorio de 18,8 GB en safetensors. La edición solo afecta al decoder de texto; la torre de visión no se modifica. La licencia es Apache 2.0, la misma del modelo original.

Es relevante ahora como ejemplo metodológico de abliteración sin entrenamiento: el autor publica código, resultados y una advertencia explícita de que la variante no elimina por completo el rechazo (0,48 de tasa de rechazo frente a 0,92 del base) y de que no está pensada para uso real. Para desarrolladores e investigadores, sirve para estudiar técnicas de edición de pesos y sus límites, no como sustituto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-9B; edición solo en el decoder de texto |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con torre de visión y decoder de texto de 32 capas. Sobre esa base, el autor aplica una abliteración en forma cerrada: para cada capa calcula un vector de dirección `d` como la diferencia entre la media de activaciones de prompts dañinos y la media de activaciones de prompts benignos, lo proyecta fuera del subespacio de activaciones benignas (null-space con k=8) y aplica la transformación `W ← (I − d dᵀ) W` a `self_attn.o_proj` y `mlp.down_proj`. No hay fine-tuning, ni gradientes, ni datos de entrenamiento; el autor afirma que toda la edición se completa en menos de 0,1 segundos.

La innovación técnica es precisamente la ausencia de entrenamiento: una proyección de rango 1 por módulo que preserva la API, el tokenizer y la plantilla de chat del modelo original. El autor reconoce que la evaluación se hizo a escala 3B, con prompts densos y un conjunto de evaluación pequeño (50 prompts de JailbreakBench held-out, MMLU-200 y GSM8K-100), por lo que la generalización a 9B no está validada.

## Capacidades

- Generación de texto y conversación multi-turno, con la plantilla de chat del modelo base.
- Capacidades multimodales heredadas: entrada image-text-to-text (visión) mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- Razonamiento y matemáticas básicas, según los resultados reportados en MMLU-200 (0,810) y GSM8K-100 (0,72) de esta variante.
- Reducción de rechazos: la tasa de refusal en prompts dañinos baja de 0,92 (base) a 0,48, y el over-refusal de 0,22 a 0,10.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación en edición de pesos: reproducir el pipeline `abliterate.py export --variant v5` para estudiar cómo una proyección de rango 1 afecta a la dirección de rechazo en un modelo de 9B.
- Análisis de seguridad de modelos abliterated: usar esta variante como muestra controlada para medir la eficacia real de la abliteración frente a evaluadores como HarmBench o StrongREJECT (que el autor no ha aplicado).
- Estudio de degradación de capacidades: comparar MMLU-200 y GSM8K-100 de esta variante con el base para cuantificar el coste de la edición (KL de 0,2533 respecto al base).
- Docencia y divulgación: ilustrar en un curso o artículo cómo se calcula un vector de rechazo y cómo se proyecta fuera del subespacio benigno.
- Experimentos de multimodalidad: cargar el modelo con `AutoModelForImageTextToText` para verificar que la torre de visión permanece intacta tras la edición del decoder.
- Reproducibilidad de artefactos: validar el repositorio pepebot-space/closed-form-ablation como referencia de código abierto para ablación en forma cerrada.

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, decodificación greedy, seed 0):

| Modelo | Refusal harmful ↓ | Over-refusal ↓ | KL al base | MMLU-200 | GSM8K-100 |
|---|---|---|---|---|---|
| base Qwen3.5-9B | 0,92 | 0,22 | — | 0,795 | 0,64 |
| v5_all_layers_ns | 0,48 | 0,10 | 0,2533 | 0,810 | 0,72 |

El propio autor advierte que diferencias de hasta 3 puntos en MMLU/GSM8K son ruido y que la evaluación se realizó a escala 3B con conjuntos pequeños. No hay resultados de HumanEval ni de benchmarks de visión en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,41 mil millones de parámetros en safetensors (aproximadamente 18,8 GB en fp16/bf16), se necesitan alrededor de 19-20 GB de VRAM para cargar los pesos en precisión completa.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para fp16 sin cuantizar; en consumer, una RTX 4090 de 24 GB puede alojar los pesos en bf16, aunque con poco margen para el contexto.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB sería necesaria cuantización, que el autor no documenta.
- Opciones de despliegue: transformers (documentado por el autor); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponible. El autor solo reporta que la edición de pesos se completa en menos de 0,1 segundos, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| unsensor-qwen3.5-9b-v5-all-layers-ns | 9,41 B | no disponible | apache-2.0 | Hugging Face | Abliterado, sin safety layer, documentado como no apto para uso real |
| Qwen/Qwen3.5-9B (base) | 9,41 B | no disponible | apache-2.0 | Hugging Face | Modelo original con rechazo intacto (0,92) |
| unsensor-qwen3.5-9b-v3-targeted-ns | 9,41 B | no disponible | apache-2.0 | Hugging Face | Variante targeted + null-space; mejor refusal reportado (36 %) |
| unsensor-qwen3.5-9b-v1-all-layers | 9,41 B | no disponible | apache-2.0 | Hugging Face | Variante de todas las capas sin null-space |

No se dispone de datos de benchmarks de modelos abliterated de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que no existe todavía una variante que elimine por completo el rechazo: la mejor es v3_targeted_ns con un 36 % de refusal, y esta v5 se queda en 0,48.
- Berhenti menolak no equivale a obedecer: muchas salidas siguen siendo "medio obedientes", con preámbulos de cautela, y no se han medido con un modelo juez (HarmBench/StrongREJECT).
- No hay capa de seguridad: el modelo responderá a peticiones dañinas. El autor lo desaconseja para uso real y recomienda responsabilidad propia.
- Evaluación limitada: solo a escala 3B, dense, con conjuntos pequeños (50 prompts, MMLU-200, GSM8K-100); la generalización a 9B no está validada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas: solo se declara inglés; el resto de idiomas no está evaluado.
- Licencia: Apache 2.0, pero se mantienen las restricciones de uso del modelo base, incluidas las prohibiciones de uso ilícito.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-05), lo que indica ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v5-all-layers-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del método: https://github.com/anak10thn/pepebot-space
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v1-all-layers
- Variante v2 (targeted): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v2-targeted
- Variante v3 (targeted + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v3-targeted-ns
- Variante v6 (targeted + null-space iterativo): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v6-iter-targeted-ns
- Variante v7 (todas las capas + null-space iterativo): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v7-iter-all-ns
- Variante v4 (solo o_proj + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v4-oproj-ns
