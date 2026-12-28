# cyttic/exp42-crnn-p3augft-aug-selftrain-f0k3p

## Resumen

`cyttic/exp42-crnn-p3augft-aug-selftrain-f0k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (HWR/OCR) basado en una red neuronal recurrente convolucional (CRNN) con cabeza CTC, publicada por el usuario `cyttic` en Hugging Face. Pertenece a la familia de experimentos "exp42" orientados al lector automático de líneas de texto manuscrito del corpus histórico *Pinkas* (registros comunitarios judíos), un dataset publicado en Zenodo en 2019 por Rabaev, Kurar Barakat y El-Sana.

El modelo no es un modelo de lenguaje: con 5.329.926 parámetros, está especializado en transcribir líneas manuscritas a texto. Se trata de un ajuste fino (run `lines_f0_s42`, semilla 42) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, entrenado con 108 líneas reales de tres páginas adaptadas más 160 líneas de otras páginas cuyas etiquetas fueron generadas por un modelo de tres páginas (autoentrenamiento, sin transcripciones humanas). Su relevancia radica en que muestra una estrategia de adaptación de dominio con datos pseudoetiquetados para manuscritos históricos, alcanzando un CER de 0,1385 y un WER de 0,4479 en el conjunto de desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no secuencial de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (transcribe manuscrito histórico; el corpus Pinkas es en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, diseñada para leer líneas de texto manuscrito a partir de imágenes. El checkpoint parte de un ajuste fino previo (`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`) y se entrena en el run `lines_f0_s42` con semilla 42. El conjunto de entrenamiento combina 108 líneas reales procedentes de tres páginas adaptadas del corpus Pinkas con 160 líneas de otras páginas etiquetadas por el modelo de tres páginas, sin usar transcripciones humanas (autoentrenamiento). Se aplica aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`.

El particionado corresponde al pliegue 0 de rotación A1, con páginas reservadas para evaluación: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El conjunto de desarrollo consta de tres páginas (108 líneas), con contraste estirado y decodificación greedy, obteniendo CER 0,1385 y WER 0,4479. El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (transcripción línea a línea mediante CTC).
- Adaptación a un dominio específico: manuscritos históricos del corpus Pinkas.
- Autoentrenamiento con pseudoetiquetas generadas por un modelo profesor de tres páginas.
- Aumento de datos integrado en el entrenamiento (rotación, pliegue A1).
- No dispone de generación de texto libre, razonamiento, tool calling ni capacidades conversacionales.
- No dispone de capacidades de visión general más allá de la lectura de líneas manuscritas.

## Casos de uso

- Digitalización de archivos históricos: transcribir automáticamente líneas de registros manuscritos del corpus Pinkas, reduciendo el trabajo manual de indización.
- Procesamiento por lotes de colecciones en archivos y bibliotecas: aplicar el modelo línea a línea sobre imágenes preprocesadas (por ejemplo, con contraste estirado) para generar transcripciones iniciales revisables por paleógrafos.
- Búsqueda y recuperación sobre manuscritos: convertir imágenes de páginas en texto indexable para motores de búsqueda interna en archivos comunitarios.
- Investigación en HTR (handwritten text recognition): servir como línea base reproducible con métricas publicadas (CER 0,1385, WER 0,4479) para comparar estrategias de autoentrenamiento y aumento de datos.
- Aprendizaje semi-supervisado en dominios con pocas etiquetas: usar el checkpoint como modelo docente para generar pseudoetiquetas en páginas no anotadas, replicando el procedimiento descrito en la model card.
- Extracción de datos estructurados de registros: combinar la transcripción por líneas con postprocesado para poblar bases de datos de registros históricos (fechas, nombres, asientos contables).
- Evaluación de pipelines de OCR histórico: comparar el rendimiento con y sin aumento de datos o con y sin autoentrenamiento mediante los archivos `results.json` y `dev_predictions.tsv` incluidos en el repositorio.

## Benchmarks y rendimiento

Únicos datos publicados en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER | 0,1385 |
| WER | 0,4479 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Con 5,3 millones de parámetros, el modelo es extremadamente ligero: la inferencia cabe holgadamente en cualquier GPU de consumo e, incluso, en CPU.
- VRAM estimada: por debajo de 1 GB en precisión completa; no se dispone de cifras oficiales de cuantización.
- GPU recomendadas: no requiere GPU dedicada; funciona en RTX 3060 o superiores y en GPUs de datacenter (A100, H100) sin aprovechamiento relevante de su capacidad.
- El cuello de botella real será el preprocesado de imágenes y la carga del backbone convolucional, no el tamaño del modelo.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables directamente a una CRNN CTC). Se requeriría un script de inferencia propio con PyTorch o similar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-selftrain-f0k3p` | 5.329.926 | imagen de línea manuscrita | CER 0,1385 / WER 0,4479 en dev Pinkas | MIT | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` (modelo base) | no disponible | imagen de línea manuscrita | no disponible | no disponible | Hugging Face |
| Modelos HTR generales (p. ej., Transkribus, Kraken) | no disponible | imagen de página/línea | no disponible | no disponible | no disponible |

La información proporcionada no permite una comparativa cuantitativa con alternativas; los datos de la fila base y de modelos HTR genéricos no están incluidos en la model card.

## Limitaciones y advertencias

- El modelo está especializado en el corpus Pinkas (manuscrito histórico en hebreo) y no se ha evaluado en otros dominios ni alfabetos.
- El WER de 0,4479 es alto y el CER de 0,1385 implica errores significativos; las transcripciones deben revisarse antes de su uso definitivo.
- El entrenamiento combina etiquetas reales con pseudoetiquetas generadas por un modelo de tres páginas, lo que puede propagar y amplificar errores del modelo docente.
- La evaluación se realiza en un único pliegue (A1, rotación 0) sobre tres páginas; la varianza entre particiones no está reportada.
- El preprocesado (contraste estirado) y la decodificación greedy son condiciones de evaluación; cambios en el pipeline pueden variar los resultados.
- Licencia MIT: permite uso comercial sin restricciones explícitas, aunque el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 (atribución a Rabaev, Kurar Barakat y El-Sana), condición a respetar si se redistribuyen datos derivados.
- No se indica el tamaño de la salida ni el vocabulario de caracteres soportado; conviene inspeccionar el fichero `model.safetensors` y el `results.json` antes de integrarlo en producción.
- No se documentan planes de mantenimiento ni versión estable.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-selftrain-f0k3p
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información proporcionada.
