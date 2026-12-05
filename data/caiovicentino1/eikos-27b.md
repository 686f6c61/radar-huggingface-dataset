# caiovicentino1/Eikos-27B

## Resumen

Eikos-27B es un modelo de decisión tipada ("typed decisions") desarrollado por caiovicentino1, un fine-tune LoRA de Qwen3.8-27B orientado a responder preguntas cerradas sobre un estado dado en un único forward pass, devolviendo una distribución de probabilidad calibrada sobre un conjunto acotado de opciones en lugar de texto libre. Está especializado en finanzas globales, trading y trade finance: aplicación de reglas y políticas (límites de orden, márgenes, bandas de precio, KYC/AML, créditos documentales, Incoterms, IVA/GST), sentimiento financiero a nivel de entidad y verificación de respuestas sobre tablas financieras.

El modelo no predice precios ni genera texto en el momento de la decisión: lee únicamente los logits del siguiente token sobre las letras de las opciones (A–Z, AA, AB, …), aplica un softmax con temperatura fija y expone la distribución completa junto con un valor de confianza que permite abstenerse por debajo de un umbral. Con 27.781.427.952 parámetros y un checkpoint autocontenido en el layout oficial de Qwen, se despliega con vLLM, PyTorch/transformers o Apple Silicon vía MLX/MPS, sin adaptadores ni API externa.

Es relevante ahora porque propone un patrón distinto al de los LLM generativos para automatización de cumplimiento normativo y decisiones auditables: salida estructurada, calibración explícita y coste de inferencia de un solo paso. El modelo se entrenó en inglés y portugués, dejando el español completamente fuera del entrenamiento como prueba zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Gated DeltaNet) heredado de Qwen3.8-27B; fine-tune LoRA rank 64, una época |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en el servicio vLLM de referencia (`--max-model-len 16384`, configurable con `MAX_MODEL_LEN`); dossiers de entrenamiento de 6k–12k tokens |
| Tipos de cuantizacion | FP8 e INT4 para GPU; MLX 4-bit para Apple Silicon (el 27B solo en 4-bit) |
| Idiomas soportados | en, pt (español excluido del entrenamiento, evaluado zero-shot) |
| Licencia | MIT |
| Formato de pesos | safetensors (layout oficial de Qwen), librería transformers |

## Arquitectura y entrenamiento

Eikos-27B parte de Qwen3.8-27B, un transformer híbrido con capas Gated DeltaNet, y se obtiene mediante un único fine-tune LoRA de rango 64 durante una época sobre el dataset `caiovicentino1/eikos-decisions`. El entrenamiento es una destilación desde un profesor fuerte (GLM-5.3-Flash con esfuerzo de razonamiento máximo) sobre cuatro fuentes: ítems de decisión generados y etiquetados a ciegas, ítems programáticos exactos, reglas composicionales y dossiers de contexto largo de 6k a 12k tokens. A diferencia de Eikos-4B, el 27B no incluye el objetivo de vista EN↔PT.

Las señales de entrenamiento son dos y ambas se desactivan en inferencia: entropía cruzada suave contra las probabilidades del profesor con permutación del orden de las opciones, y una pérdida auxiliar sobre la justificación corta del ítem (escrita junto al ítem, explicando la respuesta gold). En el momento de la decisión el modelo solo lee los logits de las letras de opción: un softmax con temperatura fija (T = 1 por defecto) produce la distribución, con hasta 160 opciones leídas en un mismo forward pass (`max_one_pass` en `decision_config.json`) y más mediante un torneo cuya ronda final es un solo paso. El prompt sigue el formato SemIf (estado, criterio y opciones letradas).

## Capacidades

- Decisión tipada con probabilidad calibrada: tipos `noul`/`boolean` (sí/no con probabilidad), `choice` (una entre N opciones) y `score` (niveles ordinales).
- Aplicación de reglas, políticas y rulebooks a un caso: límites de orden, margen, wash sales, bandas de precio, límites de pago, KYC/AML, políticas de préstamo, créditos documentales, mapeo de etapas de Incoterms, IVA/GST.
- Sentimiento financiero a nivel de entidad y verificación de respuestas sobre tablas financieras.
- Comprobaciones temporales y numéricas sobre el estado proporcionado.
- Lectura de imágenes zero-shot (serve v1.3): capturas de pantalla, gráficos, documentos y fotos a través del codificador visual del modelo base, con la misma lectura de un solo paso en builds GPU con vLLM.
- Salida de distribución completa más valor de confianza, con abstención por umbral.
- Soporte de contexto largo con prefix caching para muchas preguntas sobre el mismo estado y para sesiones de agente.
- API HTTP compatible con TypeSafe (`/v1/systemone`).
- No soporta generación de texto libre en el momento de la decisión ni predicción de precios.

## Casos de uso

