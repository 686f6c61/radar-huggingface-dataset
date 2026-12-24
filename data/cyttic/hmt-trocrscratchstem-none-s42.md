# cyttic/hmt-trocrscratchstem-none-s42

## Resumen

`cyttic/hmt-trocrscratchstem-none-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado desde cero con la arquitectura TrOCR y decodificación CTC. Lo publica el usuario `cyttic` como parte de un estudio de aumento de datos denominado "htr-metrics-transfer", en el que esta variante corresponde al ajuste sin aumentos (`none`) y semilla 42.

El modelo está especializado exclusivamente en hebreo (`he`) y se entrena sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de dev, y se evalúa sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo un CER de 0,0854 y un WER de 0,3789.

Es relevante ahora porque demuestra que un TrOCR entrenado desde cero con CTC puede alcanzar un CER inferior al 9 % en hebreo manuscrito sin necesidad de un modelo de lenguaje externo en la decodificación, lo que facilita el despliegue en entornos con recursos limitados. El repositorio ocupa 0,1 GB y contiene 24.928.588 parámetros, lo que lo sitúa en la gama de modelos pequeños desplegables en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer) con decodificacion CTC |
| Parametros totales | 24.928.588 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un encoder-decoder de tipo transformer diseñado para reconocimiento de texto en imágenes. En esta variante la salida se resuelve mediante decodificación CTC (Connectionist Temporal Classification) con decodificación greedy, según indica la model card. El número total de parámetros registrado en los metadatos del Hub es de 24.928.588, lo que corresponde a una configuración compacta pensada para tareas de OCR/HTR.

El entrenamiento se realizó desde cero (`trocrscratchstem`) sobre la partición de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en el conjunto de desarrollo. Este modelo pertenece a la variante `none` del estudio de aumentación, con semilla 42. La evaluación sobre el test HHD Option-B, con decodificación greedy y sin modelo de lenguaje, arroja CER 0,0854 y WER 0,3789. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo sobre imágenes.
- Decodificación CTC con estrategia greedy.
- Funcionamiento sin modelo de lenguaje externo en la decodificación.
- Especialización en un único idioma (`he`).

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo puede transcribir imágenes de documentos escaneados con un CER del 8,54 % en el conjunto de test, adecuado para proyectos de archivo que toleran corrección posterior.
- Procesamiento de formularios manuscritos en hebreo: integrar el modelo en un pipeline que reciba imágenes de campos rellenados a mano y extraiga el texto para su validación posterior.
- Indexación y búsqueda de archivos manuscritos: convertir lotes de imágenes a texto para alimentar un índice de búsqueda, aprovechando que el modelo no requiere un LM adicional en inferencia.
- Transcripción de correspondencia manuscrita en hebreo: uso en flujos de digitalización de cartas o notas donde el volumen no justifica un sistema OCR comercial.
- Línea base para estudios de aumentación de datos: el modelo sirve como referencia `none` en el estudio "htr-metrics-transfer" para comparar el efecto de distintas estrategias de aumentación.
- Evaluación comparativa de arquitecturas HTR: al ser un TrOCR entrenado desde cero con CTC y sin LM, resulta útil como punto de comparación reproducible (semilla 42) frente a variantes con aumentación o con LM.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al test HHD Option-B con decodificación greedy y sin LM:

| Metrica | Valor |
|---|---|
| CER | 0,0854 |
| WER | 0,3789 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 24,9 millones de parámetros, el peso en FP32 ronda los 100 MB, por lo que debería caber en cualquier GPU de consumo; esta estimación es aproximada y no procede de la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo (0,1 GB en el repositorio), aunque no se indica explícitamente.
- Opciones de despliegue: no disponible (no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo pertenece a una familia de variantes del mismo estudio (`cyttic/hmt-*`), pero no se han facilitado datos de esas variantes para construir una comparativa con cifras.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: restringe el uso comercial y exige atribución y compartir bajo la misma licencia; no es apta para producción comercial sin autorización.
- Especialización monolingüe: solo soporta hebreo (`he`), por lo que no debe emplearse en otros idiomas.
- WER elevado (0,3789) frente al CER (0,0854): sugiere errores frecuentes a nivel de palabra completa, probablemente por segmentación o palabras largas; conviene revisar la salida en aplicaciones sensibles.
- Entrenado desde cero y sin LM en decodificación: la ausencia de un modelo de lenguaje puede penalizar la corrección contextual de la transcripción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; en HTR el riesgo típico es la sustitución de caracteres, no la generación libre, pero no se documenta en la información proporcionada.
- Limitaciones de contexto: no disponible.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y la model card es mínima; no hay documentación sobre robustez ante dominios distintos al de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-none-s42
- Dataset de entrenamiento: `cyttic/hhd-optionb-split` (referenciado en la model card; no se proporciona URL directa)
- Archivo de resultados: `results.json` (referenciado en la model card; no se proporciona URL directa)
