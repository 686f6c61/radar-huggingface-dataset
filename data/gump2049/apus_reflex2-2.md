# gump2049/APUS_Reflex2.2

## Resumen

APUS_Reflex2.2 es un modelo de decisión sobre texto publicado por el usuario gump2049 en Hugging Face. No es un generador de texto conversacional al uso: su función es puntuar opciones discretas ante una pregunta dada, devolviendo la distribución completa de probabilidad sobre las alternativas. Soporta tres modalidades de consulta: elección entre opciones nombradas (con criterios clave), preguntas de sí/no y niveles ordenados con expectativa numérica.

El modelo se apoya en la arquitectura Qwen3.5 (identificador interno `qwen3_5_text`) y cuenta con 26.895.998.464 parámetros en pesos BF16 repartidos en tres shards. Se sirve mediante vLLM con un servicio auxiliar denominado System One que expone un endpoint `/v1/systemone`. La model card menciona una puntuación de 73,91 en el Decision Index 0.3, aunque no se detalla la composición de dicho índice.

Su relevancia radica en el enfoque: en lugar de generar una respuesta textual y parsearla, realiza una única lectura de token sobre la distribución de códigos candidatos, lo que simplifica la integración en pipelines de decisión automatizada y elimina el problema de formateo de salidas. La licencia Apache 2.0 facilita su uso comercial, si bien la documentación disponible es escasa y muy específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer híbrido: capas de atención bidireccional completa y capas recurrentes causales) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (incluyendo el token de lectura) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, tres shards) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nativa de Qwen3.5, que combina capas de atención completa bidireccional con capas recurrentes de tipo causal, ejecutadas en una única pasada (`loop_passes=1`). La respuesta se obtiene normalizando las probabilidades de los tokens de código candidatos, con un presupuesto de 8.192 y una longitud máxima de 65.536 tokens. El máximo admitido es de 255 códigos candidatos por consulta, sin truncamiento.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente documenta el proceso de publicación: manifiesto de release con shards, assets de entrada y ajustes de decisión, además de un fichero THIRD_PARTY_NOTICES con revisiones de código fuente y licencias. La innovación destacable es el mecanismo de lectura de un solo token sobre la distribución de opciones, que sustituye la generación autoregresiva por una clasificación directa.

## Capacidades

- Puntuación de decisiones entre opciones nombradas con criterios clave asociados.
- Respuesta a preguntas de sí/no con probabilidad de verdadero.
- Puntuación sobre niveles ordenados con expectativa numérica de base cero.
- Devolución de la distribución completa de probabilidad sobre las alternativas, no solo la opción ganadora.
- Procesamiento de hasta 255 códigos candidatos por consulta.
- Ventana de contexto de hasta 65.536 tokens sin truncamiento.
- Servicio mediante API HTTP con endpoints `/health`, `/v1/models` y `/v1/systemone`.
- No se documentan capacidades de generación libre, código, matemáticas, visión, audio ni tool calling.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: clasificar cada mensaje entrante en una de las categorías predefinidas (facturación, soporte técnico, reclamación) aprovechando la distribución de probabilidad para derivar casos ambiguos a revisión humana.
- Moderación de contenido con niveles ordenados: asignar un grado de severidad (ninguno, bajo, medio, alto) a textos generados por usuarios y usar la expectativa numérica como umbral de escalado.
- Verificación de afirmaciones en pipelines de datos: plantear preguntas de sí/no sobre la consistencia de un registro y filtrar automáticamente los que superen un umbral de probabilidad.
- Clasificación de intención en asistentes conversacionales: con 65.536 tokens de contexto, el modelo puede evaluar conversaciones multi-turno completas antes de decidir la siguiente acción del agente.
- Priorización de tickets o incidencias: puntuar cada elemento según criterios clave y ordenar por la expectativa calculada sobre niveles de urgencia.
- Evaluación automática de respuestas en pipelines de RLHF o control de calidad: comparar variantes de una respuesta contra criterios definidos y seleccionar la de mayor probabilidad.
- Filtrado en sistemas de recuperación: decidir si un documento recuperado es relevante para la consulta mediante una pregunta de sí/no con umbral configurable.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Decision Index 0.3 (texto, Full) | 73,91 | Configuración nativa con `loop_passes=1`, `budget=8192`, `max_len=65536` |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Tampoco se proporcionan métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 suman aproximadamente 53,8 GB, por lo que se requiere al menos una GPU de 80 GB para cargar el modelo completo sin cuantización.
- GPU recomendadas: la configuración de referencia emplea una H100 de 80 GB por worker. Se admite el ajuste de `GPU_MEMORY_UTILIZATION` para GPUs más grandes o compartidas.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) sin cuantización, y no se documentan pesos cuantizados.
- Requisitos de software: CUDA en Linux, Python 3.12, Bash 4.3+, curl, setsid, procps, awk y una GPU compatible con FlashAttention 3.
- Despliegue: vLLM como motor de inferencia, con un worker y un servicio System One en loopback (puertos 8814 para la API y 8815 para el worker por defecto).
- Tiempos de arranque: el script permite hasta 30 minutos para importaciones en frío e inicialización de kernels (`STARTUP_TIMEOUT_SECONDS`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión especializados). Se incluye una comparación orientativa con el modelo base del que deriva la arquitectura:

| Modelo | Parametros | Contexto | Tipo | Licencia |
|---|---|---|---|---|
| APUS_Reflex2.2 | 26,9 B | 65.536 | Decisión sobre opciones | Apache 2.0 |
| Qwen3.5 (base) | no disponible | no disponible | Generación de texto | no disponible |
| Alternativas de clasificación | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan datos de entrenamiento, composición del dataset ni proceso de alineación, lo que dificulta evaluar sesgos.
- No se documentan sesgos conocidos, pero la ausencia de información sobre el corpus de entrenamiento impide descartarlos.
- Riesgo de alucinación no aplicable en el sentido clásico (no genera texto libre), pero la calibración de las probabilidades sobre opciones no está verificada de forma independiente.
- Idiomas soportados no disponibles: no hay garantía de funcionamiento fuera del inglés.
- Límite estricto de 255 códigos candidatos por consulta y de 65.536 tokens, sin truncamiento; las entradas que excedan estos límites no serán procesadas.
- El servicio requiere una GPU compatible con FlashAttention 3 y una configuración de software muy concreta, lo que limita su portabilidad.
- La puntuación de 73,91 en el Decision Index 0.3 no es verificable de forma independiente y corresponde a una configuración de evaluación concreta.
- El modelo tiene 57 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS_Reflex2.2
- Guía de reproducción nativa: https://huggingface.co/datasets/gump2049/APUS-Reflex2-eval-dataset/blob/971fa0250a6d3a14054af3988990d9a4991f4738/runs/APUS_Reflex2.2/native/README.md
