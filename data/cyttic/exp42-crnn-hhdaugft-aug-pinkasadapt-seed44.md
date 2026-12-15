# cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt-seed44

## Resumen
`exp42-crnn-hhdaugft-aug-pinkasadapt-seed44` es un modelo de reconocimiento de texto manuscrito (lector CTC) publicado por el usuario `cyttic`. Se trata de un fine-tuning del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44 sobre 564 líneas reales del dataset Pinkas (18 páginas de adaptación), aplicando aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`.

El modelo resuelve la transcripción de líneas manuscritas del corpus Pinkas, un conjunto de manuscritos históricos hebreos documentado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). Con 5.329.926 parámetros, es un modelo compacto basado en arquitectura CRNN (red convolucional recurrente) con decodificación CTC, orientado a un dominio muy específico y no a propósito general.

Su relevancia es acotada: se trata de un experimento de investigación (run `exp42`) con 0 descargas y 0 likes en el Hub, sin pipeline declarado ni idiomas especificados en los metadatos. Resulta útil como referencia para quienes trabajan en reconocimiento de escritura histórica y quieran reproducir o comparar estrategias de adaptación de dominio con aumentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR por lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el dataset de entrenamiento es de manuscritos hebreos (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura CRNN con salida CTC, típica en reconocimiento de texto en imagen: capas convolucionales para extraer características visuales de la línea de texto y capas recurrentes para modelar la secuencia, con decodificación greedy en evaluación. No es un transformer ni un modelo de lenguaje; su entrada es una imagen de línea manuscrita y su salida es la transcripción.

El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y se adapta con 564 líneas reales de 18 páginas del dataset Pinkas, con semilla 44 y aumentación activada (`exp42_pinkas/pinkas_augment.py`). El autor reporta en el conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) un CER de 0,0981 y un WER de 0,3304. No se detallan hiperparámetros, número de épocas, tasa de aprendizaje ni composición exacta del dataset de preentrenamiento.

## Capacidades
- Reconocimiento de texto manuscrito (OCR de líneas) mediante decodificación CTC.
- Transcripción de líneas manuscritas del dominio Pinkas (manuscritos históricos hebreos).
- Evaluación con métricas CER y WER sobre páginas de desarrollo.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el dominio de entrenamiento es específico del corpus Pinkas.
- No incluye modo de razonamiento (thinking), visión general ni audio.

## Casos de uso
- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas del corpus Pinkas con un CER de 0,0981 en dev, adecuado para proyectos de preservación documental donde se acepta revisión humana posterior.
- Investigación en adaptación de dominio: sirve como punto de partida reproducible (semilla 44, aumentación documentada) para estudiar cómo el fine-tuning con pocas líneas reales (564) afecta al CER/WER en escritura histórica.
- Línea base en benchmarks de OCR histórico: al publicar `results.json` y `dev_predictions.tsv`, permite comparar estrategias de aumentación frente a otros checkpoints de la serie `exp42`.
- Preprocesado de archivos Pinkas para búsqueda y recuperación: las transcripciones pueden indexarse para consulta de contenido histórico, con umbral de confianza por CER.
- Evaluación de pipelines de OCR con contraste estirado: el modelo está evaluado con esa transformación, por lo que encaja en flujos que aplican realce de contraste previo.
- Prototipado académico de lectores CTC: con 5,3 M de parámetros, es ligero para experimentación en entornos con recursos limitados.

## Benchmarks y rendimiento
El autor reporta únicamente métricas sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0981 | Dev (3 paginas, 108 lineas) |
| WER | 0,3304 | Dev (3 paginas, 108 lineas) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 M de parámetros el peso en safetensors ocupa del orden de decenas de MB, por lo que la inferencia cabe en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con unos pocos GB de VRAM es suficiente (incluidas GTX/RTX de gama baja).
- Cabe en GPU consumer: sí, previsiblemente en cualquier modelo con al menos 1-2 GB de VRAM libre, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: no disponibles; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a CRNN/CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-pinkasadapt-seed44 | 5,3 M | no aplica (OCR por lineas) | CER 0,0981 / WER 0,3304 en dev | MIT | Hugging Face (0 descargas) |
| cyttic/optionb-crnn-hhdonly-aug-s42 (checkpoint base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros lectores CTC de la serie exp42 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas externas de OCR histórico (por ejemplo, modelos tipo Kraken o Calamari), ya que no aparecen en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo está entrenado específicamente sobre manuscritos del corpus Pinkas; su comportamiento fuera de ese dominio (otras escrituras, idiomas o tipos documentales) no está evaluado.
- Riesgo de alucinación: en OCR, el riesgo se traduce en sustituciones e inserciones; el WER de 0,3304 en dev indica una tasa de error de palabra elevada que exige revisión humana.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa contexto textual ni conversación. Los idiomas soportados no están declarados en metadatos.
- Restricciones de licencia: el modelo es MIT, pero el dataset Pinkas es CC-BY-4.0, por lo que su uso debe respetar la atribución correspondiente a Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).
- Caveats para producción: solo hay 0 descargas y 0 likes, sin pipeline declarado; las métricas provienen de un conjunto de desarrollo muy pequeño (108 líneas), por lo que la generalización no está validada. No se documentan requisitos de despliegue ni cuantizaciones.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
