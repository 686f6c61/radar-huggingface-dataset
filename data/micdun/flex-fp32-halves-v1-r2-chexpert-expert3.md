# micdun/flex-fp32-halves-v1-r2-chexpert-expert3

## Resumen

`flex-fp32-halves-v1-r2-chexpert-expert3` es un modelo de investigación desarrollado por el usuario `micdun` sobre la base de Qwen2.5-VL-3B-Instruct. Se trata de la segunda ronda de un experimento de fusión y especialización por expertos (MoE) orientado a la generación de informes de radiografías de tórax. El modelo parte de una fusión exacta de cuatro expertos de dominio (público, RexGradient, PadChest y CheXpert), cada uno con su propia fila de router, y en esta ronda se ha reentrenado únicamente el experto 3 (CheXpert) sobre la mitad restante del conjunto de datos CheXpert.

La arquitectura es una variante MoE de Qwen2.5-VL, denominada `Flex_Qwen2_5_VLMoeForConditionalGeneration`, que no forma parte de `transformers` y requiere el código de modelado de FlexBagel. El modelo totaliza 12.320.990.464 parámetros y el repositorio ocupa 24,7 GB, lo que refleja pesos en bf16 con posible material adicional. Es relevante como pieza de un experimento reproducible de especialización modular: los tres modelos `r2` pueden fusionarse tomando el experto y la fila de router correspondientes de cada uno.

