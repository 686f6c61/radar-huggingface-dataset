# hnxnq7/paper2code-inkling-2-mini

## Resumen

paper2code-inkling-2-mini es un ajuste fino mediante LoRA del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario hnxnq7 para la competición White Circle Halo (pista ft-inkling) y entrenado con el framework Halo. El modelo resuelve una tarea concreta: dado un fragmento de un artículo de investigación (el algoritmo, la ecuación o la función de pérdida descritos en los términos del propio paper) junto con la firma de una función, genera el código Python que lo implementa. Además, actúa como tutor académico, explicando y dando pistas progresivas en lugar de la solución completa.

El modelo conserva la arquitectura y el tamaño del base: 26.388.646.440 parámetros (unos 26,4 mil millones) en formato safetensors, con un repositorio de 39,7 GB. El adaptador LoRA se ha fusionado en los pesos publicados, por lo que el repositorio mantiene el diseño del release original y se sirve con la imagen de vLLM específica de Halo para Inkling 2. La licencia es Apache 2.0.

Su relevancia radica en que aborda la brecha entre la literatura científica y el código ejecutable, una tarea donde los modelos generalistas suelen producir implementaciones que compilan pero no reproducen fielmente el comportamiento del paper. El entrenamiento se apoya en rejection sampling sobre implementaciones verificadas con tests ocultos, lo que aporta una señal de calidad poco habitual en ajustes finos de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Inkling-2-Mini) con adaptador LoRA fusionado en la torre de texto |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); el repositorio incluye safetensors en el layout del release base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y aplica un adaptador LoRA con r=32 y alpha=64 sobre la atención de la torre de texto. El entrenamiento usó SFT de Halo durante 2 épocas con una tasa de aprendizaje de 5e-5, sobre dos tipos de filas con el razonamiento conservado. Las filas de implementación (378) contienen implementaciones completamente correctas generadas por el propio modelo mediante rejection sampling sobre 35 algoritmos extraídos de código de investigación publicado con licencias permisivas; una completación solo se conservaba si superaba todos los tests ocultos, que comparan su salida con la implementación de referencia de los autores sobre entradas nuevas. Las filas de explicación (132 conversaciones de tutoría de dos turnos, incluidas dos veces, cerca del 26% de los tokens entrenados) cubren estudiantes que se equivocan, se atascan, buscan la respuesta, han terminado o simplemente preguntan, sobre los mismos 35 algoritmos.

El adaptador está fusionado en los pesos del release, de modo que el repositorio conserva el layout del modelo base y se sirve con la imagen de vLLM de Halo (`public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133`). No se documentan innovaciones arquitectónicas propias más allá del ajuste; la contribución técnica reside en el pipeline de datos y en el esquema de evaluación con tests ocultos.

## Capacidades

- Generación de código Python a partir de descripciones de algoritmos, ecuaciones y funciones de pérdida extraídas de papers.
- Implementación de funciones individuales con PyTorch, NumPy y SciPy.
- Tutoría académica multi-turno: explica conceptos, da pistas progresivas y retiene la solución completa hasta que el estudiante la solicita.
- Razonamiento conservado durante el ajuste (las trazas de razonamiento se mantienen en las filas de entrenamiento).
- Razonamiento matemático y resolución de problemas (evaluado con GSM8K).
- Generación de código general (evaluado con HumanEval).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Implementación de algoritmos desde papers: el modelo recibe el extracto del paper y la firma de la función y devuelve código que reproduce el comportamiento de la implementación de referencia; es el escenario para el que fue entrenado y validado con tests ocultos.
- Reproducción de resultados científicos: un investigador puede generar implementaciones de las funciones descritas en un artículo y contrastarlas con los tests del propio paper, acelerando la verificación de resultados.
- Asistente docente en cursos de machine learning: el modo tutor permite que un estudiante pida ayuda sobre un algoritmo concreto y reciba pistas graduales en lugar de la solución, manteniéndose dentro de lo que el extracto del paper respalda.
- Prototipado rápido en laboratorios de I+D: generación de funciones de pérdida o capas personalizadas en PyTorch a partir de la formulación matemática del paper, para integrarlas después en un pipeline de entrenamiento.
- Revisión de implementaciones existentes: el modelo puede explicar qué hace un fragmento de paper y contrastarlo con el código del usuario, señalando discrepancias conceptuales.
- Generación de ejercicios y material didáctico: a partir de un paper, producir implementaciones de referencia y conversaciones de tutoría para plataformas de formación técnica.
- Integración en pipelines de evaluación de código: servir el modelo con vLLM y puntuar automáticamente sus salidas con tests ocultos, como hace el script `eval/score_model.py` del proyecto.

