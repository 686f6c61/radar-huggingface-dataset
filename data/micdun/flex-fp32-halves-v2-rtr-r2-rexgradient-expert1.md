# micdun/flex-fp32-halves-v2-rtr-r2-rexgradient-expert1

## Resumen

`flex-fp32-halves-v2-rtr-r2-rexgradient-expert1` es un modelo de investigación publicado por el usuario `micdun` en Hugging Face, derivado de `Qwen/Qwen2.5-VL-3B-Instruct` mediante una arquitectura Mixture of Experts (MoE) de cuatro expertos construida con código propio (`Flex_Qwen2_5_VLMoeForConditionalGeneration`, tipo `flex_qwen2_5_vl_moe`). Forma parte de un experimento de dos rondas sobre tres silos de informes de radiografía de tórax (RexGradient, PadChest y CheXpert), en el que cada conjunto de entrenamiento se divide 50/50 con semilla 42 y cada ronda entrena sobre una mitad disjunta.

En concreto, este checkpoint corresponde a la ejecución de la ronda 2 del silo RexGradient: parte del merge de la ronda 1 (expert 0 = FFN público del modelo base, expert 1 = RexGradient, expert 2 = PadChest, expert 3 = CheXpert) y entrena únicamente los pesos FFN del expert 1 más todas las filas del router (texto y visión, de todos los expertos), con los cuatro expertos activos por token y el resto de pesos congelados. El modelo resultante se integra en el merge `micdun/flex-fp32-halves-v2-rtr-flex-round2`, que toma el expert 1 de esta ejecución y promedia las matrices de router de las tres ejecuciones.

Su relevancia es estrictamente metodológica: sirve para estudiar cómo se comporta un MoE con expertos por dominio y enrutado ajustado en un escenario de datos clínicos particionados, no como modelo listo para producción. El autor lo etiqueta explícitamente como modelo de investigación para generación de informes de radiografía de tórax y advierte que no es apto para uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Experts de 4 expertos sobre FFN (`Flex_Qwen2_5_VLMoeForConditionalGeneration`, tipo `flex_qwen2_5_vl_moe`) |
| Parámetros totales | 12.320.990.464 (~12,3 mil millones) |
| Parámetros activos | No disponible (los 4 expertos están activos por token según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el checkpoint se guarda en bf16; el entrenamiento usó pesos maestros en fp32 con autocast bf16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería `transformers`) |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Tamaño del repositorio | 24,7 GB |
| Pipeline | image-text-to-text |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo extiende el backbone multimodal Qwen2.5-VL-3B-Instruct sustituyendo sus capas FFN por un MoE de cuatro expertos: el expert 0 conserva el FFN público del modelo base y los experts 1, 2 y 3 corresponden a los silos RexGradient, PadChest y CheXpert. En esta ejecución concreta se entrenan los pesos FFN del expert 1 y todas las filas del router (tanto del torre de texto como de visión, para todos los expertos), manteniendo congelados el expert 0, los experts 2 y 3 y todos los pesos no FFN. Los cuatro expertos permanecen activos por token durante el entrenamiento, por lo que no hay ahorro de cómputo por enrutado disperso en esta fase.

El entrenamiento se realizó sobre la mitad de la ronda 2 del silo RexGradient (69.955 filas, datos en 8 bits), durante 1 época con AdamW, tasa de aprendizaje de 2e-5 para los pesos generales y 2e-4 (10x) para los pesos del router, 10 % de warmup, decaimiento lineal, semilla 42, gradient checkpointing y batch efectivo de 192 (2 por GPU × 24 pasos de acumulación × 4 GPU). Los pesos entrenables se mantuvieron en float32 como pesos maestros con autocast bf16 en el paso forward/backward y se convirtieron a bf16 al guardar el checkpoint. La función de pérdida fue la cross-entropy lineal fusionada de Liger. Se completaron 365 pasos de optimizador, con una pérdida final de 0,80 (0,86 de media en la época). No se ha ejecutado ninguna evaluación sobre conjunto reservado.

## Capacidades

