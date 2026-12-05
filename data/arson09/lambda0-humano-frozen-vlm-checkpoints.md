# Arson09/lambda0-humano-frozen-vlm-checkpoints

## Resumen

λ₀ HUMANO (frozen VLM) es una colección de ocho checkpoints de política robótica derivados del modelo λ₀ de 2B parámetros de Symbiosis Robotics, ajustados de forma independiente para cada suite del benchmark HUMANO de loco-manipulación humanoide. El autor (Arson09) publica estos pesos como material reproducible: todos parten del checkpoint de preentrenamiento `lambda-humanoid/lambda0-midtrain-100k` y se especializan por suite manteniendo congelado el backbone VLM (Qwen3.5) y entrenando únicamente el experto de acción, los módulos de condicionamiento y las cabezas de acción `robot_sonic_dex3`.

El interés de esta publicación es doble. Por un lado, ofrece un conjunto de políticas ya entrenadas (20.000 pasos de optimización, batch global 128, predicción de velocidad) listas para inferencia sobre el contrato de 46 dimensiones de propiocepción y 78 dimensiones de acción del robot Sonic Dex3. Por otro, documenta de forma explícita el protocolo de normalización por suite (estadísticas `q01/q99` calculadas solo sobre el split de entrenamiento de cada suite, con protección `scale=1.0` en las dimensiones constantes del pulgar 64 y 71), lo que facilita la evaluación controlada y la comparación entre suites.

No se trata de un modelo de lenguaje generalista: es un artefacto de robótica con pipeline `robotics`, pesos en safetensors y un repositorio de 4,8 GB que empaqueta ocho subdirectorios autocontenidos. La relevancia actual reside en que permite reproducir y auditar el ajuste por suite de un VLM congelado en tareas de manipulación humanoide sin necesidad de reentrenar el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (backbone Qwen3.5) con experto de acción y cabezas `robot_sonic_dex3`; backbone congelado |
| Parametros totales | 2B (modelo base λ₀); parámetros entrenables limitados al experto de acción, módulos de condicionamiento y cabezas de acción |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes GGUF/AWQ indicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) más `config.json`, `processor_config.json`, `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` |
| Pipeline | robotics |
| Tamaño del repositorio | 4,8 GB |
| Suites incluidas | basic, advanced, movement, object, goal, condition, spatial, long |
| Contrato de acción | `robot_sonic_dex3` (`id=5`), propiocepción 46-D, acción 78-D |
| Pasos de entrenamiento por suite | 20.000, batch global 128, predicción de velocidad |

## Arquitectura y entrenamiento

Cada checkpoint es una política de loco-manipulación construida sobre un backbone VLM Qwen3.5 de 2B parámetros que permanece congelado durante el ajuste fino (`--freeze_vlm`). Sobre ese backbone se entrena un experto de acción, módulos de condicionamiento y las cabezas de acción que producen el vector de 78 dimensiones del contrato `robot_sonic_dex3`, consumiendo 46 dimensiones de propiocepción. El objetivo de entrenamiento es predicción de velocidad, no predicción directa de posición.

Los ocho checkpoints se inicializan desde `lambda-humanoid/lambda0-midtrain-100k` y se ajustan de forma independiente sobre las demostraciones in-distribution de cada suite del benchmark HUMANO, con 20.000 pasos de optimización y batch global 128 en todos los casos. Cada subdirectorio incluye un `data_bundle/manifest.json` y ficheros `data_bundle/stats/*.json` con estadísticas de normalización `q01/q99` calculadas estrictamente sobre el split de entrenamiento de esa suite; en las dimensiones 64 y 71 (pulgar), que son constantes, se aplica una protección con `scale=1.0` para evitar división por valores degenerados. No se documentan en la información disponible el número de tokens de entrenamiento del backbone ni detalles de RLHF/DPO, ya que el backbone no se reentrena en esta publicación.

## Capacidades

