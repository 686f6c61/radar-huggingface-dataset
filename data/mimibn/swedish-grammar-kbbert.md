# mimibn/swedish-grammar-kbbert

## Resumen

Swedish grammaticality scorer (KB-BERT) es un modelo de clasificación de texto en sueco que puntúa la gramaticalidad de una frase con un valor continuo entre 0 (agramatical) y 1 (bien formada). Lo desarrolla la autora mimibn en el contexto de un trabajo de selección de un máster de AI Sweden, y parte de KB-BERT, el BERT base en sueco cased de KBLab (125 millones de parámetros). Resuelve un problema concreto: detectar errores gramaticales en texto sueco, incluyendo errores de aprendices de sueco como segunda lengua, sin necesidad de un corrector generativo.

Técnicamente es un ajuste fino de BERT como regresor de una sola salida, entrenado en dos etapas: primero sobre errores reales de aprendices del corpus DaLAJ-GED más errores sintéticos generados con reglas de patrones de palabras, y después sobre un conjunto reducido de 478 ejemplos de juguete con puntuaciones humanas. La salida es una puntuación calibrada contra la media de esas puntuaciones humanas para 0, 1, 2 y 3 errores.

Es relevante porque ofrece una alternativa ligera (124,7 millones de parámetros, 0,7 GB de repo) y desplegable en CPU para una tarea especializada, con métricas publicadas de correlación de Spearman y ROC-AUC frente a un baseline y a una variante ELECTRA-small. No es un modelo generativo ni un corrector: es un scorer de gramaticalidad para sueco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (KB-BERT, bert-base-swedish-cased) con cabeza de clasificación de regresión de una salida |
| Parametros totales | 124.691.713 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | pesos almacenados en float16; no se documentan cuantizaciones GGUF/INT8 oficiales |
| Idiomas soportados | sueco (sv) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT base en sueco (KB-BERT, 125M parámetros) con una cabeza de clasificación para secuencia configurada como regresor de una única salida. La puntuación se obtiene aplicando clamp(0, 1) sobre el logit. El entrenamiento se hizo en dos etapas. La etapa 1 usó el split `train` del dataset mimibn/swedish-grammaticality-data: 35.125 textos de DaLAJ-GED (frases de aprendices con un error, sus versiones corregidas y frases de libros de texto), 15.000 errores sintéticos generados con 10 reglas de patrones de palabras y 1.448 textos de 6 reglas adicionales (tiempo verbal frente a expresión temporal, comparativo con *mer*, forma plural, reflexivo, concordancia de plural, preposiciones). El objetivo de regresión fue la media de las puntuaciones de los datos de juguete para 0, 1, 2 y 3 errores (0,953 / 0,393 / 0,224 / 0,094). Se entrenó con pérdida MSE, 2 épocas, batch 32, learning rate 3e-5, warm-up del 6% y máximo de 256 tokens, seleccionando el mejor checkpoint por Spearman en el dev de DaLAJ.

La etapa 2 entrenó sobre los 478 ejemplos de juguete de entrenamiento con sus puntuaciones humanas (split `train_stage2`), 5 épocas, batch 16, learning rate 2e-5 y warm-up del 10%, conservando los pesos finales. Se adoptó porque mejoró el Spearman con validación cruzada de 5 folds en el train de juguete en +0,031 (IC 95% +0,017 a +0,045, 3 semillas). Se entrenaron tres semillas (13, 14, 15); la publicada es la 15, la mejor en el dev de DaLAJ. Los pesos se guardan en float16.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve un valor continuo entre 0 y 1 para una frase, calibrado contra puntuaciones humanas por número de errores.
- Detección de errores gramaticales en texto de aprendices de sueco (errores reales de DaLAJ-GED).
- Detección de errores cubiertos por reglas sintéticas: tiempo verbal frente a expresión temporal, comparativo con *mer*, forma plural, reflexivo, concordancia de plural y preposiciones.
- Procesamiento por lotes con padding y truncado a 256 tokens.
- Inferencia en CPU y GPU; el repositorio incluye `predict.py` y `bert_scorer.py` en PyTorch puro para evitar el coste de arranque de transformers.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (no es un modelo generativo).
- No tiene capacidades de visión ni audio.
- Capacidad monolingüe: solo sueco.

## Casos de uso

- Corrección de textos de aprendices de sueco: puntuar cada frase de una redacción y ordenar por puntuación para que un profesor revise primero las más sospechosas; el modelo está entrenado precisamente sobre errores de aprendices de DaLAJ-GED.
- Filtrado de calidad en corpus suecos: descartar o marcar frases con puntuación baja antes de usar un corpus para preentrenamiento o fine-tuning, con un coste de 2,9 s para 120 frases en CPU.
- Preprocesado en pipelines de generación aumentada: puntuar las respuestas de un LLM en sueco y descartar las agramaticales antes de mostrarlas, usando el scorer como filtro ligero en CPU.
- Herramienta de apoyo en la enseñanza de sueco como segunda lengua: integrar la puntuación en un ejercicio interactivo que indique al estudiante si su frase es aceptable, con la advertencia de que el modelo omite algunos tipos de error.
- Control de calidad en traducción automática hacia sueco: comparar la puntuación de la hipótesis con la de una referencia o con variantes de decodificación para elegir la más gramatical.
- Investigación en adquisición de segundas lenguas: usar la puntuación continua como variable dependiente en estudios sobre errores de aprendices, dado que el modelo está calibrado contra puntuaciones humanas por número de errores.
- Detección de errores en herramientas de escritura para sueco: marcar frases candidatas a revisión en un editor, aceptando que errores como infinitivo por imperativo o elección léxica no se detectan.

