# flitailabs/flitai-one-30b-a3b-fp8

## Resumen

Flitai One 30B-A3B (FP8) es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por flitailabs y publicado bajo licencia Apache 2.0. Con 30.532 millones de parámetros totales y aproximadamente 3.300 millones activos por token, se presenta como un "motor de decisión System-1": en lugar de generar texto de forma autorregresiva, calcula probabilidades calibradas en un único paso hacia delante (un solo token de salida) sobre opciones discretas como letras, dígitos o pares sí/no. Está construido sobre la arquitectura `qwen3_moe` y se distribuye en formato FP8 E4M3 con cuantización por bloques de 128×128.

El modelo está pensado para tareas de enrutamiento, clasificación, guardarraíles de seguridad y puntuación ordinal dentro de pasarelas de IA y orquestadores de agentes. Su propuesta es eliminar el coste de la cadena de razonamiento y de la generación de JSON en cada comprobación: frente a los 500 ms–2 s y cientos de tokens que consume un LLM generalista, este modelo resuelve la decisión en una sola pasada. Según la model card, ocupa unos 29,9 GiB de VRAM en una única GPU de 48 GB, dejando 12,17 GiB para la caché KV.

La versión publicada es la variante para CUDA (vLLM y SGLang) de la familia Flitai One, que también incluye un modelo de 1,7B para enrutamiento rápido y variantes en MLX para Apple Silicon. El ajuste se realizó con LoRA únicamente sobre la atención, manteniendo intactos los 128 expertos MoE en FP8 nativo. Soporta chino e inglés y declara una longitud de contexto de 256K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_moe`), 48 bloques de atención, 128 expertos dispersos |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | 3,3B por token |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | FP8 E4M3 con cuantización por bloques de 128×128 (MoE nativo en FP8); LoRA de atención entrenado en precisión superior |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer de mezcla de expertos con 48 bloques de atención y 128 expertos dispersos, de los que solo se activa una fracción por token (3,3B activos de 30,5B totales). La innovación principal del ajuste es el uso de LoRA únicamente sobre la atención: se entrenaron 13,37 millones de parámetros en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, dejando el 100% de los expertos MoE intactos en su FP8 nativo. Según el autor, esto evita el olvido catastrófico en dominios no vistos y preserva el conocimiento del modelo base.

El entrenamiento está orientado a la decisión en una sola pasada: el modelo puntúa tokens de opción (A–Z, 0–9 o 是/否) con `max_tokens=1` y `temperature=0.0`, devolviendo logprobs sin calibrar que el usuario puede transformar en probabilidades. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible. Sí se especifica que el ajuste cubre cuatro primitivas de decisión: clasificación multiclase y binaria (`choice`), guardarraíl de seguridad (`predicate`/`noul` en modo safety), predicados de negocio generales (`predicate`/`noul` en modo general) y puntuación ordinal de dificultad o calidad (`score`).

## Capacidades

- Clasificación multiclase y binaria en cero ejemplos: enrutamiento de intención, análisis de sentimiento, clasificación temática y atribución de sesión.
- Guardarraíl de contenido bilingüe (chino/inglés) con modo de seguridad dedicado; el autor declara un 0,0% de falsos positivos en pruebas empresariales sobre tráfico benigno.
- Predicados de negocio generales: juicios sí/no independientes del dominio sin entrenamiento específico.
- Puntuación ordinal de dificultad y calidad: puntuación esperada y probabilidades por nivel sobre un rango 0..K-1.
- Decisión en un solo paso hacia delante con `max_tokens=1`, sin generación autorregresiva ni cadena de razonamiento.
- Probabilidades calibradas: la model card reporta ECE entre 0,034 y 0,14 según la tarea.
- Soporte de `transformers`, vLLM y SGLang; etiquetas de compatibilidad con endpoints.
- Capacidades multilingües limitadas a chino e inglés.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Enrutamiento de intenciones en pasarelas de IA: el modelo clasifica cada petición entrante en una de las categorías definidas por el operador usando la primitiva `choice` en una sola pasada, lo que permite decidir a qué modelo o servicio derivar la consulta sin coste de generación.
- Moderación de contenido en producción: con el modo safety de `predicate`, evalúa si una entrada es riesgosa en chino o inglés; el autor declara 0,0% de falsos positivos sobre tráfico benigno, lo que reduce la fricción con usuarios legítimos.
- Guardarraíl de agentes: antes de ejecutar una acción (llamada a herramienta, transferencia de fondos, envío de correo), el modelo valida una condición de negocio en formato sí/no y actúa como puerta de seguridad de baja latencia.
- Puntuación de dificultad para escalado dinámico: la primitiva `score` asigna un nivel ordinal a cada consulta, de modo que el orquestador envía las peticiones sencillas a modelos pequeños y las complejas al modelo insignia.
- Clasificación de tickets y correo entrante: con 256K de contexto puede procesar hilos de conversación largos y asignar tema, sentimiento o prioridad sin truncar el historial.
- Atribución de sesión y detección de fraude conversacional: clasifica si un mensaje pertenece a una sesión o usuario concreto comparando distribuciones de probabilidad sobre opciones predefinidas.
- Filtrado previo en pipelines de datos: descarta o etiqueta muestras de un corpus masivo mediante predicados y clasificaciones de un solo token, con un coste por elemento muy inferior al de un LLM generativo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente). Las tareas de clasificación en cero ejemplos se evaluaron sobre subconjuntos de 200 muestras:

| Tarea | Dataset | Accuracy (%) | ECE |
|---|---|---|---|
| Clasificación de sentimiento cero ejemplos | SST-2 (subconjunto de 200, validation) | 95,5 | 0,034 |
| Clasificación temática cero ejemplos | AG News (subconjunto de 200, test) | 86,0 | 0,0819 |
| Inferencia de lenguaje natural cero ejemplos | MNLI (subconjunto de 200, validation_matched) | 80,5 | 0,1399 |
| QA booleano cero ejemplos | BoolQ (subconjunto de 200, validation) | 90,5 | 0,0801 |

Además, la model card declara un 88,12% de accuracy cero ejemplos (ECE 0,0840) sobre el conjunto agregado `universal4` (800 elementos, sin solapamiento con entrenamiento), evaluado con vLLM 0.34.0 en una RTX 4090 de 48 GB con `max_tokens=1` y `temperature=0.0`; la suite completa de 800 elementos se completó en 7,75 s. No se han publicado resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) en la información disponible, lo que es coherente con el diseño del modelo, orientado a decisión y no a generación.

## Requisitos de hardware

- VRAM estimada: unos 29,9 GiB para los pesos en FP8, con 12,17 GiB libres para caché KV en una GPU de 48 GB.
- GPU recomendadas: RTX 4090 de 48 GB (hardware de referencia del autor), A100 80 GB, H100 80 GB y, en general, cualquier GPU con al menos 48 GB de memoria.
- GPU de consumo: cabe en una RTX 4090 de 48 GB; no cabe en GPUs de 24 GB sin cuantización adicional no documentada.
- Opciones de despliegue: vLLM (versión de referencia 0.34.0) y SGLang; también compatible con `transformers`.
- Latencia y throughput: la suite de 800 elementos se completó en 7,75 s en la RTX 4090 de referencia, lo que equivale a unos 103 elementos por segundo en esa configuración; no se publican cifras de latencia por petición ni de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Flitai One 30B-A3B (FP8) | 30,5B totales / 3,3B activos | 256K | FP8 E4M3, safetensors | Apache 2.0 | Decisión en un token, clasificación y guardarraíles |
| Flitai One 1.7B Turbo (FP8) | 1,7B | 40K | FP8 E4M3 | Apache 2.0 | Enrutamiento rápido y edge, misma familia |
| Flitai One 30B-A3B (MLX) | 30,5B totales / 3,3B activos | 256K | BF16 atención + MoE 4 bits | Apache 2.0 | Variante para Apple Silicon |
| Flitai One 1.7B Turbo (MLX) | 1,7B | 40K | 8 bits MLX | Apache 2.0 | Variante rápida para Apple Silicon |

Las alternativas de la misma categoría (modelos especializados en clasificación y enrutamiento de un solo paso) no están identificadas en la información disponible; la comparativa se limita a los otros miembros de la familia Flitai One, que comparten licencia y enfoque pero difieren en tamaño, hardware objetivo y ventana de contexto.

## Limitaciones y advertencias

- El modelo está diseñado para decisión en un solo token, no para generación de texto libre; usarlo como LLM generativo produciría resultados pobres.
- Idiomas limitados a chino e inglés; el rendimiento en castellano u otras lenguas no está documentado y no debería asumirse.
- Los benchmarks del model-index están declarados por el autor, marcados como no verificados y calculados sobre subconjuntos de solo 200 muestras, lo que reduce su significación estadística.
- El ECE de MNLI (0,1399) es notablemente superior al de las demás tareas, lo que indica menor calibración en inferencia de lenguaje natural.
- No se documentan sesgos conocidos, datos de entrenamiento ni procesos de alineación (RLHF/DPO); esa información no está disponible.
- Riesgo de alucinación no evaluado: al emitir una decisión sobre opciones predefinidas, el fallo se manifiesta como clasificación errónea o confianza mal calibrada, no como texto inventado.
- El guardarraíl de seguridad se apoya en una declaración del autor (0,0% de falsos positivos en pruebas empresariales) sin datos públicos de validación independiente; conviene validarlo con tráfico propio antes de producción.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales documentadas, incluida la redistribución y modificación.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere adopción aún muy baja y escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Variante 1.7B Turbo FP8: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Variante 30B-A3B MLX: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Variante 1.7B Turbo MLX: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
