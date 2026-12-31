# jun-axi-2024/xiaoyi-searchjev-27b-A4

## Resumen

xiaoyi-searchjev-27b-A4 es un modelo de decisión sobre texto desarrollado por jun-axi-2024, distribuido en formato BF16 y diseñado para ejecutarse en una única GPU. Se trata de un ajuste sobre los modelos base jun-axi-2024/xiaoyi-searchjev-27b-v1 y fastino/GLiDE-27B, con arquitectura de tipo qwen3_5 según los metadatos del Hub y 27.356.728.560 parámetros totales.

A diferencia de un modelo generativo convencional, su propósito es puntuar directamente un conjunto de opciones candidatas dadas junto con un contexto y una pregunta, sin producir texto libre ni explicaciones. Esta orientación lo hace adecuado para tareas de selección: enrutamiento de herramientas, clasificación de intenciones y elección entre respuestas predefinidas.

Su relevancia actual radica en que combina una arquitectura de atención completa bidireccional, una reutilización de capas intermedias que eleva el número de visitas a 88 sin duplicar pesos y un procedimiento de lectura en FP32 sobre la cabeza de salida, lo que permite un pipeline de inferencia determinista y acotado en coste de memoria. La model card reporta una puntuación de 73.95 en Decision Index Public 0.3 (79.98 en bruto) sobre 140.178 peticiones puntuables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 64 capas, atención completa bidireccional y reutilización de capas intermedias (tipo qwen3_5 según metadatos del Hub) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada como ventana única; parámetros de inferencia: fork_token_budget 32000, max_branch_tokens 131072, max_request_tokens 262144 |
| Tipos de cuantizacion | BF16 con lectura en FP32 (no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | fastino-community-license (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El decoder consta de 64 capas con un patrón de ejecución no uniforme: las capas 0–23 se ejecutan una vez, las capas 24–47 se ejecutan dos veces compartiendo pesos y las capas 48–63 una vez, lo que suma 88 visitas de capa por petición. Tras cada pasada por el bloque intermedio, un coeficiente aprendido controla cuánto del update se propaga, y la segunda pasada parte de la representación ya actualizada. Este mecanismo incrementa el cómputo efectivo sin almacenar una copia adicional del bloque.

Las capas de atención completa emplean una máscara bidireccional, de modo que un pasaje anterior del prompt puede atender a una opción candidata situada más adelante. El contexto, la pregunta y las respuestas candidatas se introducen en un único prompt. En la fase de salida, las opciones se mapean a etiquetas cortas y el estado oculto final puntúa las filas correspondientes de la cabeza de salida en FP32; la ruta normal de inferencia omite la proyección completa sobre el vocabulario y no genera explicaciones en texto libre. La model card menciona verificaciones de robustez al reordenar candidatos, de reejecución individual cuando las dos puntuaciones más altas difieren en menos de 0.15 logits, y de transferencia entre habilidades familiares y tareas con reglas nuevas. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Selección entre opciones candidatas: puntúa directamente las alternativas proporcionadas y devuelve probabilidades mapeadas a las opciones originales.
- Decisión con contexto largo: la atención bidireccional permite comparar restricciones del usuario con descripciones de herramientas o pasajes situados después en el prompt.
- Enrutamiento de herramientas y selección de función: la model card cita explícitamente el caso de elegir una herramienta comparando las restricciones del usuario con cada descripción.
- Clasificación de intenciones y etiquetado: las etiquetas cortas actúan como clases puntuables.
- Evaluación de respuestas candidatas: útil para ranking o selección entre respuestas ya generadas por otro modelo.
- Sin generación de texto libre: la ruta de inferencia normal no produce explicaciones.
- Soporte de agentes multi-paso: no disponible como capacidad documentada; el modelo actúa como un único paso de decisión.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio y modo de razonamiento explícito: no disponibles.

## Casos de uso

- Enrutamiento de herramientas en un agente: el modelo recibe las restricciones del usuario y la lista de herramientas disponibles, y devuelve la herramienta seleccionada con su probabilidad. Es adecuado porque evita generar texto libre y acota la decisión a las opciones suministradas.
- Clasificación de tickets de soporte: se pasan el texto del ticket y las categorías como opciones, y el modelo puntúa cada etiqueta. La máscara bidireccional permite que el contexto del ticket influya en etiquetas definidas al final del prompt.
- Selección de respuesta en un pipeline de generación: un modelo generativo produce varias candidatas y xiaoyi-searchjev-27b-A4 elige la mejor, con margen de 0.15 logits para reejecución individual en caso de empate.
- Filtrado de prompts y moderación por criterios: se presentan criterios de política como candidatos y el modelo decide el que aplica al contenido evaluado.
- Desambiguación de consultas de búsqueda: en un sistema de recuperación, se ofrecen interpretaciones alternativas de la consulta y el modelo elige la más coherente con el contexto.
- Decisión en lote offline: el worker incluido agrupa entradas por longitud con un tope de lote de 16, presupuesto de 16384 tokens y ventana de 192, lo que permite procesar grandes volúmenes de clasificaciones por lotes.
- Verificación de reglas en tareas estructuradas: la model card reporta mejora en tareas con reglas nuevas respecto a la versión anterior, lo que lo hace apto para evaluaciones donde las reglas cambian.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Decision Index Public 0.3 | 73.95 | Puntuación pública |
| Decision Index Public 0.3 (raw) | 79.98 | Puntuación en bruto |
| Peticiones puntuables | 140.178 | Peticiones exitosas en la evaluación pública |
| Held-out vs. versión anterior | Mejora en reglas nuevas; descenso leve en habilidades familiares de fuentes nuevas | Comparación interna no publicada en detalle |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Peso en disco: el repositorio ocupa 54,7 GB en safetensors BF16.
- VRAM estimada: al menos del orden del tamaño en BF16 más activaciones y caché; la model card no publica una cifra exacta. No se documentan variantes cuantizadas que reduzcan la huella.
- GPU recomendadas: la evaluación pública se ejecutó con 8 GPUs H200, cargando el modelo completo en cada una y procesando 8 particiones independientes.
- GPU de consumo: no disponible; la documentación solo describe ejecución en una única GPU de datacenter.
- Despliegue: el autor distribuye QevEngine con el snapshot local y el kit "pinned Decision Index" del repositorio apolinario/decision-index (commit 25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d).
- Entorno de referencia: torch 2.7.1+cu128, transformers 5.17.0 y fla 0.5.2.
- Configuración de inferencia: fork_mode=auto, fork_token_budget=32000, max_branch_tokens=131072, max_request_tokens=262144, debias=1, cuda_graphs=0.
- Latencia y throughput: no se publican cifras absolutas; solo se indica que los tiempos son medias por petición dentro de ventanas de lote.

## Comparativa con modelos similares

No se han encontrado alternativas comparables documentadas en la información disponible. Los modelos base citados (xiaoyi-searchjev-27b-v1 y fastino/GLiDE-27B) son los únicos puntos de referencia, y la model card solo indica que en la comparación held-out la precisión mejoró en reglas nuevas y cayó ligeramente en habilidades familiares de fuentes nuevas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xiaoyi-searchjev-27b-A4 | 27,36 B | Hasta 262144 tokens por petición (parámetro de configuración) | fastino-community-license | Hub de Hugging Face, 26 descargas |
| jun-axi-2024/xiaoyi-searchjev-27b-v1 | no disponible | no disponible | no disponible | Modelo base citado |
| fastino/GLiDE-27B | no disponible | no disponible | no disponible | Modelo base citado |

## Limitaciones y advertencias

- El modelo no genera texto libre ni explicaciones; no sirve como modelo de chat ni para respuestas abiertas.
- La evaluación cubre únicamente peticiones de texto; no hay datos de rendimiento multimodal.
- Los idiomas soportados no se documentan, por lo que no se puede asumir cobertura multilingüe.
- La model card advierte de que el rendimiento cayó ligeramente en habilidades familiares procedentes de fuentes nuevas en la comparación held-out.
- Existe sensibilidad al orden de las opciones y a diferencias numéricas por batching; la mitigación descrita (reordenado, reejecución con margen de 0.15 logits) no está activa por defecto en el servicio de producción según la propia model card.
- La licencia fastino-community-license impone condiciones de uso comercial y de producción que deben revisarse en LICENSE, NOTICE y CREDITS antes de desplegar.
- El código de inferencia incluido tiene una licencia separada (LICENSE-code).
- La distribución incluye una licencia de Qwen referenciada en licenses/Qwen3.8-27B-LICENSE, cuyos términos conviene verificar.
- El uso de resultados públicos y diagnósticos de tarea durante el desarrollo introduce riesgo de sobreajuste al conjunto de evaluación público.
- El tamaño del repositorio (54,7 GB) dificulta el despliegue en entornos con almacenamiento o ancho de banda limitados.
- No se publican datos de sesgos, alucinación ni robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jun-axi-2024/xiaoyi-searchjev-27b-A4
- Archivo de evaluación: https://huggingface.co/datasets/jun-axi-2024/xiaoyi-searchjev-27b-A4-JDI-results
- Licencia: https://huggingface.co/jun-axi-2024/xiaoyi-searchjev-27b-A4/blob/main/LICENSE
- Créditos: https://huggingface.co/jun-axi-2024/xiaoyi-searchjev-27b-A4/blob/main/CREDITS
- Kit Decision Index: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Modelo base v1: https://huggingface.co/jun-axi-2024/xiaoyi-searchjev-27b-v1
- Modelo base GLiDE-27B: https://huggingface.co/fastino/GLiDE-27B
