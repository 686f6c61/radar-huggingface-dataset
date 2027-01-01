# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed44

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed44` es un modelo OCR basado en una red neuronal recurrente convolucional (CRNN) con cabecera CTC, desarrollado por el usuario `cyttic` en el marco del "Pinkas pilot" (experimento 42, run `read_f0_pre_s44`). Está entrenado desde cero (pretrain from scratch) con la semilla 44 sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleanread-f0k3p-llmgen-50k`, derivado de las páginas del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). Su propósito es la lectura de texto manuscrito hebreo histórico.

El modelo ocupa 5.329.926 parámetros (metadatos del Hub) y se distribuye en formato `safetensors` con licencia MIT. Aunque su ID contiene "llmgen", no se trata de un modelo de lenguaje generativo, sino de un lector CRNN especializado en reconocimiento de líneas de texto. En las páginas de desarrollo indicadas por el autor (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) obtiene un CER de 0,2433 y un WER de 0,7443.

Su relevancia es acotada y metodológica: documenta un experimento reproducible de OCR con aumento de datos (A1: rotación, fold 0) y un conjunto de validación con páginas retenidas concretas, útil como referencia para investigación en reconocimiento de escritura manuscrita hebrea y para comparar pipelines de OCR histórico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con texto manuscrito hebreo del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con pérdida CTC: capas convolucionales para extracción de rasgos de la imagen de la línea de texto seguidas de capas recurrentes y una clasificación por carácter con alineamiento CTC. Está entrenado desde cero, sin inicialización desde un modelo preexistente, con la semilla 44. No se indica el número de tokens ni la composición detallada del dataset de entrenamiento más allá del conjunto sintético citado, `cyttic/heb-pinkasglyph-cleanread-f0k3p-llmgen-50k`.

El entrenamiento incluye aumento de datos en tiempo de entrenamiento (archivo `exp42_pinkas/pinkas_augment.py`), concretamente la variante A1 de rotación en el fold 0. Las páginas retenidas para evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se documenta RLHF ni DPO, algo esperable en un modelo OCR.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de página (OCR de línea, no de página completa ni de documento end-to-end).
- Decodificación CTC greedy sobre salida de la CRNN.
- Especialización en escritura manuscrita hebrea del corpus Pinkas; no se declara soporte de otros idiomas.
- No se documenta tool calling, function calling, razonamiento multi-paso, soporte de agentes, visión general ni modo "thinking".

## Casos de uso

- Reconocimiento de líneas de registros históricos hebreos: integrar el CRNN en un pipeline que segmenta páginas de censos o registros comunitarios en líneas y pasa cada imagen por el modelo para obtener transcripciones con CER en torno a 0,24 en el conjunto de desarrollo.
- Generación de transcripciones asequibles para investigación en humanidades digitales: usar el modelo como paso base en proyectos de transcripción asistida de fondos hebreos, con revisión humana posterior dada la tasa de error.
- Referencia experimental en comparativas de OCR: emplear la run como baseline reproducible (semilla y fold documentados) frente a otros lectores CRNN o a pipelines con modelos de visión más recientes.
- Evaluación de técnicas de aumento de datos: el experimento A1 de rotación y el ajuste de contraste permiten medir el impacto del aumento y del preprocesado en CER/WER sobre las mismas páginas de desarrollo.
- Componente en pipelines de búsqueda sobre corpus digitalizados: aplicar el lector sobre líneas segmentadas para indexar textos hebreos con confianza aproximada, priorizando términos candidatos para revisión manual.
- Prototipado docente o de laboratorio: con 5,3 millones de parámetros y pesos en safetensors, el modelo sirve como ejemplo didáctico de entrenamiento OCR con CTC, aumento de datos y métricas CER/WER.
- Validación de conjuntos sintéticos: usar el modelo como sonda para evaluar la calidad del corpus sintético `heb-pinkasglyph-cleanread-f0k3p-llmgen-50k` comparando su rendimiento en páginas reales retenidas frente a las líneas sintéticas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2433 | Dev: 3 paginas, 108 lineas, contrast-stretched, greedy |
| WER | 0,7443 | Dev: 3 paginas, 108 lineas, contrast-stretched, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con 5,3 millones de parámetros en `float32` el peso ronda los 21 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se indica una GPU concreta; cualquier GPU consumer (por ejemplo, serie RTX 20/30/40) es suficiente para este tamaño de modelo, e incluso la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, por tamaño de pesos y familia de arquitectura.
- Opciones de despliegue: no se citan; la distribución es `safetensors`, por lo que requeriría cargar los pesos en el código del autor (no se publica pipeline en el Hub).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed44` | 5.329.926 | no disponible | 0,2433 / 0,7443 | MIT | Hugging Face (`cyttic`) |
| Baseline OCR hebreo del Pinkas Dataset | no disponible | no disponible | no disponible | CC-BY-4.0 (dataset) | Zenodo 2019 |
| Otros lectores CRNN+CTC publicados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de cifras de comparativa con lectores OCR alternativos; la única referencia de rendimiento es la del propio modelo.

## Limitaciones y advertencias

- CER de 0,2433 y WER de 0,7443 en desarrollo: el error es alto y hace imprescindible revisión humana en cualquier uso de producción.
- Modelo especializado en un único idioma (hebreo del corpus Pinkas) y en un solo tipo de fuente; no se documenta generalización a otros documentos ni a otras escrituras.
- Entrenado principalmente con datos sintéticos generados a partir del corpus (`llmgen`/synthetic set); el salto al dominio real puede penalizar el rendimiento fuera de las condiciones evaluadas.
- Requiere preprocesado concreto (estirado de contraste en la evaluación documentada); cambios en el pipeline de imagen pueden alterar las métricas.
- El campo "pipeline" del Hub es no disponible y no se publica código de inferencia en la model card; la integración depende del repositorio del autor.
- No se han publicado datos de sesgos ni de robustez frente a ruido, manchas o rotaciones distintas de la variante A1.
- Licencia MIT: permite uso comercial, pero no incluye garantías; el dataset fuente Pinkas es CC-BY-4.0 y su uso debe cumplir los términos de atribución correspondientes.
- El tamaño del repo indicado es 0,0 GB y las descargas/likes son 0: el modelo no tiene validación de la comunidad en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed44
- Dataset sintético citado por el autor: `cyttic/heb-pinkasglyph-cleanread-f0k3p-llmgen-50k` (en el mismo perfil de Hugging Face)
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
