# micdun/flex-fp32-halves-v1-r2-padchest-expert2

## Resumen

flex-fp32-halves-v1-r2-padchest-expert2 es un modelo de investigacion derivado de Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. Forma parte de un experimento de dos rondas con expertos tipo MoE (mixture of experts) sobre la arquitectura Flex_Qwen2_5_VLMoeForConditionalGeneration, orientado a la generacion de informes de radiografias de torax. En concreto, esta variante corresponde al experto 2 (dominio PadChest) tras la segunda ronda de entrenamiento.

El punto de partida es la fusion exacta de los tres modelos de la ronda 1 (expertos 0 = publico, 1 = RexGradient, 2 = PadChest, 3 = CheXpert), cada uno con su propia fila de router. En esta ronda 2 solo se reentrenan los pesos FFN del experto 2 y su fila de router sobre la mitad de PadChest reservada para la ronda 2 (50.651 filas en ingles, disjuntas de las de la ronda 1), manteniendo congelados el resto de expertos, sus routers y todos los pesos no FFN.

El modelo tiene 12.320.990.464 parametros segun los safetensors y un tamano de repositorio de 24,7 GB. Es relevante como pieza de un diseno modular reproducible: al compartir todos los pesos salvo el experto de dominio y su fila de router, los tres modelos r2 pueden fusionarse tomando el experto *e* y la fila de router *e* de cada uno. Se trata de un modelo de investigacion, no apto para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flex_Qwen2_5_VLMoeForConditionalGeneration (model type flex_qwen2_5_vl_moe), basada en Qwen2.5-VL con mezcla de expertos |
| Parametros totales | 12.320.990.464 |
| Parametros activos | no disponible (4 expertos activos por token segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16) |
| Idiomas soportados | no disponible (entrenamiento sobre informes en ingles de PadChest) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una variante MoE de Qwen2.5-VL-3B-Instruct denominada Flex_Qwen2_5_VLMoeForConditionalGeneration, con cuatro expertos de dominio (publico, RexGradient, PadChest y CheXpert) y una fila de router por experto. La model card indica que la fusion de los modelos de la ronda 1 es exacta porque comparten todos los pesos salvo el experto de dominio y su fila de router. En esta ronda 2 solo se reentrenan los pesos FFN del experto 2 y la fila de router 2, con los cuatro expertos activos por token y el resto de pesos congelados.

El entrenamiento consistio en 1 epoca con AdamW, learning rate 2e-5, 10% de warmup, semilla 42, gradient checkpointing y batch efectivo de 192 (2 por GPU x 24 pasos de acumulacion x 4 GPUs). Los pesos entrenables se mantuvieron en float32 como master weights con autocast bf16 en forward/backward y se convirtieron a bf16 para el modelo guardado. Se realizaron 264 pasos de optimizador, con una perdida de entrenamiento de aproximadamente 1,01 al final. La funcion de perdida fue la cross-entropy lineal fusionada de Liger.

## Capacidades

- Generacion de texto e informes a partir de imagenes (pipeline image-text-to-text).
- Procesamiento de radiografias de torax y generacion de informes en ingles, dado el dominio de entrenamiento (PadChest).
- Razonamiento multimodal heredado de Qwen2.5-VL-3B-Instruct.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de tool calling, agentes o thinking mode: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el entrenamiento especifico se realizo sobre informes en ingles.

## Casos de uso

- Generacion de informes de radiografia de torax: el modelo puede producir texto descriptivo a partir de una imagen de torax, aprovechando el experto PadChest entrenado sobre 50.651 informes en ingles.
- Investigacion en arquitecturas MoE multimodales: sirve como pieza reproducible para estudiar el enrutamiento por dominio y la fusion de expertos con pesos compartidos.
- Experimentos de especializacion modular: permite comparar el comportamiento del experto 2 frente a los expertos 1 y 3 del mismo experimento, manteniendo el resto de pesos constantes.
- Evaluacion de tecnicas de entrenamiento con precision mixta: el uso de master weights en float32 con autocast bf16 y perdida fusionada de Liger es un caso de estudio para reproducir pipelines de bajo coste.
- Prototipado de asistentes radiologicos en entornos de laboratorio: util para validar flujos de image-text-to-text antes de abordar modelos clinicos reales.
- Docencia y formacion en vision-lenguaje aplicada a imagen medica: el modelo y sus variantes permiten ilustrar el diseno de mezclas de expertos por dominio sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 12.320.990.464 parametros, en bf16 los pesos ocupan aproximadamente 24,6 GB, por lo que se requiere al menos una GPU con 24 GB o mas para cargar el modelo completo en bf16.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, serian necesarias GPU de clase A100, H100 o similares con 40-80 GB para margen de activaciones.
- Cabe en GPU de consumo: no disponible; con cuantizacion a 8 bits o 4 bits podria intentarse en GPUs de 24 GB, pero no se documenta soporte de cuantizacion.
- Opciones de despliegue: la carga requiere el codigo FlexBagel `modeling/flex_qwen2_5_vl_moe`, ya que la arquitectura no forma parte de transformers. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| flex-fp32-halves-v1-r2-padchest-expert2 | 12.320.990.464 | no disponible | no disponible | Hugging Face (micdun) |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| flex-fp32-halves-v1-r1-padchest | no disponible | no disponible | no disponible | Hugging Face (micdun) |
| flex-fp32-halves-v1-r2-chexpert-expert3 | no disponible | no disponible | no disponible | Hugging Face (micdun) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: la propia model card indica explicitamente que no es apto para uso clinico.
- Sesgos conocidos: no disponible; al entrenarse sobre PadChest (informes en ingles), puede reflejar sesgos de esa cohorte y de la practica radiologica de origen.
- Riesgo de alucinacion: inherente a los modelos generativos de vision-lenguaje; no se han publicado evaluaciones especificas de fidelidad de los informes.
- Limitaciones de contexto e idioma: no disponible; el entrenamiento especifico se limita a informes en ingles.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- Requiere codigo externo (FlexBagel) para cargar el modelo, ya que la arquitectura no esta integrada en transformers.
- Solo se reentrena el experto 2 y su fila de router; el rendimiento fuera del dominio PadChest depende de los expertos congelados.
- No se documentan tipos de cuantizacion ni soporte en frameworks de despliegue habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/flex-fp32-halves-v1-r2-padchest-expert2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Ronda 1, experto RexGradient: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-rexgradient
- Ronda 1, experto PadChest: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-padchest
- Ronda 1, experto CheXpert: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-chexpert
- Ronda 2, experto RexGradient: https://huggingface.co/micdun/flex-fp32-halves-v1-r2-rexgradient-expert1
- Ronda 2, experto CheXpert: https://huggingface.co/micdun/flex-fp32-halves-v1-r2-chexpert-expert3
