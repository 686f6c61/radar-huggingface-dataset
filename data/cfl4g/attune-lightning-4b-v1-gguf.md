# cfl4g/attune-lightning-4b-v1-gguf

## Resumen

Attune Lightning 4B v1 (GGUF) es un ajuste fino mediante LoRA del modelo h2oai/h2o-lightning-4b, desarrollado por el usuario cfl4g para Attune, una aplicación local de grabación de reuniones y transcripción en vivo para macOS. El modelo no es un chat de propósito general: está especializado en responder preguntas de decisión de un solo token (elección entre opciones y sí/no) sobre transcripciones de llamadas en inglés y danés, alimentando las funciones de segmentación de temas, detección de bucles abiertos, seguimiento de agenda, decisiones y elementos de acción de la aplicación.

Con 4.205.751.296 parámetros y una ventana de contexto operativa de 8192 tokens según la configuración de despliegue recomendada, se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M y Q5_K_M) para su uso con llama.cpp a través del endpoint /v1/systemone. El modelo conserva los metadatos qwen35.decision.* y tokenizer.chat_template.systemone del GGUF base, lo que condiciona fuertemente su integración.

Su relevancia actual es acotada pero específica: demuestra un patrón de especialización extrema en tareas de decisión sobre transcripciones, con calibración preservada mediante una pérdida que combina entropía cruzada y divergencia KL frente a probabilidades de profesor calibradas. La licencia Apache 2.0 facilita su reutilización, aunque su diseño de un solo token lo aleja de los casos de uso conversacionales habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de h2oai/h2o-lightning-4b); detalles arquitectónicos del base no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en la configuración de llama-server recomendada (-c 8192) |
| Tipos de cuantizacion | Q4_K_M (imatrix), Q5_K_M (imatrix) |
| Idiomas soportados | Inglés (en), danés (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16 convertido desde pesos fusionados; distribución en Q4_K_M y Q5_K_M) |

## Arquitectura y entrenamiento

El modelo parte de h2oai/h2o-lightning-4b y se ajusta con LoRA en BF16. La innovación principal reside en la función de pérdida: una pérdida de logits de candidato en una única posición (la posición de "Answer:") con temperatura escalada para coincidir con llama-server (choice = 0.75, noul = 0.80). Esta pérdida combina entropía cruzada con divergencia KL frente a probabilidades de profesor calibradas, con el objetivo de preservar la calibración en los umbrales de decisión que utiliza Attune. Es decir, el modelo no genera texto libre, sino que selecciona entre candidatos predefinidos.

El conjunto de entrenamiento emplea transcripciones de reuniones públicas y sintéticas en inglés y danés, sin grabaciones privadas ni de usuarios reales, y se divide a nivel de reunión para evitar fugas entre entrenamiento y validación. Los pesos fusionados se convierten a GGUF F16 copiando los metadatos qwen35.decision.* y tokenizer.chat_template.systemone del GGUF base, se calibran con una importance matrix (imatrix) y se cuantizan a Q4_K_M y Q5_K_M.

## Capacidades

- Respuesta a preguntas de decisión de un solo token: elección entre opciones (choice) y sí/no (noul) sobre transcripciones de llamadas en vivo.
- Segmentación de temas y nombrado de temas dentro de una reunión.
- Detección de bucles abiertos: preguntas sin responder, desacuerdos y elementos aparcados.
- Detección de cierre de bucles y seguimiento de agenda.
- Identificación de decisiones y elementos de acción.
- Detección de cierre o wrap-up de la reunión.
- Alertas personalizadas y análisis de sentimiento en vivo.
- Verificación de memoria (recall verification) y atribución de nombres de hablantes.
- Soporte bilingüe inglés y danés.
- No soporta generación de texto libre ni conversación general; no se documenta tool calling ni razonamiento multi-paso.

## Casos de uso

- Grabación de reuniones en local en macOS: el modelo alimenta Attune para segmentar y nombrar temas en tiempo real a partir de la transcripción, aprovechando su ventana de 8192 tokens para mantener contexto de la llamada en curso.
- Detección de elementos de acción: clasifica fragmentos de transcripción para identificar tareas asignadas, adecuado por su entrenamiento específico sobre reuniones en inglés y danés.
- Seguimiento de agenda: responde preguntas de decisión sobre si un punto de la agenda se ha tratado o cerrado, integrándose en el flujo de la aplicación mediante el endpoint /v1/systemone.
- Alertas en vivo: evalúa condiciones personalizadas definidas por el usuario sobre la transcripción y devuelve una decisión binaria calibrada, útil para avisos en tiempo real.
- Análisis de sentimiento por turno: clasifica el tono de intervenciones concretas con decisiones de un solo token, manteniendo baja latencia en llamadas en vivo.
- Atribución de hablantes y verificación de memoria: apoya la identificación de quién dijo qué y la comprobación de que la información recordada coincide con la transcripción, en un contexto de privacidad local sin envío de datos a la nube.
- Reuniones bilingües inglés-danés: cubre escenarios de equipos mixtos donde se alternan ambos idiomas, gracias al entrenamiento conjunto en las dos lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,8 GB para Q4_K_M (2.741.245.984 bytes) y 3,1 GB para Q5_K_M (3.091.699.744 bytes), más el espacio de caché KV.
- Cabe en GPU de consumo: sí, cualquier GPU con 4 GB o más de VRAM puede ejecutar la cuantización Q4_K_M; se recomienda 6-8 GB para margen con caché KV.
- GPU recomendadas: no se especifican; por tamaño, tarjetas de consumo tipo RTX 3060/4060 en adelante son suficientes. Para despliegues con múltiples peticiones concurrentes (-np 4), se aconseja mayor VRAM.
- Opciones de despliegue: llama.cpp mediante llama-server con el endpoint /v1/systemone; la model card proporciona una configuración concreta (-c 8192 -b 2048 -ub 2048 -np 4 -fa on -ctk q8_0 -ctv q8_0 --kv-unified --cache-ram 256 --ctx-checkpoints 8). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; al tratarse de decisiones de un solo token, la latencia por petición es baja por diseño, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Attune Lightning 4B v1 | 4,2 B | 8192 | GGUF (Q4_K_M, Q5_K_M) | Apache 2.0 | Decisiones de un token sobre transcripciones (en/da) |
| h2oai/h2o-lightning-4b (base) | 4,2 B | no disponible | safetensors/GGUF | Apache 2.0 | Modelo base de propósito general |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos especializados comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat de propósito general: solo responde preguntas de decisión de un solo token; usarlo para generación libre producirá resultados no válidos.
- Dependencia estricta del endpoint /v1/systemone de llama-server y de los metadatos qwen35.decision.* y tokenizer.chat_template.systemone; otros servidores o endpoints no funcionarán correctamente.
- Cobertura lingüística limitada a inglés y danés; no se garantiza rendimiento en castellano ni en otras lenguas.
- Riesgo de alucinación en las decisiones: aunque la calibración se preserva con divergencia KL, los umbrales de decisión pueden fallar en transcripciones ruidosas o con habla solapada.
- Sesgos: no se documentan análisis de sesgo; el entrenamiento con transcripciones sintéticas y públicas puede no representar dominios especializados.
- Ventana de contexto de 8192 tokens: transcripciones muy largas requieren truncado o segmentación, lo que puede perder contexto relevante.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, lo que sugiere poca validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento de la licencia del modelo base recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cfl4g/attune-lightning-4b-v1-gguf
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Repositorio de Attune: https://github.com/cfl4g/attune
