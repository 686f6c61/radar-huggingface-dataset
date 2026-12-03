# cyttic/exp42-crnn-p3augft-aug-pinkasadapt

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-pinkasadapt` es un sistema de reconocimiento óptico de escritura manuscrita (HTR, Handwritten Text Recognition) basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC. Lo desarrolla la entidad `cyttic` como parte de la serie experimental exp42, orientada al reconocimiento de texto manuscrito histórico en hebreo sefardí. Este checkpoint concreto es un ajuste fino (fine-tuning) del modelo base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` sobre 564 líneas reales del corpus Pinkas, procedentes de 18 páginas de adaptación.

La relevancia del modelo es acotada y muy específica: no es un modelo de lenguaje generativo de propósito general, sino un lector de líneas de manuscrito entrenado para un dominio documental concreto (registros comunitarios sefardíes del corpus Pinkas, publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo en 2019). Con 5.329.926 parámetros, es un modelo compacto diseñado para inferencia ligera y para servir como componente de un pipeline de digitalización de archivos históricos.

El checkpoint incorpora aumentación de datos en tiempo de entrenamiento (mediante el script `exp42_pinkas/pinkas_augment.py`) y reporta en su model card un CER de 0,0925 y un WER de 0,3210 sobre un conjunto de desarrollo de 3 páginas (108 líneas) con estiramiento de contraste y decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas en hebreo sefardí histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para HTR: una pila convolucional extrae características visuales de la imagen de línea, una capa recurrente modela la secuencia temporal de rasgos y una cabeza lineal con CTC produce la transcripción sin necesidad de alineación explícita carácter a carácter. El modelo no emplea mecanismos de atención ni arquitecturas transformer, y no es un modelo generativo de texto.

El entrenamiento consiste en un ajuste fino desde el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`, con semilla 42, sobre 564 líneas reales de 18 páginas del corpus Pinkas. Se aplicó aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá del corpus Pinkas, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo HTR). El corpus fuente es *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas de manuscrito del corpus Pinkas.
- Transcripción carácter a carácter mediante decodificación CTC (greedy en la evaluación reportada).
- Procesamiento de líneas con contraste estirado (contrast-stretched), según la configuración de evaluación del autor.
- Ajuste específico al dominio documental de registros comunitarios sefardíes (Pinkas).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión general, audio ni capacidades multimodales más allá de la lectura de imagen de línea.
- Capacidades multilingües: no disponible; el modelo está especializado en el dominio del corpus de entrenamiento.

## Casos de uso

- Digitalización de archivos históricos sefardíes: el modelo transcribe líneas manuscritas del corpus Pinkas, lo que permite convertir registros comunitarios en texto indexable y buscable. Es adecuado por su ajuste específico al dominio y su bajo coste computacional.
- Enriquecimiento de catálogos archivísticos: integrado en un pipeline que segmenta páginas en líneas y pasa cada línea al CRNN, permite generar transcripciones preliminares que los archiveros revisan y corrigen, reduciendo el tiempo de catalogación manual.
- Investigación en humanidades digitales: investigadores pueden procesar lotes de páginas Pinkas para análisis léxico, onomástico o prosopográfico sobre las transcripciones generadas, con la ventaja de que el modelo está entrenado sobre 564 líneas reales del mismo corpus.
- Componente de un sistema de búsqueda en archivos manuscritos: al producir transcripciones por línea, se puede construir un índice de texto completo sobre imágenes de manuscritos, habilitando búsquedas por nombres o términos dentro de colecciones digitalizadas.
- Evaluación comparativa de pipelines HTR: al ser un checkpoint con métricas CER/WER publicadas y artefactos de evaluación (`results.json`, `dev_predictions.tsv`), sirve como referencia reproducible para comparar variantes de aumentación o arquitecturas en el mismo corpus.
- Prototipado de bajo coste en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto de transcripción antes de escalar a modelos mayores.
- Ajuste fino posterior sobre nuevas páginas: al ser un checkpoint de adaptación con licencia MIT, puede servir como punto de partida para fine-tuning sobre otras colecciones documentales con características gráficas similares.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| CER | 0,0925 | 3 páginas de desarrollo (108 líneas), contraste estirado, greedy |
| WER | 0,3210 | 3 páginas de desarrollo (108 líneas), contraste estirado, greedy |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo HTR y no de un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros en safetensors, el peso del modelo ocupa del orden de decenas de megabytes, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cualquier modelo actual; también es viable la inferencia en CPU.
- Opciones de despliegue: no se especifican en la información disponible. Al ser un CRNN con pesos safetensors, requeriría un runtime compatible con la arquitectura del autor (no es desplegable directamente en vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos transformer generativos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos HTR ni con checkpoints de la misma serie exp42, más allá de la referencia al modelo base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` del que deriva.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está ajustado sobre 564 líneas de 18 páginas del corpus Pinkas; su rendimiento fuera de ese corpus o de manuscritos con características gráficas distintas no está garantizado.
- Conjunto de evaluación pequeño: las métricas CER 0,0925 y WER 0,3210 se calculan sobre solo 108 líneas de 3 páginas, por lo que la incertidumbre estadística es alta.
- WER elevado en términos absolutos (0,3210): aproximadamente uno de cada tres tokens a nivel de palabra presenta error, lo que exige revisión humana en producción.
- Sesgos conocidos: no disponibles; al ser un modelo HTR entrenado sobre un corpus histórico concreto, puede reflejar las convenciones ortográficas y gráficas de ese corpus.
- Riesgo de alucinación: no procede en el sentido generativo, pero el decodificador CTC puede producir sustituciones, omisiones e inserciones de caracteres, especialmente en líneas degradadas.
- Limitaciones de idioma: no disponible; el modelo está orientado al hebreo sefardí histórico del corpus Pinkas y no se documenta soporte para otras lenguas.
- Restricciones de licencia: MIT para los pesos del modelo; el corpus Pinkas subyacente está bajo CC-BY-4.0, por lo que su uso derivado debe respetar la atribución correspondiente.
- Caveat para producción: el repositorio no incluye pipeline declarado, no hay descargas ni likes, y el tamaño del repo figura como 0.0 GB; conviene verificar la integridad de los artefactos antes de integrarlo en un sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-pinkasadapt
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
