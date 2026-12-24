# cyttic/hmt-trocrscratchline-stroke2-s42

## Resumen

`cyttic/hmt-trocrscratchline-stroke2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo se basa en la arquitectura TrOCR entrenada desde cero (*scratch*) y emplea una cabeza de clasificación CTC, con un total de 22,4 millones de parámetros y un tamaño de repositorio de aproximadamente 0,1 GB. Su propósito es transcribir líneas de texto manuscrito en hebreo (`he`), un idioma con relativamente pocos recursos para tareas de HTR.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación con 0 descargas y 0 likes en el Hub, no de un modelo de producción. Su interés radica en documentar el efecto de una estrategia concreta de aumento de datos (`stroke2`, es decir, una variante de aumento basada en trazos) sobre la transferencia de métricas de reconocimiento, con una semilla fija (42) para garantizar reproducibilidad. Los resultados reportados por el autor son CER de 0,3591 y WER de 0,9559 sobre el conjunto de test HHD Option-B, lo que sitúa el rendimiento en un rango bajo para uso práctico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR (*scratch*) con cabeza CTC |
| Parámetros totales | 22.421.004 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, un transformer de reconocimiento de texto diseñado para operar sobre imágenes de líneas de texto, pero en esta variante se entrena desde cero (*scratch*) en lugar de partir de un backbone preentrenado. La decodificación se realiza con una cabeza CTC y decodificación voraz (*greedy*), sin modelo de lenguaje externo, tal y como indica la model card.

El entrenamiento se llevó a cabo sobre el split de entrenamiento del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores (*writers*) que forman parte del conjunto de desarrollo, con el fin de evitar fuga de información entre splits. La condición experimental es el aumento de datos `stroke2` con semilla 42. No se dispone de información sobre el número de tokens, la composición detallada del dataset, el uso de RLHF/DPO ni otras innovaciones técnicas más allá de lo indicado.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de línea.
- Decodificación CTC con estrategia voraz, sin modelo de lenguaje.
- Entrenamiento desde cero sobre un dataset específico de escritores hebreos.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo de pensamiento (*thinking*).
- Capacidad multilingüe limitada al hebreo (`he`).

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede procesar imágenes de líneas manuscritas y producir transcripciones preliminares que después se revisan manualmente, dado su CER de ~0,36.
- Investigación en aumento de datos para HTR: sirve como punto de referencia reproducible (semilla 42) para comparar el efecto de la estrategia `stroke2` frente a otras aumentaciones en la transferencia de métricas.
- Línea base para experimentos de arquitectura TrOCR desde cero: permite medir el impacto de entrenar sin backbone preentrenado en un idioma de bajos recursos.
- Análisis de errores en reconocimiento de escritura hebrea: las métricas CER/WER reportadas permiten estudiar patrones de confusión en trazos y caracteres.
- Evaluación de pipelines de preprocesado: al ser un modelo pequeño (22M parámetros, 0,1 GB), se puede integrar en pruebas rápidas de pipelines de OCR sin requerir infraestructura pesada.
- Prototipado académico en reconocimiento de manuscritos: útil como componente inicial en proyectos de investigación que necesiten un modelo entrenado específicamente sobre el split HHD Option-B.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los reportados por el autor de la model card sobre el conjunto de test HHD Option-B, con decodificación voraz y sin modelo de lenguaje:

| Métrica | Valor |
|---|---|
| CER | 0,3591 |
| WER | 0,9559 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 millones de parámetros y pesos en safetensors de ~0,1 GB, la huella en memoria es muy reducida y cabe en cualquier GPU de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: sí, por el tamaño del modelo (22M parámetros).
- Opciones de despliegue: no disponible en la información proporcionada; al usar safetensors, sería compatible con frameworks que carguen ese formato, pero no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (HTR en hebreo con arquitectura TrOCR/CTC) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Rendimiento bajo: CER de 0,3591 y WER de 0,9559 indican que la transcripción requiere revisión humana en la mayoría de los casos.
- Licencia CC-BY-NC-SA-4.0: restringe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Idioma limitado exclusivamente al hebreo (`he`); no se documenta soporte para otros idiomas.
- Entrenado desde cero (*scratch*) sobre un dataset acotado, lo que puede limitar la generalización a escritores y dominios no vistos.
- Sin modelo de lenguaje en la decodificación, lo que reduce la corrección contextual de errores.
- Modelo experimental de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento activo más allá de la actualización registrada.
- No se documentan sesgos específicos, pero al ser un modelo de investigación con datos limitados, existe riesgo de sesgo hacia los escritores y estilos presentes en el conjunto de entrenamiento.
- Riesgo de alucinación en transcripciones: no disponible como dato explícito, aunque el uso de CTC voraz sin LM reduce la generación libre pero no elimina errores de sustitución.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-stroke2-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Resultados detallados: `results.json` (referenciado en la model card, sin URL directa en la información disponible)