- Generación de texto e image-text-to-text: el pipeline declarado es `image-text-to-text`, heredado de Qwen2.5-VL-3B-Instruct.
- Comprensión de imágenes y generación de informes a partir de radiografías de tórax, que es la tarea objetivo del experimento.
- Enrutado condicional por token mediante router entrenado sobre texto y visión, con cuatro expertos especializados por dominio.
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (razonamiento multimodal, seguimiento de instrucciones conversacional), aunque no se documentan en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think), visión adicional o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre enrutado MoE por dominio: el checkpoint permite analizar cómo evoluciona el router cuando se ajusta con datos de un silo concreto (RexGradient) mientras el resto de expertos permanece congelado, comparando las matrices de router con las de las ejecuciones de PadChest y CheXpert.
- Experimentos de aprendizaje federado o por silos: sirve como pieza de un merge de ronda 2 (`micdun/flex-fp32-halves-v2-rtr-flex-round2`) para estudiar cómo combinar expertos entrenados sobre particiones disjuntas de datos clínicos.
- Generación de informes de radiografía de tórax en entorno de laboratorio: el modelo puede procesar una imagen de tórax y producir texto descriptivo, siempre fuera de cualquier uso clínico y solo con fines de evaluación metodológica.
- Estudio de especialización de expertos: al mantener el expert 0 como FFN público y los experts 1-3 como dominios, se pueden medir diferencias de perplejidad o de calidad de informe entre silos sobre el mismo conjunto de prueba.
- Análisis de sensibilidad del router: con tasas de aprendizaje 10x para el router, el checkpoint es útil para estudiar estabilidad del enrutado y colapso de expertos en entrenamientos cortos (365 pasos).
- Reproducción de experimentos: la configuración completa (semilla 42, partición 50/50, batch efectivo 192, 4 GPU) permite replicar el entrenamiento y comparar curvas de pérdida entre silos.
- Base para ablaciones de congelación: al estar congelados los experts 2 y 3 y todos los pesos no FFN, se puede comparar frente a variantes que entrenen más componentes y aislar el efecto del ajuste del router.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha ejecutado ninguna evaluación sobre conjunto reservado; el único dato de rendimiento reportado es la pérdida de entrenamiento (0,80 al final de la ejecución, 0,86 de media en la época) tras 365 pasos de optimizador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa a partir de los 12,3 mil millones de parámetros del checkpoint, en bf16 se requerirían aproximadamente 24-25 GB solo para pesos, más overhead de activaciones y del codificador visual; en cuantización de 8 bits, en torno a 12-13 GB; en 4 bits, alrededor de 7-8 GB. Estas cifras son estimaciones y no aparecen en la model card.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento se realizó con 4 GPU y batch efectivo de 192, pero no se especifica el modelo de GPU.
- ¿Cabe en GPU de consumo? No disponible de forma oficial; por tamaño, un checkpoint en bf16 no cabría en GPU de consumo de 24 GB sin cuantización, y en 4 bits podría caber en tarjetas de 8-12 GB, siempre que el código de arquitectura personalizado sea compatible.
- Opciones de despliegue: la model card indica que la arquitectura `Flex_Qwen2_5_VLMoeForConditionalGeneration` no forma parte de `transformers` y que la carga requiere el código `modeling/flex_qwen2_5_vl_moe` de FlexBagel. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `micdun/flex-fp32-halves-v2-rtr-r2-rexgradient-expert1` | 12,3 mil millones (MoE de 4 expertos, todos activos) | No disponible | Pérdida de entrenamiento 0,80; sin evaluación | No disponible | Hugging Face, requiere código FlexBagel |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | ~3 mil millones | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face, `transformers` estándar |
| `micdun/flex-fp32-halves-v2-rtr-flex-round2` (merge de ronda 2) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `micdun/flex-fp32-halves-v1-r1-{rexgradient,padchest,chexpert}` (ronda 1) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos de la misma familia experimental, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que es para experimentos de generación de informes de radiografía de tórax y que no debe usarse en clínica.
- Sin evaluación: no se ha ejecutado ninguna evaluación sobre conjunto reservado, por lo que no hay evidencia de calidad en generación de informes.
- Licencia no disponible: no se especifica la licencia, lo que impide determinar las condiciones de uso comercial.
- Idiomas no disponibles: no se documentan los idiomas soportados.
- Dependencia de código no estándar: la arquitectura `flex_qwen2_5_vl_moe` no está en `transformers` y requiere el código de FlexBagel, lo que limita la portabilidad a servidores de inferencia habituales.
- Entrenamiento muy corto: 365 pasos de optimizador y 1 época sobre una mitad del silo RexGradient, con los experts 2 y 3 congelados, lo que puede producir un enrutado sesgado hacia el dominio entrenado.
- Tamaño del repositorio: 24,7 GB, con pesos en bf16, lo que condiciona el despliegue en hardware limitado.
- Riesgo de alucinación: no evaluado; en generación de informes clínicos el riesgo es relevante y no hay datos que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El checkpoint es una pieza de un merge mayor; su uso aislado puede no reflejar el comportamiento del modelo final de ronda 2.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/flex-fp32-halves-v2-rtr-r2-rexgradient-expert1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Merge de ronda 2: https://huggingface.co/micdun/flex-fp32-halves-v2-rtr-flex-round2
- Ejecuciones de ronda 1: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-rexgradient, https://huggingface.co/micdun/flex-fp32-halves-v1-r1-padchest, https://huggingface.co/micdun/flex-fp32-halves-v1-r1-chexpert
- Código de arquitectura FlexBagel (`modeling/flex_qwen2_5_vl_moe`): no se proporciona URL en la información disponible
- Papers, blogs y demos: no disponibles en la información proporcionada
