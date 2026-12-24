# cyttic/hmt-htrvt-none-s42

## Resumen

`cyttic/hmt-htrvt-none-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado "htr-metrics-transfer", ola 1. El modelo corresponde a la variante arquitectónica `htrvt` (probablemente una variante de Vision Transformer para HTR) entrenada sin aumentos de datos (`none`) y con semilla 42, sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de desarrollo.

El modelo resuelve la transcripción de texto manuscrito en hebreo (`he`) mediante decodificación CTC, un enfoque clásico en OCR/HTR que evita la necesidad de un modelo de lenguaje externo. Con 13,8 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto orientado a investigación comparativa más que a despliegue comercial, dado que su licencia es CC BY-NC-SA 4.0 (no comercial).

Su relevancia actual radica en que forma parte de un conjunto de experimentos controlados sobre transferencia de métricas HTR, lo que permite a investigadores reproducir y comparar el efecto de distintas estrategias de aumento de datos sobre el rendimiento de reconocimiento manuscrito en hebreo, un idioma con recursos limitados en esta tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `htrvt`, presumiblemente Vision Transformer para HTR; no se detalla en la model card) |
| Parámetros totales | 13.821.574 |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta `htrvt` y del uso de decodificación CTC (Connectionist Temporal Classification), técnica estándar para secuencias de longitud variable en reconocimiento de texto. Los tags indican `htr`, `ctc` y `he`, y los metadatos del Hub confirman 13.821.574 parámetros almacenados en safetensors.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split`, tomando la partición de entrenamiento y excluyendo los escritores del conjunto de desarrollo. La configuración experimental corresponde a la ola 1 del estudio "htr-metrics-transfer" con aumento `none` y semilla `s42`. La evaluación se realizó sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo CER 0,0633 y WER 0,2858. No se documentan en la información disponible el número de tokens o muestras de entrenamiento, la composición del dataset ni el uso de RLHF/DPO (improcedente en este tipo de tarea).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo.
- Transcripción de secuencias mediante decodificación CTC con decodificación greedy.
- Funcionamiento sin modelo de lenguaje externo (modo "no LM"), lo que reduce dependencias en producción.
- Evaluación reproducible mediante métricas CER (tasa de error de caracteres) y WER (tasa de error de palabras).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes o modo de pensamiento (etiquetas think). Cualquier capacidad distinta de la transcripción manuscrita debe considerarse no disponible según la información proporcionada.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir imágenes de documentos históricos o administrativos en hebreo, aprovechando su entrenamiento sobre el corpus HHD con métricas CER/WER documentadas (CER 0,0633, WER 0,2858) como referencia de calidad base.
- Investigación en aumento de datos HTR: al formar parte de un estudio controlado con variantes de aumento (`none`, `htrvt`, semilla 42), sirve como línea base para medir la ganancia de técnicas de aumento o de modelos de lenguaje en la decodificación.
- Evaluación comparativa de arquitecturas HTR: los 13,8 millones de parámetros y el formato safetensors permiten cargar el modelo rápidamente para comparar arquitecturas `htrvt` frente a alternativas en el mismo split `hhd-optionb-split`.
- Prototipado de pipelines OCR/HTR en hebreo con presupuesto computacional reducido: al ser un modelo pequeño (0,1 GB), puede ejecutarse en CPU o GPU consumer para validar la viabilidad antes de invertir en modelos mayores.
- Análisis de errores por caracteres y palabras: las métricas CER y WER permiten identificar patrones de confusión en hebreo y guiar el etiquetado o la corrección de datos de entrenamiento.
- Replicación de experimentos académicos: la configuración explícita (semilla 42, aumento none, split concreto) facilita la reproducción exacta del experimento en un entorno de investigación, siempre que se respete la licencia no comercial.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados sobre el test HHD Option-B, con decodificación greedy y sin modelo de lenguaje:

| Métrica | Valor |
|---|---|
| CER | 0,0633 |
| WER | 0,2858 |

No se han publicado resultados de benchmarks comparativos adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a esta tarea) en la información disponible, ni se proporciona comparativa con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 13,8 millones de parámetros en precisión FP32 se requieren aproximadamente 55 MB solo para los pesos; en FP16 o BF16, unos 28 MB; en cuantización a 8 bits, alrededor de 14 MB. El tamaño del repositorio es de 0,1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requieren A100 ni H100. Una NVIDIA RTX 4090, RTX 3060, T4 o incluso una GTX con 4 GB de VRAM son suficientes para inferencia de un solo modelo.
- Compatibilidad con GPU consumer: sí, cabe holgadamente en cualquier GPU consumer, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan opciones específicas en la información disponible. Dado el formato safetensors, sería necesario un framework que cargue los pesos (por ejemplo PyTorch o Transformers si la arquitectura está registrada); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible en la información proporcionada. No se identifican modelos comparables de HTR en hebreo con los que establecer una comparación de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: no permite uso comercial; cualquier uso en producción con ánimo de lucro requiere autorización del autor.
- El modelo está entrenado exclusivamente en hebreo (`he`); no se garantiza comportamiento en otros idiomas.
- La evaluación se realizó con decodificación greedy sin modelo de lenguaje; con un LM externo los errores podrían cambiar, pero no se documentan resultados en ese modo.
- No se documentan datos sobre sesgos, dominios de entrenamiento ni robustez frente a diferentes estilos caligráficos, por lo que el riesgo de degradación fuera del dominio HHD es desconocido.
- No se dispone de información sobre la arquitectura exacta ni sobre el preprocesado esperado de las imágenes, lo que complica su integración directa sin consultar el repositorio del estudio.
- Los metadatos indican pipeline no disponible, por lo que el uso requiere carga manual de los pesos en lugar de un pipeline estándar de Hugging Face.
- Licencia de compartición igual (SA): las obras derivadas deben publicarse bajo la misma licencia.
- Descargas y likes del repositorio son 0, lo que sugiere bajo uso y validación comunitaria nula.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-none-s42
- Dataset de entrenamiento referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
