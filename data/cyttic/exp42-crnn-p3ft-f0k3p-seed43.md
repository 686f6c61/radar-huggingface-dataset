# cyttic/exp42-crnn-p3ft-f0k3p-seed43

## Resumen

exp42-crnn-p3ft-f0k3p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, handwritten text recognition) desarrollado por cyttic dentro del proyecto experimental "Pinkas pilot" (exp42). Se trata de una red neuronal convolucional recurrente (CRNN) con capa de decodificación CTC, afinada desde el checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` con semilla 43 sobre 108 líneas reales del corpus Pinkas repartidas en 3 páginas de adaptación. No es un modelo de lenguaje generativo: es un transcriptor de líneas de texto manuscrito histórico.

El modelo resuelve la transcripción de líneas de manuscritos hebreos históricos del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). Su relevancia es acotada y experimental: se publica como un checkpoint de investigación con métricas de validación publicadas (CER 0,2592 y WER 0,7117 sobre 3 páginas de desarrollo), lo que permite reproducir y comparar el efecto del fine-tuning sobre el modelo base. Con 5.329.926 parámetros, es un modelo muy pequeño, orientado a inferencia ligera en CPU o GPU de gama baja.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face. No hay información sobre arquitectura detallada, composición del dataset de preentrenamiento ni resultados de benchmarks estándar, por lo que varios apartados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos hebreos historicos) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | no disponible |
| Tamano del repo | 0,0 GB (pesos de ~5,3 M de parametros) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "crnn CTC reader": una red convolucional que extrae rasgos de la imagen de la línea manuscrita, seguida de una capa recurrente que modela la secuencia y una salida CTC para alinear caracteres sin segmentación explícita. El checkpoint es un fine-tuning del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k`, con semilla 43, sobre 108 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación.

El entrenamiento se realizó sin augmentación en tiempo de entrenamiento ("Train-time augmentation: off") y con una partición de validación cruzada A1 (rotation fold 0). Las páginas retenidas para evaluación son Pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo consta de 3 páginas (108 líneas), con imágenes con contraste estirado y decodificación greedy, sobre el que se reportan CER 0,2592 y WER 0,7117. No se detalla el número de tokens, la composición exacta del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de reconocimiento y no de generación.

## Capacidades

- Transcripción de líneas de texto manuscrito histórico en imágenes, mediante decodificación CTC.
- Reconocimiento sobre manuscritos hebreos del corpus Pinkas (dataset de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0).
- Adaptación a dominio mediante fine-tuning sobre pocas páginas (3 páginas, 108 líneas en este run).
- Inferencia ligera: 5,3 M de parámetros permiten ejecución en CPU y GPU de gama baja.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni capacidades multimodales más allá de la entrada de imagen de línea.
- Capacidades multilingües: no documentadas; el modelo está especializado en el dominio Pinkas.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas de manuscritos del corpus Pinkas y puede integrarse en un pipeline de digitalización junto con un detector de líneas previo, dado que su salida es texto por línea de imagen.
- Investigación en HTR histórica: sirve como checkpoint de referencia para estudiar el efecto del fine-tuning con pocas páginas (108 líneas) sobre un modelo base preentrenado, comparando CER y WER entre semillas.
- Reproducción de experimentos: al publicarse con `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite reproducir el run `crnn_f0k3p_p3ft_s43` y contrastar métricas.
- Prototipado en entornos sin GPU: sus 5,3 M de parámetros permiten desplegarlo en CPU para pruebas de concepto de transcripción de líneas manuscritas.
- Anotación asistida de corpus: las predicciones del modelo pueden servir como preanotación para revisores humanos en la transcripción de páginas Pinkas, reduciendo el esfuerzo manual.
- Evaluación comparativa de arquitecturas CRNN-CTC: útil como línea base pequeña frente a modelos HTR mayores en estudios de eficiencia y precisión.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de desarrollo del run:

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2592 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,7117 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros modelos HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 5,3 M de parámetros; en la práctica, el cuello de botella es la imagen de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090, etc.) y en dispositivos embebidos con suficiente memoria.
- Opciones de despliegue: al ser un CRNN con pesos safetensors y sin pipeline declarado, requiere cargar la arquitectura desde el código del autor o reimplementarla; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos HTR ni con checkpoints del mismo proyecto, y no se dispone de datos de benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo experimental de investigación: no es un producto listo para producción y no declara pipeline ni API de inferencia.
- Métricas de validación sobre solo 3 páginas (108 líneas): alta varianza y escasa representatividad; el CER de 0,2592 y el WER de 0,7117 indican un rendimiento modesto.
- Entrenado sin augmentación en tiempo de entrenamiento, lo que puede reducir la robustez ante variaciones de escritura, iluminación o contraste no vistas.
- Especializado en manuscritos hebreos del corpus Pinkas; no se documenta su comportamiento en otros idiomas o dominios.
- Riesgo de errores de transcripción y de alucinación de caracteres en pasajes degradados, inherente a la decodificación CTC.
- Sesgos conocidos: no documentados; el corpus Pinkas tiene una composición histórica y geográfica concreta que puede sesgar el reconocimiento.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento Pinkas es CC-BY-4.0, por lo que conviene revisar las obligaciones de atribución al redistribuir derivados.
- Sin descargas ni likes en Hugging Face en el momento de la consulta: no hay evidencia de uso en la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k3p-seed43
- Modelo base del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
