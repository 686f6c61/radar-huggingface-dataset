# cyttic/exp42-crnn-p3augft-aug-letters12-f0k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-letters12-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de una serie experimental denominada exp42. El modelo está especializado en la lectura de líneas de texto manuscrito del corpus Pinkas (documentos históricos hebreos), y se ha obtenido mediante ajuste fino (finetune) a partir de un modelo previo de la misma familia, `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k`, con semilla 43.

El problema que resuelve es la transcripción automática de líneas manuscritas en manuscritos históricos, un dominio de baja disponibilidad de datos etiquetados. El modelo se entrenó con 108 líneas reales del conjunto Pinkas procedentes de 3 páginas de adaptación, con aumento de datos activado durante el entrenamiento (rotación A1, fold 0), y reservando 6 páginas como conjunto de retención.

Es relevante para investigadores en reconocimiento de escritura histórica porque publica resultados de desarrollo medibles (CER 0,1275 y WER 0,4403 con decodificación greedy sobre 3 páginas de desarrollo) junto con las predicciones y el log de entrenamiento. Sus 5.329.926 parámetros lo sitúan en la categoría de modelos ligeros, aptos para inferencia en CPU o GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de lectura por lineas, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre texto manuscrito del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0.0 GB (metadatos Hub) |
| Semilla de entrenamiento | 43 |
| Pipeline Hub | no disponible |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para OCR de líneas: un extractor convolucional de características seguido de capas recurrentes y una cabeza de clasificación entrenada con la pérdida Connectionist Temporal Classification (CTC). Este diseño permite alinear secuencias de caracteres sin segmentación previa, lo que resulta adecuado para escritura manuscrita con espaciado irregular.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` y se ajusta con 108 líneas reales del conjunto Pinkas extraídas de 3 páginas de adaptación. Durante el entrenamiento se aplica aumento de datos (rotación A1, fold 0) implementado en `exp42_pinkas/pinkas_augment.py`. El conjunto de retención comprende las páginas `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El modelo se publica junto con el log de entrenamiento y las predicciones de desarrollo (`dev_predictions.tsv`), lo que facilita su reproducibilidad.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC.
- Salida de transcripciones de secuencia de caracteres sin necesidad de segmentación previa de palabras.
- Manejo de imágenes con contraste normalizado: las páginas de desarrollo se evaluaron con estiramiento de contraste y decodificación greedy.
- El nombre del experimento indica un vocabulario de 12 letras (`letters12`), aunque la lista exacta de caracteres no está documentada en la información disponible.
- No se documentan capacidades de generación de lenguaje, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalización de archivos históricos: el modelo puede integrarse en una cadena de OCR para transcribir líneas de manuscritos del corpus Pinkas, reduciendo el trabajo manual de transcripción.
- Transcripción asistida de libros de actas comunitarios: con un CER de desarrollo de 0,1275, sirve como primera pasada que un revisor humano corrige, acelerando el procesamiento de documentos extensos.
- Evaluación comparativa de aumentos de datos: al ser un experimento con configuración documentada (semilla 43, aumento de rotación A1), permite medir el impacto del aumento en OCR histórico frente a modelos base de la misma serie.
- Investigación en reconocimiento de escritura histórica: el modelo y sus predicciones de desarrollo (`dev_predictions.tsv`) permiten analizar errores a nivel de carácter y palabra con métricas CER/WER reproducibles.
- Prototipado rápido en entornos sin GPU: con 5,3 millones de parámetros, puede ejecutarse en CPU para pruebas de integración de pipelines de OCR antes de escalar a modelos mayores.
- Generación de datos etiquetados: las transcripciones producidas pueden usarse como pseudoetiquetas para preentrenar o aumentar modelos más grandes en dominios con pocos datos anotados.
- Despliegue en dispositivos con recursos limitados: su tamaño reducido permite incluirlo en aplicaciones locales de digitalización sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Decodificacion |
|---|---|---|---|
| CER | 0,1275 | 3 paginas de desarrollo (108 lineas, contraste estirado) | greedy |
| WER | 0,4403 | 3 paginas de desarrollo (108 lineas, contraste estirado) | greedy |

No se han publicado resultados de benchmarks en la informacion disponible (no hay comparaciones con otros modelos ni métricas adicionales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de OCR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 5.329.926 parámetros, en precisión completa (float32) los pesos ocupan aproximadamente 21 MB, y en float16 aproximadamente 11 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponibles. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede ejecutar el modelo sin limitaciones de memoria; tampoco requiere GPU para inferencia básica.
- Cabe en GPU consumer: sí, con amplio margen, y también en CPU.
- Opciones de despliegue: no se documentan. El formato safetensors permite cargarlo con librerías estándar del ecosistema PyTorch/Transformers; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a CRNN CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-letters12-f0k3p-seed43 | 5.329.926 | no aplica (OCR por lineas) | 0,1275 | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos de OCR historico (por ejemplo, Kraken, Calamari) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; la comparación se limita al modelo base de la misma serie experimental.

## Limitaciones y advertencias

- Riesgo de alucinación en OCR: la decodificación CTC puede producir sustituciones y omisiones de caracteres; el WER de desarrollo de 0,4403 indica que más del 40 % de las palabras evaluadas no coinciden exactamente.
- Evaluación limitada: solo se reportan métricas sobre 3 páginas de desarrollo (108 líneas) con contraste estirado; no hay evaluación en otros dominios, estilos de escritura ni conjuntos públicos.
- Dominio estrecho: el modelo está ajustado a líneas del corpus Pinkas; su generalización a otros manuscritos o idiomas no está documentada.
- Idiomas: no se documenta el conjunto de idiomas soportados, aunque el nombre del experimento (`letters12`) sugiere un vocabulario reducido de 12 letras.
- Riesgo de sobreajuste: el ajuste fino se hizo con solo 108 líneas reales, lo que limita la robustez frente a variaciones de escritura.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento Pinkas está publicado bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que debe mantenerse la atribución correspondiente al usar datos derivados.
- Metadatos incompletos: el repositorio declara tamaño 0.0 GB y el pipeline no está disponible en el Hub, lo que puede complicar la integración automática.
- Documentación escasa: no se detallan el preprocesado exacto de imagen, el vocabulario de caracteres ni los hiperparámetros de inferencia más allá de la decodificación greedy con estiramiento de contraste.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-letters12-f0k3p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL exacta no disponible en la informacion proporcionada.
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
