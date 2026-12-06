# francescothor1/thorjev

## Resumen

Thorjev es un ajuste fino mediante LoRA de los modelos Spark-X2.5 (en sus variantes de 4B y 1.7B) desarrollado por el usuario francescothor1, orientado específicamente a la generación de decisiones tipadas dentro del framework Rizzo Flow. A diferencia de un modelo conversacional al uso, este modelo no genera texto: recibe un estado no estructurado y produce decisiones con tipo (`boolean`, `choice`, `score`) acompañadas de sus probabilidades. Cada consulta se resuelve con un único forward pass, leyendo la softmax sobre los logits de las letras de respuesta (`A`, `B`, …) en la última posición del prompt.

El modelo base es la familia Spark-X2.5 de XHToken, con arquitectura transformer y pesos en BF16. El repositorio incluye tanto los adaptadores PEFT (r 16, alpha 32) como los modelos fusionados en safetensors BF16 (8,2 GB para el 4B) y en varios formatos GGUF (BF16, Q8_0 y Q4_K_M). Los parámetros totales reportados en safetensors ascienden a 4.112.079.360, correspondientes a la variante de 4B fusionada.

Su relevancia radica en que aborda un problema concreto de los sistemas de agentes: convertir salidas de modelos en decisiones estructuradas y calibradas, en lugar de texto libre que luego hay que parsear. El ajuste se entrenó con los prompts exactos de `PROMPT_VERSION = "spark-decisions-v3"` del proyecto Rizzo Flow, y el autor advierte que cualquier otro formato de prompt puede inutilizar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Spark-X2.5, `spark2_5` en GGUF) con adaptadores LoRA |
| Parametros totales | 4.112.079.360 (variante 4B fusionada); variante 1.7B tambien incluida |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); safetensors BF16; adaptadores PEFT |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (BF16, Q8_0, Q4_K_M), adaptadores PEFT |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Spark-X2.5 de XHToken, cuyo código (`modeling_spark.py`) se mantiene sin cambios y requiere `trust_remote_code=True` al cargarse con transformers. El ajuste fino se realizó exclusivamente sobre los adaptadores LoRA (rango 16, alpha 32), sin modificar los pesos base. La innovación clave del entrenamiento es que no existe un objetivo de texto: la pérdida es una entropía cruzada suave entre la distribución objetivo y la softmax calculada sobre los logits de las letras de respuesta en la última posición del prompt. De este modo, el modelo aprende a asignar probabilidades calibradas a cada opción de respuesta.

El entrenamiento se hizo con los prompts exactos de la versión `spark-decisions-v3` (commit `c30cc63`) del proyecto Rizzo Flow. El autor indica que el split de test del benchmark `LocalLLaMA/typed-decisions` no se usó durante el entrenamiento: se excluyó la configuración Open-Jev que comparte flujos (`workflow-controls-v1`) y cualquier estado de entrenamiento que contuviera texto del conjunto de test. Los historiales de entrenamiento (argumentos, pérdida y evaluaciones de desarrollo) están disponibles en `training/history.json` y `training/history-1.7b.json`.

## Capacidades

