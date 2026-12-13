# axel-darmouni/ascension-inkling-kl60k-step1750

## Resumen

Ascension Inkling KL60K step 1750 es un adaptador LoRA (PEFT) entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por axel-darmouni en el contexto de la competición White Circle Halo. No se trata de un modelo completo, sino de un checkpoint intermedio de destilación: en concreto, el paso 1750 de un total previsto de 7500 actualizaciones, entrenado sobre 14 000 ejemplos de la mezcla de transferencia de 60 000 ejemplos (ascension-transfer-60k). El objetivo declarado es la imitación restringida de un profesor externo, AlphaDefect Ironclad EMA v24782, en el entorno del juego Slay the Spire 2 v0.114.0.

El adaptador se aplica sobre una revisión fijada del modelo base y opera con una observación compacta y un menú ordenado de elecciones legales proporcionado por un entorno externo. Es, por tanto, un artefacto muy especializado: no está pensado para uso generalista, sino para evaluar hasta qué punto un modelo pequeño puede imitar las decisiones de un profesor en un dominio de juego con acciones discretas y restringidas.

La relevancia de esta ficha es acotada: se trata de un checkpoint intermedio con cero descargas y sin resultados de benchmarks publicados. La propia model card advierte de que la evaluación mide imitación restringida y que el rendimiento en juego real y la retención de capacidades generales quedan sin probar. La licencia es Apache 2.0, pero los derechos de terceros sobre el material subyacente permanecen con sus titulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA lineal (rank 16, alpha 32) sobre transformer denso (modelo base Inkling-2-Mini) |
| Parametros totales | no disponible (adaptador PEFT; el repositorio ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA lineal de rango 16 con alpha 32, entrenado en BF16 sobre el modelo base thinkingmachines/Inkling-2-Mini en una revisión fijada (commit fcd43a42). El entrenamiento emplea batch de uno con acumulación de gradiente de ocho pasos, semilla 42 y decaimiento coseno desde una tasa de aprendizaje de 0.0001. Se ejecutó sobre una GPU Hyperbolic H200 y utiliza la librería Halo 1.3.1 como marco de entrenamiento. La model card insiste en mantener el horizonte original del planificador al reproducir el entrenamiento.

El régimen es de destilación por imitación: el profesor es AlphaDefect Ironclad EMA v24782 actuando sobre Slay the Spire 2 v0.114.0, y el alumno aprende a reproducir sus elecciones a partir de una observación compacta y un menú ordenado de acciones legales. La mezcla de datos es ascension-transfer-60k. El checkpoint publicado corresponde al paso 1750 (14 000 ejemplos) de un total planificado de 7500 actualizaciones, por lo que es un artefacto parcial, no un modelo final. No se documentan innovaciones arquitectónicas adicionales más allá del esquema LoRA estándar.

## Capacidades

- Imitación de decisiones en un dominio restringido: selección de acciones legales en Slay the Spire 2 a partir de observaciones compactas y un menú ordenado de opciones.
- Aprendizaje por destilación de un profesor concreto (AlphaDefect Ironclad EMA v24782), orientado a reproducir su política.
- Integración como adaptador PEFT sobre el modelo base Inkling-2-Mini, aplicable mediante la librería PEFT.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- No se documenta soporte de function calling ni de razonamiento multi-paso fuera del bucle de decisión del entorno.

## Casos de uso

- Evaluación de imitación restringida: aplicar el adaptador sobre la revisión fijada del modelo base y medir la coincidencia de decisiones frente al profesor en el panel de desarrollo común de 256 decisiones. Es el uso previsto explícito en la model card.
- Investigación en destilación de políticas: servir como punto de control intermedio para estudiar la curva de aprendizaje entre el paso 1750 y el horizonte de 7500 actualizaciones, comparando checkpoints.
- Reproducción experimental: permite reproducir el régimen de entrenamiento (LoRA rank 16, alpha 32, BF16, batch acumulado, semilla 42, decaimiento coseno desde 1e-4) manteniendo el horizonte del planificador.
- Estudio de entornos con acciones discretas: útil para analizar cómo un modelo pequeño maneja menús ordenados de elecciones legales y observaciones compactas.
- Base para comparaciones de profesor-alumno: al estar atado a un profesor concreto, permite contrastar la fidelidad de imitación frente a otros profesores o variantes.
- Análisis de retención de capacidades: la model card señala que la retención general no está probada, por lo que el adaptador puede usarse como objeto de estudio de olvido catastrófico en ajuste fino con LoRA sobre un modelo base pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación prevista con el panel de desarrollo común de 256 decisiones, pero no reporta cifras. Tampoco se aportan resultados de MMLU, HumanEval, GSM8K ni métricas de juego.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Inkling-2-Mini, cuyos parámetros no se detallan en la información proporcionada; el adaptador LoRA en sí ocupa un espacio mínimo (repositorio de 0.0 GB).
- GPU recomendadas: el entrenamiento se realizó en una Hyperbolic H200; para inferencia se requiere una GPU compatible con el modelo base y con PEFT.
- ¿Cabe en GPU de consumo? no disponible, al no conocerse el tamaño del modelo base.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores o checkpoints comparables de la misma competición, mismo profesor o mismo modelo base con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1750 de 7500 actualizaciones previstas; no es un modelo final ni representa el resultado completo del entrenamiento.
- Rendimiento en juego real no probado: la model card indica explícitamente que el rendimiento en gameplay y la retención general quedan sin testear.
- Métrica limitada: la evaluación mide imitación restringida frente a un profesor concreto, no capacidad general ni calidad de política autónoma.
- Dependencia del entorno: requiere observación compacta y menú ordenado de elecciones legales proporcionados por un entorno externo; fuera de ese bucle no está diseñado para operar.
- Dependencia de la revisión del modelo base: debe aplicarse sobre la revisión fijada (commit fcd43a42) de thinkingmachines/Inkling-2-Mini; otras revisiones pueden romper la compatibilidad.
- Idiomas, sesgos y riesgo de alucinación: no documentados; al ser un adaptador de imitación en dominio cerrado, no se aportan datos sobre estos aspectos.
- Licencia: Apache 2.0 para el adaptador, pero los derechos de terceros sobre el material subyacente (modelo base, profesor, juego) permanecen con sus titulares; conviene revisar el NOTICE antes de cualquier uso.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de uso externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-inkling-kl60k-step1750
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión fijada del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset de transferencia: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-60k
- Informe de transferencia (Space): https://huggingface.co/spaces/axel-darmouni/ascension-transfer
