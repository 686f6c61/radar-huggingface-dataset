# jwieting/paraphrase-at-scale-tr

## Resumen

`jwieting/paraphrase-at-scale-tr` es un codificador de frases (sentence encoder) parafrástico para turco-inglés publicado junto al artículo *Paraphrastic Representations at Scale* (Wieting, Gimpel, Neubig y Berg-Kirkpatrick, EMNLP 2022, arXiv:2104.15114). Su objetivo es mapear oraciones con el mismo significado a vectores cercanos, de modo que la similitud coseno entre embeddings sirva como medida de similitud semántica entre idiomas.

La arquitectura es deliberadamente mínima: una tabla de embeddings SentencePiece y un pooling de media, sin torres Transformer. El modelo tiene vectores de 1024 dimensiones y un vocabulario de 56.328 piezas. Según la model card, esta simplicidad le permite superar a codificadores mucho más pesados en similitud semántica fuera de dominio y codificar miles de oraciones por segundo en CPU.

Su relevancia actual es reproducible: el artefacto empaquetado en sentence-transformers reproduce las cifras publicadas en el artículo (SemEval17 tr-en con Pearson ×100 de 79,23 y tasa de error de Tatoeba ×100 de 1,40) y mantiene equivalencia numérica exacta con el checkpoint original. Los pesos provienen de una copia local del archivo del 12 de mayo de 2021, ya que la descarga primaria del proyecto devuelve una página de error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Media de embeddings de palabras (SentencePiece + mean pooling), sin capas Transformer |
| Parametros totales | No disponible (el `state_dict` es un único tensor `embedding.weight`; no se indica el recuento explícito) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay contexto posicional; se promedian todos los tokens supervivientes de la oración) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco e inglés (`tr`, `en`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Pesos de sentence-transformers (tensor `embedding.weight`) en un repositorio de 0,2 GB; no se indica si en safetensors o PyTorch binario |

Dimensiones del embedding: 1024. Vocabulario: 56.328 entradas. Tokenizador: SentencePiece en minúsculas, con comportamiento de descarte de tokens desconocidos.

## Arquitectura y entrenamiento

El modelo no contiene un encoder neuronal. El paso hacia delante consiste en tokenizar con SentencePiece, buscar cada token en `embedding.weight`, descartar los tokens fuera de vocabulario y promediar los vectores supervivientes. Las oraciones cuyo resultado queda vacío caen al vector de la fila `UUUNKKK`. Esta regla de descarte es importante: los tokens desconocidos no contribuyen ni al numerador ni al denominador, de modo que el resultado difiere de las implementaciones habituales que mapean desconocidos a un vector `unk`.

Se entrenó sobre 5,12 millones de pares de texto bilingüe turco-inglés, en el epoch 25. La model card no detalla composición del dataset ni si se emplearon RLHF o DPO; por la naturaleza del entrenamiento parafrástico multilingüe del artículo, el objetivo es presumiblemente supervisado con pares paralelos y de paráfrasis, pero este dato no aparece explícitamente en la información disponible.

El preprocesado reproduce el del código original: minúsculas aplicadas antes y después de SentencePiece, sin tokenización Moses y con `zero_unk=1`. La model card advierte que el vocabulario es un superconjunto del vocabulario SentencePiece (56.328 entradas frente a 50.000 piezas), por lo que hay filas inalcanzables a través del tokenizador enviado, retenidas para mantener los pesos idénticos byte a byte. El código personalizado (`paraphrase_sp.py`, unas cien líneas) requiere `trust_remote_code=True`.

## Capacidades

- Generación de embeddings de oraciones para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Detección de paráfrasis y equivalencia semántica entre oraciones.
- Recuperación bilingüe turco-inglés y búsqueda semántica multilingüe del par de idiomas soportado.
- Codificación eficiente en CPU: por la ausencia de encoder, la model card indica miles de oraciones por segundo sin GPU.
- Soporte vía la librería `sentence-transformers` con `encode()` y comparación por similitud coseno.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento explícito.
- Longitud de contexto no aplicable; el modelo trabaja con frases u oraciones completas, no con secuencias largas.

## Casos de uso

- Recuperación bilingüe turco-inglés en buscadores documentales: se indexan documentos en ambos idiomas con los vectores del modelo y se recuperan por similitud coseno, aprovechando su evaluación en Tatoeba con tasa de error ×100 de 1,40.
- Deduplicación de textos paralelos en corpus de traducción automática: se codifican pares o frases y se filtran los que superan un umbral de similitud, usando su velocidad en CPU para volúmenes grandes.
- Minería de pares de paráfrasis para entrenamiento de modelos: el modelo identifica equivalentes semánticos entre frases turcas e inglesas para construir datasets supervisados.
- Búsqueda semántica en atención al cliente: se generan embeddings de consultas y de entradas de base de conocimiento; la baja latencia en CPU permite desplegarlo sin GPU en servicios de bajo tráfico.
- Clasificación y agrupación por similitud: clustering de tickets o FAQ mediante similitud coseno entre embeddings de 1024 dimensiones, sin necesidad de reentrenar.
- Sistemas de control de calidad de traducción: alinear segmentos turco-inglés y detectar traducciones ausentes o desalineadas por baja similitud, usando la métrica evaluada en SemEval17 (Pearson ×100 de 79,23).
- Punto de referencia ligero para investigaciones en similitud semántica: verificar implementaciones propias frente a un codificador con coste de cómputo mínimo y pesos reproducibles.

## Benchmarks y rendimiento

| Benchmark | Artículo | Este artefacto | Diferencia |
|---|---|---|---|
| SemEval17 tr-en (Pearson ×100) | 79,2 | 79,23 | +0,03 |
| Tatoeba (tasa de error ×100) | 1,4 | 1,40 | +0,00 |

Según la model card, las cifras se obtuvieron con el código de evaluación del lanzamiento (`evaluate_sts.py` y sus clases de tarea importadas sin modificar). Tatoeba se presenta como conjunto genuinamente retenido, excluido del entrenamiento por parte del artículo. Además, la model card reporta equivalencia exacta con el checkpoint original sobre 1.009 oraciones reales (desviación absoluta máxima 0,000e+00, similitud coseno mínima por vector 1,000000000000).

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no se indica de forma explícita. Un tensor de embeddings de 1024 dimensiones y 56.328 filas ocupa en el orden de unos pocos cientos de MB en precisión de 32 bits; el repositorio completo mide 0,2 GB.
- GPU recomendadas: no disponibles; la model card destaca explícitamente que el modelo está pensado para codificar miles de oraciones por segundo en CPU.
- Cabe en cualquier GPU consumer y también en CPU; no se requiere la serie A100, H100 ni RTX 4090.
- Opciones de despliegue: `sentence-transformers` con `trust_remote_code=True`; endpoints compatibles según las etiquetas del repositorio. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que no son el formato de destino de este tipo de codificador.
- Latencia y throughput: no se publican cifras concretas; la model card solo describe «miles de oraciones por segundo» en CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables con parámetros, contexto y licencia en la información proporcionada. Como referencia funcional de la misma categoría se puede mencionar el trabajo de Artetxe y Schwenk citado en la model card (sobre traducción y similitud semántica multilingüe), pero no se tienen sus cifras ni sus condiciones de licencia para una comparación rigurosa: no disponible.

## Limitaciones y advertencias

- Modelo de bolsa de palabras con media: no captura orden, negación ni estructura sintáctica; las oraciones con las mismas palabras en distinto orden producen el mismo vector.
- Los tokens fuera de vocabulario se descartan y no cuentan en el denominador. Implementaciones que mapeen desconocidos a `unk` obtienen resultados distintos; la model card subraya este riesgo.
- El vocabulario contiene 6.328 filas inalcanzables con el tokenizador enviado, retenidas para preservar los pesos originales.
- El idioma soportado es únicamente el par turco-inglés; no hay evaluación disponible en otros pares ni en español.
- Requiere `trust_remote_code=True`, lo que ejecuta código del repositorio; conviene revisar `paraphrase_sp.py` antes de usarlo en producción.
- No hay capacidad generativa, por lo que no sirve para tareas de razonamiento ni generación de texto.
- Riesgo de alucinación no aplicable al ser un modelo de embeddings, pero la similitud coseno puede dar falsos positivos en frases con solapamiento léxico sin equivalencia semántica.
- Licencia BSD-3-Clause: permite uso comercial manteniendo aviso de copyright y sin respaldar productos derivados con el nombre del autor; conviene verificar los términos completos del archivo de licencia.
- Los pesos se reconstruyeron desde un archivo local del 12 de mayo de 2021 porque la descarga primaria del proyecto estaba caída; la trazabilidad depende de esa copia.

## Enlaces

- Hugging Face: https://huggingface.co/jwieting/paraphrase-at-scale-tr
- Artículo (arXiv): https://arxiv.org/abs/2104.15114
- Código de entrenamiento: https://github.com/jwieting/paraphrastic-representations-at-scale
- Descarga original referenciada (no operativa según la model card): http://phontron.com/data/paraphrase-at-scale.zip
