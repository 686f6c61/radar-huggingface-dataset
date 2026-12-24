# cyttic/exp39-ctc-webfonts10mix-hhdgeom-byp-25k-seed44

## Resumen

El modelo `cyttic/exp39-ctc-webfonts10mix-hhdgeom-byp-25k-seed44` es un checkpoint publicado en Hugging Face por el usuario cyttic, con un total de 87.279.756 parámetros y un tamaño de repositorio de 0,3 GB. El identificador sugiere un experimento de reconocimiento de texto con pérdida CTC ("ctc"), entrenado sobre una mezcla de diez conjuntos de fuentes web ("webfonts10mix"), con alguna variante geométrica ("hhdgeom") y un presupuesto de 25.000 pasos o muestras ("25k") con semilla 44 ("seed44"). No obstante, la model card no confirma ninguno de estos extremos: es la plantilla por defecto de Hugging Face sin rellenar.

La relevancia práctica del checkpoint es limitada en su estado actual. No se declara pipeline, no se declaran idiomas, no hay resultados de evaluación ni instrucciones de uso, y la licencia CC BY-NC-SA 4.0 impide el uso comercial. Para un desarrollador o investigador, el interés principal es documental o de reproducibilidad de experimentos de OCR/CTC, no de despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el identificador sugiere un modelo con cabeza CTC para reconocimiento de texto; no confirmado en la model card) |
| Parametros totales | 87.279.756 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura, los datos de entrenamiento, el número de tokens procesados ni el procedimiento de optimización. La etiqueta `arxiv:1910.09700` corresponde a Lacoste et al. (2019), el artículo del calculador de impacto medioambiental de Machine Learning, que aparece en la plantilla por defecto de la model card y no describe el modelo en sí.

El nombre del repositorio aporta las únicas pistas: "ctc" apunta a Connectionist Temporal Classification, una función de pérdida habitual en reconocimiento de texto en imagen (OCR) y reconocimiento de voz, que permite alinear secuencias sin segmentación previa; "webfonts10mix" sugiere entrenamiento sobre una mezcla de diez fuentes tipográficas de origen web; "25k" podría indicar pasos de entrenamiento o tamaño de muestra; y "seed44" indica la semilla aleatoria del experimento. Todo ello es inferencia a partir del identificador, no información confirmada.

## Capacidades

- No se documenta ninguna capacidad en la model card.
- Por el identificador, es plausible que el modelo realice reconocimiento de texto en imágenes (OCR) mediante decodificación CTC, pero no hay confirmación ni ejemplos de uso.
- No hay información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No hay información sobre modos especiales (thinking, visión, audio).

## Casos de uso

- Reconocimiento de texto en fuentes tipográficas web: si el identificador refleja el entrenamiento real, el modelo podría emplearse para transcribir texto renderizado con fuentes de la web en imágenes sintéticas; no obstante, no hay métricas que respalden su precisión.
- Investigación en pérdida CTC: el checkpoint puede servir como referencia para reproducir experimentos de alineación secuencial sin segmentación, comparando configuraciones de datos y semillas.
- Estudio de ablaciones sobre mezclas de fuentes: el sufijo "10mix" sugiere una comparativa entre mezclas de diez fuentes, útil para analizar el efecto de la diversidad tipográfica en el reconocimiento.
- Reproducibilidad de semillas: el sufijo "seed44" permite replicar un experimento concreto en estudios de variabilidad de entrenamiento.
- Evaluación de checkpoints de bajo presupuesto ("25k"): útil como línea base de un entrenamiento corto frente a modelos más grandes.
- Docencia y prototipado interno: el tamaño reducido (0,3 GB) permite cargar el checkpoint en un portátil para inspeccionar pesos y capas, siempre que el uso sea no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 87,3 millones de parámetros, en fp32 ocuparía aproximadamente 0,35 GB de pesos, y en fp16 unos 0,17 GB; estas cifras son estimaciones a partir del recuento de parámetros, no datos del autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en cualquier GPU consumer con más de 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090) si se confirma que es un modelo de visión de ese orden.
- Cabe en GPU consumer: sí, por el tamaño de pesos indicado, aunque no hay confirmación de los requisitos reales de inferencia (resolución de entrada, tamaño de lote, etc.).
- Opciones de despliegue: no disponible. Al estar en safetensors, sería necesario un script de carga propio; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (reconocimiento de texto con CTC sobre fuentes web) ni datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- La model card está sin rellenar: no hay descripción, datos de entrenamiento, evaluación ni instrucciones de uso.
- No se declara el pipeline ni la tarea, por lo que el uso previsto es incierto.
- No se declaran idiomas soportados; si el modelo es de OCR, el alfabeto cubierto es desconocido.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Sin métricas de precisión, no es recomendable su uso en producción sin una evaluación propia.
- El identificador sugiere un experimento académico con semilla y presupuesto concretos, lo que reduce su generalización esperada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp39-ctc-webfonts10mix-hhdgeom-byp-25k-seed44
- Artículo referenciado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculador de impacto medioambiental: https://mlco2.github.io/impact#compute
