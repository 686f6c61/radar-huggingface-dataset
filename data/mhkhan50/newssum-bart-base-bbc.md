# MHkhan50/newssum-bart-base-bbc

## Resumen

`MHkhan50/newssum-bart-base-bbc` es un modelo BART-base afinado (fine-tuned) por Muzammal Hussain para resumen automático de noticias en inglés, entrenado sobre el dataset BBC News Summary. Forma parte del estudio NewsSum V2, una comparación sin fuga de datos entre líneas base extractivas, transformers afinados y un LLM pequeño. El checkpoint publicado corresponde a la semilla 0 del estudio.

El modelo se basa en `facebook/bart-base`, con 139,47 millones de parámetros totales y una ventana de entrada de hasta 1.024 tokens y salida de hasta 320 tokens. Su propósito es generar resúmenes de artículos periodísticos de la BBC en el estilo de la casa, seleccionando y copiando frases del texto original.

Su relevancia es metodológica más que de rendimiento: el propio autor documenta que una línea base extractiva sin entrenamiento (TextRank con longitud emparejada) obtiene 82,9 ROUGE-Lsum frente a los 68,4 de este modelo, porque las referencias del dataset son extractivas en un 94,8 %. El modelo incluye además una copia ONNX cuantizada para ejecutarse en navegador con Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder, seq2seq) |
| Parametros totales | 139.470.681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada hasta 1.024 tokens; salida hasta 320 tokens |
| Tipos de cuantizacion | ONNX cuantizado (q8) para Transformers.js; pesos principales en fp16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BART estándar de `facebook/bart-base`, un transformer encoder-decoder con atención bidireccional en el encoder y autoregresiva en el decoder. Se afinó completamente (full fine-tuning) con AdamW, tasa de aprendizaje 5e-5, tamaño de lote 8, planificador lineal con 5 % de warm-up y autocast en fp16 sobre una NVIDIA T4. Se aplicó parada temprana sobre la pérdida de validación: 8 épocas máximas, con el mejor checkpoint en la época 6. Los pesos se almacenan en fp16.

Los datos de entrenamiento provienen del dataset BBC News Summary (artículos de la BBC de 2004 y 2005, cinco temáticas, un resumen por artículo). Se eliminaron 154 artículos casi duplicados de los 2.225 originales y se hizo una partición fija 70/15/15 estratificada por temática: 1.449 artículos de entrenamiento, 311 de validación y 311 de test. Los titulares se eliminaron de la entrada. Un dato crítico del diseño: los resúmenes de referencia son frases copiadas literalmente del artículo en el 94,8 % de los casos y tienen aproximadamente el 45 % de la longitud del artículo, por lo que el modelo aprendió a seleccionar y copiar frases en estilo BBC, no a redactar resúmenes abstractivos breves.

## Capacidades

- Generación de texto mediante resumen extractivo de artículos periodísticos en inglés.
- Resumen de documentos largos: acepta entradas de hasta 1.024 tokens y genera salidas de hasta 320 tokens.
- Decodificación con búsqueda por haz (beam search): el ejemplo de uso recomienda `num_beams=4` y `no_repeat_ngram_size=3`.
- Ejecución en navegador mediante Transformers.js con la copia ONNX cuantizada (dtype q8).
- Integración directa con la librería `transformers` mediante el pipeline `summarization`.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Resumen de noticias en pipelines editoriales: el modelo recibe artículos de la BBC de hasta 1.024 tokens y devuelve un resumen de hasta 320 tokens en estilo BBC, adecuado para generar borradores de sumarios que un editor revise después.
- Clasificación y filtrado de contenidos informativos: al generar resúmenes concisos de artículos largos, se pueden usar como entrada para sistemas de etiquetado temático o de recomendación de noticias.
- Demostraciones interactivas en navegador: la copia ONNX cuantizada (q8) permite ejecutar el resumen íntegramente en el cliente con Transformers.js, sin servidor, para prototipos y demos educativas.
- Investigación en evaluación de resumen: el checkpoint sirve como referencia reproducible (semilla 0) en estudios comparativos entre métodos extractivos y transformers afinados sobre BBC News Summary.
- Generación de resúmenes para boletines internos: en entornos con artículos de estilo similar al de la BBC (2004-2005, cinco temáticas), el modelo produce sumarios coherentes con la longitud de referencia del dataset.
- Benchmarking de cuantización y despliegue: al incluir versiones fp16 y ONNX q8, es útil para medir el impacto de la cuantización en calidad (ROUGE) y latencia en distintos entornos de ejecución.
- Docencia y formación en NLP: su tamaño (139 M de parámetros) y su licencia Apache 2.0 lo hacen manejable para prácticas de fine-tuning y evaluación con ROUGE y BERTScore.

