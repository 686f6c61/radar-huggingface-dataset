# micdun/flex-fp32-halves-v1-r1-rexgradient

## Resumen

flex-fp32-halves-v1-r1-rexgradient es un modelo experimental de investigacion desarrollado por el usuario micdun, derivado de Qwen/Qwen2.5-VL-3B-Instruct. Se trata de la ronda 1 de un experimento de dos rondas en el que el modelo base se convierte en una arquitectura Mixture of Experts (MoE) de dos expertos: el experto 0 conserva los pesos FFN originales del modelo publico y el experto 1 se entrena como experto de dominio. En esta ronda solo se entrenan los pesos FFN del experto 1 y la fila 1 del router, manteniendo congelado el resto de la red.

El modelo parte de micdun/rexgradient_flex_untrained_v2, una conversion del Qwen2.5-VL-3B-Instruct a MoE de 2 expertos, y entrena sobre la mitad de la ronda 1 del dataset RexGradient (8-bit), compuesta por 69.955 filas. El objetivo declarado es la generacion de informes de radiografias de torax, por lo que se enmarca en la linea de modelos experimentales del autor orientados a imagen medica. No obstante, el autor advierte explicitamente de que no es apto para uso clinico.

La relevancia de este modelo es fundamentalmente metodologica: ilustra una tecnica de expansion de un modelo denso a MoE con multiples expertos de dominio entrenados por rondas, manteniendo el experto publico intacto. Su arquitectura requiere codigo externo (FlexBagel) no incluido en transformers, lo que limita su adopcion directa en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flex_Qwen2_5_VLMoeForConditionalGeneration (MoE de 2 expertos sobre Qwen2.5-VL) |
| Parametros totales | 6.610.155.264 |
| Parametros activos | 2 expertos activos por token (no se especifica el reparto exacto de parametros activos) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16; el entrenamiento uso float32 con autocast bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una variante MoE del Qwen2.5-VL-3B-Instruct, un transformer multimodal texto-imagen. La conversion a MoE duplica la FFN en dos expertos: el experto 0 mantiene los pesos publicos del modelo base y el experto 1 se inicializa desde el modelo sin entrenar y se especializa durante el entrenamiento. El router tiene dos filas, una por experto, y en esta ronda solo se actualiza la fila 1. Todos los pesos no pertenecientes a la FFN (atencion, embeddings, capas de vision, etc.) permanecen congelados e identicos al modelo de partida.

El entrenamiento se realizo durante 1 epoca con AdamW, learning rate 2e-5, 10% de warmup, semilla 42, gradient checkpointing y batch efectivo de 192 (2 por GPU, 24 pasos de acumulacion, 4 GPUs). Los pesos entrenables se mantuvieron en float32 como pesos maestros con autocast bf16 en forward/backward, y se convirtieron a bf16 para el guardado. Se usaron 365 pasos de optimizador y la perdida de entrenamiento final fue aproximadamente 0,87, empleando la entropia cruzada lineal fusionada de Liger. El dataset fue la mitad de la ronda 1 de RexGradient (8-bit), con 69.955 filas, separada 50/50 con semilla 42 respecto a la mitad usada en la ronda 2.

## Capacidades

- Generacion de texto e imagen-texto a texto, heredadas del modelo base Qwen2.5-VL-3B-Instruct.
- Comprension de imagenes y generacion de descripciones o informes a partir de ellas (pipeline image-text-to-text).
- Especializacion potencial en generacion de informes de radiografias de torax, segun el proposito declarado del experimento.
- Razonamiento multimodal limitado al entrenamiento recibido: solo se ha ajustado el experto 1, por lo que las capacidades generales dependen del experto 0 congelado.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, vision o audio adicional: no disponible en la informacion.

## Casos de uso

