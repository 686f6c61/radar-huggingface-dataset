# Arkheon/Arkheon-Command-0.8B

## Resumen

Arkheon-Command-0.8B es un modelo de lectura en conjunto cerrado (closed-set reading) de 752 millones de parámetros, desarrollado por Arkheon Technologies. A diferencia de un modelo generativo, no produce tokens: dada una orden corta escrita o transcrita, puntúa simultáneamente un conjunto cerrado de opciones y devuelve qué orden es, la unidad de cada número y el valor de cada campo. Cada opción se evalúa en una única pasada directa (forward pass) con atención no causal, leyendo el logit diferencia entre " yes" y " no" en el hueco " ->" de cada opción.

El modelo parte de Qwen/Qwen3.5-0.8B, pasa por un ajuste intermedio (chaoliangUNSW/Jev-Style-0.8B-Decision-v3) mediante LoRA y se especializa finalmente en la tabla de comandos de un producto concreto (el modo Command de una simulación). Sus opciones se cargan en tiempo de ejecución desde esa tabla, por lo que no es un modelo de decisión zero-shot general. La versión publicada incluye un único archivo GGUF Q6_K de 630 MB (el repositorio ocupa 1,9 GB).

Es relevante ahora porque este tipo de "verdict-slot" permite sustituir un pipeline de clasificación y extracción de campos por una única pasada determinista de baja latencia (mediana de 199-318 ms, p95 de 333-435 ms) en GPU de consumo (RTX 4080 Laptop), con umbrales calibrados para derivar lecturas dudosas al operador. Todo ello bajo licencia Apache-2.0 con soporte de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no causal (attention_type = NON_CAUSAL), ajustado con LoRA sobre Qwen3.5-0.8B a trav\u00e9s de Jev-Style-0.8B-Decision-v3 |
| Parametros totales | 752 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (GGUF); no se publican otras cuantizaciones |
| Idiomas soportados | en, tr (ingl\u00e9s y turco) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un \u00fanico archivo `Arkheon-Command-0.8B-Q6_K.gguf`, `--no-mtp`, SHA-256 `dcfcae45\u2026c39c`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 752 M de parámetros derivado de Qwen/Qwen3.5-0.8B mediante ajuste LoRA en dos etapas: primero como adaptador sobre Jev-Style-0.8B-Decision-v3 y finalmente especializado en la tabla de órdenes del modo Command de un producto de simulación. La inferencia se ejecuta con atención no causal (`attention_type = NON_CAUSAL` en llama.cpp), lo que permite que todas las opciones se puntúen en una sola pasada directa: para cada opción se calcula `logit(" yes") - logit(" no")` en su hueco `" ->"`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La evaluación se realizó sobre cuatro conjuntos ciegos bilingües (968, 315, 295 y 537 casos respectivamente) nunca vistos durante el entrenamiento, más un conjunto de calibración de 1162 casos para fijar umbrales por pregunta. La primera etapa (Jev-Style-0.8B-Decision-v3) procede de chaoliangUNSW y sobre ella Arkheon aplica el ajuste específico de producto.

## Capacidades

- Lectura de órdenes cortas en inglés y turco, tanto escritas como transcritas.
- Clasificación en conjunto cerrado: identifica qué orden es, la unidad de cada número y el valor de cada campo de la orden.
- Extracción estructurada de campos: orden (order), unidad (unit), ubicación (where), dirección (direction) y destino (target).
- Puntuación no generativa: no produce texto; devuelve un margen por opción que puede umbralizarse para derivar decisiones dudosas al operador.
- Operación en una única pasada con atención no causal, lo que reduce la latencia frente a decodificación autoregresiva.
- Manejo de casos difíciles: múltiples destinos, desplazamientos (offsets), posiciones escritas con palabras y peticiones deícticas, según el conjunto ciego 2.
- Gestión de plantillas de tareas y cambios sobre una tarea en ejecución (conjunto ciego 3).
- Comandos propios de un vehículo y decisión sobre qué queda en espera cuando hay otra orden junto a una tarea en ejecución (conjunto ciego 4).
- Compatibilidad con endpoints y con llama.cpp (GGUF).
- No soporta tool calling ni uso como modelo conversacional ni modo de razonamiento explícito (el autor indica explícitamente "Not a chat model").

