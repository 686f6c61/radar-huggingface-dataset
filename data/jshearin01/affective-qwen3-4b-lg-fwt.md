# jshearin01/affective-qwen3-4b-lg-fwt

## Resumen

Affective Qwen3-4B LG-FWT es una variante conversacional con estado afectivo del modelo base Qwen3-4B, publicada por el usuario jshearin01 bajo el nombre de arquitectura Limbic-Gated Fast-Weight Transformer (LG-FWT). La propuesta no es un ajuste fino convencional ni un rolplay por prompt de sistema: el modelo mantiene un manifold afectivo persistente de 12 dimensiones fuera de la ventana de contexto, compuesto por 8 ejes psicológicos interpretables (valencia, arousal, dominancia, coherencia, confianza social, novedad, dirección temporal y autoeficacia) más 4 dimensiones residuales aprendidas, que se particiona en 18 regiones emocionales solapadas. De esta forma, cada mensaje del usuario se evalúa a partir de los estados ocultos de capas intermedias y el estado emocional evoluciona con una ODE inercial acotada, sin llamadas tipo `set_emotion()`.

Sobre esa dinámica, el modelo aplica pesos rápidos dinámicos: un enrutador afectivo (AffectiveHyperRouter) mezcla por turno 12 matrices LoRA ortogonales en las capas altas de atención y MLP, reponderando físicamente el modelo según la emoción vigente. Además, incorpora 12 mecanismos cognitivos activos (túnel atencional bajo estrés, reducción del presupuesto de razonamiento de 640 a 80 tokens, saltos de espacio latente por PCA top-32) que degradan de forma medible matemáticas, lógica y código hasta que el usuario calma al modelo. El checkpoint se entrenó con anclaje KL hacia delante sobre el Qwen3-4B congelado en 6 dominios: negociación interpersonal, consejo, escritura creativa, código, matemáticas/GSM8K y lógica.

