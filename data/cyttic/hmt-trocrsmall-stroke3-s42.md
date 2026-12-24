# cyttic/hmt-trocrsmall-stroke3-s42

## Resumen

`cyttic/hmt-trocrsmall-stroke3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con una cabeza CTC sobre una arquitectura de tipo transformer pequeña ("trocrsmall") por el autor `cyttic`. Forma parte de un estudio de aumento de datos (*augmentation study*) denominado `htr-metrics-transfer`, en el que se comparan distintas estrategias de aumento sobre una misma arquitectura y semilla. En concreto, esta variante corresponde al aumento `stroke3` con semilla 42.

El modelo está especializado en hebreo (`he`) y se entrenó sobre el split de entrenamiento del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores (writers) asignados al conjunto de desarrollo. Se evaluó sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo un CER de 0,2090 y un WER de 0,7165.

Con 22.421.004 parámetros y un repositorio de apenas 0,1 GB en formato safetensors, es un modelo ligero pensado para investigación en HTR y para experimentos reproducibles de transferencia de métricas entre configuraciones de aumento. Su relevancia actual radica en que documenta de forma explícita una ablación concreta (aumento `stroke3`, semilla 42) con métricas publicadas, lo que facilita la comparación frente a otras variantes del mismo estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeña con cabeza CTC (denominada `trocrsmall` en la model card) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como `trocrsmall`, una arquitectura de tipo transformer de tamaño pequeño con cabeza de clasificación CTC (Connectionist Temporal Classification) para reconocimiento de texto manuscrito línea a línea. El número total de parámetros es de 22.421.004. No se detallan en la información disponible el número de capas, dimensiones de atención, número de cabezas ni la resolución de entrada de las imágenes.

El entrenamiento se realizó sobre el split de entrenamiento del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo, con el aumento `stroke3` y semilla 42, dentro del estudio `htr-metrics-transfer`. La evaluación se llevó a cabo sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, registrando CER 0,2090 y WER 0,7165; los detalles adicionales se remiten a un archivo `results.json` que no está incluido en la información proporcionada. No se documenta el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (no aplica en un modelo CTC).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo, a nivel de línea o segmento de imagen.
- Decodificación CTC greedy para transcripción directa sin modelo de lenguaje externo.
- Entrenamiento y evaluación sobre el benchmark interno HHD Option-B (split de escritores).
- Capacidad de servir como punto de comparación reproducible en estudios de aumento de datos (`stroke3`, semilla 42).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling ni agentes.

## Casos de uso

- Digitalización de manuscritos en hebreo: el modelo transcribe imágenes de texto manuscrito línea a línea mediante CTC greedy, adecuado para archivos históricos o colecciones documentales en hebreo.
- Investigación en aumento de datos para HTR: sirve como configuración de referencia (`stroke3`, semilla 42) para medir la transferencia de métricas frente a otras variantes del estudio `htr-metrics-transfer`.
- Reproducibilidad de experimentos: al estar publicado con métricas explícitas (CER 0,2090, WER 0,7165) y semilla fija, permite replicar y comparar resultados en condiciones controladas.
- Línea base para modelos con modelo de lenguaje: al evaluarse sin LM, ofrece un punto de partida para cuantificar la mejora que aporta un LM o un decodificador beam en hebreo manuscrito.
- Análisis de errores por escritor: el split excluye los escritores de desarrollo, lo que facilita estudiar la generalización a escritores no vistos en el conjunto HHD Option-B.
- Prototipado ligero en entornos con recursos limitados: con ~22,4 M de parámetros y 0,1 GB de pesos, es viable para pruebas rápidas de inferencia en investigación.
- Evaluación comparativa de arquitecturas pequeñas: útil como referencia de un transformer pequeño con CTC frente a modelos más grandes en tareas de HTR en hebreo.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Condiciones |
|---|---|---|---|
| HHD Option-B (test) | CER | 0,2090 | Decodificación greedy, sin LM |
| HHD Option-B (test) | WER | 0,7165 | Decodificación greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo está orientado a HTR y no a tareas de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22.421.004 parámetros en fp32 serían aproximadamente 90 MB de pesos, y en fp16/bf16 aproximadamente 45 MB, a lo que habría que sumar activaciones y memoria de la imagen de entrada.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no se documenta.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, dado el tamaño del modelo (0,1 GB de repositorio).
- Opciones de despliegue: no se documentan; los pesos están en safetensors, por lo que se requiere cargarlos con la librería del framework de entrenamiento (no especificada). No hay indicios de soporte GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento HTR (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrsmall-stroke3-s42 | 22.421.004 | No disponible | 0,2090 (HHD Option-B, greedy, sin LM) | cc-by-nc-sa-4.0 | Hugging Face |
| Otras variantes `trocrsmall` del estudio `htr-metrics-transfer` | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros modelos HTR en hebreo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada; la única referencia explícita es el propio estudio `htr-metrics-transfer`, cuyas demás variantes no se detallan.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; revisar implicaciones antes de cualquier despliegue en producción.
- Sesgos conocidos: no disponibles; al entrenarse solo con hebreo y sobre un conjunto concreto (`hhd-optionb-split`), es probable que no generalice bien a otras lenguas o estilos de escritura, aunque no se documenta.
- Riesgo de alucinación: en HTR con CTC, el riesgo se traduce en sustituciones, inserciones y borrados de caracteres; el WER de 0,7165 indica una tasa alta de errores a nivel de palabra en las condiciones evaluadas.
- Limitaciones de idioma: soporta únicamente hebreo (`he`).
- Limitaciones de contexto: la longitud de contexto no está disponible; el modelo está pensado para segmentos o líneas de imagen, no para documentos completos sin segmentación previa.
- Caveat de producción: las métricas se obtuvieron con decodificación greedy y sin modelo de lenguaje; el rendimiento puede variar con beam search, LM o preprocesado distinto.
- El archivo `results.json` mencionado en la model card no está incluido en la información disponible, por lo que faltan detalles de la configuración experimental.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-stroke3-s42
- Conjunto de datos de entrenamiento: `cyttic/hhd-optionb-split` (referenciado en la model card, sin URL directa en la información disponible)
- Resultados detallados: `results.json` (referenciado en la model card, no incluido en la información disponible)