## Benchmarks y rendimiento

Spearman (ROC-AUC) según la model card. El test de juguete (120 textos) nunca se usó en entrenamiento, pero influyó en el desarrollo y no es un holdout intacto.

| Modelo | toy test (120) | toy train (478, CV) | DaLAJ dev | DaLAJ test | DaLAJ test, frases de aprendices |
|---|---|---|---|---|---|
| Este modelo (E11, semilla 15) | 0,864 (0,980) | 0,835 (0,981) | 0,754 (0,935) | 0,761 (0,939) | 0,537 (0,875) |
| Misma receta, media de 3 semillas | 0,872 (0,979) | 0,849 (0,989) | 0,748 (0,932) | 0,755 (0,936) | 0,531 (0,871) |
| Solo etapa 1, media de 3 semillas | 0,841 (0,976) | 0,809 (0,978) | 0,761 (0,940) | 0,771 (0,945) | 0,529 (0,870) |
| Primera versión de las reglas adicionales (E10), media de 3 | 0,872 (0,976) | 0,842 (0,988) | 0,744 (0,930) | 0,752 (0,934) | 0,528 (0,869) |
| 10 reglas (E9), mismas dos etapas, media de 3 | 0,855 (0,961) | 0,836 (0,982) | 0,743 (0,929) | 0,751 (0,934) | 0,530 (0,870) |
| ELECTRA-small (22M), 10 reglas, mismas dos etapas, media de 3 | 0,831 (0,957) | 0,808 (0,968) | 0,711 (0,910) | 0,720 (0,916) | 0,508 (0,855) |
| Baseline inicial | 0,528 (0,783) | — | 0,523 (0,802) | 0,520 (0,800) | 0,350 (0,744) |

Con 120 textos, las diferencias por debajo de ~0,03 en el test de juguete no son significativas. El conjunto DaLAJ completo premia reconocer el estilo de libro de texto, por lo que las frases de aprendices se reportan por separado.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en float16 (124,7M parámetros); el repo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; la model card midió con una RTX 2000 Ada.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 3060, GTX 1650 y similares; también funciona en CPU.
- Despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles; el repo incluye `predict.py` y `bert_scorer.py` en PyTorch puro. No se documentan opciones GGUF ni llama.cpp.
- Latencia medida con `predict.py` (incluye arranque de Python y carga del modelo, con E10, misma arquitectura y tamaño) en un portátil Intel Core Ultra 9 185H: 2,9 s para 120 textos en CPU y 2,2 s en GPU; para 4.335 textos, 38-45 s en CPU y 3,6 s en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Spearman toy test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mimibn/swedish-grammar-kbbert (este) | 124,7M | 256 tokens | 0,864 | CC BY 4.0 | Hugging Face |
| ELECTRA-small, misma receta (según model card) | 22M | no disponible | 0,831 | no disponible | variante interna del estudio |
| KB-BERT base (KBLab/bert-base-swedish-cased) | 125M | no disponible | no disponible (modelo base, sin ajuste a esta tarea) | no disponible | Hugging Face |

No se dispone de comparación con otros scorers de gramaticalidad en sueco en la información proporcionada.

## Limitaciones y advertencias

- Omite algunos errores: infinitivo en lugar de imperativo (*Stänga dörren när du går* puntúa 0,98), elección léxica (*Han tog ett misstag* 0,92) y pasado con expresión de futuro (*Nästa vecka åkte vi till Göteborg* 0,94).
- El test de juguete influyó en el desarrollo (las 6 reglas adicionales se eligieron a partir de errores del train de juguete), por lo que las ganancias reportadas en ese conjunto son optimistas y no es un holdout intacto.
- El conjunto DaLAJ completo premia reconocer el estilo de libro de texto; el rendimiento en frases reales de aprendices es notablemente inferior (Spearman 0,537 en el test de DaLAJ restringido a aprendices).
- Solo cubre sueco; no es multilingüe.
- Ventana de contexto limitada a 256 tokens: textos más largos se truncan.
- No es un modelo generativo: no corrige ni explica errores, solo puntúa.
- Riesgo de falso negativo en errores no representados en las reglas sintéticas ni en DaLAJ-GED.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos de los datos de entrenamiento (DaLAJ-GED) para usos derivados.
- Pesos en float16; no hay cuantizaciones oficiales publicadas para despliegue en entornos con recursos muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mimibn/swedish-grammar-kbbert
- Dataset de entrenamiento: https://huggingface.co/datasets/mimibn/swedish-grammaticality-data
- Modelo base KB-BERT: https://huggingface.co/KBLab/bert-base-swedish-cased
- Código, experimentos y evaluación: https://github.com/meryambn/swedish_grammar