- Investigacion en expansion de modelos densos a MoE: el modelo sirve como referencia reproducible para estudiar como un experto de dominio entrenado por separado convive con un experto publico congelado, comparando el comportamiento de ambos en la misma arquitectura.
- Generacion de informes de radiografias de torax en entornos de laboratorio: el experto 1 se ha entrenado sobre el dataset RexGradient orientado a este dominio, por lo que puede evaluarse en tareas de descripcion de imagenes medicas siempre fuera de uso clinico.
- Experimentos de evaluacion de especializacion por experto: al mantener intacto el experto 0, permite medir la degradacion o mejora del rendimiento general frente al modelo base original.
- Estudio de estrategias de congelacion de pesos: la configuracion de solo entrenar FFN del experto 1 y la fila 1 del router es un caso de estudio para analizar eficiencia de entrenamiento y estabilidad de la perdida.
- Reproduccion de pipelines de entrenamiento con Liger y autocast bf16: el modelo documenta una receta concreta (AdamW, lr 2e-5, batch efectivo 192) que puede replicarse en otros dominios.
- Base para la ronda 2 del experimento: este checkpoint es el punto de partida de los modelos de segunda ronda del autor, por lo que su uso principal es encadenar el experimento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 13,2 GB solo para pesos (6.610.155.264 parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 6,6 GB para pesos, aunque no se documentan pesos cuantizados oficiales.
- GPU recomendadas: A100 o H100 para inferencia en bf16 con margen; una RTX 4090 (24 GB) podria alojar los pesos en bf16 pero con poco margen para contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en bf16, y potencialmente en 16 GB si se aplica cuantizacion no oficial.
- Opciones de despliegue: requiere el codigo FlexBagel (modeling/flex_qwen2_5_vl_moe), no incluido en transformers; vLLM, llama.cpp, Ollama y TGI no estan confirmados como compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| flex-fp32-halves-v1-r1-rexgradient | 6.610.155.264 | no disponible | no disponible | Hugging Face, requiere codigo externo |
| Qwen/Qwen2.5-VL-3B-Instruct | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face, transformers nativo |
| micdun/rexgradient_flex_untrained_v2 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face, modelo de partida sin entrenar |

La comparacion con alternativas de la misma categoria (MoE multimodal de ~6,6 mil millones de parametros) no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-VL-3B-Instruct es el referente directo, pero sus especificaciones completas no se detallan en la informacion recibida.

## Limitaciones y advertencias

- Modelo de investigacion: el autor declara explicitamente que no es apto para uso clinico.
- Sesgos conocidos: no disponible en la informacion; al derivar de Qwen2.5-VL hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: alto en generacion de informes medicos, dado el dominio y el caracter experimental del ajuste.
- Limitaciones de contexto e idioma: no disponibles en la informacion; no se confirman los idiomas soportados ni la ventana de contexto efectiva.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- Dependencia de codigo externo: la arquitectura flex_qwen2_5_vl_moe no forma parte de transformers y requiere el codigo FlexBagel, lo que complica el despliegue y la portabilidad.
- Solo se entrena el experto 1 y la fila 1 del router: el comportamiento del modelo depende en gran medida del experto congelado, y el equilibrio de enrutamiento puede no estar optimizado.
- Perdida de entrenamiento de 0,87 en una sola epoca: no hay garantia de convergencia ni de calidad fuera del conjunto de entrenamiento.
- Sin datos de benchmarks: no es posible evaluar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-rexgradient
- Modelo de partida: https://huggingface.co/micdun/rexgradient_flex_untrained_v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Modelo relacionado (ronda 1, padchest): https://huggingface.co/micdun/flex-fp32-halves-v1-r1-padchest
- Modelo relacionado (ronda 1, chexpert): https://huggingface.co/micdun/flex-fp32-halves-v1-r1-chexpert
- Modelo relacionado (ronda 2, experto 1): https://huggingface.co/micdun/flex-fp32-halves-v1-r2-rexgradient-expert1
- Modelo relacionado (ronda 2, experto 2): https://huggingface.co/micdun/flex-fp32-halves-v1-r2-padchest-expert2
- Modelo relacionado (ronda 2, experto 3): https://huggingface.co/micdun/flex-fp32-halves-v1-r2-chexpert-expert3
