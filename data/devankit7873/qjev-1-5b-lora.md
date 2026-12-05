# devankit7873/QJev-1.5B-LoRA

## Resumen

QJev-1.5B-LoRA es un adaptador PEFT (LoRA de rango 16) publicado por el usuario devankit7873 sobre el modelo base AnkitNayak-dev/QJev-1.5B, que a su vez parte de Qwen2.5-1.5B-Instruct. No es un modelo generativo de propósito general: es un motor de decisión ("System 1") que, dada una descripción de contexto y una lista cerrada de opciones, devuelve la elección más probable junto con una confianza. El adaptador incluye las proyecciones LoRA de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y una cabeza MLP calibrada de dos capas (`decision_head.safetensors`).

El artefacto pesa aproximadamente 20,7 MB, lo que permite añadir capacidad de selección de acciones a entornos que ya sirven o cachean Qwen2.5-1.5B-Instruct sin duplicar pesos. Está pensado para agentes que necesitan decisiones de baja latencia (el autor reporta unos 28 ms por consulta en el ejemplo del agente autónomo) y para escenarios de enrutamiento o clasificación probabilística sobre un conjunto acotado de acciones.

El modelo se distribuye con licencia Apache 2.0, pipeline declarado de text-classification, y está orientado a inglés (`en`). Su relevancia actual radica en el patrón de "adaptador pequeño sobre backbone ya desplegado" para agentes: reduce el coste de servir un decisor especializado frente a invocar un LLM grande en cada paso del bucle agéntico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre atención de Qwen2.5-1.5B-Instruct + cabeza MLP de decisión de 2 capas (LayerNorm → Linear 1536→512 → GELU → Linear 512→10) |
| Parametros totales | Adaptador de ~20,7 MB; el backbone base Qwen2.5-1.5B-Instruct tiene 1,5B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen2.5-1.5B-Instruct, no especificada en la información) |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16 junto al backbone; el ejemplo usa QLoRA en entrenamiento) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT + `decision_head.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se compone de dos piezas. Por un lado, proyecciones LoRA de rango 16 sobre las matrices de atención del backbone Qwen2.5-1.5B-Instruct. Por otro, una cabeza MLP de decisión que recibe el estado oculto de 1536 dimensiones, lo normaliza, lo proyecta a 512 dimensiones con activación GELU y emite logits sobre hasta 10 opciones (`max_choices=10`), enmascarando las posiciones no utilizadas con -1e4. La salida es una distribución de probabilidad sobre las opciones, lo que permite reportar confianza además de la elección.

El entrenamiento se realizó, según los tags de la model card, con QLoRA sobre el dataset SargeDev/jev-distill-corpus-v3, un corpus de destilación orientado a decisiones. El autor declara métricas de accuracy, TVD (distancia de variación total) y divergencia KL, lo que sugiere que el objetivo de entrenamiento busca aproximar una distribución de referencia sobre las opciones más que una etiqueta dura. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Selección de acciones sobre un conjunto cerrado de hasta 10 opciones, devolviendo la mejor elección y un porcentaje de confianza.
- Clasificación probabilística con distribución calibrada (métricas TVD y KL declaradas).
- Razonamiento de "System 1": decisiones rápidas y de baja latencia para bucles agénticos.
- Integración con agentes de IA como módulo de enrutamiento o selección de herramienta.
- Ejecución en inglés.
- Compatible con PEFT y transformers para carga estándar, además del cliente propio `qjev`.
- No se declaran capacidades de generación libre de texto, código, matemáticas, visión, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de herramientas en agentes: dado el estado de la conversación y una lista de herramientas disponibles, el modelo elige cuál invocar y con qué confianza, sustituyendo una llamada a un LLM grande en cada paso del bucle.
- Gestión de incidencias de infraestructura: ante una descripción como "partición al 98% con cola de escritura atascada", selecciona entre expandir volumen, purgar logs o detener escrituras, tal como muestra el ejemplo de la model card.
- Agentes de control en tiempo real: el ejemplo del agente autónomo de Snake consulta el decisor solo en cruces y límites (~28 ms) y usa passthrough de <0,1 ms en tramos rectos, un patrón aplicable a robótica ligera o videojuegos.
- Triaje de tickets de soporte: clasificar cada incidencia en una de hasta 10 categorías de acción (escalar, responder con plantilla, pedir información, cerrar) con umbral de confianza para derivar los casos dudosos a revisión humana.
- Decisión de siguiente paso en pipelines de datos: elegir entre reintentar, descartar, transformar o alertar ante un fallo de procesamiento, con la ventaja de no requerir un LLM generativo completo.
- Moderación o policy routing: seleccionar la política de respuesta adecuada ante una entrada, usando la confianza para activar revisión manual cuando la distribución es plana.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| JevBench Strict | 62,53 % (tol=0,05) | Métrica declarada en la model card del adaptador |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos de decisión.

## Requisitos de hardware

- VRAM estimada: el backbone Qwen2.5-1.5B-Instruct en bfloat16 ocupa aproximadamente 3 GB; el adaptador añade ~21 MB. En cuantización de 4 bits el backbone baja a alrededor de 1 GB, aunque la información no detalla cuantizaciones soportadas del adaptador.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bfloat16; A100/H100 no son necesarias y solo aportarían margen de throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y similares; también en GPUs de 8 GB con cuantización del backbone.
- Opciones de despliegue: transformers + peft (vía oficial), cliente `qjev` (carga en una línea), y potencialmente vLLM o TGI sirviendo el backbone con el adaptador LoRA; el ejemplo del autor usa `device_map="cuda"` en bfloat16.
- Latencia: el autor reporta ~28 ms por consulta del decisor en el agente de Snake, con passthrough de <0,1 ms en rutas claras. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QJev-1.5B-LoRA | Adaptador ~20,7 MB sobre 1,5B | No disponible | Decisión sobre opciones cerradas (System 1) | Apache 2.0 | Hugging Face (131 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (según documentación pública de Qwen) | Generación de propósito general | Apache 2.0 | Hugging Face, ampliamente desplegado |
| LLM grande como decisor (p. ej. familia 7B-70B) | 7B-70B | Variable | Decisión vía prompting generativo | Variable | Hugging Face y APIs |

La ventaja diferencial del adaptador es el coste: reutiliza un backbone ya servido y añade 20,7 MB, mientras que un LLM grande como decisor multiplica la VRAM y la latencia por paso. La contrapartida es que solo resuelve selección entre opciones predefinidas y en inglés. No se dispone de comparativas numéricas publicadas frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo elige entre opciones predefinidas (máximo 10); no genera texto libre ni razonamiento encadenado.
- Soporte únicamente en inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- No se detallan sesgos conocidos ni composición del dataset de destilación, lo que dificulta auditar el comportamiento en dominios sensibles.
- Riesgo de calibración deficiente fuera de la distribución del corpus de entrenamiento: la confianza reportada puede no ser fiable en contextos novedosos.
- Depende del backbone AnkitNayak-dev/QJev-1.5B y de Qwen2.5-1.5B-Instruct; cambios de versión del backbone pueden romper la compatibilidad del adaptador.
- El repositorio tiene 0 likes y 131 descargas, con fecha de creación en 2026: validación comunitaria escasa.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del backbone base antes de uso comercial en producción.
- El benchmark JevBench Strict (62,53 %) es una métrica propia del autor; no hay validación independiente publicada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/devankit7873/QJev-1.5B-LoRA
- Hugging Face del modelo base: https://huggingface.co/AnkitNayak-dev/QJev-1.5B
- Repositorio GitHub: https://github.com/AnkitNayak-dev/QJev-1.5B
- Resultados JevBench: https://benchmarkheaven.com/jev-models
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- PEFT (Hugging Face): https://github.com/huggingface/peft
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
