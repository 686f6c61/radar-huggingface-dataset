# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) publicado por el usuario `cyttic` en Hugging Face el 1 de enero de 2027. No es un modelo de lenguaje generativo pese a su sufijo `llmgen` y a los metadatos que informan de 5.329.926 parámetros: se trata de una red neuronal convolucional recurrente (CRNN) con cabeza CTC entrenada desde cero para leer líneas manuscritas del corpus Pinkas, un conjunto de manuscritos históricos hebreos anotados a nivel de línea.

El problema que aborda es la transcripción automática de texto manuscrito hebreo sobre documentos históricos escaneados con calidad y contraste heterogéneos. El entrenamiento parte de un conjunto sintético (``cyttic/heb-pinkasglyph-cleanread-f0k3p-llmgen-50k``) con aumentado de datos activado, y se evalúa sobre páginas retenidas del corpus Pinkas bajo las condiciones de lectura preprocesada (contraste estirado) y decodificación greedy, obteniendo un CER de 0,2442 y un WER de 0,7305 en el conjunto de desarrollo (3 páginas, 108 líneas).

Su relevancia es experimental: pertenece a una serie de ejecuciones controladas (`exp42`) orientadas a medir el efecto del pretrain sintético y del aumentado de datos en OCR de manuscritos históricos. La llamada `llmgen` del nombre apunta a que el conjunto sintético se generó con un modelo de lenguaje generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset fuente está en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de lectura de líneas: capas convolucionales para extraer características visuales de la imagen de la línea, una secuencia recurrente para modelar la dimensión temporal y una cabeza de Connectionist Temporal Classification (CTC) para alinear la imagen con la secuencia de caracteres sin necesidad de segmentación a nivel de glifo. El identificador interno de la ejecución es `read_f0_pre_s42`, es decir, un lector CRNN CTC con pretrain desde cero, semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleanread-f0k3p-llmgen-50k`.

El entrenamiento activó aumentado de datos (`exp42_pinkas/pinkas_augment.py`) con un pliegue de rotación A1, y las páginas retenidas (`pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`) se excluyeron del ajuste. No se documentan en la model card detalles sobre número de tokens o pasos de entrenamiento, composición exacta del dataset sintético ni uso de RLHF o DPO (no aplicables en un modelo CTC).

## Capacidades

- Reconocimiento de líneas manuscritas a nivel de carácter a partir de imágenes de documento.
- Salida de secuencia mediante decodificación CTC; la evaluación reportada usa decodificación greedy.
- Lectura bajo preprocesado de contraste estirado, según las condiciones del conjunto de desarrollo.
- Capacidad multilingüe: no disponible; el corpus de entrenamiento y evaluación es hebreo.
- Tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio y thinking mode: no aplicables ni documentados.
- Generación de texto libre: no; es un modelo de transcripción imagen-a-texto.

## Casos de uso

- Transcripción masiva de manuscritos históricos en hebreo: el modelo procesa líneas escaneadas y devuelve transcripciones alineadas, lo que permite acelerar la catalogación de archivos con revisión humana posterior.
- Ayuda a la búsqueda en archivos digitalizados: convirtiendo las líneas a texto, se pueden indexar y buscar registros o anotaciones dentro de colecciones de documentos históricos.
- Generación de transcripciones de primera pasada para paleografía: el modelo produce una hipótesis inicial sobre la que el especialista corrige, reduciendo el coste del etiquetado manual.
- Investigación en OCR histórico: la ejecución forma parte de una serie controlada `exp42`, por lo que sirve como punto de referencia para medir el impacto del pretrain sintético y del aumentado de datos en el CER.
- Evaluación de pipelines de OCR: con `results.json` y `dev_predictions.tsv` incluidos en el repositorio, se puede reproducir el cálculo de CER y WER sobre el conjunto de desarrollo y comparar con otras ejecuciones.
- Prototipado de lectura de glifos: aunque el modelo opera a nivel de línea, sus salidas carácter a carácter permiten estudiar patrones de error por glifo en documentos intentados de forma sintética.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev Pinkas (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,2442 |
| Dev Pinkas (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,7305 |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros, el peso en fp32 ocupa aproximadamente 21 MB, y en fp16 unos 11 MB, a los que se suma el estado de la capa recurrente durante la decodificación.
- GPU recomendadas: no disponibles; el tamaño es compatible con cualquier GPU con al menos unos pocos gigabytes de VRAM, incluida la integrada.
- Cabe en GPU de consumo: sí, por tamaño; no se documentan pruebas.
- Opciones de despliegue: no disponibles; al incluir `model.safetensors`, es compatible con `transformers` y bibliotecas basadas en safetensors, aunque el preprocesado de imagen y el decodificador CTC deben implementarse según el repositorio del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k | 5.329.926 | no disponible | MIT | Hugging Face (0 descargas, 0 likes) | CRNN CTC para línea manuscrita hebrea; dev: CER 0,2442 / WER 0,7305 |
| Modelos CRNN CTC de OCR histórico | no disponible | no disponible | no disponible | no disponible | no se dispone de alternativas concretas en la información |
| Modelos de transcripción de manuscritos hebreos | no disponible | no disponible | no disponible | no disponible | no se dispone de comparaciones en la información |

## Limitaciones y advertencias

- El WER de desarrollo es muy alto (0,7305), lo que indica que la salida por palabras rara vez es exacta; el uso en producción requiere revisión humana sistemática.
- El conjunto de desarrollo es muy pequeño (3 páginas, 108 líneas), por lo que las métricas tienen una variabilidad elevada.
- Las condiciones de evaluación son de contraste estirado y decodificación greedy; el rendimiento sobre documentos sin ese preprocesado no está documentado.
- No se documentan sesgos específicos, pero el modelo se limita al dominio visual de las páginas Pinkas; la transferencia a otras manos, soportes o épocas no está validada.
- El idioma de salida y del material de entrenamiento es hebreo; no hay soporte declarado para otros idiomas ni para texto impreso.
- No es un modelo generativo ni instruccional: no debe usarse para peticiones de texto libre ni como base para tareas de razonamiento.
- Licencia MIT: permite uso comercial con atribución y conservación del aviso de copyright; los datos fuente (Pinkas Dataset, Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) están bajo CC-BY-4.0, cuyos requisitos de atribución deben respetarse igualmente.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB; el `model.safetensors` existe pero el modelo carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k
- Dataset sintético: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleanread-f0k3p-llmgen-50k
- Pinkas Dataset (Zenodo, 2019): https://zenodo.org/records/ (referencia citada en la model card como Zenodo 2019, con licencia CC-BY-4.0)
- Ficheros mencionados en la model card: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento (`train log`) y script de aumentado `exp42_pinkas/pinkas_augment.py`
- Paper asociado o repositorio adicional: no disponible
