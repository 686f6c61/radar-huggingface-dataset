# cyttic/exp42-crnn-real-k12p-seed43

## Resumen

exp42-crnn-real-k12p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic dentro de un proyecto piloto denominado exp42. El modelo se ha entrenado específicamente para leer líneas de texto de documentos históricos del corpus Pinkas (registros manuscritos de la comunidad judía), un dominio especialmente difícil por la variabilidad caligráfica, la baja calidad de escaneo y la presencia de escritura hebrea cursiva.

Se trata de un modelo de tamaño muy reducido, con 5.329.926 parámetros totales, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o GPU de gama baja. El entrenamiento parte de cero (finetune from scratch) con semilla 43 y utiliza 326 líneas reales extraídas de 12 páginas de adaptación del corpus Pinkas. Los resultados reportados por el autor en las páginas de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) son un CER de 0,1941 y un WER de 0,5773.

La relevancia del modelo reside en su carácter experimental y de nicho: demuestra que una CRNN compacta puede obtener métricas de error razonables en un subconjunto controlado de un corpus histórico, sirviendo como línea base reproducible (semilla fija, datos y predicciones publicadas) para futuras iteraciones de reconocimiento de escritura manuscrita hebrea en documentos Pinkas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre escritura manuscrita hebrea del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imagen: un extractor convolucional que procesa la imagen de la línea de texto, seguido de una capa recurrente que modela la secuencia y una cabeza de clasificación por carácter entrenada con la función de pérdida CTC. El modelo se ha inicializado desde cero (no hay fine-tuning desde un checkpoint previo) y se ha entrenado con semilla 43 sobre 326 líneas reales procedentes de 12 páginas del corpus Pinkas.

Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). El autor reporta el uso de estiramiento de contraste en las páginas de desarrollo y decodificación greedy. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de las líneas citadas. El repositorio incluye el fichero de pesos, un `results.json`, las predicciones de desarrollo (`dev_predictions.tsv`) y el log de entrenamiento, lo que facilita la reproducibilidad.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de documentos históricos del corpus Pinkas.
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC greedy.
- Entrenamiento y evaluación reproducibles: semilla fija (43) y predicciones de desarrollo publicadas.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe general; el dominio es la escritura manuscrita hebrea del corpus Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR de líneas.

## Casos de uso

- Digitalización de archivos históricos Pinkas: el modelo transcribe líneas manuscritas de registros comunitarios, permitiendo indexar y buscar contenido en colecciones escaneadas.
- Línea base para investigación en HTR (handwritten text recognition): al publicar pesos, semilla y predicciones, sirve como referencia reproducible para comparar nuevas arquitecturas sobre el mismo subconjunto.
- Preetiquetado asistido para transcripción humana: las salidas del modelo pueden usarse como borrador que un transcriptor corrige, reduciendo el tiempo de anotación en corpus históricos.
- Experimentación académica de bajo coste: con 5,3 millones de parámetros, se puede entrenar y evaluar en hardware modesto, lo que lo hace adecuado para docencia e investigación con recursos limitados.
- Evaluación de técnicas de preprocesado: el pipeline reportado (estiramiento de contraste, decodificación greedy) permite medir el impacto de distintas transformaciones de imagen sobre el CER y el WER.
- Prototipado de pipelines OCR para hebreo cursivo: integrable como componente de reconocimiento de línea dentro de un sistema mayor de segmentación y transcripción de documentos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1941 | Páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, greedy) |
| WER | 0,5773 | Páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 5,3 millones de parámetros; en la práctica, el cuello de botella es la memoria para las imágenes de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; también es viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: al ser un modelo CRNN personalizado con pesos safetensors, requiere cargar la arquitectura definida por el autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-k12p-seed43 | 5,3 M | no disponible | 0,1941 (dev, Pinkas) | MIT | Hugging Face |
| TrOCR (variantes base/large) | 334 M / 558 M | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| Kraken (modelos HTR) | variable | no disponible | no disponible en esta ficha | MIT | GitHub / Zenodo |

No se dispone de datos comparativos directos publicados en la información proporcionada; la comparación con TrOCR o Kraken es cualitativa y basada en categoría de tarea, no en resultados medidos sobre el mismo conjunto.

## Limitaciones y advertencias

- Modelo experimental de nicho: entrenado con solo 326 líneas de 12 páginas, por lo que la generalización a otras páginas, manuscritos o dominios es muy limitada.
- Métricas de desarrollo modestas: un WER de 0,5773 implica que más de la mitad de las palabras presentan algún error, lo que exige revisión humana en producción.
- Sesgos y dominio restringido: el modelo está ajustado a la caligrafía y al estilo del corpus Pinkas; no se ha evaluado su comportamiento fuera de ese conjunto.
- Riesgo de alucinación: en OCR, los errores se manifiestan como sustituciones, omisiones e inserciones de caracteres; no hay mecanismo de confianza documentado.
- Restricciones de licencia: los pesos se publican bajo MIT, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que conviene verificar para usos derivados.
- Sin soporte documentado de cuantización, despliegue estándar ni contexto lingüístico amplio; requiere integrar la arquitectura del autor para su uso.
- Idioma: no se declaran idiomas soportados en la model card; el uso previsto es la escritura manuscrita hebrea del corpus Pinkas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k12p-seed43
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/record/3238897 (referencia citada en la model card)
- Repositorio del autor en Hugging Face: https://huggingface.co/cyttic