## Casos de uso

- Interpretación de órdenes en un simulador (modo Command): el modelo lee furmulaciones cortas en inglés o turco y devuelve de forma estructurada cuál es la orden, la unidad de cada número y cada campo (destino, dirección, ubicación), alimentando directamente la tabla de comandos del modo.
- Transcripción a comandos conversacionales: integrado tras un ASR que produzca texto transcrito, el modelo convierte la transcripción en una opción cerrada de la tabla con puntuación de confianza por campo, evitando errores de generación libre.
- Puerta de decisión con derivación al operador: aplicando umbrales por pregunta fijados en el conjunto de calibración, las lecturas por debajo del umbral se ofrecen como elección al operador; sobre los cuatro conjuntos ciegos, las lecturas actuadas sin elección siguen teniendo una tasa de error de 1,9 %, 3,8 %, 0,3 % y 0,4 %.
- Automatización en GPU de consumo: con 630 MB en Q6_K y latencia mediana de 199-318 ms (p95 333-435 ms) en una RTX 4080 Laptop, es viable desplegarlo en un portátil o estación de trabajo sin GPU de centro de datos.
- Gestión de comandos de vehículo en simulación: el conjunto ciego 4 evalúa comandos propios de un vehículo y órdenes simultáneas a una tarea en ejecución, caso realista para colas de comandos en entornos de simulación de conducción.
- Clasificación de plantillas de tarea y cambios incrementales: el conjunto ciego 3 (91,9 % de lecturas completas correctas) permite usar el modelo para reconocer plantillas recurrentes y modificaciones sobre una tarea activa en pipelines de gestión de tareas.
- Investigación en evaluación no generativa: su diseño de verdict-slot no causal sirve como base para estudios sobre lectura de conjunto cerrado y calibración de umbrales en clasificación de comandos.
- Sustitución de pipelines clásicos de extracción de entidades y clasificación: una sola pasada evalúa todas las opciones, lo que simplifica la infraestructura frente a modelos secuenciales de clasificación y extracción.

## Benchmarks y rendimiento

Resultados de lectura completa (todas las preguntas de la orden correctas) sobre cuatro conjuntos ciegos bilingües, Q6_K, una RTX 4080 Laptop GPU:

| Conjunto | Casos | Lectura completa correcta | Intervalo 95 % |
|---|---:|---:|---|
| Ciego 1 | 968 | 91,5 % | 89,6 – 93,1 % |
| Ciego 2 (más difícil: varios destinos, offsets, posiciones escritas, peticiones deícticas) | 315 | 86,3 % | 82,1 – 89,7 % |
| Ciego 3 (plantillas de tarea y cambios sobre una tarea en ejecución) | 295 | 91,9 % | 88,2 – 94,5 % |
| Ciego 4 (comandos propios de vehículo, otra orden junto a una tarea, decisión sobre lo que espera) | 537 | 93,9 % | 91,5 – 95,6 % |

Desglose por pregunta del conjunto ciego 2:

| Pregunta | Exactitud |
|---|---:|
| Order | 95,2 % |
| Unit | 99,4 % |
| Where | 96,4 % |
| Direction | 97,2 % |
| Target | 100 % (43 de 43) |

Con umbrales por pregunta ajustados en un conjunto de calibración separado (1162 casos), las lecturas actuadas sin derivación a operador con resultado erróneo fueron 1,9 %, 3,8 %, 0,3 % y 0,4 % en los cuatro conjuntos ciegos. Latencia por lectura: mediana 199-318 ms según conjunto y p95 333-435 ms (mediana de 2 llamadas al scorer).

## Requisitos de hardware

