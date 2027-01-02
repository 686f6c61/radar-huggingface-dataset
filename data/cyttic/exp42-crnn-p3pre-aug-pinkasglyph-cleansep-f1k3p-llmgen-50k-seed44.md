# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed44

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed44` es un lector de reconocimiento de texto manuscrito (HTR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, entrenado por el usuario `cyttic` dentro del proyecto de investigación "Pinkas pilot" (experimento exp42, ejecución `sep_f1_pre_s44`). Se trata de un modelo especializado en el reconocimiento de escritura hebrea manuscrita histórica procedente del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), no de un modelo de lenguaje generativo.

El modelo se ha entrenado desde cero (pretrain from scratch) con la semilla 44 sobre un conjunto sintético propio de 50 000 muestras denominado `cyttic/heb-pinkasglyph-cleansep-f1k3p-llmgen-50k`, con aumento de datos activo durante el entrenamiento (módulo `exp42_pinkas/pinkas_augment.py`, giro A1, pliegue 1). Cuenta con 5 329 926 parámetros en formato `safetensors` y licencia MIT.

Su relevancia radica en el campo del reconocimiento de documentos históricos manuscritos, donde los modelos especializados pequeños siguen siendo competitivos frente a modelos multimodales grandes. El modelo reporta un CER de 0,2400 y un WER de 0,7374 sobre particiones de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy), lo que sitúa su rendimiento en un régimen experimental y preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5 329 926 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`) |
| Idiomas soportados | no disponibles (por nombre y dataset, orientado a hebreo manuscrito) |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, diseñada para reconocer líneas de texto manuscrito. La model card no detalla el número de capas convolucionales, el tipo de capa recurrente (LSTM, GRU) ni la dimensión de los estados ocultos, por lo que esos detalles específicos están "no disponibles".

El entrenamiento parte de cero (pretrain from scratch) con la semilla 44 sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleansep-f1k3p-llmgen-50k`, que contiene 50 000 muestras generadas a partir de glifos de escritura manuscrita hebrea con un proceso de limpieza de separadores ("cleansep"). Se aplica aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, con pliegues de rotación A1 (pliegue 1). No consta el número de tokens de entrenamiento (no aplica en un modelo HTR), la composición exacta del dataset ni el uso de técnicas como RLHF, DPO u otras alineaciones, que son ajenas a este tipo de modelo. Entre las páginas retenidas (held-out) se incluyen Pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en líneas de documentos históricos hebreos.
- Decodificación CTC con salida directa de transcripciones (modo greedy en las métricas reportadas).
- Evaluación sobre particiones de desarrollo con 3 páginas y 108 líneas, y sobre un conjunto de páginas retenidas.
- No se reportan capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.
- Soporte multilingüe no disponible: el modelo está entrenado específicamente sobre glifos hebreos del *Pinkas Dataset*.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Digitalización de registros comunitarios históricos (pinkasim): el modelo puede transcribir líneas manuscritas hebreas de los libros de actas del *Pinkas Dataset* en pipelines de digitalización masiva, reduciendo el coste de transcripción manual.
- Investigación en HTR hebreo: sirve como lector base experimental para comparar técnicas de aumento de datos (rotación, limpieza de separadores) y de preentrenamiento sintético frente a modelos con preentrenamiento sobre datos reales.
- Generación de transcripciones borrador para revisión humana: con un CER de 0,24 en desarrollo, sus salidas son adecuadas como primera pasada que un paleógrafo corrige, no como transcripción final.
- Enganche en motores de búsqueda documental: las transcripciones pueden indexarse para localizar nombres, fechas y eventos en archivos históricos digitalizados.
- Evaluación de pipelines sintéticos de datos: el modelo valida la calidad del dataset `heb-pinkasglyph-cleansep-f1k3p-llmgen-50k` y del esquema de aumento `pinikas_augment.py` como parte de estudios controlados.
- Línea base para modelos multimodales grandes: al tener solo 5,3 millones de parámetros y licencia MIT, puede desplegarse como referencia ligera en experimentos comparativos de reconocimiento de escritura frente a VLMs.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contrast-stretched, greedy) | CER | 0,2400 |
| Dev (3 paginas, 108 lineas, contrast-stretched, greedy) | WER | 0,7374 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de las métricas de desarrollo del autor que se indican en la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un CRNN de 5,3 millones de parámetros, la huella es del orden de decenas de megabytes en `float32` (unos 21 MB de pesos) más el coste de los buffers intermedios; con cuantización `float16` se reduce a la mitad. No se dispone de cifras oficiales de perfilado.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente, incluidas GPUs consumer como la Serie RTX 30/40 o incluso placas de gama de entrada; también puede ejecutarse en CPU en escenarios de bajo rendimiento.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: la model card solo menciona `model.safetensors`; no se listan integraciones con vLLM, llama.cpp, Ollama o TGI (no disponibles para este formato de modelo HTR).
- Latencia y throughput estimados: no disponibles. El modelo reporta decodificación greedy sobre 108 líneas de desarrollo, pero sin cifras de tiempo por línea ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR hebreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed44` | 5 329 926 | no disponible | CER 0,2400 / WER 0,7374 en dev | MIT | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas con modelos equivalentes de HTR hebreo o con lectores CRNN-CTC alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el modelo se ha entrenado sobre un dataset sintético derivado de glifos hebreos del *Pinkas Dataset*, por lo que puede generalizar mal a otras caligrafías, épocas o tradiciones de escritura hebrea.
- Riesgo de alucinación: aunque el modelo no es generativo en sentido amplio, la decodificación CTC puede producir confusiones entre glifos similares y errores de segmentación en escritura manuscrita; las métricas de dev (WER 0,7374) indican que las transcripciones requieren corrección humana en la mayoría de las líneas.
- Limitaciones de contexto o idioma: no se ha especificado longitud de contexto ni cobertura lingüística; el entrenamiento es específicamente sobre escritura hebrea manuscrita de los archivos del *Pinkas Dataset*.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación siempre que se incluya el aviso de copyright; sin embargo, el dataset de origen (*The Pinkas Dataset*, Zenodo 2019) se distribuye bajo CC-BY-4.0, por lo que su uso debe reconocer la atribución correspondiente (Rabaev, Kurar Barakat, El-Sana).
- Caveats para producción: los datos reportados son preliminares (CER 0,24 en dev), el número de descargas es 0 en el momento de la consulta y el modelo es de un experimento de investigación ("exp42"), no de un sistema productivo. No se recomienda su uso directo en producción sin una evaluación independiente sobre el domino de destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed44
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleansep-f1k3p-llmgen-50k
- *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible como enlace directo en la información proporcionada (referencia bibliográfica mencionada en la model card)
- Repositorio del código de aumento de datos (`exp42_pinkas/pinkas_augment.py`): no disponible como enlace en la información proporcionada
