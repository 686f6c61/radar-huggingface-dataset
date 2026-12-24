# cyttic/hmt-htrvt-elastic3-s42

## Resumen

`cyttic/hmt-htrvt-elastic3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) publicado por el usuario cyttic, entrenado con cabecera CTC y 13.821.574 parámetros totales. Forma parte de un estudio de aumento de datos denominado htr-metrics-transfer, en su primera oleada, y corresponde a la variante `htrvt` con aumento `elastic3` y semilla 42. El modelo está orientado exclusivamente al hebreo (`he`), tal y como declaran las etiquetas de idioma del Hub y de la model card.

El checkpoint se entrenó sobre el conjunto de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo, y se evaluó sobre el test de HHD Option-B con decodificación voraz y sin modelo de lenguaje, obteniendo un CER de 0,0756 y un WER de 0,3290. Su relevancia es acotada: se trata de un artefacto de investigación reproducible para medir la transferencia de métricas bajo distintas estrategias de aumento de datos, no de un modelo generalista listo para producción.

El repositorio ocupa aproximadamente 0,1 GB y los pesos se distribuyen en formato safetensors con la etiqueta `ctc`. La licencia es CC-BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para HTR con cabecera CTC (tipo de backbone concreto no disponible) |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un modelo de HTR con cabecera CTC, es decir, un modelo de reconocimiento de secuencias que emite etiquetas por marco o por posición y aplica la función de pérdida CTC para alinear transcripciones sin segmentación previa. No se especifica el backbone (si es convolucional, transformer o híbrido), ni la resolución de entrada de las imágenes, ni el vocabulario de salida. El tamaño del repositorio (0,1 GB) y el número de parámetros (13.821.574) son coherentes con un modelo compacto de investigación.

El entrenamiento se describe como un estudio de aumento de datos en la oleada 1 de htr-metrics-transfer, con la variante de modelo `htrvt` y la estrategia de aumento `elastic3` (aumento elástico de las imágenes de entrada) bajo la semilla 42. Los datos provienen de `cyttic/hhd-optionb-split`, usando el split de entrenamiento sin los escritores de desarrollo. La evaluación se realizó sobre el test de HHD Option-B con decodificación voraz y sin modelo de lenguaje, lo que explica un WER (0,3290) notablemente superior al CER (0,0756): sin corrección léxica, los errores a nivel de palabra se amplifican. No consta información sobre el número de tokens, composición del dataset, ni sobre etapas de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes, mediante decodificación CTC.
- Transcripción a nivel de carácter y de palabra (métricas CER y WER reportadas).
- Funcionamiento sin modelo de lenguaje externo: la decodificación voraz produce la salida directamente desde la cabecera CTC.
- Capacidad de ser reentrenado o evaluado como parte de un estudio reproducible de aumento de datos (semilla y configuración documentadas).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; únicamente hebreo.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe imágenes de documentos a texto, y su CER de 0,0756 sobre el test de HHD Option-B lo hace adecuado como primera pasada en pipelines de digitalización masiva con revisión humana posterior.
- Investigación en aumento de datos para HTR: la configuración `elastic3` y la semilla 42 permiten reproducir experimentos y comparar la transferencia de métricas frente a otras variantes de la misma oleada.
- Evaluación comparativa de decodificación CTC: al publicarse resultados con decodificación voraz sin modelo de lenguaje, sirve como línea base para medir la mejora que aportan modelos de lenguaje o corrección léxica.
- Generación de conjuntos de entrenamiento sintéticos o aumentados: el modelo puede emplearse para etiquetar datos no anotados y alimentar iteraciones posteriores del estudio.
- Prototipado de reconocimiento de escritura para colecciones privadas en hebreo: con 13,8 millones de parámetros y pesos safetensors de 0,1 GB, cabe en entornos modestos para pruebas de concepto.
- Análisis de errores por escritor: el split excluye escritores de desarrollo, por lo que el modelo permite estudiar la generalización a escritores no vistos en el conjunto de test de HHD Option-B.
- Docencia y reproducción académica: el repositorio documenta semilla, aumento y partición de datos, lo que facilita replicar el experimento en un aula o laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de evaluación presentes en la model card son los siguientes, sobre el test de HHD Option-B con decodificación voraz y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,0756 |
| WER | 0,3290 |
| Decodificacion | Greedy (voraz) |
| Modelo de lenguaje | No usado |
| Conjunto de evaluacion | HHD Option-B test |

No se proporcionan comparaciones con MMLU, HumanEval, GSM8K ni con otros modelos de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13.821.574 parámetros en precisión completa (FP32) serían aproximadamente 55 MB de pesos, y en FP16 unos 28 MB, a lo que habría que sumar memoria para las activaciones de las imágenes de entrada.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas GPUs de gama de entrada y uso consumer (por ejemplo, RTX 3060, RTX 4090) y GPUs de centro de datos (A100, H100) si se necesita procesar lotes grandes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna; no se especifica el mínimo exacto.
- Opciones de despliegue: no disponible; al publicarse en safetensors no hay conversiones GGUF, ONNX ni integraciones declaradas con vLLM, llama.cpp, Ollama o TGI. El despliegue requeriría cargar los pesos con la librería de entrenamiento original del estudio, que no se detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de la misma familia (otras variantes de la oleada 1 del estudio htr-metrics-transfer, como otras configuraciones de aumento o semillas) no se detallan en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-elastic3-s42 | 13.821.574 | no disponible | CER 0,0756 / WER 0,3290 en HHD Option-B test | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir derivados bajo la misma licencia; cualquier aplicación empresarial queda excluida sin permiso adicional del autor.
- El modelo solo está entrenado y declarado para hebreo (`he`); no hay evidencia de funcionamiento en otros idiomas.
- El WER de 0,3290 sin modelo de lenguaje indica que la salida requiere corrección léxica o revisión humana para usos donde la precisión a nivel de palabra sea crítica.
- Se trata de un artefacto de investigación de una oleada concreta de aumentos de datos y semilla fija; su generalización a dominios de escritura distintos a HHD Option-B no está demostrada.
- No se documenta el backbone ni los detalles de preprocesado de imagen, lo que dificulta reproducir la inferencia fuera del entorno original.
- Riesgo de sesgo: el conjunto de entrenamiento excluye escritores de desarrollo y procede de una única partición (HHD Option-B); el rendimiento puede degradarse con estilos de escritura, caligrafías o calidades de escaneo diferentes.
- Riesgo de alucinación: en un modelo CTC la salida se limita al vocabulario de etiquetas, pero errores sistemáticos de segmentación o confusiones entre caracteres hebreos similares son plausibles.
- No hay información sobre cuantización, formatos alternativos ni soporte de despliegue en servidores de inferencia, lo que limita su uso en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validación por la comunidad.
- Fecha de creación registrada en el Hub: 2026-10-31; última actualización: 2026-12-17.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-elastic3-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (no se incluye URL completa en la información disponible)
- Detalles adicionales del experimento: archivo `results.json` dentro del repositorio del modelo (no se incluye URL directa)
- Paper, blog, repositorio de código y demo: no disponible en la información proporcionada
