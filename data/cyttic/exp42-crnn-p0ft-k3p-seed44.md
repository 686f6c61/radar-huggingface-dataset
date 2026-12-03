# cyttic/exp42-crnn-p0ft-k3p-seed44

## Resumen

exp42-crnn-p0ft-k3p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por cyttic dentro de una serie experimental denominada exp42, centrada en la lectura automática de manuscritos históricos hebreos. Concretamente, el modelo es un lector CRNN (red convolucional recurrente) con capa de salida CTC, especializado en transcribir líneas de texto de documentos del corpus Pinkas, un conjunto de registros manuscritos de la comunidad judía centroeuropea de los siglos XVII-XVIII.

El modelo se ha obtenido mediante fine-tuning a partir de un checkpoint previo del mismo autor (cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k) sobre 83 líneas reales del Pinkas Dataset correspondientes a 3 páginas de adaptación. Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy específica: la transcripción línea a línea de manuscritos hebreos, no un modelo de lenguaje generativo.

Su relevancia es acotada pero clara: se trata de un experimento reproducible (semilla 44) que documenta el rendimiento de un pipeline de fine-tuning sobre datos de adaptación escasos, con métricas de error de carácter (CER) y de palabra (WER) publicadas. Los resultados actuales (CER 0,3191 y WER 0,8204 en el conjunto de desarrollo) indican que el modelo aún está lejos de ser utilizable en producción, pero sirve como referencia metodológica para investigaciones sobre HTR (handwritten text recognition) de bajo recurso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con salida CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito histórico por el corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto en imagen: un extractor convolucional que procesa la imagen de la línea manuscrita, seguido de capas recurrentes que modelan la secuencia de caracteres y una capa de salida CTC que permite alinear la secuencia de etiquetas sin segmentación explícita a nivel de carácter. El modelo es un fine-tune del checkpoint cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k, que a su vez parece haberse preentrenado con datos sintéticos generados por un LLM y datos humanos (el nombre del checkpoint sugiere "human10bi" y "llmgen-50k").

El ajuste fino se realizó sobre 83 líneas reales del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), repartidas en 3 páginas de adaptación. La semilla utilizada fue 44. El conjunto de desarrollo consta de 3 páginas con 108 líneas, sobre las que se reporta un CER de 0,3191 y un WER de 0,8204 con decodificación greedy y contraste estirado de las imágenes. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset de preentrenamiento, por lo que esos datos no están disponibles.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas: transcribe secuencias de caracteres hebreos manuscritos a texto digital.
- Decodificación CTC greedy: genera la secuencia de caracteres directamente a partir de las probabilidades por frame.
- Especialización en el dominio Pinkas: entrenado para el estilo caligráfico y las convenciones de los registros históricos de la comunidad judía centroeuropea.
- Adaptación a partir de un modelo preentrenado: permite fine-tuning con pocas líneas reales (83 en este caso).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües generales.
- No es un modelo generativo de texto: no produce respuestas conversacionales ni código.

## Casos de uso

- Digitalización de registros históricos de la comunidad judía: el modelo puede transcribir líneas de manuscritos del corpus Pinkas para proyectos de archivística y humanidades digitales, aunque el CER actual (0,3191) exige revisión humana posterior.
- Investigación en HTR de bajo recurso: sirve como punto de partida para experimentos de fine-tuning con pocas líneas anotadas, evaluando el impacto de la semilla y del preentrenamiento sintético.
- Generación de transcripciones preliminares para indexación: las salidas del modelo pueden alimentar un motor de búsqueda aproximada sobre documentos históricos, con corrección manual posterior.
- Benchmark de pipelines de OCR histórico: permite comparar el rendimiento de un CRNN con CTC frente a modelos basados en transformers visuales en la misma tarea.
- Análisis de estilos caligráficos: al estar especializado en un corpus concreto, puede usarse para estudiar la variabilidad de escritura entre páginas y escribas.
- Docencia y reproducción de experimentos: la publicación de results.json, dev_predictions.tsv y el log de entrenamiento facilita la replicación del experimento en cursos de aprendizaje automático aplicado a patrimonio cultural.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas del conjunto de desarrollo del propio modelo:

| Métrica | Valor |
|---|---|
| CER (dev, 3 páginas, 108 líneas, greedy) | 0,3191 |
| WER (dev, 3 páginas, 108 líneas, greedy) | 0,8204 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 5,3 millones de parámetros (aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una GTX 1650 o superior basta para inferencia en tiempo real.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: no se documentan en la información disponible; al ser un modelo CRNN con pesos safetensors, requeriría un script de inferencia propio (por ejemplo, con PyTorch) y no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de HTR para manuscritos hebreos históricos son escasos y no se han incluido referencias en la model card. Se indica "no disponible".

## Limitaciones y advertencias

- Rendimiento limitado: un CER de 0,3191 y un WER de 0,8204 implican que aproximadamente uno de cada tres caracteres es incorrecto y la mayoría de las palabras no se transcriben exactamente; no es apto para producción sin revisión humana.
- Entrenamiento con muy pocos datos: solo 83 líneas reales de adaptación, lo que limita la generalización a otras páginas, escribas o estilos.
- Dominio muy restringido: especializado en el corpus Pinkas; no se espera un buen rendimiento en otros manuscritos hebreos ni en texto impreso.
- Riesgo de alucinación: como modelo CTC, puede generar secuencias plausibles pero incorrectas en zonas de la imagen con ruido o baja calidad.
- Sesgos: no documentados, pero probables hacia el estilo caligráfico y las convenciones ortográficas del corpus de entrenamiento.
- Restricciones de licencia: licencia MIT para el modelo; los datos Pinkas tienen licencia CC-BY-4.0, por lo que su uso requiere atribución.
- Sin soporte multilingüe declarado: los idiomas soportados no están disponibles en la información, aunque por el corpus se infiere hebreo.
- Fecha de creación futura (2026-12-02): el repositorio indica una fecha de creación posterior a la actual, lo que puede indicar un error de metadatos o un entorno de pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible; referencia bibliográfica: *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0.
