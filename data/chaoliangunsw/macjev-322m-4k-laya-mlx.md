# chaoliangUNSW/MacJev-322M-4K-Laya-MLX

## Resumen

MacJev-322M-4K-Laya-MLX es un modelo de decisión compacto (321,9 millones de parámetros) desarrollado por Chaoliang Yan (usuario `chaoliangUNSW`) para agentes locales en macOS. No es un modelo generativo al uso: recibe un estado observado y una pregunta tipada con un conjunto de respuestas candidatas, y en un único forward pass devuelve una probabilidad calibrada para cada candidata. Su función es clasificar, enrutar llamadas a herramientas y verificar el estado de una tarea, todo ello en local sobre Apple Silicon.

Técnicamente parte del checkpoint multilingüe Laya (arquitectura mmBERT/ModernBERT) y le añade embeddings de tipo, un transformer de decisión y un scorer de candidatos. El presupuesto de entrada es de 4.096 tokens, lo que le permite leer observaciones largas (historial de conversación, ficheros de estado, trazas de herramientas) sin truncar. Esta release es una conversión nativa a MLX, sin PyTorch ni Transformers, con resultados en FP32 idénticos al modelo de referencia.

Es relevante porque demuestra que un modelo de 322M puede sustituir a un LLM grande en el subproblema concreto de decidir entre acciones discretas, con latencias de 0,05 a 0,54 s según longitud de entrada en un M1 Max. El autor lo mantiene como archivo histórico: la release recomendada actual es 2B v4 (texto e imágenes) y, para el modelo de texto más pequeño, 0.8B v3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mmBERT/ModernBERT encoder + type embeddings + decision transformer + candidate scorer |
| Parámetros totales | 321.908.998 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | FP32 (runtime MLX); no se documentan otras |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), runtime propio `macjev_mlx.py` |

## Arquitectura y entrenamiento

El modelo es un encoder estilo ModernBERT (variante mmBERT multilingüe) sobre el que se apilan tres componentes adicionales: embeddings de tipo que codifican la naturaleza de cada campo de la pregunta (por ejemplo `choice`, `yes/no`), un transformer de decisión que agrega la representación del estado y de la pregunta, y un scorer que produce una probabilidad por candidato en un solo paso. No genera texto libre: la salida es siempre una distribución sobre las respuestas propuestas.

El punto de partida es el checkpoint Laya multilingüe, y el ajuste se realizó sobre datos de decisión con etiquetas duras y tipadas. La model card reporta que las mejoras frente a Laya se reproducen en tres semillas entrenadas de forma independiente, y que esta release es la semilla elegida a priori sobre datos de desarrollo. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset. Tampoco se menciona RLHF ni DPO; el énfasis está en la calibración de probabilidades (error de calibración de 0,032 en entradas largas frente a 0,253 de Laya).

## Capacidades

- Clasificación de texto con conjuntos de etiquetas arbitrarios definidos en tiempo de inferencia.
- Preguntas de sí/no sobre estados de tarea, con probabilidad calibrada para umbralizar.
- Decisiones tipadas: elección única, verificación de estado, scoring de opciones fijas.
- Enrutado de llamadas a herramientas (`tool-routing`) entre acciones disponibles.
- Lectura de observaciones largas de hasta 4.096 tokens (historial, trazas, ficheros de estado).
- Multilingüe limitado a inglés y chino.
- Sin tool calling generativo: la herramienta se elige como candidata, no se emite una llamada estructurada.
- Sin modo thinking, visión ni audio en esta release.
- Ejecución nativa en Apple Silicon vía MLX, con verificación de checksums SHA-256 en carga (~2 s).

## Casos de uso

- Enrutado de acciones en un agente de escritorio macOS: el agente observa la petición del usuario y la lista de acciones disponibles, y MacJev devuelve la probabilidad de cada acción. Es adecuado porque la latencia (0,05 s para entradas de hasta 1.024 tokens) permite evaluar cada turno sin bloquear la interacción.
- Verificación de estado de tarea antes de continuar un flujo multi-paso: con entradas de 2K–4K tokens alcanza un 89,1% de acierto en comprobaciones sí/no, frente al 31,0% del checkpoint Laya de partida, lo que lo hace fiable para decidir si un paso previo se completó.
- Clasificación de tickets o correos con etiquetas personalizadas: se define el conjunto de categorías como candidatas y se umbraliza la probabilidad; la calibración baja (0,032 de error en entradas largas) permite fijar umbrales sin recalibrar.
- Filtro previo a un LLM grande: descartar o preseleccionar rutas baratas antes de invocar un modelo mayor, reduciendo coste y latencia en pipelines de agentes.
- Análisis de sentimiento o clasificación de noticias sobre textos largos: la model card reporta mejoras de 1,5 puntos de accuracy sobre 11.600 decisiones públicas (typed decisions, Emotion y AG News), con intervalo del 95% de 1,1 a 1,8.
- Prototipado de agentes locales sin conexión: al no requerir API ni PyTorch, se puede integrar en una app de escritorio macOS con solo `mlx` y `tokenizers` como dependencias.
- Scoring de opciones en sistemas de recomendación o desambiguación restringida: cualquier problema formulado como "elige entre estas N respuestas" encaja en el interfaz del modelo.