- Generación de acciones de loco-manipulación humanoide en el espacio de acción `robot_sonic_dex3` (78-D) a partir de observaciones propioceptivas (46-D) y entrada visual/contextual procesada por el backbone VLM.
- Especialización por suite: ocho políticas independientes cubren las tareas basic, advanced, movement, object, goal, condition, spatial y long del benchmark HUMANO.
- Predicción de velocidad como señal de control, adecuada para integración en bucles de control a frecuencia de política.
- Condicionamiento multimodal a través del backbone VLM congelado, que aporta representaciones visuales y de instrucción sin reentrenamiento.
- Normalización por suite autocontenida, lo que permite desplegar cada checkpoint de forma aislada con sus estadísticas correctas.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, multilingüismo general ni modo de razonamiento explícito; estas capacidades no son el objeto de esta publicación.

## Casos de uso

- Evaluación reproducible del benchmark HUMANO: cada suite se puede cargar por separado con `hf download ... --include "basic/*"` y evaluarse con sus estadísticas de normalización originales, lo que permite comparar políticas sin contaminación entre suites.
- Investigación en ajuste fino con backbone congelado: sirve como referencia de qué rendimiento se obtiene entrenando solo el experto de acción y las cabezas sobre un VLM fijo, frente a alternativas con descongelado total.
- Desarrollo de políticas de manipulación diestra: las cabezas `robot_sonic_dex3` con 78-D de acción y protección específica en las dimensiones del pulgar (64 y 71) son útiles para experimentos de agarre fino en robots con manos diestras.
- Reentrenamiento por suite como línea base: el protocolo de 20.000 pasos y batch 128 es un punto de partida reproducible para comparar variantes de arquitectura o de datos en cada tarea.
- Integración en simulación de loco-manipulación: los checkpoints se pueden cargar en entornos de simulación compatibles con el contrato Sonic Dex3 para validar políticas antes de transferencia a hardware.
- Auditoría de normalización: los ficheros `data_bundle/stats/*.json` permiten verificar que las políticas no se han ajustado con estadísticas del split de test, un control relevante en publicaciones de robótica.
- Docencia y prototipado: el repositorio autocontenido por suite facilita demostraciones de políticas de manipulación humanoide sin infraestructura de entrenamiento propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo de entrenamiento (pasos, batch, contrato de acción y normalización) pero no incluye métricas de éxito por suite ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 4,8 GB y el backbone es de 2B parámetros, por lo que un checkpoint individual en fp16 requeriría del orden de varios GB, pero no se confirma en la información disponible.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090 u otros).
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; depende del checkpoint individual y de la precisión de carga, dato no publicado.
- Opciones de despliegue: no se documentan en la model card (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El pipeline declarado es `robotics`, y la descarga se realiza con `hf download`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de loco-manipulación humanoide comparables ni datos de rendimiento que permitan una comparación rigurosa. El único punto de referencia citado es el checkpoint de preentrenamiento `lambda-humanoid/lambda0-midtrain-100k`, del que estos pesos derivan, pero no se ofrecen métricas comparativas.

## Limitaciones y advertencias

- Es un artefacto de robótica especializado, no un modelo de lenguaje general: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse para generación de texto libre.
- Cada checkpoint está ajustado a una única suite del benchmark HUMANO; usar una política de una suite en otra tarea invalida las estadísticas de normalización y el rendimiento esperado.
- El backbone VLM está congelado: la política no incorpora conocimiento nuevo del backbone y su rendimiento depende de las representaciones de Qwen3.5 tal como se distribuyeron en el midtrain.
- Las estadísticas de normalización `q01/q99` son específicas por suite; mezclar `data_bundle` entre suites produce comportamientos incorrectos en las dimensiones 64 y 71, protegidas con `scale=1.0` solo en el contexto correcto.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque el modelo no opera en el espacio lingüístico general; cualquier afirmación al respecto sería especulativa.
- Licencia apache-2.0: permite uso comercial y modificación, pero conviene verificar las condiciones del backbone Qwen3.5 y del checkpoint de preentrenamiento original antes de un despliegue en producción.
- No hay métricas publicadas de éxito por suite ni de transferencia sim-to-real, por lo que no se puede garantizar el comportamiento en hardware físico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Arson09/lambda0-humano-frozen-vlm-checkpoints
- Checkpoint de preentrenamiento λ₀: https://huggingface.co/lambda-humanoid/lambda0-midtrain-100k
- Benchmark HUMANO (repositorio): https://github.com/Symbiosis-Robotics/HUMANO
