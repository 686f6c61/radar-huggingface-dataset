# cyttic/hmt-htrvt-elastic3-s43

## Resumen

`cyttic/hmt-htrvt-elastic3-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con una cabeza CTC over un backbone denominado `htrvt`. Lo publica el autor `cyttic` como parte de un estudio de aumento de datos (*augmentation study*) llamado `htr-metrics-transfer`, y corresponde a la combinación de backbone `htrvt`, estrategia de aumento `elastic3` y semilla `43`.

El modelo está especializado en hebreo (`he`) y se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split` (partición de entrenamiento excluyendo los escritores de desarrollo), evaluándose sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje. Con esas condiciones reporta un CER de 0,0762 y un WER de 0,3290.

Su relevancia es acotada pero clara: se trata de un artefacto de investigación reproducible orientado a medir cómo distintas políticas de aumento de datos transfieren métricas entre particiones de escritores, más que un modelo listo para producción. El repositorio ocupa 0,1 GB y los metadatos del Hub indican 13.821.574 parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `htrvt` con cabeza CTC (reconocimiento de texto manuscrito) |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia; depende de la altura/ancho de la imagen de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones publicadas no disponibles) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 (cc-by-nc-sa-4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema HTR con backbone `htrvt` y decodificación CTC (tag `ctc`). No se proporcionan en la información disponible detalles sobre el número de capas, dimensión de los estados ocultos, mecanismo de atención ni sobre la resolución de entrada; los únicos datos estructurales explícitos son el total de parámetros (13.821.574) y el uso de una cabeza CTC para mapear la secuencia visual a caracteres.

El entrenamiento se realizó sobre la partición de entrenamiento de `cyttic/hhd-optionb-split` tras excluir a los escritores del conjunto de desarrollo, con la política de aumento `elastic3` y semilla 43. La evaluación se hizo sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo CER 0,0762 y WER 0,3290. No consta en la información disponible el número de tokens, el corpus exacto, ni si se aplicaron etapas de ajuste fino supervisado o preferencias.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes de líneas o páginas.
- Salida a nivel de secuencia mediante decodificación CTC (greedy decoding en la evaluación publicada).
- Entrenado específicamente para transferencia de métricas bajo aumento de datos (`htr-metrics-transfer`), útil para experimentos de ablación.
- Capacidad multilingüe: no; el modelo está etiquetado únicamente para hebreo (`he`).
- Tool calling, agentes, razonamiento multi-paso, visión general, audio o modo *thinking*: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir líneas de texto manuscrito escaneado a texto plano con un CER de referencia del 7,62 % en la partición HHD Option-B, lo que resulta adecuado para procesos de indexación asistida con revisión humana posterior.
- Investigación en aumento de datos para HTR: al estar etiquetado con la política `elastic3` y la semilla 43 dentro de un estudio de transferencia de métricas, sirve como punto de comparación reproducible frente a otras políticas de aumento y otras semillas.
- Evaluación de pipelines CTC: la combinación de cabeza CTC y decodificación greedy permite medir de forma aislada el efecto del reconocedor sin el sesgo de un modelo de lenguaje, útil en experimentos de ablación.
- Procesamiento por lotes de colecciones documentales: al tratarse de un modelo de 13,8 M de parámetros y 0,1 GB en disco, se puede desplegar en infraestructura modesta para transcripción offline de lotes de imágenes.
- Extracción de datos para humanidades digitales: transcripción preliminar de manuscritos hebreos para búsqueda y análisis textual, con umbral de confianza y revisión manual.
- Línea base en proyectos de OCR/HTR personalizados: sirve como referencia inicial antes de ajustar un modelo mayor o un modelo con LM integrado, gracias a sus métricas publicadas (CER 0,0762, WER 0,3290).

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0762 | Test HHD Option-B, decodificación greedy, sin LM |
| WER | 0,3290 | Test HHD Option-B, decodificación greedy, sin LM |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, coherente con 13,8 M de parámetros y un repositorio de 0,1 GB; el pico de memoria dependerá del tamaño de las imágenes de entrada, dato no disponible.
- GPU recomendadas: cualquier GPU con unos pocos GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (por ejemplo, gama RTX 30/40 o inferiores) e incluso en CPU para lotes pequeños, aunque no se aportan mediciones.
- Opciones de despliegue: al publicarse en safetensors, es necesario cargar los pesos con el código del autor o con una implementación compatible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no disponibles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de HTR en hebreo con los que contrastar parámetros, contexto, métricas y licencia. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un conjunto concreto de escritores (`hhd-optionb-split`), el rendimiento puede degradarse fuera de esa distribución de escritura.
- Riesgo de alucinación: propio de sistemas CTC; los errores se manifiestan como sustituciones, inserciones y omisiones de caracteres, con un WER de 0,3290 bastante superior al CER de 0,0762.
- Limitaciones de idioma y contexto: solo hebreo (`he`); no hay información sobre longitud máxima de secuencia ni resolución de imagen admitida.
- Restricción de licencia: CC BY-NC-SA 4.0 prohíbe el uso comercial y exige atribución y compartir igual; no es apta para productos comerciales sin autorización del titular.
- Caveat de producción: es un artefacto de estudio de investigación (0 descargas, 0 likes al momento de la consulta, sin pipeline declarado), sin documentación de inferencia ni código de carga publicado en la información disponible.
- La evaluación publicada usa decodificación greedy sin modelo de lenguaje; integrar un LM podría cambiar sustancialmente las métricas, pero no hay datos al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-elastic3-s43
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referencia en la model card; no se ha verificado la URL en la información disponible)
- Otros enlaces (paper, blog, repositorio, demo): no disponibles.
