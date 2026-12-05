# AIArchiveInfo/Hy-Embodied-Apexio-1.0-nano-umt5

## Resumen

Hy-Embodied-Apexio-1.0-nano-umt5 es el checkpoint de referencia "text-only" de la familia Hy-Embodied-Apexio-1.0 (Hy-Apexio), un sistema de modelo del mundo para robótica encarnada desarrollado por Tencent Robotics X, Futian Laboratory y Tencent Hy Team. Concretamente, este repositorio contiene el núcleo PerAction preentrenado del tier `nano`, emparejado con un encoder UMT5-small recortado a un vocabulario de 32k tokens (35M parametros) como módulo de cognición congelado. No es un modelo de lenguaje generativo: es un núcleo de política y predicción que opera sobre un espacio de estado-acción de cuerpo completo de 100 dimensiones denominado `pose100`, compartido por todas las morfologías de preentrenamiento.

El modelo se entrena desde cero sobre ese espacio unificado, lo que permite después recortar las proyecciones de 100 dimensiones a la morfología de un robot concreto mediante la herramienta `apexio-peraction checkpoint init` y posentrenar con demostraciones en formato LeRobot v3. Su relevancia radica en que actúa como punto de partida reproducible para posentrenamiento en robots reales, con una latencia de acción declarada de 7,8 ms en el tier `nano`.

El checkpoint tiene 394.746.333 parametros totales en safetensors (bf16), de los cuales 0,47B corresponden al núcleo PerAction según la model card. La licencia es Apache-2.0 y el repositorio ocupa 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + encoder UMT5-small recortado (Cognition-Sys1) |
| Parametros totales | 394.746.333 (safetensors, bf16) |
| Parametros activos | 0,47B en el núcleo PerAction; 35M en el encoder UMT5-small-trim32k (no es MoE en el sentido habitual; los "expertos" son módulos Perception/Action/Prediction) |
| Longitud de contexto | 32k tokens de vocabulario recortado en Cognition-Sys1; longitud de secuencia de instrucción no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (el encoder UMT5 es multilingüe por diseño, pero la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, format_version 4) + YAML de configuración + tokenizer y vocab_map.npy del encoder UMT5 |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers de anchura 768 y profundidad 16 con 12 cabezas de atención, organizado en tres expertos con multiplicadores de FFN distintos: Perception (×4), Action (×6) y Prediction (×2). Este diseño separa el procesamiento perceptivo, la generación de acciones y la predicción del mundo dentro de un mismo transformer, lo que permite compartir representaciones sin que las tres tareas compitan por la misma capacidad. El módulo Cognition-Sys1 es un encoder UMT5-small con vocabulario recortado a 32k tokens, leído mediante un pool Perceiver de profundidad 2 sobre la instrucción en bruto; en este checkpoint está congelado y sus tokens de objetivo se cachean fuera del bucle de control, de modo que no añaden latencia por paso.

El preentrenamiento se realiza desde cero sobre el espacio `pose100` de estado-acción de cuerpo completo, compartido por todas las morfologías de la familia, lo que constituye la innovación central: un único espacio de representación corporal que luego se recorta a la morfología objetivo. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esos datos deben consultarse en el informe técnico enlazado. El repositorio incluye un manifest con procedencia y SHA256 de cada fichero, y el encoder DINOv3 referenciado para percepción es un repositorio con acceso restringido que requiere autenticación y concesión por parte de Meta.

## Capacidades

- Generación de acciones motoras de cuerpo completo en el espacio `pose100` de 100 dimensiones, base para control robótico.
- Predicción de estado futuro (experto Prediction) como modelo del mundo dentro del mismo transformer.
- Procesamiento perceptivo multimodal a través del experto Perception, con encoder DINOv3 para visión (acceso restringido).
- Comprensión de instrucciones en lenguaje natural mediante el encoder UMT5-small congelado, con vocabulario recortado de 32k tokens.
- Adaptación a morfologías arbitrarias mediante recorte de proyecciones (`--embodiment`) y posentrenamiento con demostraciones LeRobot v3.
- Latencia de acción de 7,8 ms en el tier `nano`, adecuada para bucles de control en tiempo real.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; es un núcleo de política, no un asistente conversacional.
- Capacidades multilingües: no declaradas explícitamente; el encoder subyacente UMT5 es multilingüe, pero el recorte de vocabulario puede alterar la cobertura.

## Casos de uso

