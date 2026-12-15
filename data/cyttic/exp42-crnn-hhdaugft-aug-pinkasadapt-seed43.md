# cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt-seed43

## Resumen

`exp42-crnn-hhdaugft-aug-pinkasadapt-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de tipo CRNN con decodificación CTC, desarrollado por el usuario `cyttic` y publicado en Hugging Face bajo licencia MIT. Se trata de un fine-tuning del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` sobre 564 líneas reales del conjunto Pinkas, correspondientes a 18 páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. El modelo cuenta con 5.329.926 parámetros y está orientado a la lectura de texto manuscrito histórico, en concreto del corpus Pinkas (registros comunitarios judíos).

El modelo no es un modelo de lenguaje generativo ni un transformer multimodal: es un lector CRNN especializado en transcripción de líneas de texto manuscrito. Su relevancia radica en que aborda la transcripción automática de manuscritos históricos, un dominio con escasez de datos etiquetados y alta variabilidad de escritura, mediante adaptación de dominio con aumento de datos y fine-tuning sobre un conjunto pequeño de líneas reales. El resultado reportado por el autor en el conjunto de desarrollo es de CER 0,1026 y WER 0,3417 sobre 108 líneas de 3 páginas con contraste estirado y decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre texto manuscrito del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificación CTC, un esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características de la imagen de la línea de texto y una capa recurrente modela la secuencia antes de la salida CTC, que permite alinear secuencias de longitud variable sin segmentación previa por carácter. No se dispone de información sobre el número de capas, el tipo de celda recurrente (LSTM o GRU) ni la dimensión de las características.

El entrenamiento parte de `cyttic/optionb-crnn-hhdonly-aug-s42` y realiza un fine-tuning con semilla 43 sobre 564 líneas reales de Pinkas procedentes de 18 páginas de adaptación, con aumento de datos activado durante el entrenamiento. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. No se indica el número de épocas, la tasa de aprendizaje ni la composición exacta del conjunto de entrenamiento más allá de las 564 líneas citadas.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas, mediante transcripción secuencia a secuencia con decodificación CTC.
- Decodificación greedy sobre las salidas CTC, según el protocolo de evaluación reportado por el autor.
- Adaptación a un dominio específico: manuscritos históricos del corpus Pinkas.
- Aumento de datos integrado en el pipeline de entrenamiento (`pinkas_augment.py`) para mejorar la robustez frente a variaciones de escritura.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen a texto.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión general, audio).

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo transcribe líneas manuscritas del corpus Pinkas, lo que permite convertir registros manuscritos en texto indexable para archivos y bibliotecas.
- Procesamiento por lotes de páginas escaneadas: al operar a nivel de línea, puede integrarse en un pipeline que primero segmenta las páginas en líneas y después aplica el CRNN a cada una, con decodificación greedy para obtener transcripciones rápidas.
- Investigación en humanidades digitales: sirve como base para estudios de paleografía y análisis de corpus históricos, ya que el fine-tuning sobre 564 líneas reales adapta el lector al estilo de escritura del dominio Pinkas.
- Punto de partida para adaptación de dominio: al estar construido sobre `optionb-crnn-hhdonly-aug-s42` y documentar el script de aumento de datos, puede reentrenarse con nuevas líneas etiquetadas de otros fondos documentales.
- Evaluación comparativa de lectores CTC: el repositorio incluye `dev_predictions.tsv` y `results.json`, lo que facilita reproducir la evaluación y comparar con otros modelos sobre el mismo conjunto de desarrollo.
- Prototipado de OCR histórico en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo es lo bastante pequeño para ejecutarse en CPU o en GPU de gama baja en tareas de transcripción por líneas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1026 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,3417 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros en precisión completa (float32) los pesos ocupan aproximadamente 21 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo CRNN con pesos safetensors, su despliegue requiere cargar la arquitectura correspondiente desde el código de entrenamiento del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia del mismo autor, el modelo base del que deriva es `cyttic/optionb-crnn-hhdonly-aug-s42`, sobre el que se aplica este fine-tuning; no se han encontrado en la información disponible otros lectores CRNN-CTC del mismo dominio con datos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está especializado en líneas manuscritas del corpus Pinkas; su rendimiento fuera de ese dominio no está documentado y previsiblemente será inferior.
- El conjunto de evaluación es muy pequeño (3 páginas, 108 líneas) y con preprocesado específico (contraste estirado), por lo que las métricas reportadas (CER 0,1026, WER 0,3417) tienen alta incertidumbre estadística.
- El WER de 0,3417 indica que aproximadamente uno de cada tres caracteres o palabras presenta errores en el conjunto de desarrollo, lo que limita su uso directo en producción sin revisión humana.
- No se documentan sesgos conocidos ni comportamiento multilingüe; los idiomas soportados figuran como no disponibles.
- La licencia MIT permite uso comercial, pero el corpus Pinkas subyacente tiene licencia CC-BY-4.0, por lo que debe respetarse la atribución correspondiente al usar datos derivados.
- No se proporciona información sobre cuantización, latencia ni integración con frameworks de despliegue estándar, lo que exige trabajo adicional para llevar el modelo a producción.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB en los metadatos del Hub, lo que sugiere que los artefactos pueden no estar completos o que el modelo es de muy reciente publicación.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt-seed43
- Modelo base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
