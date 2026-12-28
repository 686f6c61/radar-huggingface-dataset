# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed43

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed43`, publicado por el usuario `cyttic`, es un lector de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, entrenado para el reconocimiento de lineas de escritura hebrea historica del dataset Pinkas. Se trata de un experimento de la serie "Pinkas pilot (exp42)" y corresponde a la ejecucion `letters_f0_pre_s43` con semilla 43.

El modelo se ha entrenado desde cero (pretrain from scratch) sobre un conjunto sintetico generado automaticamente, `cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k`, y emplea aumento de datos en tiempo de entrenamiento. El checkpoint tiene un total de 5.329.926 parametros y se distribuye en formato safetensors bajo licencia MIT.

Su relevancia es acotada al ambito de la investigacion en reconocimiento optico de escritura historica (HTR): aporta un punto de referencia reproducible (semilla, pliegue de rotacion A1, paginas de validacion y desarrollo declaradas) y una evaluacion objetiva sobre paginas retenidas del corpus Pinkas, con un CER de 0,2906 y un WER de 0,8003 sobre 3 paginas de desarrollo (108 lineas). No es un modelo de proposito general ni un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (reconocimiento de lineas de texto) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (unicamente safetensors en precision completa) |
| Idiomas soportados | No disponible (entrenado sobre escritura hebrea historiquea del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (combination de capas convolucionales para extraccion de caracteristicas visuales y capas recurrentes para modelar la secuencia) con cabeza de decodificacion CTC, el esquema clasico para reconocimiento de lineas de texto sin segmentacion previa a nivel de caracter. El modelo se ha entrenado desde cero (from scratch), sin inicializacion a partir de pesos preentrenados de terceros.

El entrenamiento utiliza el conjunto sintetico `cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k` (50.000 muestras, inferido del nombre) con aumento de datos activado mediante `exp42_pinkas/pinkas_augment.py`. La ejecucion corresponde al pliegue de rotacion A1 de la serie exp42 con semilla 43 y se evalua frente a paginas retenidas del corpus Pinkas: Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. No se documenta en la informacion disponible el numero total de tokens, la composicion detallada del dataset ni el uso de tecnicas de alineacion adicional como RLHF o DPO (no aplicables, por otra parte, a un modelo CTC supervisado).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea mediante decodificacion CTC.
- Entrenamiento especifico sobre escritura hebrea historica (corpus Pinkas).
- Uso de datos sinteticos generados para ampliar el dominio de entrenamiento.
- Aumento de datos en entrenamiento (rotacion, transformaciones de la linea), segun el script `pinkas_augment.py`.
- Evaluacion reproducible con paginas de desarrollo y predicciones greedy.
- No dispone de capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general ni tool calling.

## Casos de uso

- Digitalizacion de protocolos notariales historicos (Pinkas): transcripcion automatica de lineas de escritura hebrea para alimentar indices de busqueda y catalogos archivisticos.
- Investigacion en HTR: servir de punto de partida reproducible (semilla 43, pliegue A1, paginas retenidas declaradas) para comparar tecnicas de aumento de datos o de decodificacion CTC.
- Generacion de datos sinteticos como linea base: el modelo puede evaluar la calidad del conjunto `heb-pinkasglyph-unlab-f0k3p-llmgen-50k` midiendo como un lector entrenado solo con sintetico generaliza a paginas reales.
- Analisis cuantitativo de errores: sus predicciones (`dev_predictions.tsv`) permiten estudiar patrones de confusion caracter a caracter en escritura hebrea historica.
- Preetiquetado asistido: pese a su CER de 0,2906, puede utilizarse como primer paso para acelerar la anotacion manual por parte de humanos, que corrigen las transcripciones.
- Pruebas de infraestructura de inferencia: con 5,3 M de parametros y formato safetensors resulta adecuado para validar pipelines ligeros de OCR/HTR en entornos con recursos limitados.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card sobre paginas de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,2906 |
| WER | 0,8003 |
| Paginas de desarrollo | 3 (108 lineas) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El modelo tiene 5.329.926 parametros, por lo que en precision completa (float32) ocupa aproximadamente 21 MB de pesos, mas las activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM.
- Inferencia posible en CPU con latencia de decenas de milisegundos por linea, aunque no se han publicado mediciones concretas.
- GPU recomendadas: cualquier GPU NVIDIA consumer (RTX 3060, RTX 4090) es mas que suficiente; el modelo no requiere A100 ni H100.
- Despliegue: puede servirse mediante PyTorch/TorchScript, ONNX Runtime, o integrarse en un microservicio Python; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI (no son aplicables al no ser un modelo de lenguaje auto-regresivo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug (este modelo) | 5,3 M | No aplica | HTR hebreo historico (CTC) | MIT | Hugging Face |
| Alternatives de HTR hebreo (Kraken, modelo de referencia) | No disponible | No aplica | HTR general / hebreo | No disponible | No disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa numerica con modelos equiparables. Se indica por tanto "no disponible" para las alternativas.

## Limitaciones y advertencias

- CER de 0,2906 y WER de 0,8003 sobre las paginas de desarrollo: calidad insuficiente para transcripcion directa sin revision humana en producción.
- El rendimiento se ha medido unicamente sobre 3 paginas (108 lineas) del corpus Pinkas; la generalizacion a otros corpus, epocas o escribas no esta validada.
- El modelo se ha entrenado exclusivamente con datos sinteticos; el dominio real puede estar peor cubierto que en modelos entrenados con datos reales de forma mixta.
- El numero de descargas y likes es 0, y el tamano del repo reportado es 0.0 GB: el modelo no ha sido validado por la comunidad.
- No se documentan tipos de cuantizacion ni formatos adicionales (GGUF, ONNX); la integracion en runtimes ligeros requerira conversion manual.
- La licencia MIT permite uso comercial y modificaciones con atribucion, pero el modelo hereda las obligaciones de atribucion del corpus Pinkas (CC-BY-4.0, Rabaev, Kurar Barakat y El-Sana, 2019) si los datos derivados se redistribuyen.
- No se dispone de informacion sobre sesgos, alucinaciones (no aplica al ser un modelo discriminativo) ni limitaciones linguisticas fuera del hebreo historico.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed43
- Conjunto de datos sintetico (referencia en la model card): `cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k`
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo, 2019 (CC-BY-4.0)