El modelo es estrictamente de investigación, no apto para uso clínico, y no dispone de licencia declarada ni de idiomas documentados en la información disponible. Su interés principal reside en la metodología de entrenamiento (congelación selectiva de pesos, mezcla de precisión fp32/bf16, pérdida fusionada de Liger) más que en un uso productivo directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Flex_Qwen2_5_VLMoeForConditionalGeneration` (MoE sobre Qwen2.5-VL), tipo `flex_qwen2_5_vl_moe` |
| Parametros totales | 12.320.990.464 |
| Parametros activos | no disponible (4 expertos activos por token según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16; entrenamiento con maestros fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una variante MoE de la familia Qwen2.5-VL, con cuatro expertos de dominio y una fila de router independiente por experto. La fusión de partida es exacta porque los modelos de la ronda 1 comparten todos los pesos salvo el experto de dominio y su fila de router. En esta ronda 2 se han reentrenado únicamente los pesos FFN del experto 3 y la fila 3 del router sobre la mitad de ronda 2 de CheXpert (90.829 filas, disjunta de la mitad de ronda 1), manteniendo los cuatro expertos activos por token. El experto público, los otros dos expertos de dominio, sus filas de router y todos los pesos no FFN permanecen congelados.

El entrenamiento consistió en 1 época con AdamW, tasa de aprendizaje 2e-5, 10 % de warmup, semilla 42, checkpointing de gradientes y batch efectivo de 192 (2 por GPU × 24 pasos de acumulación × 4 GPUs). Los pesos entrenables se mantuvieron en float32 como maestros con autocast bf16 en forward/backward, y se convirtieron a bf16 para el modelo guardado. Se usó la pérdida de entropía cruzada lineal fusionada de Liger. El run completó 474 pasos de optimizador con una pérdida de entrenamiento de aproximadamente 1,17 al final.

## Capacidades

- Generación de texto e informes a partir de imagen-texto (pipeline `image-text-to-text`), orientada a radiografías de tórax.
- Procesamiento de visión y lenguaje integrado, heredado de Qwen2.5-VL-3B-Instruct.
- Especialización de dominio en CheXpert mediante el experto 3 reentrenado.
- Enrutamiento MoE con cuatro expertos activos por token y filas de router independientes.
- Capacidades conversacionales heredadas del modelo base (etiqueta `conversational`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Soporte de tool calling, agentes, matemáticas o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Investigación en generación de informes de radiografía de tórax: el modelo permite estudiar cómo un experto especializado en CheXpert contribuye a la salida final dentro de una arquitectura MoE con cuatro expertos activos por token.
- Experimentos de especialización modular: al congelar el resto de pesos, sirve para aislar el efecto del reentrenamiento del experto 3 y compararlo con las variantes `r1` y `r2` de los otros dominios.
- Fusión reproducible de modelos: los tres modelos `r2` pueden combinarse tomando el experto y la fila de router correspondientes, lo que facilita estudios de composición de expertos.
- Análisis de mezcla de precisión en entrenamiento: el uso de maestros fp32 con autocast bf16 y pérdida fusionada de Liger es un caso práctico para evaluar estabilidad y coste de entrenamiento en GPUs de consumo y profesionales.
- Evaluación de arquitecturas no estándar en `transformers`: requiere el código de FlexBagel, por lo que es útil para probar flujos de carga de modelos personalizados y su integración con pipelines de imagen-texto.
- Docencia y reproducción de experimentos: la configuración detallada (batch efectivo, pasos, semilla, warmup) permite replicar el run en entornos académicos con 4 GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 12.320.990.464 parámetros, en bf16 los pesos ocupan aproximadamente 24,6 GB; en cuantización de 8 bits rondaría 12,3 GB y en 4 bits unos 6,2 GB, aunque no se han validado estas conversiones para esta arquitectura.
- GPU recomendadas: el entrenamiento se realizó con 4 GPUs (batch 2 por GPU, 24 pasos de acumulación), lo que sugiere GPUs profesionales con memoria suficiente; no se especifica el modelo exacto.
- Cabe en GPU de consumo: no confirmado; en bf16 no cabría en una RTX 4090 de 24 GB por el tamaño de pesos, y en cuantizaciones bajas requeriría verificación al no ser una arquitectura estándar de `transformers`.
- Opciones de despliegue: requiere el código de modelado de FlexBagel (`modeling/flex_qwen2_5_vl_moe`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| flex-fp32-halves-v1-r2-chexpert-expert3 | 12.320.990.464 | no disponible | no disponible | Hugging Face (repo de investigación) | MoE de 4 expertos, requiere FlexBagel |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3B | no disponible en la información | no disponible en la información | Hugging Face | Modelo base del que deriva |
| micdun/flex-fp32-halves-v1-r2-rexgradient-expert1 | no disponible | no disponible | no disponible | Hugging Face | Variante r2 del experto 1 |
| micdun/flex-fp32-halves-v1-r2-padchest-expert2 | no disponible | no disponible | no disponible | Hugging Face | Variante r2 del experto 2 |

## Limitaciones y advertencias

- Modelo de investigación: la propia model card indica explícitamente que no es para uso clínico.
- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que no debe asumirse permiso de explotación.
- Idiomas no documentados: se desconoce el soporte multilingüe real.
- Arquitectura no estándar: al no formar parte de `transformers`, la carga requiere código externo de FlexBagel, lo que complica el despliegue y la portabilidad.
- Riesgo de alucinación: inherente a los modelos generativos de imagen-texto; en dominio médico el riesgo es especialmente crítico.
- Sesgos: no documentados en la información disponible; los datos de CheXpert pueden introducir sesgos de población y de centro hospitalario.
- Contexto: no se especifica la longitud de contexto soportada.
- Datos de evaluación ausentes: no hay benchmarks publicados que permitan estimar calidad frente a alternativas.

## Enlaces

- [Hugging Face: micdun/flex-fp32-halves-v1-r2-chexpert-expert3](https://huggingface.co/micdun/flex-fp32-halves-v1-r2-chexpert-expert3)
- [micdun/flex-fp32-halves-v1-r1-rexgradient](https://huggingface.co/micdun/flex-fp32-halves-v1-r1-rexgradient)
- [micdun/flex-fp32-halves-v1-r1-padchest](https://huggingface.co/micdun/flex-fp32-halves-v1-r1-padchest)
- [micdun/flex-fp32-halves-v1-r1-chexpert](https://huggingface.co/micdun/flex-fp32-halves-v1-r1-chexpert)
- [micdun/flex-fp32-halves-v1-r2-rexgradient-expert1](https://huggingface.co/micdun/flex-fp32-halves-v1-r2-rexgradient-expert1)
- [micdun/flex-fp32-halves-v1-r2-padchest-expert2](https://huggingface.co/micdun/flex-fp32-halves-v1-r2-padchest-expert2)
- [Qwen/Qwen2.5-VL-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct)
