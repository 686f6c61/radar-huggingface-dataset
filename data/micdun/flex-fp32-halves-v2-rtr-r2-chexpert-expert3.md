# micdun/flex-fp32-halves-v2-rtr-r2-chexpert-expert3

## Resumen

`flex-fp32-halves-v2-rtr-r2-chexpert-expert3` es un modelo de investigación desarrollado por el usuario `micdun` que adapta el modelo base `Qwen/Qwen2.5-VL-3B-Instruct` (3.000 millones de parámetros, arquitectura Qwen2.5-VL multimodal) a un formato de mezcla de expertos (MoE) de cuatro expertos mediante un experimento de ajuste fino federado o "flex". El modelo forma parte de un experimento de dos rondas sobre tres silos de datos de informes de radiografía de tórax (RexGradient, PadChest y CheXpert), donde cada silo divide su conjunto de entrenamiento al 50% con semilla 42 y entrena de forma disjunta en cada ronda.

Esta ejecución concreta entrena únicamente las matrices FFN del experto 3 (asociado a CheXpert) junto con todas las filas del router (texto y visión, para todos los expertos) sobre la mitad de la ronda 2 de CheXpert (90.829 filas), manteniendo congelados el experto público 0, los otros dos expertos de dominio y todos los pesos no FFN. El resultado es un checkpoint intermedio que se fusiona con las otras dos ejecuciones de la ronda 2 para producir el modelo final `flex-fp32-halves-v2-rtr-flex-round2`.

El modelo es relevante como caso de estudio de ajuste fino modular y eficiente en parámetros sobre modelos de visión-lenguaje aplicados a dominios médicos especializados, aunque no está destinado a uso clínico ni a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flex_Qwen2_5_VLMoeForConditionalGeneration (MoE de 4 expertos sobre Qwen2.5-VL) |
| Parámetros totales | 12.320.990.464 (metadatos del Hub) |
| Parámetros activos | No disponible (los 4 expertos están activos por token durante el entrenamiento) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos guardados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-VL-3B-Instruct` y lo convierte en un MoE de cuatro expertos: el experto 0 corresponde al FFN original del modelo base (experto público), el experto 1 a RexGradient, el experto 2 a PadChest y el experto 3 a CheXpert. Esta ejecución concreta entrena las matrices FFN del experto 3 y todas las filas del router (tanto de texto como de visión, para todos los expertos) sobre la mitad de la ronda 2 de CheXpert (90.829 filas), con los cuatro expertos activos por token. El resto de pesos (experto público 0, expertos 1 y 2, y todos los pesos no FFN) permanecen congelados.

El entrenamiento consistió en 1 época con AdamW, tasa de aprendizaje de 2e-5 con los pesos del router a 10x (2e-4), 10% de warmup, decaimiento lineal, semilla 42, gradient checkpointing y batch efectivo de 192 (2 por GPU × 24 pasos de acumulación × 4 GPUs). Los pesos entrenables se mantuvieron en float32 como pesos maestros con autocast bf16 en forward/backward, y se convirtieron a bf16 para el guardado. Se usó la pérdida de entropía cruzada lineal fusionada de Liger. Se realizaron 474 pasos de optimizador, con una pérdida de entrenamiento final de 1.16 (1.20 de media en la época). No se ha ejecutado ninguna evaluación con conjunto de validación reservado.

## Capacidades

- Generación de texto e informes de radiografía de tórax a partir de imágenes (pipeline `image-text-to-text`).
- Procesamiento multimodal imagen-texto heredado de Qwen2.5-VL.
- Conversación multi-turno (etiqueta `conversational`).
- Enrutamiento MoE con router entrenado para texto y visión.
- Capacidades de tool calling, agentes, razonamiento matemático o código: no disponibles en la información proporcionada (el modelo base Qwen2.5-VL-3B-Instruct las soporta, pero no se documentan para este ajuste).

## Casos de uso

- Investigación en ajuste fino modular de modelos de visión-lenguaje: el modelo sirve como checkpoint intermedio para estudiar cómo el entrenamiento de un experto de dominio y del router afecta a la fusión posterior en un MoE de cuatro expertos.
- Experimentos de aprendizaje federado o por silos: permite reproducir el flujo de dos rondas con particiones disjuntas al 50% (semilla 42) sobre datos de CheXpert, RexGradient y PadChest.
- Generación de informes de radiografía de tórax en entornos de laboratorio: el experto 3 está especializado en CheXpert y puede emplearse para generar borradores de informes sobre imágenes de tórax en investigación, nunca en diagnóstico clínico.
- Evaluación de estrategias de enrutamiento MoE: al entrenar todas las filas del router con una tasa 10x, el modelo permite analizar el comportamiento del router entre expertos de dominio y el experto público.
- Estudio de eficiencia de parámetros: solo se entrenan las FFN del experto 3 y el router, lo que facilita analizar el coste de adaptación por dominio frente a un ajuste completo.
- Reproducción de pipelines de entrenamiento con precisión mixta: el uso de pesos maestros en float32 con autocast bf16 y pérdida fusionada de Liger sirve como referencia técnica para entrenamientos similares.
- Base para la fusión final: este checkpoint se combina con las ejecuciones de RexGradient y PadChest en `flex-fp32-halves-v2-rtr-flex-round2`, por lo que es un componente necesario para reproducir el modelo agregado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha ejecutado ninguna evaluación con conjunto de validación reservado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 12.320.990.464 parámetros en bf16 (aproximadamente 24,6 GB de pesos) se necesitarían del orden de 25-30 GB de VRAM, aunque el tamaño del repo (24,7 GB) es coherente con pesos en bf16.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, serían necesarias GPUs de 24 GB o más (RTX 3090/4090 en cuantización, A100/H100 para bf16 completo).
- Cabe en GPU de consumo: no confirmado; en bf16 no cabría en una RTX 4090 de 24 GB sin cuantización adicional.
- Opciones de despliegue: no disponibles; la arquitectura `Flex_Qwen2_5_VLMoeForConditionalGeneration` (tipo `flex_qwen2_5_vl_moe`) no forma parte de `transformers` y requiere el código `modeling/flex_qwen2_5_vl_moe` de FlexBagel.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| flex-fp32-halves-v2-rtr-r2-chexpert-expert3 | 12.320.990.464 (metadatos Hub) | No disponible | No disponible | Hugging Face (micdun) |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3B | No disponible en la información | No disponible en la información | Hugging Face (Qwen) |
| flex-fp32-halves-v2-rtr-flex-round2 | No disponible | No disponible | No disponible | Hugging Face (micdun) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor declara explícitamente que no es para uso clínico.
- Sin evaluación con conjunto de validación reservado: no hay métricas de calidad ni de generalización.
- Licencia no disponible: no se puede confirmar si permite uso comercial.
- Idiomas no disponibles: no se documenta el soporte multilingüe de este ajuste.
- Dependencia de código externo: la arquitectura `flex_qwen2_5_vl_moe` no está en `transformers` y requiere el código de FlexBagel, lo que complica el despliegue estándar.
- Es un checkpoint parcial: el experto 3 y el router se entrenaron sobre una mitad de CheXpert; el modelo final es la fusión `flex-fp32-halves-v2-rtr-flex-round2`.
- Riesgo de alucinación en generación de informes médicos: inherente a los modelos de lenguaje y agravado por la ausencia de evaluación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de contexto: longitud de contexto no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/flex-fp32-halves-v2-rtr-r2-chexpert-expert3
- Modelo fusionado de la ronda 2: https://huggingface.co/micdun/flex-fp32-halves-v2-rtr-flex-round2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
