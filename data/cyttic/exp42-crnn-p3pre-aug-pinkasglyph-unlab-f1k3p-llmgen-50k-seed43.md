# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43

## Resumen
`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43` es un modelo de OCR histórico entrenado para lectura de líneas de texto manuscrito en escritura hebrea y cursiva, desarrollado en el marco del proyecto exp42 "Pinkas pilot" del usuario cyttic. No es un modelo de lenguaje: se trata de una red neuronal convolucional recurrente (CRNN) con cabeza CTC, de algo más de 5,3 millones de parámetros, destinada a transcribir líneas completas a partir de imágenes.

El modelo se entrenó desde cero (sin preentrenamiento) con la semilla 43, sobre el conjunto sintético `cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k`, y se evaluó sobre páginas reales del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0) dejando fuera cinco páginas concretas. En el conjunto de desarrollo de tres páginas (108 líneas) y decodificación greedy con estiramiento de contraste, obtiene CER 0,2517 y WER 0,7305.

Su relevancia es de nicho: documenta una configuración reproducible del experimento exp42 (augmentation activada, fold A1 de rotación, 50.000 muestras sintéticas) y sirve como referencia para investigar OCR de manuscritos históricos con datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza CTC (lector de líneas) |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de OCR por línea, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en los metadatos; el corpus de entrenamiento y evaluación es hebreo (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es una CRNN clásica: extractor convolucional sobre la imagen de la línea seguido de capas recurrentes y una cabeza CTC que decodifica secuencias de caracteres sin fragmentación manual previa. El modelo se entrenó desde cero, sin etapas de preentrenamiento externas más allá del conjunto sintético indicado por el autor.

El entrenamiento emplea augmentation en tiempo de ejecución (`exp42_pinkas/pinkas_augment.py`) y una partición de validación correspondiente al fold 1 de rotación A1, con páginas retenidas específicas: pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. El conjunto sintético de partida es `cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k`, generado con glyphs con glifos Pinkas no etiquetados. No se documentan etapas de RLHF, DPO ni ajuste por preferencias, ni datos de composición detallada del conjunto de entrenamiento más allá del nombre del dataset y el número de muestras implicado (50k).

## Capacidades
- Transcripción de líneas de texto manuscrito e impreso en escritura hebrea/cursiva (OCR de líneas), no de documento completo: el modelo trabaja a nivel de línea.
- Decodificación greedy CTC según el protocolo de evaluación reportado (estiramiento de contraste aplicado a las imágenes de dev).
- No dispone de generación de texto libre, razonamiento, matemáticas, código ni visión general.
- No hay soporte documentado de tool calling, function calling ni comportamiento de agente.
- No hay modo de pensamiento ni capacidades multimodales más allá de la lectura de imágenes de línea.
- Capacidad multilingüe: no documentada; el entrenamiento y la evaluación son específicos de hebreo (Pinkas).

## Casos de uso
- Digitalización de registros históricos en hebreo: el modelo está entrenado sobre líneas del corpus Pinkas, por lo que encaja en flujos de transcripción de manuscritos comunitarios o notariales de este tipo. Es adecuado porque su arquitectura CRNN+CTC está optimizada para líneas continuas sin segmentación de caracteres.
- Investigación en OCR con datos sintéticos: sirve como punto de partida reproducible (semilla 43, augmentation activada, fold A1) para comparar el impacto de conjuntos sintéticos (`heb-pinkasglyph-unlab-f1k3p-llmgen-50k`) frente a entrenamiento con datos reales.
- Generación de transcripciones previas para revisión humana: con CER ~0,25 sobre líneas de dev, sus salidas son un punto de partida útil para corrección humana asistida en archivos con alto valor documental, no para uso directo sin supervisión.
- Experimentación sobre augmentación y robustez: el modelo documenta explícitamente la config de augmentation (`pinkas_augment.py`), por lo que es útil para estudiar how-to de augmentation en OCR de escritura cursiva.
- Base para fine-tuning en colecciones relacionadas: al ser un CRNN pequeño (5,3 M de parámetros) con licencia MIT, es viable adaptarlo con poco cómputo a otras colecciones de manuscritos en hebreo.
- Docencia y prototipado de OCR en pipelines ligeros: su reducido tamaño permite entrenarlo y ejecutarlo en entornos modestos, útil para asignaturas de visión por computador o proyectos con pocos recursos.

## Benchmarks y rendimiento
Solo se ha publicado la evaluación en el conjunto de desarrollo descrito por el autor (3 páginas, 108 líneas, estiramiento de contraste, decodificación greedy):

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas) | CER | 0,2517 |
| Dev (3 páginas, 108 líneas) | WER | 0,7305 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo) ni más métricas que las citadas.

## Requisitos de hardware
- VRAM estimada para inferencia: no publicada. Con 5,3 millones de parámetros en fp32, el peso ocupa aproximadamente 21 MB, de modo que la inferencia cabe holgadamente en memoria de cualquier GPU consumer actual.
- GPU recomendadas: cualquier GPU consumer (RTX 3060 o superior) es suficiente; también funciona en CPU para procesamiento por lotes.
- Cabe en GPU consumer: sí, con amplia holgura (el cuello de botella no será la memoria).
- Opciones de despliegue: el repo contiene `model.safetensors`; el autor no documenta integración con vLLM, llama.cpp, Ollama ni TGI. Lo habitual sería Atención: cargar el state dict en una implementación CRNN propia, ya que no se publica código de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye referencias a otros modelos comparables ni resultados de benchmarks cruzados.

## Limitaciones y advertencias
- Modelo de OCR por línea, no un modelo de lenguaje: no genera texto libre ni razona; su uso fuera de tareas de transcripción no está soportado.
- Precisión limitada en el conjunto de dev: CER 0,2517 y WER 0,7305 con decodificación greedy, es decir, un cuarto de caracteres incorrectos y algo más de siete palabras de cada diez con error. Requiere postproceso o revisión humana para uso documental.
- Rendimiento dependiente del dominio: el entrenamiento se basa en un conjunto sintético (`heb-pinkasglyph-unlab-f1k3p-llmgen-50k`) y en páginas concretas del Pinkas; la generalización a otras caligrafías o colecciones no está evaluada.
- No hay información sobre sesgos más allá de la derivada del corpus Pinkas, que refleja la escritura de un corpus documental histórico específico.
- Riesgo de alucinación: no aplica en el sentido de un LLM (no genera texto libre), pero existe riesgo de transcripciones plausibles pero incorrectas en caracteres confusos.
- Idioma: cobertura documentada solo para el corpus Pinkas en hebreo; no hay evidencia de cobertura multilingüe.
- Licencia MIT en el modelo, pero el corpus Pinkas es CC-BY-4.0: conviene revisar las obligaciones de atribución al distribuir resultados derivados que usen esos datos.
- Repositorio recién creado (2026-12-28) con 0 descargas y 0 likes; tamaño de repo anunciado de 0,0 GB en los metadatos, por lo que puede no estar cargado completamente aunque se liste `model.safetensors`.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43
- Dataset sintético citado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k
- Corpus Pinkas (Zenodo 2019, CC-BY-4.0), cita del autor: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019. Enlace directo al registro: no disponible en la información suministrada.
- Archivos adicionales en el repo: `results.json`, `dev_predictions.tsv`, log de entrenamiento.
