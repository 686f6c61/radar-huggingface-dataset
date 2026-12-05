# cyttic/exp42-crnn-real-f1k12p-seed44

## Resumen

exp42-crnn-real-f1k12p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic dentro de su proyecto "Pinkas pilot" (experimento 42, run `crnn_f1k12p_real_s44`). El modelo está entrenado desde cero sobre 374 líneas reales del corpus Pinkas, un conjunto de manuscritos hebreos históricos, y se publica como un checkpoint de investigación con licencia MIT.

Con 5.329.926 parámetros, es un modelo compacto orientado exclusivamente a la transcripción de líneas de texto manuscrito, no a generación de lenguaje. Su relevancia es acotada: sirve como referencia reproducible para experimentos de OCR sobre el dataset Pinkas y como punto de partida para quien trabaje en reconocimiento de escritura hebrea histórica, aunque su rendimiento medido (CER 0.1653, WER 0.5138 en el conjunto de desarrollo) indica que se trata de un piloto, no de un sistema listo para producción.

La información disponible es muy limitada: la model card no documenta arquitectura detallada, idiomas, cuantizaciones ni pipeline de Hugging Face, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos hebreos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con cabecera CTC, según la descripción de la model card ("crnn CTC reader"). La arquitectura combina capas convolucionales para extracción de rasgos visuales con capas recurrentes para modelar la secuencia de caracteres, y decodifica mediante CTC, un esquema habitual en reconocimiento de texto manuscrito por líneas. No se detalla el número de capas, canales, tamaño de las celdas recurrentes ni el vocabulario de salida.

El entrenamiento se realizó "from scratch" (sin inicialización a partir de otro checkpoint) con semilla 44, sobre 374 líneas reales del corpus Pinkas correspondientes a 12 páginas adaptadas. No se aplicó aumento de datos en tiempo de entrenamiento. El particionado usa un esquema de validación cruzada A1 (fold 1) con páginas retenidas: pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. El conjunto de desarrollo consta de 3 páginas (108 líneas) con contraste estirado y decodificación greedy, sobre el que se reporta CER 0.1653 y WER 0.5138. No se documentan número de épocas, función de pérdida concreta, optimizador ni composición completa del dataset más allá del origen Pinkas.

## Capacidades

- Reconocimiento de texto manuscrito por líneas sobre imágenes de manuscritos del corpus Pinkas.
- Decodificación CTC con estrategia greedy documentada en la evaluación.
- Entrenamiento específico sobre escritura hebrea histórica (según el origen del dataset Pinkas).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales.
- Capacidades multilingües: no documentadas; el modelo está especializado en el dominio del corpus de entrenamiento.

## Casos de uso

- Investigación reproducible en OCR de manuscritos hebreos: sirve como baseline con semilla y particionado documentados para comparar nuevas arquitecturas o técnicas de aumento de datos sobre el corpus Pinkas.
- Transcripción asistida de líneas de manuscritos históricos: con un CER de 0.1653 en desarrollo, puede usarse como primera pasada que un revisor humano corrige después, no como transcripción automática final.
- Generación de datos etiquetados preliminares: las predicciones del modelo (dev_predictions.tsv incluido en el repo) pueden servir para preetiquetar líneas y acelerar el etiquetado manual en proyectos de digitalización.
- Estudio de técnicas de normalización de imagen: el uso de contraste estirado en el conjunto de desarrollo permite evaluar el impacto del preprocesado en el reconocimiento.
- Docencia y experimentación con CRNN+CTC: al ser un modelo pequeño (5,3 M de parámetros) y con licencia MIT, es adecuado para prácticas de reconocimiento de secuencias visuales.
- Punto de partida para fine-tuning: al entrenarse desde cero, puede servir como inicialización para dominios de escritura similares, aunque no hay evidencia publicada de transferencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.1653 |
| WER (dev) | 0.5138 |
| Lineas de entrenamiento | 374 |
| Paginas de entrenamiento | 12 |
| Lineas de desarrollo | 108 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni resultados sobre el conjunto de test retenido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros, ~21 MB de pesos); holgadamente por debajo de 1 GB en cualquier cuantización.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, etc.), e incluso en CPU para inferencia por líneas.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser un modelo CRNN+CTC, requeriría un runtime específico de OCR (por ejemplo, PyTorch con el código del autor), que no se incluye en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de OCR de manuscritos ni con alternativas del ecosistema Hugging Face. Como referencia cualitativa, los sistemas OCR comerciales o los modelos tipo TrOCR son de mayor tamaño y propósito general, pero no se dispone de datos medidos para comparar en este contexto.

## Limitaciones y advertencias

- Rendimiento limitado: un WER de 0.5138 en desarrollo implica que aproximadamente la mitad de las palabras se transcriben mal; no es apto para transcripción automática sin revisión humana.
- Entrenamiento con solo 374 líneas y 12 páginas: alta probabilidad de sobreajuste y escasa generalización a otras manos, épocas o estilos de escritura.
- Evaluación sobre un conjunto de desarrollo reducido (108 líneas) y con preprocesado específico (contraste estirado); los resultados pueden no trasladarse a imágenes sin ese preprocesado.
- No se documentan sesgos, pero al ser un modelo de OCR no genera texto libre; el riesgo principal es la alucinación de caracteres en trazos ambiguos.
- Idiomas y dominio limitados al corpus Pinkas (manuscritos hebreos históricos); no se ha validado en otros alfabetos ni en texto impreso.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y sin pipeline de inferencia documentado.
- Repositorio sin descargas ni validación comunitaria; no hay evidencia de uso en producción.
- No se especifican restricciones de contexto porque el modelo no opera sobre texto, sino sobre imágenes de líneas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f1k12p-seed44
- Dataset Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.