- Clasificación y decisión tipada: produce decisiones de tipo `boolean`, `choice` y `score` con sus probabilidades asociadas.
- Lectura de logits: la respuesta se obtiene de la softmax sobre las letras de respuesta (`A`, `B`, …) en la última posición, no de texto generado.
- Un único forward pass por consulta, lo que reduce la latencia frente a esquemas de generación autoregresiva.
- Soporte de cuantización GGUF para despliegue en llama.cpp (release b11081) y safetensors para transformers y MLX.
- Compatibilidad con backend MLX (Apple Silicon y MLX-CUDA) usando el checkpoint safetensors.
- No orientado a conversación: en una aplicación de chat se comporta como un Spark-X2.5 ligeramente modificado y el ajuste no aporta nada en ese contexto.
- Capacidades multilingües limitadas al inglés (`en`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Clasificación de tickets de atención al cliente: el modelo recibe el estado del ticket y devuelve una decisión tipada (categoría, prioridad o score de urgencia) con probabilidad asociada. El benchmark reporta 0,710 de accuracy en el flujo `customer_service`.
- Procesamiento de facturas: dado el estado de una factura, el modelo decide la acción a tomar (aprobar, revisar, rechazar) con una distribución de probabilidad calibrada. Flujo `invoice_processing` con 0,714 de accuracy.
- Triage de incidentes de seguridad: clasificación de incidentes en categorías de respuesta con scores de confianza, útil para enrutar alertas. Flujo `security_incidents` con 0,674 de accuracy.
- Control de flujos de agentes: selección de la siguiente acción en un pipeline de agente a partir del estado de ejecución, sustituyendo reglas heurísticas por decisiones probabilísticas.
- Enrutamiento con umbral de confianza: al devolver probabilidades calibradas (ECE 0,112 en Q8_0), permite derivar a revisión humana los casos con baja confianza.
- Despliegue en hardware modesto: la variante Q4_K_M (2,6 GB) permite ejecutar el modelo en GPUs con poca memoria manteniendo resultados prácticamente idénticos en el benchmark (0,650 de accuracy frente a 0,648 en Q8_0).
- Integración en pipelines existentes mediante el servidor de Rizzo Flow (`rizzo serve`), que descarga el modelo por commit y verifica el sha256 de cada archivo.

## Benchmarks y rendimiento

Resultados sobre el split de test de `LocalLLaMA/typed-decisions` (config `all`, 400 casos, 2.000 decisiones), medidos con llama.cpp b11081 sobre CUDA en una RTX 5060 Ti:

| Modelo | Accuracy ↑ | KL from gold ↓ | Brier ↓ | ECE ↓ | p50 por caso |
|---|---:|---:|---:|---:|---:|
| Spark-X2.5-4B Q8_0, base | 0,574 | 2,899 | 0,480 | 0,349 | 201 ms |
| This model, Q8_0 | 0,648 | 0,452 | 0,205 | 0,112 | 195 ms |
| TypeSafe Jev 1.13.0 (de su dataset card, no re-medido) | 0,727 | 1,442 | 0,148 | – | – |

La mejora en accuracy es de +0,074 con intervalo del 95% de [+0,050, +0,101] (bootstrap emparejado sobre casos). En una RTX PRO 6000 el mismo archivo puntúa 0,650 / 0,454 / 0,205 / 0,111, con una diferencia entre GPUs inferior a 0,002. La variante Q4_K_M puntúa 0,650 / 0,436 / 0,201 / 0,093 con p50 de 198 ms, empatada con Q8_0 en este benchmark (+0,002 [−0,011, +0,015]); el autor advierte que en los pesos originales Q4_K_M costó 4 puntos en los fixtures de SemIf, no re-ejecutados aquí.

Resultados por flujo (accuracy / KL): customer_service 0,710 / 0,350; invoice_processing 0,714 / 0,506; security_incidents 0,674 / 0,434; agent_trace_ob (datos truncados en la información disponible).

## Requisitos de hardware

- VRAM estimada: 2,6 GB para Q4_K_M, 4,4 GB para Q8_0, 8,2 GB para BF16 (variante 4B); 1,8 GB para Q8_0 y 3,4 GB para BF16 en la variante 1.7B.
- GPU recomendadas: RTX 5060 Ti (medida de referencia del autor), RTX PRO 6000; cualquier GPU con al menos 3 GB de VRAM para Q4_K_M.
- Cabe en GPU de consumo: sí, la variante Q4_K_M en GPUs con 3-4 GB y la Q8_0 en GPUs con 5-6 GB.
- Opciones de despliegue: llama.cpp (release b11081), Rizzo Flow (`rizzo serve`), transformers con `trust_remote_code=True`, backend MLX (Apple Silicon o MLX-CUDA).
- Latencia: p50 de 195 ms por caso en Q8_0 y 198 ms en Q4_K_M sobre RTX 5060 Ti.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (typed-decisions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| This model (4B, Q8_0) | 4,1B | no disponible | 0,648 | Apache 2.0 | Hugging Face |
| Spark-X2.5-4B base | 4B | no disponible | 0,574 | no disponible | Hugging Face |
| TypeSafe Jev 1.13.0 | no disponible | no disponible | 0,727 | no disponible | no disponible |

El modelo base Spark-X2.5-4B sirve como referencia directa del efecto del ajuste LoRA: +0,074 de accuracy y una reducción notable de KL (2,899 a 0,452), Brier (0,480 a 0,205) y ECE (0,349 a 0,112). TypeSafe Jev 1.13.0 obtiene mejor accuracy (0,727) y mejor KL (1,442) según su dataset card, aunque esos valores no fueron re-medidos por el autor en la misma máquina.

## Limitaciones y advertencias

- El modelo no genera texto: está diseñado para leerse, no para conversar. En una aplicación de chat se comporta como un Spark-X2.5 apenas modificado y el ajuste no aporta valor.
- Dependencia estricta del formato de prompt: el adaptador se entrenó con los prompts exactos de `PROMPT_VERSION = "spark-decisions-v3"` (commit `c30cc63`); cualquier otro formato puede inutilizarlo.
- Solo soporta inglés (`en`).
- Riesgo de alucinación no evaluado en la información disponible; al ser un clasificador de decisiones, el riesgo se traslada a decisiones mal clasificadas con confianza alta.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no se pronuncia sobre la licencia del modelo base Spark-X2.5, que conviene verificar por separado.
- El modelo no está afiliado a TypeSafe ni es Jev, según aclara el autor.
- Q4_K_M puede degradar el rendimiento en datos distintos al benchmark: en los pesos originales costó 4 puntos en los fixtures de SemIf, por lo que conviene validarlo con datos propios antes de usarlo en producción.
- La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/francescothor1/thorjev
- Modelo base 4B: https://huggingface.co/XHToken/Spark-X2.5-4B
- Modelo base 1.7B: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Repositorio Rizzo Flow: https://github.com/Rizzo-AI-Academy/rizzo-flow
- Variante 1.7B en Hugging Face: https://huggingface.co/rizzoaiacademy/rizzo-flow-1.7b
- Dataset de benchmark: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
