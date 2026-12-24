# cyttic/hmt-trocrscratchline-stroke1-s42

## Resumen

cyttic/hmt-trocrscratchline-stroke1-s42 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) basado en la arquitectura TrOCR, ajustado desde cero (*scratch*) por el autor cyttic para el idioma hebreo (`he`). Forma parte de un estudio de aumento de datos (*augmentation study*) denominado `htr-metrics-transfer`, y esta variante concreta corresponde al experimento con aumento `stroke1` y semilla 42. El modelo cuenta con aproximadamente 22,4 millones de parámetros y un tamaño de repositorio de 0,1 GB, lo que lo hace muy ligero y adecuado para entornos de cómputo limitados.

El problema que resuelve es la transcripción automática de líneas de texto manuscrito en hebreo mediante decodificación CTC (*Connectionist Temporal Classification*). Su relevancia actual reside en que publica métricas cerradas y reproducibles (CER 0,3588 y WER 0,9526 sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje), lo que lo convierte en una referencia útil para investigar cómo el aumento de datos y la semilla afectan al rendimiento en HTR de idiomas con alfabetos no latinos. La licencia es CC-BY-NC-SA 4.0, por lo que su uso comercial está restringido.

## Especificaciones técνας

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR ajustado desde cero (transformer encoder-decoder para HTR, según el nombre y las etiquetas del repositorio) |
| Parámetros totales | 22.421.004 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF u otras) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia TrOCR, un transformer encoder-decoder diseñado para reconocimiento de texto en imágenes. Según la model card, se ha entrenado desde cero (*scratch*) con el pipeline `trocrscratchline` y un esquema de aumento de datos llamado `stroke1`, con semilla 42. El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split` de train, excluyendo los escritores (*writers*) asignados a *dev*, lo que indica una división por escritor para evitar fuga de información entre particiones.

La decodificación empleada en la evaluación es greedy, sin modelo de lenguaje, y la métrica se reporta mediante CTC, según las etiquetas del repositorio (`htr`, `ctc`). No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del estudio de aumento de datos que da nombre al experimento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a nivel de línea.
- Decodificación CTC para alinear secuencias de caracteres con la imagen de entrada.
- Entrenado específicamente con aumento de datos `stroke1`, orientado a variaciones de trazo.
- Evaluación reproducible con decodificación greedy y sin modelo de lenguaje.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, vision general, tool calling, agentes, multilingüismo ni modo *thinking*.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas de manuscritos escaneados, útil en proyectos de preservación documental donde el texto está en hebreo y se dispone de imágenes segmentadas por líneas.
- Investigación en aumento de datos para HTR: al ser una variante concreta (`stroke1`, semilla 42) de un estudio sistemático, permite comparar el impacto de distintas estrategias de aumento sobre el CER y el WER.
- Línea base ligera en experimentos académicos: sus 22,4 millones de parámetros y 0,1 GB de pesos permiten entrenar y evaluar réplicas en una sola GPU de gama media.
- Preprocesado en pipelines de OCR histórico: puede actuar como primer paso para generar transcripciones preliminares de líneas hebreas antes de una revisión humana.
- Evaluación de estrategias de división por escritor: el diseño del split (excluyendo escritores de dev) sirve de ejemplo para validar modelos que deban generalizar a escritores no vistos.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite desplegarlo en CPU o GPU consumer para pruebas de concepto de HTR en hebreo.

## Benchmarks y rendimiento

La model card reporta las siguientes métricas sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje:

| Conjunto / configuración | CER | WER |
|---|---|---|
| HHD Option-B test (greedy, sin LM) | 0,3588 | 0,9526 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar no aplican a esta tarea, y no se ofrecen cifras frente a alternativas).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~22,4 millones de parámetros en safetensors, la huella en memoria es muy reducida (del orden de decenas o pocos cientos de MB según precisión y overhead del runtime); no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la información; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente, aunque no se documenta.
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,1 GB de repositorio), aunque no se especifican modelos concretos.
- Opciones de despliegue: no se documentan; al usar safetensors, sería compatible con frameworks de inferencia estándar de transformers, pero no se confirma vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables (mismo tamaño o misma tarea de HTR en hebreo) con métricas, licencia y disponibilidad verificables.

| Modelo | Parámetros | Contexto | Rendimiento (CER/WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-stroke1-s42 | 22.421.004 | No disponible | 0,3588 / 0,9526 (HHD Option-B test) | CC-BY-NC-SA 4.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas, además de atribución.
- El rendimiento reportado es modesto (CER 0,3588 y WER 0,9526 sin modelo de lenguaje), lo que implica una tasa alta de errores si se usa tal cual en producción.
- Está restringido al idioma hebreo (`he`); no se documenta soporte para otros idiomas.
- Entrenado únicamente con el aumento `stroke1` y la semilla 42, por lo que su rendimiento puede no generalizar a otros estilos de escritura o dominios distintos al de `hhd-optionb-split`.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre un dataset concreto de escritores, puede presentar sesgos hacia ese dominio.
- Riesgo de alucinación en transcripción: al ser un modelo generativo de secuencias, puede producir caracteres o palabras no presentes en la imagen, especialmente con entrada degradada.
- No se especifican longitudes de contexto ni límites de longitud de línea, lo que supone una incertidumbre para entradas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documentan opciones de cuantización ni despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-stroke1-s42
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos).
