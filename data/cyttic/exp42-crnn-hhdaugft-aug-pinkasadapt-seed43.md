# cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt-seed43

## Resumen

`exp42-crnn-hhdaugft-aug-pinkasadapt-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por cyttic, entrenado como experimento de adaptación al conjunto de datos Pinkas (documentos históricos hebreos). Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, ajustada finamente a partir del punto de control `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43 usando 564 líneas reales de 18 páginas adaptadas del corpus Pinkas.

El modelo resuelve la tarea de reconocimiento de líneas de texto manuscrito: recibe una imagen de línea y devuelve la transcripción de caracteres, con una métrica de error de caracteres (CER) de 0,1026 y error de palabra (WER) de 0,3417 en un conjunto de desarrollo de 3 páginas (108 líneas) con contraste estirado y decodificación voraz. Es relevante para la comunidad de humanidades digitales e investigación en OCR histórico, ya que el conjunto Pinkas es un referente en reconocimiento de manuscritos hebreos y este experimento documenta un flujo de adaptación con aumentación de datos.

Con 5.329.926 parámetros, es un modelo ligero que puede desplegarse en hardware modesto; su licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada por línea de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (entrenado sobre texto hebreo manuscrito del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (convolutional recurrent neural network) estándar para reconocimiento de texto en imágenes: capas convolucionales para extracción de características visuales a partir de líneas de imagen, capas recurrentes para modelar la secuencia y una capa de salida CTC (connectionist temporal classification) para alinear la predicción con la transcripción sin necesidad de segmentación por carácter.

El modelo parte del punto de control `cyttic/optionb-crnn-hhdonly-aug-s42` y se ajusta finamente (seed 43) con 564 líneas reales de 18 páginas adaptadas del corpus Pinkas, activando aumentación de datos durante el entrenamiento (módulo `exp42_pinkas/pinkas_augment.py`). El corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0) es un conjunto de documentos manuscritos históricos hebreos. La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación voraz (greedy). No se mencionan RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Reconocimiento de texto manuscrito por líneas (OCR/HWR) sobre documentos históricos en hebreo.
- Decodificación secuencial mediante CTC sin segmentación previa de caracteres.
- Aumentación de datos aplicada en entrenamiento para robustecer la adaptación al estilo del corpus Pinkas.
- Salida de transcripciones evaluables con métricas CER y WER (archivo `dev_predictions.tsv` incluido en el repositorio).
- Entrada basada en imagen de línea con preprocesado de contraste estirado.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas escaneadas del corpus Pinkas, permitiendo construir transcripciones anotadas con CER ~0,10 que después pueden ser corregidas por revisores humanos.
- Investigación en humanidades digitales: se puede usar para generar transcripciones automáticas semi-supervisadas de nuevos documentos del mismo dominio y evaluar la calidad con CER/WER de forma reproducible.
- Línea base de experimentos de adaptación: al ser un experimento documentado (semilla, páginas de adaptación, aumentación), sirve como referencia para comparar estrategias de fine-tuning en OCR histórico.
- Extracción de datos para indexación y búsqueda: las transcripciones generadas pueden alimentar índices de texto completo sobre archivos manuscritos, con una tasa de error conocida para priorizar la revisión manual.
- Automatización de flujos de preservación documental: integración del modelo en pipelines que segmentan páginas en líneas (detección previa) y luego aplican esta CRNN para obtener texto, reduciendo el coste de transcripción manual.
- Validación de técnicas de aumentación: el repositorio incluye el script `pinkas_augment.py`, útil para reproducir y comparar cómo la aumentación afecta al CER en dominios con pocas líneas de entrenamiento (564 líneas de 18 páginas).
- Análisis de errores en OCR: el archivo `dev_predictions.tsv` permite estudiar patrones de confusiones (WER 0,3417 frente a CER 0,1026), lo que ayuda a diseñar post-procesado o modelos de corrección.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor | Notas |
|---|---|---|---|
| Dev Pinkas (3 paginas, 108 lineas) | CER | 0.1026 | Contraste estirado, greedy |
| Dev Pinkas (3 paginas, 108 lineas) | WER | 0.3417 | Contraste estirado, greedy |

No se han publicado resultados comparativos adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no es un LLM de texto y las métricas pertinentes son CER/WER.

## Requisitos de hardware

- Con ~5,3 millones de parámetros, la inferencia es muy ligera: el peso en fp32 ocupa aproximadamente 21 MB, y en fp16 unos 11 MB, por lo que cabe sobradamente en GPU consumer, en CPU y en dispositivos embebidos.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) ejecuta la inferencia sin cuello de botella; para procesamiento por lotes de muchas líneas, una GPU de gama media acelera el rendimiento.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en Raspberry Pi o entorno CPU para lotes pequeños; no se dispone de medidas de latencia o throughput publicadas.
- Opciones de despliegue: no se documentan en la información disponible; al ser pesos safetensors de una CRNN, requiere cargar la arquitectura desde código (por ejemplo, PyTorch) y no consta conversión a formatos GGUF, ONNX o compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt-seed43 | 5.329.926 | no aplica (linea de imagen) | CER 0.1026 / WER 0.3417 | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas, 0 likes |
| cyttic/optionb-crnn-hhdonly-aug-s42 (punto de partida) | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado como finetune base) |
| Otros modelos CRNN de OCR historico (p. ej. de la comunidad HTR) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada; la única referencia directa es el punto de control del que parte el fine-tuning.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir igual, además de atribución; no es apta para productos comerciales sin autorización.
- Ámbito muy restringido: entrenado específicamente sobre líneas del corpus Pinkas (hebreo manuscrito histórico); no hay evidencia de generalización a otros idiomas, escrituras o tipos de documento.
- Conjunto de evaluación pequeño: solo 3 páginas de desarrollo (108 líneas), por lo que CER/WER tienen alta varianza y no garantizan comportamiento estable en producción.
- Preprocesado sensible: los resultados se obtuvieron con contraste estirado y decodificación greedy; otros preprocesados o decodificaciones pueden degradar las métricas.
- Riesgo de alucinación en la transcripción: con WER 0,3417, aproximadamente una de cada tres palabras puede ser incorrecta en el conjunto de desarrollo, lo que requiere revisión humana.
- Sesgos conocidos: no documentados en la información disponible.
- Repositorio sin descargas ni likes y papers ausentes: no hay validación externa independiente del modelo.
- Etiquetas think: no aplica; el modelo no es un modelo de razonamiento conversacional y la model card no menciona etiquetas think.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt-seed43
- Punto de control base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se incluye URL directa en la información disponible; buscar "The Pinkas Dataset Zenodo 2019".
- Paper, blog o demo adicionales: no disponibles.
