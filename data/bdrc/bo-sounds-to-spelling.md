# BDRC/Bo-Sounds-to-Spelling

## Resumen

Bo-Sounds-to-Spelling es un modelo de corrección ortográfica para tibetano (código de idioma `bo`) desarrollado por BDRC. Aborda un problema concreto: la mayoría de errores de escritura en tibetano son homófonos, es decir, sílabas que suenan igual pero se escriben de forma distinta (por ejemplo, བརྟན frente a བསྟན). El modelo recibe cada sílaba junto con su representación fonética y puntúa hasta 64 grafías candidatas para decidir cuál encaja en ese contexto.

Se entrenó sobre 161 millones de sílabas del corpus `openpecha/BoCorpus` y tiene 63 millones de parámetros, con 8 capas y anchura 512. Está diseñado para combinarse con el modelo de lenguaje [BoKenlm-syl-heldout](https://huggingface.co/BDRC/BoKenlm-syl-heldout) dentro de la herramienta [BoOrtho](https://github.com/WeBuddhist/BoOrtho), donde su puntuación logarítmica se suma a la del KenLM para la corrección final. Su relevancia radica en que ofrece una mejora medible sobre el corrector basado solo en KenLM en la detección de grafías correctas (98,2 % frente a 97,5 % con sonido exacto) y en la reparación de homófonos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (8 capas, anchura 512; 63 millones de parametros) |
| Parametros totales | 63 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 silabas por pasada |
| Tipos de cuantizacion | int8 (fichero ONNX para CPU, con precision equivalente al original) |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX (`model.int8.onnx`) y PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 8 capas y anchura 512 con 63 millones de parámetros, que procesa secuencias de hasta 256 sílabas. Para cada sílaba de entrada se proporcionan tres datos: la grafía, el sonido exacto y un sonido "cercano" que ignora tono, aspiración, nasalización y duración vocálica. La grafía de la sílaba evaluada se oculta y el modelo puntúa hasta 64 grafías candidatas para ese sonido. Las representaciones fonéticas provienen de la librería [bophono](https://github.com/buda-base/bophono), usando `MST_phonology` para el sonido exacto y `BDRC_lenient` para el cercano.

El entrenamiento se realizó sobre 161 millones de sílabas de `openpecha/BoCorpus`. No se detalla en la información disponible si hubo etapas de RLHF o DPO. El vocabulario de grafías evaluables está fijado en `spellings.tsv`, con 29.386 entradas, cada una acompañada de su recuento en los textos de entrenamiento y su representación fonética.

## Capacidades

- Corrección de homófonos tibetanos mediante puntuación de hasta 64 grafías candidatas por sílaba.
- Puntuación contextual con ventana de 256 sílabas, que permite desambiguar en función de las sílabas circundantes.
- Manejo de dos niveles de representación fonética: sonido exacto y sonido cercano (sin tono, aspiración, nasalización ni duración).
- Combinación opcional con un modelo de lenguaje KenLM (BoKenlm-syl-heldout) sumando las puntuaciones logarítmicas.
- Integración directa en la herramienta BoOrtho mediante la función `fix_homophones`, con registro de cambios (origen, destino y estado).
- Salida como modelo ONNX en int8 para inferencia en CPU y como pesos PyTorch.
- Evaluación sobre textos retenidos (`heldout.tsv`) con 48 documentos.

## Casos de uso

- Edición y corrección de textos tibetanos históricos: el modelo puntúa grafías candidatas por sílaba con contexto de 256 sílabas y puede integrarse en un flujo de revisión asistida junto a KenLM para reducir más del 90 % de los errores homófonos.
- Digitalización de corpus budistas: al trabajar sobre `openpecha/BoCorpus` y archivos de BDRC, encaja en procesos de transcripción donde el texto OCR presenta confusiones entre grafías homófonas.
- Normalización de variantes ortográficas en bases de datos documentales: los 29.386 grafías de `spellings.tsv` sirven como referencia cerrada para homogeneizar entradas.
- Prepocesamiento de datos para entrenamiento de modelos tibetanos: la corrección previa reduce ruido ortográfico en corpus generados automáticamente.
- Despliegue en entornos sin GPU: al disponerse como `model.int8.onnx`, el modelo de 63 millones de parámetros puede ejecutarse en CPU con precisión equivalente al original.
- Sistemas de escritura asistida en tibetano: el modelo devuelve la lista de candidatas puntuadas por sílaba, utilizable para ofrecer sugerencias de escritura en editores.
- Evaluación comparativa de correctores: el propio repositorio incluye `heldout.tsv` (48 textos) para medir el modelo frente a KenLM o la frecuencia simple.

## Benchmarks y rendimiento

Resultados sobre 48 textos retenidos del entrenamiento (`heldout.tsv`), en pasajes que apenas aparecen en los textos de entrenamiento. Porcentaje de acierto al ocultar una sílaba:

| Modelo | Sonido exacto | Sonido cercano |
|---|---|---|
| Grafía más frecuente | 87,1 % | 61,3 % |
| KenLM | 97,5 % | 92,8 % |
| Este modelo | 98,2 % | 94,5 % |
| Ambos | 98,2 % | 95,0 % |

Reparación de homófonos escritos por error, medido como porcentaje de sílabas correctas cambiadas indebidamente (falsos positivos):

| Tasa de cambio erróneo | Sonido exacto: KenLM | Sonido exacto: ambos | Sonido cercano: ambos |
|---|---|---|---|
| 0,1 % | 79 % | 89 % | 70 % |
| 0,25 % | 88 % | 94 % | 82 % |
| 0,5 % | 93 % | 96 % | 88 % |

"Ambos" combina el log10 p de este modelo con la mitad del log10 p de KenLM.

## Requisitos de hardware

- El modelo pesa 63 millones de parámetros, aproximadamente 0,3 GB en el repositorio (formato int8 ONNX).
- Ejecutable en CPU sin GPU: el fichero `model.int8.onnx` está pensado para inferencia en CPU con precisión equivalente al modelo original.
- Los pesos PyTorch (`model.pt`) permiten ejecución en GPU, pero no se especifican requisitos concretos de VRAM.
- Ventana de inferencia de 256 sílabas por pasada, lo que acota la memoria de activaciones.
- Opciones de despliegue: runtime ONNX (CPU) o PyTorch; la integración recomendada es la librería BoOrtho, que también carga el KenLM asociado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Bo-Sounds-to-Spelling | KenLM (BoKenlm-syl-heldout) | Grafía más frecuente |
|---|---|---|---|
| Tipo | Red neuronal (transformer) | Modelo de lenguaje estadístico | Línea base de frecuencia |
| Parámetros | 63 millones | No disponible | No disponible |
| Ventana | 256 sílabas | No disponible | No disponible |
| Acierto sonido exacto | 98,2 % | 97,5 % | 87,1 % |
| Acierto sonido cercano | 94,5 % | 92,8 % | 61,3 % |
| Licencia | CC0-1.0 | No disponible | No disponible |
| Formato | ONNX int8, PyTorch | No disponible | No disponible |

## Limitaciones y advertencias

- Aprende lo habitual en `openpecha/BoCorpus`, por lo que puede sustituir una grafía rara pero correcta por otra más frecuente. En un texto médico cambió el 0,6 % de las sílabas frente al 0,1 % esperado.
- Solo conoce las 29.386 grafías de `spellings.tsv`; cualquier otra no se evalúa.
- Entre lecturas de distintas ediciones no obtiene mejores resultados que KenLM por sí solo.
- El modelo está orientado a desambiguación de homófonos, no a corrección ortográfica general ni a otros tipos de error.
- Es específico del idioma tibetano clásico de los corpus utilizados; su comportamiento fuera de ese registro no está documentado.
- La licencia CC0-1.0 no impone restricciones conocidas para uso comercial.
- Requiere representación fonética previa (bophono) para generar las entradas que espera el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BDRC/Bo-Sounds-to-Spelling
- Modelo de lenguaje asociado: https://huggingface.co/BDRC/BoKenlm-syl-heldout
- Herramienta BoOrtho: https://github.com/WeBuddhist/BoOrtho
- Librería bophono: https://github.com/buda-base/bophono
- Dataset de entrenamiento: https://huggingface.co/datasets/openpecha/BoCorpus