## Benchmarks y rendimiento

Comparación con el checkpoint Laya multilingüe del que parte, mismo presupuesto de 4.096 tokens, sobre conjuntos de test reservados:

| Tarea | Laya multilingual | MacJev |
|---|---:|---:|
| Comprobaciones sí/no en entradas de 2K–4K tokens | 31,0% | 89,1% |
| Decisiones de reglas en entradas de 2K–4K tokens | 23,7% | 44,7% |
| Decisiones de reglas en entradas largas, todas las longitudes | 23,2% | 39,7% |
| Decisiones tipadas | 35,2% | 42,2% |
| Error de calibración en entradas largas (menor es mejor) | 0,253 | 0,032 |

Rendimiento agregado en benchmarks públicos: 11.600 decisiones (typed decisions, Emotion, AG News), +1,5 puntos de accuracy (IC 95%: 1,1–1,8).

Latencia de forward pass en M1 Max con MLX 0.32.2:

| Longitud de entrada | Mediana | Percentil 90 |
|---|---:|---:|
| Hasta 1.024 tokens | 0,05 s | 0,15 s |
| 1.025–2.048 tokens | 0,22 s | 0,34 s |
| 2.049–4.096 tokens | 0,54 s | 0,85 s |

Fidelidad numérica: en las 9.000 decisiones de validación, el runtime MLX elige la misma respuesta top que el modelo PyTorch FP32, con probabilidades dentro de 0,00026.

## Requisitos de hardware

- Apple Silicon Mac (M1 o superior); requisito explícito de la release.
- Python 3.11 o superior.
- Pesos en FP32; el repo ocupa 1,3 GB, por lo que se necesita al menos ese espacio en disco y memoria unificada suficiente para cargar el modelo (~1,3 GB más overhead del runtime).
- No requiere GPU dedicada ni CUDA; no hay soporte documentado para NVIDIA, AMD ni CPU x86 en esta release.
- Dependencias mínimas: `mlx` y `tokenizers`; sin PyTorch ni Transformers.
- Despliegue mediante el runtime incluido `macjev_mlx.py`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: coherente con las latencias anteriores, del orden de 2–20 inferencias por segundo según longitud de entrada en un M1 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| MacJev-322M-4K-Laya-MLX | 322M | 4.096 | Decisión/clasificación restringida | Apache 2.0 | HF, solo Apple Silicon |
| Laya multilingual (base) | no disponible | 4.096 | Encoder multilingüe | no disponible | HF |
| JevStyle 2B v4 | 2B | 8.192 (hosted, texto) | Decisión texto e imagen | no disponible en la información | Local (`jev-style`) y API hosted |
| JevStyle 0.8B v3 | 800M | no disponible | Decisión de texto | no disponible en la información | Local (`jev-style`) |

No se dispone de datos de benchmarks de los modelos JevStyle en la información proporcionada, por lo que no se puede comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- Modelo de archivo: el autor indica explícitamente que la release recomendada es 2B v4 (o 0.8B v3 para texto pequeño); esta versión no recibe mantenimiento activo.
- El paquete `jev-style` no carga este modelo; solo funciona con el runtime incluido en el repositorio.
- Solo inglés y chino; no hay soporte documentado de castellano.
- No genera texto libre ni llamadas a herramientas estructuradas: la salida es una distribución sobre candidatas predefinidas.
- El rendimiento en decisiones de reglas sobre entradas largas es modesto (39,7–44,7%), muy por debajo del de las comprobaciones sí/no; conviene validar por tarea antes de producción.
- Solo Apple Silicon: no es desplegable en servidores Linux/NVIDIA, lo que limita su uso en backend.
- No se documentan sesgos específicos ni evaluación de seguridad; al derivar de un encoder multilingüe, es esperable heredar sesgos del corpus de Laya.
- Riesgo de alucinación acotado por diseño (no genera texto), pero la calibración puede degradarse fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantías ni auditoría de procedencia de datos de entrenamiento.
- El acceso hosted mencionado en la model card corresponde a las releases JevStyle actuales, no a este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaoliangUNSW/MacJev-322M-4K-Laya-MLX
- Modelo base: https://huggingface.co/chaoliangUNSW/MacJev-322M-4K-Laya
- Página de modelos JevStyle: https://jevstyle.com/models/
- Guía de instalación local: https://jevstyle.com/guides/run-locally/
- Clasificación de texto en Python: https://jevstyle.com/guides/local-text-classification/
- Enrutado local y Apple Silicon: https://jevstyle.com/guides/local-decision-models/
- Decisiones sí/no con recibos o capturas: https://jevstyle.com/use-cases/local-vision-decisions/
- Benchmark de enrutado bancario: https://jevstyle.com/benchmarks/banking-routing/
- Estado del servicio hosted: https://jevstyle.com/api/#service-status
- Health check de la API: https://api.jevstyle.com/healthz