## Benchmarks y rendimiento

Resultados publicados por el autor en los 311 artículos de test para este checkpoint (semilla 0):

| Metrica | Valor |
|---|---|
| ROUGE-1 | 69,3 |
| ROUGE-2 | 59,7 |
| ROUGE-L | 48,4 |
| ROUGE-Lsum | 68,4 |
| BERTScore | 55,1 |
| Longitud media (palabras) | 136 |

Media de ROUGE-Lsum en tres semillas de entrenamiento: 67,8 ± 1,3. Línea base TextRank con longitud emparejada (sin entrenamiento) sobre el mismo dataset: 82,9 ROUGE-Lsum, superior al modelo afinado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,3 GB para los pesos (139 M de parámetros), más overhead de activaciones y del runtime; en la práctica cabe en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; el autor entrenó en una NVIDIA T4. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con al menos 2 GB de VRAM; también puede ejecutarse en CPU con latencia aceptable para documentos de hasta 1.024 tokens.
- Opciones de despliegue: `transformers` (pipeline `summarization`), Transformers.js con ONNX q8 en navegador, y despliegue estándar con TGI, vLLM o llama.cpp no aplica (no hay GGUF; es un modelo encoder-decoder, no un LLM generativo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-Lsum en BBC News Summary | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MHkhan50/newssum-bart-base-bbc | 139,47 M | 1.024 tokens entrada / 320 salida | 68,4 (media 67,8 ± 1,3 en 3 semillas) | Apache 2.0 | Hugging Face (156 descargas) |
| facebook/bart-base (base sin afinar) | 139,47 M | 1.024 tokens | no disponible | MIT | Hugging Face |
| TextRank (línea base extractiva, sin entrenamiento) | no aplica | no aplica | 82,9 | no aplica | Código en el repositorio del autor |
| LLM pequeño del estudio NewsSum V2 | no disponible | no disponible | inferior a TextRank según el título del paper | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo unos 1.450 artículos de la BBC de 2004 y 2005: el estilo y las temáticas son muy estrechos y no generaliza bien fuera de ese dominio.
- Las métricas (ROUGE y BERTScore) se calculan contra una única referencia extractiva por artículo; no miden corrección factual y no se realizó evaluación humana.
- Una línea base TextRank sin entrenamiento obtiene 82,9 ROUGE-Lsum frente a los 68,4 de este modelo; el propio autor lo documenta en el paper.
- Los artículos de la BBC están protegidos por derechos de autor; el modelo está destinado a investigación y educación, aunque la licencia del checkpoint sea Apache 2.0.
- Riesgo de alucinación bajo: el modelo tiende a copiar frases del texto, pero puede producir resúmenes incoherentes o incompletos si la entrada se aleja del formato esperado.
- Solo soporta inglés; no hay capacidades multilingües.
- No apto para resúmenes abstractivos breves: aprendió a seleccionar y copiar frases, no a redactar.
- Ventana de entrada limitada a 1.024 tokens: artículos más largos deben truncarse o dividirse.
- Sesgos derivados de la fuente (BBC, 2004-2005) y de las cinco temáticas del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/newssum-bart-base-bbc
- Repositorio de código y resultados: https://github.com/MHKhan50/NewsSum-Bench
- Particiones del dataset: https://github.com/MHKhan50/NewsSum-Bench/blob/main/results/splits.csv
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24136873
- Software (Zenodo): https://doi.org/10.5281/zenodo.24046039
- Dataset BBC News Summary: https://www.kaggle.com/datasets/pariza/bbc-news-summary
- Demo Space (Transformers.js): https://huggingface.co/spaces/{user}/newssum-demo
- Modelo base: https://huggingface.co/facebook/bart-base