- VRAM estimada: 630 MB para el peso Q6_K, más overhead de contexto y activaciones de un transformer de 752 M; con longitudes de orden cortas cabe sobradamente en menos de 2 GB según configuración.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM utilizable; el autor evalúa en una RTX 4080 Laptop.
- Cabe en GPU de consumo: sí, en tarjetas integradas o de gama baja (RTX 3050, GTX 1650, GPUs integradas con suficiente memoria compartida) y en Apple Silicon.
- Opciones de despliegue: llama.cpp, obligatoriamente con `attention_type = NON_CAUSAL` y `--no-mtp`; no es un modelo de chat, por lo que vLLM, TGI u Ollama no son el formato de uso documentado (aunque Ollama podría cargar el GGUF, el modo de lectura no causal y el slot `" ->"` requieren control sobre llama.cpp).
- Latencia y throughput: mediana de 199-318 ms por lectura y p95 de 333-435 ms (mediana de 2 llamadas al scorer) en la RTX 4080 Laptop usada por el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkheon-Command-0.8B | 752 M | no disponible | Lectura en conjunto cerrado (verdict-slot), en/tr | Apache-2.0 | GGUF Q6_K, llama.cpp |
| Arkheon-Verdict-0.8B | 752 M (según tarjeta del hermano, no confirmado) | no disponible | Lectura en conjunto cerrado, otro conjunto de preguntas | Apache-2.0 | GGUF, llama.cpp |
| chaoliangUNSW/Jev-Style-0.8B-Decision-v3 | 0.8B (por el nombre) | no disponible | Decisión zero-shot general | no disponible en esta ficha | adaptador/base no especificado aquí |
| Qwen/Qwen3.5-0.8B | 0.8B (por el nombre) | no disponible | Modelo base generativo/chat | no disponible en esta ficha | Hugging Face |

Respecto al modelo base Qwen3.5-0.8B, Arkheon-Command-0.8B cambia de un generador autoregresivo a un lector no causal de opciones cerradas, con restricción de dominio a una tabla de comandos concreta. Frente a su hermano Arkheon-Verdict-0.8B, se distingue por estar ajustado sobre un conjunto de preguntas distinto (modo Command de una simulación). Frente a Jev-Style-0.8B-Decision-v3, no es un modelo de decisión general y requiere cargar las opciones de la tabla en tiempo de ejecución.

## Limitaciones y advertencias

- Modelo especializado y no general: sus opciones provienen de la tabla de órdenes de un producto concreto (modo Command de una simulación), cargadas en tiempo de ejecución; no sirve como modelo de decisión zero-shot general. Para eso, el autor recomienda el upstream Jev-Style-0.8B-Decision-v3.
- No es un modelo conversacional ni generativo: no produce tokens ni mantiene diálogo; usarlo como chat es un error de uso.
- Solo inglés y turco; no se declara soporte de otros idiomas.
- Umbral de derivación obligatorio en producción: sin los umbrales por pregunta calibrados, la tasa de lecturas erróneas actuadas sin derivación fue de hasta el 3,8 % en el conjunto ciego más difícil (conjunto 2, 86,3 % de lecturas completas correctas).
- Sesgos conocidos: no disponible; no se documentan análisis de sesgos en la información proporcionada.
- Riesgo de alucinación: no genera texto libre, por lo que el riesgo se manifiesta como elección incorrecta de una opción fuera del conjunto (sobre todo código de orden equivocado), mitigable con umbrales.
- Longitud de contexto: no se documenta; el diseño apunta a órdenes cortas, por lo que entradas largas no están soportadas explícitamente.
- Licencia: Apache-2.0, con NOTICE y aviso de modificaciones por parte de Arkheon Technologies; no hay afiliación con Alibaba Cloud/Qwen, TypeSafe, Jev ni Laya.
- Requisito técnico específico: atención no causal (`attention_type = NON_CAUSAL`) y `--no-mtp` en llama.cpp; un despliegue estándar causal o con decodificación especulativa alteraría la lectura.
- Detalles ausentes en la información publicada: longitud de contexto, composición del dataset de entrenamiento, número de tokens y resultado de comparativas con benchmarks académicos (MMLU, HumanEval, GSM8K) no están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arkheon/Arkheon-Command-0.8B
- Hermano Arkheon-Verdict-0.8B: https://huggingface.co/Arkheon/Arkheon-Verdict-0.8B
- Modelo base de decisión upstream: https://huggingface.co/chaoliangUNSW/Jev-Style-0.8B-Decision-v3
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Archivo GGUF: `Arkheon-Command-0.8B-Q6_K.gguf` (en el repositorio del modelo)
