# cyttic/hmt-htrvt-stroke4-s43

## Resumen

`cyttic/hmt-htrvt-stroke4-s43` es un modelo de reconocimiento de escritura manuscrita (HTR, Handwritten Text Recognition) desarrollado por el usuario `cyttic` en el marco de un estudio de aumentación de datos denominado `htr-metrics-transfer`. El modelo corresponde a la variante de arquitectura `htrvt`, entrenada con la estrategia de aumentación `stroke4` y la semilla 43, sobre el conjunto de datos `cyttic/hhd-optionb-split`.

El modelo resuelve la tarea de transcripción automática de texto manuscrito en hebreo (`he`), empleando un esquema de decodificación CTC y salida en etiquetas `htr` y `ctc`. Con 13.821.574 parámetros, ocupa un espacio en disco de aproximadamente 0,1 GB, por lo que está orientado a experimentación ligera y despliegue en entornos con recursos limitados.

Su relevancia actual radica en que forma parte de una comparativa sistemática de aumentación de datos para HTR: el autor publica el resultado exacto de evaluación (CER 0,0612 y WER 0,2791 sobre el test HHD Option-B, con decodificación greedy y sin modelo de lenguaje) junto con un `results.json`, lo que permite reproducir y comparar configuraciones de forma rigurosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag `htrvt`; se deduce red de reconocimiento de texto manuscrito con salida CTC, sin detalle en la model card) |
| Parámetros totales | 13.821.574 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a secuencia, no de contexto de lenguaje) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se indica cuantización oficial) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card únicamente identifica la arquitectura como `htrvt` y el método de entrenamiento por clasificación CTC (`ctc`), sin especificar el número de capas, la dimensión del encoder de imagen ni los detalles del codificador visual. El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores del conjunto de desarrollo (dev writers), lo que evita fugas de identidad entre particiones.

La variante concreta corresponde al experimento de aumentación `stroke4` con semilla 43 dentro del estudio `htr-metrics-transfer`, orientado a medir cómo distintas estrategias de aumentación afectan a las métricas de transcripción. No se indica en la información disponible si hubo etapas de ajuste fino adicional, datos sintéticos más allá del aumento `stroke4`, o uso de RLHF/DPO (poco habitual en HTR). La decodificación reportada es greedy y sin modelo de lenguaje intermedio.

## Capacidades

- Reconocimiento de escritura manuscrita (HTR) sobre imágenes de texto, generando la transcripción como secuencia de caracteres.
- Salida con etiquetas de decodificación CTC (`ctc`), apta para transcripción sin alineamiento carácter a carácter.
- Soporte del idioma hebreo exclusivamente (`he`), incluyendo su alfabeto y dirección de escritura.
- Evaluable directamente con métricas CER y WER sobre conjuntos de referencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión más allá del propio HTR, audio ni modo de pensamiento.
- No se documenta multilingüismo aparte del hebreo.

## Casos de uso

- **Digitalización de archivos y manuscritos en hebreo**: el modelo transcribe imágenes de texto manuscrito a texto plano, adecuado para digitalizar fondos documentales históricos en hebreo con CER reportado del 0,0612 sobre el conjunto de prueba.
- **Evaluación reproducible de aumentación de datos**: al estar asociado a un experimento de `stroke4` y semilla 43 con `results.json`, sirve como punto de comparación frente a otras variantes del estudio `htr-metrics-transfer`.
- **Investigación en HTR de bajo recursos**: con 13,8 M de parámetros y 0,1 GB de repo, permite iterar experimentos de entrenamiento y decodificación en equipos modestos.
- **Prototipado de pipelines de transcripción**: puede integrarse como componente de reconocimiento en un flujo de preprocesado de imagen, segmentación de líneas y transcripción secuencial.
- **Línea base sin modelo de lenguaje**: al reportarse el resultado con decodificación greedy y sin LM, resulta útil como referencia mínima frente a sistemas que incorporan corrección lingüística posterior.
- **Formación y docencia en CTC aplicado a HTR**: ilustra un caso completo de entrenamiento y métricas (CER/WER) sobre un corpus de escritores separados entre train y dev.

## Benchmarks y rendimiento

| Conjunto | Decodificación | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | Greedy | No | 0,0612 | 0,2791 |

No se han publicado en la información disponible otros resultados de benchmarks ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13.821.574 parámetros en safetensors (repo de 0,1 GB), el modelo cabe holgadamente en GPU consumer de gama media, aunque el consumo real depende del tamaño de las imágenes y del batch de inferencia.
- GPU recomendadas: no disponibles; por tamaño de pesos, cualquier GPU con varios GB de VRAM es suficiente (por ejemplo, RTX 3060 o superior), si bien no hay medición oficial.
- Cabe en GPU consumer: sí, por el tamaño de los pesos (0,1 GB en repositorio).
- Opciones de despliegue: no se documentan frameworks compatibles (no se confirma vLLM, llama.cpp, Ollama ni TGI); al ser un modelo HTR con pesos safetensors, se requiere cargarlo mediante la librería de entrenamiento original o un runtime que soporte la arquitectura `htrvt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de HTR en hebreo ni comparaciones con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo está entrenado y etiquetado para hebreo (`he`); no se garantiza su funcionamiento en otros idiomas.
- Licencia CC-BY-NC-SA-4.0: uso comercial prohibido y obligación de compartir bajo la misma licencia las obras derivadas.
- El resultado reportado (CER 0,0612, WER 0,2791) corresponde a decodificación greedy sin modelo de lenguaje; el rendimiento en producción con textos manuscritos distintos a los del dominio HHD Option-B no está validado.
- El entrenamiento excluyó a los escritores del split de desarrollo, por lo que la generalización a escritores completamente nuevos no se detalla más allá de esa partición.
- Riesgo de errores de transcripción en caracteres ambiguos o caligrafía fuera de distribución; no hay análisis de sesgos publicado.
- No se documentan requisitos de preprocesado de imagen (resolución, normalización, segmentación) necesarios para reproducir las métricas; habrá que consultar el `results.json` y el repositorio del estudio.
- El modelo tiene 0 descargas y 0 likes en el Hub en la información disponible, lo que indica que no cuenta con validación comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-stroke4-s43
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Archivo de resultados referenciado (`results.json`): no se proporciona URL directa en la información disponible; se indica su existencia en la model card.