- Posentrenamiento en un robot humanoide propio: recortar las proyecciones de 100 dimensiones a la morfología del robot con `apexio-peraction checkpoint init --embodiment <yaml>` y entrenar con demostraciones LeRobot v3, aprovechando que el preentrenamiento ya cubre el espacio corporal completo.
- Manipulación bimanual en laboratorio: usar el núcleo PerAction como política base y posentrenar con el recipe RoboTwin 2.0 incluido en el repositorio, que sirve de referencia reproducible para tareas de dos brazos.
- Control en tiempo real de bajo coste: la latencia de 7,8 ms del tier `nano` permite cerrar bucles de control a más de 100 Hz en hardware moderado, adecuado para tareas reactivas como seguimiento o inserción.
- Investigación en modelos del mundo: el experto Prediction permite evaluar la calidad de la predicción de estado futuro como señal auxiliar, útil para estudiar representaciones latentes de dinámica física.
- Benchmarking de morfologías: al compartir el espacio `pose100`, el modelo permite comparar transferencia entre brazos, humanoides y otras morfologías bajo una misma inicialización.
- Prototipado rápido en simulación: cargar el checkpoint con `PerActionCore.from_pretrained` en bf16 sobre CUDA y validar políticas antes de invertir en posentrenamiento real.
- Referencia de ablación para la familia: al ser el tier `nano` con cognición congelada, sirve como línea base para medir la contribución del encoder entrenado (variantes `hy05` y `rynn1.1`) frente al congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara la latencia de acción por tier (7,8 ms para `nano`, 17,5 ms para `s`, 28,1 ms para `m`), sin métricas de éxito en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en bf16 ocupa aproximadamente 0,8 GB (394,7M parametros × 2 bytes), más el encoder DINOv3 y los buffers de activación; una estimación conservadora sitúa el total en 2-4 GB en bf16.
- GPU recomendadas: cualquier GPU con soporte bf16 y al menos 8 GB de VRAM; para posentrenamiento con `torchrun --nproc_per_node 8` se recomienda un nodo de 8 GPU (A100, H100 o similares).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y superiores, dado el reducido tamaño del núcleo.
- Opciones de despliegue: el paquete oficial `apexio-peraction` (instalable con `pip install -e "packages/apexio-peraction[train]"`) sobre PyTorch con CUDA y bf16; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un núcleo de política.
- Latencia: 7,8 ms por acción en el tier `nano` según la model card; throughput no disponible.
- Requisito adicional: el encoder DINOv3 es un repositorio con acceso restringido que exige `hf auth login` con una cuenta autorizada por Meta.

## Comparativa con modelos similares

| Modelo | Tier | Parametros PerAction | Cognicion-Sys1 | Latencia de accion | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-umt5 (este) | nano | 0,47B | UMT5-small-trim32k (congelado) | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | 0,47B | HY-Embodied-0.5 (entrenado) | 7,8 ms | no disponible |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | 1,46B | UMT5-small-trim32k (entrenado) | 17,5 ms | no disponible |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | 3,26B | HY-Embodied-0.5 (entrenado) | 28,1 ms | no disponible |

La comparación con modelos de otras familias (por ejemplo, políticas robóticas de otros laboratorios) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no un modelo listo para producción: los cabezales de lectura arrancan desde cero y requiere posentrenamiento en el robot objetivo antes de cualquier despliegue real.
- No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones; su salida es acción y predicción en el espacio `pose100`.
- La cobertura idiomática no está declarada y el recorte de vocabulario a 32k tokens puede degradar el rendimiento en idiomas distintos del inglés.
- El encoder DINOv3 necesario para la percepción tiene acceso restringido y su concesión depende de Meta, lo que puede bloquear la reproducibilidad.
- No se han publicado métricas de éxito en tareas ni evaluaciones de sesgo; el riesgo de alucinación en el sentido de los LLM no aplica, pero sí el riesgo de predicciones de dinámica incorrectas en estados fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los componentes externos (DINOv3 y UMT5) antes de integrar en producto.
- El modelo está entrenado sobre un espacio corporal de 100 dimensiones; morfologías con más grados de libertad o articulaciones no representables requerirán adaptación y podrían perder expresividad.
- La fecha de creación del repositorio (2026-12-05) y la ausencia de descargas y likes indican un artefacto reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AIArchiveInfo/Hy-Embodied-Apexio-1.0-nano-umt5
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Informe técnico (PDF): https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/Hy-Embodied-Apexio-1.0.pdf
- Guía de posentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Colección de modelos de la familia: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Checkpoint hermano nano-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Checkpoint hermano s-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Checkpoint hermano m-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Checkpoint posentrenado RoboTwin: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
