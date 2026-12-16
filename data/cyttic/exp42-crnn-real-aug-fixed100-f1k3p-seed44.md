# cyttic/exp42-crnn-real-aug-fixed100-f1k3p-seed44

## Resumen

`exp42-crnn-real-aug-fixed100-f1k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` como parte de un piloto experimental denominado `exp42`. El modelo está especializado en la lectura de líneas de texto manuscrito procedentes del dataset Pinkas (documentos históricos hebreos), y se ha entrenado desde cero sobre 83 líneas reales de tres páginas del citado corpus.

Con 5.329.926 parámetros totales, se trata de un modelo compacto orientado a una tarea muy concreta: la transcripción de líneas manuscritas. Su relevancia radica en que documenta un experimento reproducible (semilla 44, esquema fijo de 100 épocas, aumento de datos activado) sobre un dominio especializado y con recursos limitados, lo que resulta útil como referencia para investigaciones en OCR histórico y para evaluar el impacto del aumento de datos en corpus pequeños.

No se dispone de información sobre arquitectura detallada, contexto, idiomas soportados ni benchmarks comparativos más allá de las métricas de desarrollo reportadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificación CTC, un esquema clásico para reconocimiento de texto en imágenes que combina capas convolucionales para extraer características visuales, capas recurrentes para modelar la secuencia y una cabeza CTC para alinear la salida con la transcripción sin necesidad de segmentación previa a nivel de carácter.

El entrenamiento se realizó desde cero (`finetune from scratch`) con semilla 44 sobre 83 líneas reales de tres páginas del dataset Pinkas. Se aplicó aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, con una rotación A1 y plegado 1. El esquema de entrenamiento fue fijo: 100 épocas, seleccionando el modelo final sin que las páginas de desarrollo intervinieran en la elección. Las páginas retenidas para evaluación fueron `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se reporta información sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imágenes del dataset Pinkas (documentos históricos en hebreo).
- Decodificación CTC greedy para generar transcripciones a partir de la salida de la red.
- Procesamiento de imágenes con contraste estirado (contrast-stretched) según la configuración de evaluación reportada.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües generales.
- No se dispone de información sobre modos especiales (thinking, visión general, audio).

## Casos de uso

- Digitalización de manuscritos históricos en hebreo: el modelo puede transcribir líneas de documentos del corpus Pinkas, facilitando la indexación y búsqueda de archivos históricos. Su entrenamiento específico en este dominio lo hace adecuado para líneas con características visuales similares a las del conjunto de entrenamiento.
- Investigación en OCR de bajo recurso: al ser un modelo pequeño (5,3 M de parámetros) entrenado con solo 83 líneas, sirve como línea base reproducible para estudiar el efecto del aumento de datos y del esquema de entrenamiento en corpus reducidos.
- Evaluación de técnicas de aumento de datos: el experimento documenta el uso de rotación A1 y plegado 1, por lo que puede emplearse como referencia para comparar configuraciones de aumento en tareas de reconocimiento de escritura.
- Prototipado de pipelines de transcripción CTC: su formato safetensors y su tamaño reducido permiten integrarlo en flujos de experimentación con decodificación greedy sobre imágenes preprocesadas con contraste estirado.
- Análisis de errores en transcripción manuscrita: las métricas de CER (0,4798) y WER (0,9629) en desarrollo permiten usar el modelo para estudiar patrones de error en líneas manuscritas y guiar mejoras en preprocesado o aumento.
- Docencia y formación en OCR: el modelo y sus artefactos asociados (`results.json`, `dev_predictions.tsv`, log de entrenamiento) ofrecen un caso práctico completo para enseñar el ciclo de entrenamiento y evaluación de un CRNN con CTC.

## Benchmarks y rendimiento

Los únicos resultados reportados en la información disponible son las métricas de desarrollo del autor:

| Métrica | Valor |
|---|---|
| CER (dev, 3 páginas, 108 líneas, contraste estirado, greedy) | 0,4798 |
| WER (dev, 3 páginas, 108 líneas, contraste estirado, greedy) | 0,9629 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque no se reportan cifras concretas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM sería suficiente, pero no se especifica.
- Cabe en GPU consumer: sí, por el tamaño del modelo (5,3 M de parámetros), aunque no se detallan modelos concretos.
- Opciones de despliegue: no disponible; el repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, pero no se mencionan frameworks de servicio como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo pertenece a la categoría de CRNN con CTC para OCR de manuscrito histórico, pero no se ofrecen alternativas ni datos de comparación.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f1k3p-seed44 | 5.329.926 | no disponible | CER 0,4798 / WER 0,9629 (dev) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado sobre un conjunto muy reducido (83 líneas reales de tres páginas del dataset Pinkas), por lo que su generalización a otros documentos o dominios es previsiblemente limitada.
- Las métricas de desarrollo son altas en error (CER 0,4798, WER 0,9629), lo que indica un rendimiento bajo incluso en las páginas de evaluación del propio experimento.
- No se dispone de información sobre sesgos conocidos ni sobre el comportamiento del modelo fuera del dominio Pinkas.
- Riesgo de alucinación en transcripción: al ser un modelo CTC, puede producir caracteres o secuencias incorrectas en líneas con ruido, contraste deficiente o escritura atípica; no se reportan análisis específicos.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el entrenamiento se realizó sobre manuscrito hebreo del dataset Pinkas, y no hay evidencia de soporte para otros idiomas.
- Restricciones de licencia: el modelo se distribuye bajo licencia MIT, que permite uso comercial, pero los datos de entrenamiento (dataset Pinkas) están bajo CC-BY-4.0 según la model card, por lo que debe respetarse la atribución correspondiente al dataset.
- Caveat para producción: el modelo no ha sido validado en entornos de producción, no se reportan pruebas fuera del conjunto de desarrollo y las métricas de error son elevadas; no se recomienda su uso directo en aplicaciones críticas sin una evaluación adicional.
- No se dispone de información sobre cuantización, despliegue ni latencia, lo que dificulta planificar su integración en sistemas reales.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f1k3p-seed44
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset* — referencia citada en la model card; no se proporciona URL directa en la información disponible.
