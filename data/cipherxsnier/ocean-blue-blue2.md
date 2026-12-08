# cipherxsnier/ocean-blue-blue2

## Resumen

Ocean Blue: Blue-2 es un ajuste fino (fine-tuning) por LoRA fusionado sobre Qwen2.5-3B-Instruct, publicado por el usuario cipherxsnier bajo el paraguas del proyecto "Ocean Blue". El modelo se presenta como un especialista en familias concretas de razonamiento estructurado (verificación de libros contables, afirmaciones basadas en logs, comparación de notas obsoletas frente a recientes, ordenación de líneas y lectura de código), no como un modelo de chat generalista. Su entrenamiento se realizó mediante un bucle de destilación con rejection sampling: un profesor abierto (Qwen2.5-14B-Instruct) genera respuestas a puzles evaluados por código y solo se conservan las soluciones que el evaluador verifica (1.464 soluciones, 3 épocas).

Arquitectura transformer decoder-only heredada de Qwen2.5, con 3.085.938.688 parámetros totales y pesos en safetensors. El repositorio ocupa 6,2 GB y la librería declarada es transformers. El modelo base aporta una ventana de contexto de 32.768 tokens (característica estándar de Qwen2.5-3B-Instruct), aunque la model card no la documenta explícitamente.

Su relevancia es acotada: con solo 60 descargas y 0 likes en el momento de la consulta, es un experimento de nicho. Resulta interesante como ejemplo de pipeline de destilación con verificación por código sobre un modelo pequeño, pero su licencia qwen-research restringe el uso a fines no comerciales, lo que limita seriamente su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA fusionado |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement); uso no comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atención de causalidad estándar y rope, y aplica un ajuste fino LoRA que se fusiona posteriormente en los pesos base. El proceso de entrenamiento descrito es un bucle de destilación: se parte de un profesor abierto (Qwen2.5-14B-Instruct), se generan respuestas a puzles con evaluación automática por código, se filtran mediante rejection sampling y solo las respuestas que pasan el evaluador se usan como datos de entrenamiento. El conjunto final consta de 1.464 soluciones verificadas, entrenadas durante 3 épocas. El autor afirma explícitamente que no se utilizaron salidas de Claude ni de otros modelos cerrados.

No se documentan detalles sobre la composición del dataset más allá de las cinco familias de tareas evaluadas, ni sobre el uso de RLHF o DPO. La innovación principal es metodológica (verificación por código antes de aceptar datos de destilación), no arquitectónica.

## Capacidades

- Razonamiento estructurado especializado en cinco familias: verificación de libros contables, afirmaciones basadas en logs, comparación de notas obsoletas frente a recientes, ordenación de líneas y lectura de código.
- Generación de texto y respuestas conversacionales básicas, heredadas del modelo base.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (heredada de Qwen2.5-3B-Instruct).
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base lo soporta, pero no hay evidencia de que el ajuste fino lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- El autor indica explícitamente que es un especialista, no un modelo de chat general.

## Casos de uso

- Verificación de libros contables y registros financieros: el modelo alcanza un 95% en tareas de "ledger checking" según la model card, por lo que puede integrarse en pipelines de auditoría automática para detectar inconsistencias en asientos.
- Validación de afirmaciones basadas en logs: con un 100% en "log-based claims", es adecuado para sistemas que comprueban si una afirmación sobre el estado de un sistema se corresponde con los registros de log disponibles.
- Detección de notas obsoletas frente a recientes: con un 70% en "stale vs fresh notes", puede usarse en gestores de documentación o bases de conocimiento para marcar entradas desactualizadas.
- Ordenación de líneas en artefactos estructurados: con un 25% en "line ordering", su uso debe limitarse a escenarios donde el coste del error sea bajo o se combine con verificación humana.
- Lectura y extracción de información de código: con un 22% en "code reading", es útil como apoyo en herramientas de análisis estático o revisión de parches, siempre con validación posterior.
- Investigación sobre destilación con verificación por código: el modelo sirve como caso de estudio reproducible para investigadores que quieran replicar el bucle de rejection sampling con un profesor de 14B sobre un alumno de 3B.
- Evaluación comparativa de modelos pequeños especializados: útil en entornos de investigación para medir la brecha entre un alumno de 3B y un profesor de 14B en tareas de razonamiento estructurado.

## Benchmarks y rendimiento

Resultados publicados por el autor en un test held-out de 300 tareas evaluadas por código:

| Familia | Blue-2 antes | Blue-2 después | Profesor (14B) |
|---|---|---|---|
| Verificación de libros contables | 37% | 95% | 82% |
| Afirmaciones basadas en logs | 60% | 100% | 92% |
| Notas obsoletas frente a recientes | 28% | 70% | 62% |
| Ordenación de líneas | 13% | 25% | 33% |
| Lectura de código | 3% | 22% | 17% |
| **Global** | **28%** | **62,3%** | **57%** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16 (aproximadamente 6,2 GB), se necesitan al menos 8 GB de VRAM; en cuantización de 8 bits, unos 4 GB; en 4 bits, unos 2,5 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con throughput alto; RTX 4090 o RTX 3090 para inferencia en fp16 con lote pequeño.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 en adelante y GPUs con 8 GB o más en cuantización de 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama tras convertir los pesos a GGUF (no se proporcionan GGUF en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue: Blue-2 | 3,09B | no disponible (base: 32.768) | 62,3% global en test propio de 300 tareas | qwen-research (no comercial) | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | no evaluado en el test del autor | Apache 2.0 (según el modelo base) | Hugging Face |
| Qwen2.5-14B-Instruct (profesor) | 14B | 32.768 | 57% global en el test del autor | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3,21B | 128.000 | no disponible en esta comparativa | Llama 3.2 Community License | Hugging Face |

La comparación con Qwen2.5-3B-Instruct es la más directa, ya que Blue-2 es un ajuste fino del mismo. No hay datos independientes que confirmen que el ajuste fino no degrade capacidades generales del modelo base.

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial (investigación o evaluación). No apto para producción comercial sin autorización.
- Especialista, no generalista: el propio autor advierte que no es un modelo de chat general; su rendimiento fuera de las cinco familias evaluadas no está documentado.
- Rendimiento bajo en ordenación de líneas (25%) y lectura de código (22%): no debe usarse en estas tareas sin verificación humana o de código.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de calibración; al ser un modelo de 3B, el riesgo es alto en dominios fuera de su especialización.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no documentados; se desconoce si el ajuste fino degradó capacidades multilingües del modelo base.
- Contexto: la model card no especifica la ventana de contexto efectiva tras el ajuste fino.
- Datos de benchmarks no verificados de forma independiente: proceden únicamente de la model card del autor.
- El repositorio incluye enlaces a servicios de pago y de "prueba de modelo" (aioceanblue.com) que no forman parte del modelo; deben tratarse con cautela.
- Trazabilidad limitada: 60 descargas y 0 likes; sin revisión comunitaria ni evaluaciones externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Profesor utilizado en la destilación: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Servicio de prueba citado por el autor: https://aioceanblue.com/agentproof/prove/
- Página de pago del piloto citada por el autor: https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