## Benchmarks y rendimiento

Conjunto de test congelado: 18 funciones de nueve papers publicados después del 21 de noviembre de 2026, comprometidas antes de puntuar ningún modelo y evaluadas una sola vez, semillas 0-7, una H200, temperatura 0,6, hasta 8192 tokens nuevos.

| Modelo | Items superados por semilla (de 18) | Media | Fraccion media de tests superados |
|---|---|---|---|
| Inkling-2-Mini | 7, 11, 7, 9, 9, 8, 8, 9 | 8,500 | 0,474 |
| Solo filas de implementacion | 8, 10, 9, 8, 8, 8, 10, 8 | 8,625 | 0,484 |
| Este modelo | 10, 10, 8, 11, 9, 8, 10, 11 | 9,625 | 0,542 |

Bootstrap emparejado sobre items frente al base: +1,125 items por semilla, intervalo del 95% de +0,00 a +2,50 (3,9% de remuestreos en cero o por debajo); agrupado por paper: +0,125 a +2,25. Frente al modelo solo con filas de implementación: +1,00, intervalo de -0,12 a +2,38.

Conjunto de desarrollo: 20 funciones de siete papers de finales de 2026, semillas 0-11.

| Modelo | Media de items superados por semilla (de 20) | Fraccion media de tests superados |
|---|---|---|
| Inkling-2-Mini | 15,59 | 0,828 |
| Solo filas de implementacion | 16,25 | 0,857 |
| Este modelo | 16,66 | 0,875 |

Capacidad general (sin regresión): HumanEval pass@1 de 0,940 a 0,963 (164 problemas) y precisión en GSM8K de 0,940 a 0,955 (primeros 200 problemas del test), base frente a este modelo, semilla 0.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,4 mil millones de parámetros, en 8 bits se requieren aproximadamente 26-28 GB solo para pesos, más overhead de activaciones y caché KV; en bf16 serían unos 53 GB.
- GPU recomendadas: la evaluación oficial se realizó en una NVIDIA H200; para servir el modelo con comodidad en bf16 se recomienda A100 80 GB o H100. En 8 bits puede caber en una A100 40 GB o L40S.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en 8 bits (26-28 GB de pesos); una RTX 4090 de 24 GB no es suficiente en esa cuantización. Cuantizaciones de 4 bits no están documentadas en la información disponible.
- Opciones de despliegue: imagen de vLLM específica de Halo (`public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133`); el repositorio conserva el layout del release base, por lo que en principio es compatible con las herramientas que soporten Inkling-2-Mini. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluación usa hasta 8192 tokens nuevos por respuesta, lo que sugiere generaciones largas y costosas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test congelado (media de 18) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paper2code-inkling-2-mini | 26,4 mil M | no disponible | 9,625 | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 8,500 | no disponible | Hugging Face |
| Solo filas de implementacion (variante) | 26,4 mil M | no disponible | 8,625 | Apache 2.0 | no publicada como repo independiente |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (implementación de papers) en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test es pequeño (18 items) y la ganancia frente al base es de aproximadamente un item, con un intervalo de confianza que alcanza el cero; la evidencia estadística es débil.
- Alrededor del 40% de las respuestas del test (tanto del base como de este modelo) terminan sin una respuesta final dentro del presupuesto de 8192 tokens; cuatro items del test no son superados por ningún modelo.
- Entrenado y medido sobre implementaciones de función única en Python (PyTorch, NumPy, SciPy), no sobre repositorios completos.
- Como su base, puede devolver código que se ejecuta pero no coincide con el paper.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modo tutor está diseñado para mantenerse dentro de lo que respalda el extracto, pero no hay evaluación específica de fidelidad en ese modo.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, no documentada en esta ficha.
- Para producción: exige la imagen de vLLM específica de Halo y una GPU de gama alta; el modelo no está pensado para generación de código general sino para la tarea concreta de implementar papers.

## Enlaces

- Hugging Face: https://huggingface.co/hnxnq7/paper2code-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del proyecto (rama `work`): https://github.com/hnxnq7/halo
- Framework Halo: https://github.com/whitecircle/halo
- Imagen de vLLM de Halo: `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133`