- Cumplimiento de límites de orden en trading: el modelo recibe el ticket, el patrimonio y la regla aplicable (por ejemplo, "una orden no puede superar el 50% del patrimonio sin aprobación escrita") y devuelve la probabilidad de que la orden cumpla, permitiendo bloquear en automático por debajo de un umbral de confianza.
- KYC/AML y políticas de préstamo: clasificación booleana o de elección sobre expedientes con múltiples campos, con la distribución completa como registro auditable de la decisión.
- Créditos documentales y trade finance: mapeo de etapas de Incoterms y verificación de condiciones documentales contra un rulebook, con contexto de hasta 16k tokens para dossiers completos.
- Verificación de respuestas sobre tablas financieras: comprobaciones numéricas y temporales de cifras extraídas de estados financieros, usando el tipo `boolean` con probabilidad para marcar discrepancias.
- Sentimiento financiero a nivel de entidad: clasificación ordinal (`score`) de tono por entidad en noticias o informes, agregable después por cartera.
- Enrutado y triaje en pipelines de agentes: uso como "System-1" que resuelve decisiones cerradas en un solo paso y delega al LLM generativo solo los casos con baja confianza, reduciendo coste y latencia.
- Lectura de documentos escaneados: capturas, gráficos y fotos procesadas por el codificador visual con la misma lectura de opciones, útil para extraer decisiones sobre pantallas de terminal o PDFs renderizados.

## Benchmarks y rendimiento

La model card referencia JevBench (precisión en casos difíciles y error con al menos 90% de confianza y contexto largo) frente a Jev y Laya, pero los resultados numéricos no están incluidos en la información disponible. Las ejecuciones oficiales de JevBench están solicitadas para Eikos-27B-FP8 (issue 117) y Eikos-4B (issue 116), y las realizan los organizadores.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, el checkpoint de 27.781 millones de parámetros ocupa aproximadamente 55,6 GB, por lo que la inferencia requiere GPUs de 80–96 GB; los builds FP8 e INT4 reducen el requisito, y el build MLX 4-bit está pensado para Apple Silicon.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs de 96 GB para el build bf16; el servicio vLLM de referencia asume una sola GPU de 80–96 GB con `--max-num-seqs 64` (cada petición en vuelo ocupa un bloque de caché híbrida).
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; solo sería viable con cuantizaciones agresivas no documentadas en la información disponible.
- Despliegue: vLLM ≥ 0.30.0 (obligatorio; versiones anteriores dan respuestas incorrectas al batchear peticiones largas en esta arquitectura híbrida, con caídas de 3–6 puntos), PyTorch/transformers, MLX o MPS en Apple Silicon, y el servidor `serve.py` con API TypeSafe.
- Flags de vLLM necesarios: `--enable-prefix-caching --mamba-cache-mode align`, `--logprobs-mode processed_logprobs --max-logprobs 600`, `--dtype bfloat16`, `--max-model-len 16384`.
- Latencia y throughput: no disponibles; la lectura de hasta 160 opciones en un solo forward pass y el prefix caching para estados compartidos son las optimizaciones documentadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eikos-27B | 27,8B | 16.384 tokens (servicio) | Decisión tipada calibrada, finanzas | MIT | Hugging Face, 134 descargas |
| Eikos-4B | no disponible | no disponible | Misma tarea, menor tamaño; demo en Spaces | MIT (según repo del autor) | Hugging Face Spaces |
| Qwen3.8-27B (base) | 27B (aprox.) | no disponible | LLM generativo multimodal | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada. La comparación con Jev y Laya aparece mencionada en la gráfica de la model card, pero sin cifras accesibles.

## Limitaciones y advertencias

- No predice precios: solo aplica reglas a los hechos que recibe; usarlo como señal de mercado sería un uso indebido.
- No genera texto en el momento de la decisión; requiere un prompt estructurado en formato SemIf y opciones letradas.
- Idiomas: entrenado solo en inglés y portugués; el español es una prueba zero-shot, por lo que su rendimiento en castellano no está garantizado.
- Riesgo de alucinación en la aplicación de reglas: la calibración permite abstenerse, pero la distribución de probabilidad no elimina errores en casos ambiguos o fuera de distribución.
- Dependencia crítica de la versión de vLLM: por debajo de 0.30.0 se han medido caídas de 3–6 puntos en ítems largos con documento compartido; hay que fijar la versión en producción.
- El flag `inference: false` en la model card indica que la inferencia no está habilitada en el endpoint alojado de Hugging Face; hay que desplegarlo por cuenta propia.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.8-27B puede tener sus propias condiciones que conviene revisar.
- El modelo solo tiene 134 descargas y 41 likes, con creación en septiembre de 2026: ecosistema y validación externa todavía limitados.
- Los benchmarks propios del autor no están publicados con cifras en la información disponible; las ejecuciones oficiales de JevBench están pendientes.

## Enlaces

- Hugging Face: https://huggingface.co/caiovicentino1/Eikos-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/caiovicentino1/eikos-decisions
- Demo de Eikos-4B en Spaces: https://huggingface.co/spaces/caiovicentino1/eikos-4b-typed-decisions-demo
- Repositorio de código: https://github.com/caiovicentino/eikos
- Issue JevBench para Eikos-27B-FP8: https://github.com/fstandhartinger/jevbench/issues/117
- Issue JevBench para Eikos-4B: https://github.com/fstandhartinger/jevbench/issues/116
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