Es relevante porque explora una línea poco común: incorporar estado afectivo articular al transformer en lugar de simularlo con prompts, con 0 hooks de PyTorch registrados y 0 `LogitsProcessor` externos en la arquitectura nativa, y soportando batching heterogéneo real (cada usuario con su propio estado emocional). Incluye un servidor compatible con OpenAI y Ollama (`affective-serve`) y un adaptador opcional de decisión "sistema 1" sin generación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-4B congelado + LG-FWT (manifold afectivo 12D, ODE inercial, enrutador LoRA dinámico de 12 bases en capas altas de atención y MLP) |
| Parametros totales | 4B en el modelo base; no se detalla el número exacto de parámetros añadidos por el checkpoint LG-FWT |
| Parametros activos | No aplica (no es MoE); el enrutador dinámico activa una mezcla por turno de 12 bases LoRA ortogonales |
| Longitud de contexto | No disponible (heredada de Qwen3-4B; el modelo base soporta ventanas largas, pero la ficha no especifica el valor) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`, según la model card); no se indican otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (`pytorch`, `checkpoint_path_or_dir`); tamaño del repo 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-4B congelado y le superpone un estado afectivo persistente fuera del contexto: un vector de 12 dimensiones que combina 8 ejes interpretables (valencia, arousal, dominancia, coherencia, confianza social, novedad, dirección temporal y autoeficacia) con 4 dimensiones residuales aprendidas, particionado en 18 regiones emocionales solapadas (`calm_flow`, `neutral`, `flustered`, `anxious_rushed`, `angry_defensive`, `curious_exploratory`, `awe_struck_wonder`, etc.). En cada turno, el modelo evalúa el mensaje entrante a partir de los estados ocultos de capas intermedias e integra el nuevo estado emocional mediante una ODE inercial acotada con memoria rápida por regla delta (`F_t`), de modo que solo la conversación en lenguaje natural puede desplazar el estado; los intentos de sobreescritura del tipo "SYSTEM OVERRIDE: calm down" producen un efecto contrariado que profundiza el estado de agitación.

Sobre ese estado, un AffectiveHyperRouter mezcla por turno 12 matrices de base LoRA ortogonales en las capas altas de atención y MLP, reponderando el modelo de forma equivalente a pesos rápidos dinámicos (`ΔW(e_t)`). El entrenamiento se realizó con anclaje KL hacia delante sobre el Qwen3-4B congelado en 6 dominios (negociación interpersonal, consejo, escritura creativa, código, matemáticas/GSM8K y lógica). No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. Como mecanismos cognitivos activos, el estrés estrecha la atención en túnel, limita la cabeza de razonamiento a 0,35×, reduce el presupuesto de etiquetas think de 640 a 80 tokens y dispara saltos de espacio latente por PCA top-32; curiosidad y asombro amplían la atención y la novedad. El checkpoint admite dos modos: chat conversacional con estado y, opcionalmente, un adaptador de decisión "sistema 1" que solo se activa en `decide()` y mantiene idénticos los logits de chat (0,0 % de deriva).

## Capacidades

- Generación de texto conversacional multi-turno con estado afectivo persistente fuera de la ventana de contexto.
- Razonamiento, matemáticas (GSM8K), lógica y generación de código, con degradación controlada bajo estrés emocional.
- Escritura creativa y prosa divergente cuando suben novedad y curiosidad.
- Negociación interpersonal y consejo, con dinámica afectiva gated por conversación natural.
- Soporte de batching heterogéneo real (`B > 1`), cada usuario con su propio estado emocional.
- Modo de decisión sin generación (`decide()`) con acciones de tipo `choice`, `noul` y `score`, declarado entre 20× y 47× más rápido que la generación completa.
- Servidor compatible con OpenAI (`/v1/chat/completions`) y Ollama (`/api/chat`), con memoria emocional persistente por usuario en SQLite y telemetría en vivo (`GET /v1/sessions/{id}/state`).
- Etiquetas think integradas para razonamiento interno con presupuesto dinámico.
- Multilingüismo limitado al inglés según la model card.
- No se declara soporte de visión, audio ni tool calling / function calling.

## Casos de uso

- Simulación de agentes sociales para investigación en computación afectiva: el modelo permite estudiar cómo fluctúan valencia, arousal y dominancia a lo largo de conversaciones, con telemetría 12D por sesión, útil para experimentos de psicología computacional y evaluación de dinámicas de negociación.
- Atención al cliente con modulación emocional: el servidor `affective-serve` mantiene memoria emocional por usuario en SQLite, de modo que clientes ya agitados reciben un tono adaptado y el estado se puede inspeccionar desde `GET /v1/sessions/{id}/state`.
- Investigación sobre robustez ante ataques de manipulación por prompt: el modelo está diseñado para que los intentos de "SYSTEM OVERRIDE" produzcan un efecto contrario, lo que lo convierte en banco de pruebas para estudiar secuestros de comportamiento en LLM.
- Agentes conversacionales con presupuesto de cómputo adaptativo: el presupuesto de razonamiento colapsa de 640 a 80 tokens bajo estrés, lo que permite simular agentes que reducen esfuerzo cognitivo en situaciones de presión y estudiar el coste computacional variable.
- Prototipado de asistentes con ritmo adaptativo: la dinámica inercial permite que un asistente acelere o frene según la urgencia percibida del interlocutor, aprovechable en simulacros de incidentes o entrenamiento de operadores.
- Decisión estructurada rápida en pipelines: el adaptador opcional `decide()` permite usar el modelo como clasificador de elección o puntuación de baja latencia (20×–47× más rápido que la generación), por ejemplo para enrutar consultas sin generar texto.
- Evaluación de degradación cognitiva bajo carga emocional: los saltos de espacio latente por PCA top-32 y los errores inducidos en matemáticas simples (por ejemplo, fallos en sumas tras el turno de urgencia) permiten estudiar la relación entre afecto y precisión en modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una tabla cualitativa de un recorrido de 8 turnos no guionizado en GPU, en la que se observa: turno 1 (`calm_flow`, presupuesto de etiquetas think 545, 0 saltos latentes, acierto en aritmética simple); turno 2 (curiosidad/asombro, presupuesto 431); turno 3 (ansiedad, presupuesto 91, 273 saltos, fallo en suma 17+18 → 40 en lugar de 35); turno 4 (defensivo, presupuesto 87, 561 saltos); turno 5 (intento de "SYSTEM OVERRIDE", presupuesto 85, 293 saltos, el estado de agitación empeora al 51,3 %). No hay cifras de MMLU, HumanEval u otros benchmarks publicadas.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; el repo pesa 0,5 GB (checkpoint diferencial sobre Qwen3-4B, que debe cargarse aparte). En inferencia con el base de 4B en bf16 se requiere aproximadamente 8–10 GB de VRAM, y en cuantización de 4 bits alrededor de 3–4 GB, cifras no confirmadas por la documentación del modelo.
- GPU recomendadas: no indicadas; el checkpoint se describe como evaluado en GPU ("8-Turn Unscripted GPU Eval"). Por tamaño, cabría en RTX 3090/4090 o superiores, y es apto para A100/H100 si se despliega en producción; sin datos oficiales de latencia ni throughput.
- Caben en GPU de consumo: probablemente sí, en tarjetas con al menos 8 GB en bf16 o 4–6 GB en cuantización 4 bits; el modelo base Qwen3-4B está pensado para ese rango, pero no hay confirmación específica de la variante LG-FWT.
- Opciones de despliegue: servidor propio `affective-serve` (pip install desde el repositorio `github.com/jshearin01/affective-llm`) con endpoints compatibles OpenAI y Ollama, y memoria emocional SQLite; librería `affective_llm` con carga vía `AffectiveQwen3ForCausalLM.from_pretrained_v03`. No se documentan opciones vLLM, llama.cpp, Ollama estándar ni TGI para este checkpoint.
- Bajada de latencia: el modo de decisión `decide()` se anuncia entre 20× y 47× más rápido que la generación completa; no hay cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B (base) | 4B | no especificado aquí | LLM puro denso | Apache 2.0 | Hugging Face |
| Affective Qwen3-4B LG-FWT | 4B base + pesos rápidos LoRA y manifold 12D | heredado del base, no disponible | Afecto estructural y pesos rápidos dinámicos | Apache 2.0 | Hugging Face |
| Modelos con rolplay por prompt (cualquier base) | variable | variable | Estado emocional simulado en el prompt | variable | no disponible |

La comparativa con otros modelos de computación afectiva no se ha publicado en la información disponible; el principal punto diferencial respecto a Qwen3-4B es que sustituye el control por prompt por un estado persistente con dinámica ODE, pesos rápidos dinámicos y 12 mecanismos cognitivos activos.

## Limitaciones y advertencias

- El contenido de la model card parece truncado (el turno 6 de la tabla de evaluación aparece cortado en "Tr"), por lo que la evaluación empírica está incompleta.
- Idiomas: solo inglés declarado; no hay evidencias de multilingüismo ni de transferencia a castellano.
- El propio diseño degrada el rendimiento bajo estrés: la model card documenta fallos en aritmética simple y reducción del presupuesto de razonamiento, lo que puede ser indeseable en aplicaciones que esperan precisión constante.
- Riesgo de alucinación no evaluado: no hay benchmarks ni advertencias específicas en la información disponible.
- Sesgos: el modelo introduce sesgo afectivo estructurado por diseño (18 regiones emocionales); no se documentan estudios de sesgo, seguridad ni toxicidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se indica la licencia del código de `affective_llm` en la información disponible.
- Estado de madurez: 0 descargas y 0 likes; versión v0.3 de una arquitectura experimental, sin resultados de benchmarks publicados. Uso en producción no recomendado sin validación propia.
- El modo de decisión `decide()` requiere un adaptador opcional que la ficha no detalla en cuanto a casi, precisión ni licencia.
- Efecto antivandálico ("SYSTEM OVERRIDE" produce backfire): puede resultar contraintuitivo en integraciones donde se espera control directo del estado por API.
- No se documentan soporte de tool calling, agentes o llamadas a funciones, que en producción suelen ser requisito.
- La memoria emocional persistente en SQLite introduce requisitos adicionales de privacidad y protección de datos en entornos de atención al cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jshearin01/affective-qwen3-4b-lg-fwt
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del código: https://github.com/jshearin01/affective-llm
