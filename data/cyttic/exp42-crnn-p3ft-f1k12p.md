# cyttic/exp42-crnn-p3ft-f1k12p

## Resumen

`exp42-crnn-p3ft-f1k12p` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) desarrollado por el usuario **cyttic** dentro del proyecto experimental «exp42». Se trata de una red neuronal convolucional-recurrente (CRNN) con decodificación CTC, especializada en la lectura de líneas manuscritas del corpus **Pinkas** (documentos históricos en hebreo), y no de un modelo generativo de lenguaje.

El modelo resulta de un *finetune* del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` sobre 374 líneas reales del corpus Pinkas procedentes de 12 páginas adaptadas, manteniendo un conjunto de validación (dev) de 3 páginas y 108 líneas con un CER de 0,1449 y un WER de 0,4730 bajo decodificación voraz (*greedy*).

Es relevante únicamente en el ámbito de la transcripción de manuscritos históricos y la investigación en HTR, por su licencia restrictiva (CC BY-NC-SA 4.0, solo no comercial) y por tratarse de un *checkpoint* experimental de un proyecto piloto con cero descargas y cero *likes* en el Hub. Su tamaño (~5,3 millones de parámetros) y su ausencia de *pipeline* declarado lo sitúan como artefacto de investigación reutilizable, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional-recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de líneas, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (especializado en escritura manuscrita del corpus Pinkas, presumiblemente hebreo; no declarado en la ficha) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red CRNN con decodificación CTC, es decir, un *front-end* convolucional para extracción de características seguido de capas recurrentes y una salida de clasificación por *timestep* alineada mediante CTC. Esta es la arquitectura estándar en HTR de líneas manuscritas: no genera texto mediante un decodificador autorregresivo, sino que produce una secuencia de etiquetas a partir de la imagen de la línea.

Según la *model card*, el *run* se identifica como `crnn_f1k12p_p3ft_s42` y parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k`. El *finetune* emplea una semilla (`seed 42`) y 374 líneas reales de Pinkas extraídas de 12 páginas adaptadas. Las *augmentations* en tiempo de entrenamiento están desactivadas («Train-time augmentation: off»). La validación corresponde al *fold* 1 de la rotación A1, con páginas excluidas: `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se reporta el número de tokens de entrenamiento (no aplica en HTR) ni el uso de RLHF/DPO.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) sobre páginas del corpus Pinkas.
- Predicción de secuencias de caracteres mediante decodificación CTC en modo voraz (*greedy*), según la evaluación reportada.
- Entrada de imagen de línea preprocesada (las páginas de evaluación se describen como *contrast-stretched*).
- No dispone de generación de lenguaje, razón conversacional, soporte de *tool calling*, capacidad de agentes ni multilingüismo declarado.
- No cuenta con modo de razonamiento (*thinking*), visión de propósito general, audio ni otras modalidades.

## Casos de uso

- **Transcripción de documentos históricos**: el modelo puede procesar líneas de manuscritos del corpus Pinkas y devolver la cadena CTC decodificada, sirviendo como cotizador base para proyectos de digitalización archivística. Por su arquitectura, funciona cuando se le alimentan imágenes de línea recortadas y contrastadas.
- **Investigación en HTR**: hospedado como *checkpoint* experimental de un piloto, permite reproducir el estudio *fold 1* de rotación A1 y comparar el efecto de las *augmentations* desactivadas frente a configuraciones alternativas.
- **Generación de datos sintéticos / pre-anotación**: los ~5,3 millones de parámetros permiten ejecutarlo en CPU y generar anotaciones preliminares que luego se revisan manualmente en el conjunto de páginas objetivo.
- **Preprocesado de pipelines documentales**: puede encadenarse como paso intermedio de un sistema de OCR/HTR más amplio (detección de línea → recorte → CRNN → postprocesado léxico) dentro de flujos de archivo.
- **Benchmark académico de bajo coste**: sirve como línea base comparativa en experimentos de HTR con datos limitados (374 líneas reales), útil para tesis o artículos sobre adaptación con pocas muestras.
- **Reproducibilidad de experimentos**: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita validar métricas y comparar configuraciones en condiciones controladas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la *model card* son las métricas de validación (dev), con 3 páginas (108 líneas), imágenes con *contrast-stretched* y decodificación voraz:

| Conjunto | CER | WER |
|---|---|---|
| Dev (3 páginas, 108 líneas) | 0.1449 | 0.4730 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: con 5,3 millones de parámetros en `safetensors`, los pesos ocupan del orden de decenas de megas; el modelo cabe en una GPU de entrada y, en principio, también en CPU.
- **GPU recomendadas**: no se especifican; por tamaño, cualquier GPU doméstica (RTX 3060, RTX 4090, T4) es suficiente. No requiere A100 ni H100.
- **GPU de consumo**: sí, cabe en cualquier GPU de consumo actual; también en ejecución solo CPU.
- **Opciones de despliegue**: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (al no ser un modelo de lenguaje, esos *runtimes* no aplican). Se requeriría un *harness* de inferencia CRNN/CTC a medida.
- **Latencia y throughput**: no disponibles. La única métrica publicada es el CER/WER de dev.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de HTR con arquitectura CRNN-CTC ni su rendimiento en el corpus Pinkas. Se puede señalar únicamente el *checkpoint* base `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` como antecedente dentro del mismo proyecto, sin datos de rendimiento comparativo.

## Limitaciones y advertencias

- **Licencia restrictiva**: CC BY-NC-SA 4.0 prohíbe expresamente el uso comercial; cualquier despliegue en producción comercial requeriría permisos adicionales del autor y, además, compartir bajo la misma licencia las obras derivadas.
- **Alcance de dominio muy estrecho**: entrenado sobre 374 líneas reales de 12 páginas del corpus Pinkas y 3 páginas de validación; la generalización a otros documentos, escribas o formatos no está verificada.
- **Idioma no declarado**: la *model card* no indica idiomas soportados; los documentos Pinkas son manuscritos históricos hebreos, pero el dato no aparece formalmente en la ficha.
- **Pipeline no especificado**: el metadato `Pipeline: no disponible` y la ausencia de instrucciones de invocación obligan a deducir la interfaz a partir de la arquitectura CRNN-CTC y de los ficheros del repositorio.
- **Riesgo de error de lectura elevado**: un CER de 0,1449 y un WER de 0,4730 implican que casi la mitad de las palabras pueden contener errores; debe tratarse como salida preliminar sujeta a revisión.
- **Factor de normalización no documentado**: se indica *contrast-stretched* y decodificación voraz, pero no se detallan parámetros de normalización, *resize* ni vocabulario, lo que complica la reproducibilidad exacta.
- **Metadatos escasos**: 0 descargas, 0 *likes*, repo de 0,0 GB y sin paper asociado; el modelo es un artefacto experimental sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f1k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k
- Corpus de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); la ficha no incluye URL directa, solo la referencia.
- Ficheros incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento (dentro de la página del modelo).
