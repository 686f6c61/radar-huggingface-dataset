# cyttic/exp42-crnn-p3ft-f0k3p-seed43

## Resumen

`cyttic/exp42-crnn-p3ft-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional-recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de su serie experimental "exp42". El modelo no genera texto libre: transcribe líneas de manuscrito histórico, concretamente del *Pinkas Dataset* (documentos manuscritos en hebreo de los siglos XVIII y XIX), mediante un lector CTC afinado a partir del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` con semilla 43 y 108 líneas reales de 3 páginas de adaptación.

Su relevancia es acotada pero clara para el ámbito de humanidades digitales: se trata de un experimento reproducible (seed fijada, registro de entrenamiento, predicciones de dev incluidas) que documenta un CER de 0,2592 y un WER de 0,7117 sobre 3 páginas de dev (108 líneas, contraste estirado, decodificación greedy). El repo de Hugging Face no ocupa espacio (0,0 GB) y los metadatos de pesos registran 5.329.926 parámetros.

No existe información sobre arquitectura interna más allá de la etiqueta "crnn", ni sobre composición del dataset de preentrenamiento, idiomas declarados o lenguajes de cuantización; todo ello se indica como "no disponible" en la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (Convolutional Recurrent Neural Network) con cabeza CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por línea, sin ventana de contexto textual) |
| Tipos de cuantización | no disponibles (solo se publica `model.safetensors`) |
| Idiomas soportados | no disponibles (la tarea es transcripción de líneas manuscritas del Pinkas, en hebreo histórico) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | `safetensors` |
| Tamaño del repositorio | 0,0 GB |
| Semilla de entrenamiento | 43 |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificación CTC, es decir, una pila convolucional que extrae rasgos visuales de la imagen de la línea seguida de una capa recurrente y una cabeza de clasificación por fotograma, entrenada con pérdida CTC para alinear la secuencia de caracteres con la imagen sin segmentación previa. El entrenamiento consiste en un *fine-tuning* del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k`, con 108 líneas reales del Pinkas de 3 páginas de adaptación y sin aumento de datos (*train-time augmentation: off*). El experimento utiliza un esquema de validación A1 rotation fold 0 con páginas retenidas concretas: `pinkas:Page 127_1`, `Page 122_2`, `Page 113_2`, `Page 121_1`, `Page 114_2` y `Page 116_1`.

No se especifican en la información disponible el número de capas convolucionales o recurrentes, el número de tokens de entrenamiento previos, la composición del dataset de preentrenamiento ni si se aplicó algún tipo de optimización posterior. El dataset base citado por el autor es el *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El repositorio acompaña a los pesos con `results.json`, `dev_predictions.tsv` y un *train log*, lo que permite revisar la reproducibilidad del experimento.

## Capacidades

- Transcripción de líneas de manuscrito histórico (OCR de línea completa) del *Pinkas Dataset*, en hebreo manuscrito de los siglos XVIII-XIX.
- Decodificación CTC greedy de secuencias de caracteres.
- Evaluación controlada mediante métricas de tasa de error de caracteres (CER) y de palabra (WER).
- No dispone de: generación de texto libre, razonamiento, matemáticas, tool calling, function calling, agentes, visión general (más allá de la imagen de línea), audio, modo *thinking*, ni capacidades multilingües declaradas.
- Es un modelo de una sola tarea: entrada = imagen de línea manuscrita; salida = cadena de caracteres transcritos.

## Casos de uso

- Digitalización de registros comunitarios históricos (Pinkas): el modelo transcribe líneas manuscritas en hebreo a partir de escaneos, aprovechando su afinado específico sobre 108 líneas del corpus Pinkas para acelerar la creación de índices de búsqueda sobre libros de actas manuscritos.
- Procesamiento por lotes de colecciones archivísticas: al ser un CRNN de unos 5,3 millones de parámetros, puede ejecutarse sobre CPU o GPU modesta para pasar volúmenes de páginas escaneadas en pipelines nocturnos, con revisión humana posterior de las líneas marcadas por CER alto.
- Benchmarking reproducible de OCR para humanidades digitales: el repo incluye `dev_predictions.tsv` y `results.json`, lo que permite comparar nuevas técnicas de aumento de datos, post-procesado o modelos CTC contra este punto de partida (CER 0,2592 / WER 0,7117).
- Investigación en transferencia entre dominios: el *fine-tuning* desde `exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` sirve como ejemplo de adaptación con muy pocas líneas reales (108) de 3 páginas, útil para estudiar regímenes de *few-shot* en OCR histórico.
- Generación de datos sintéticos anotados: las predicciones del modelo pueden usarse como pseudoetiquetas preliminares sobre nuevas páginas del corpus Pinkas, reduciendo el coste de etiquetado manual antes de entrar en un ciclo de corrección por parte de paleógrafos.
- Auditoría de pipelines de OCR en producción: al ser un modelo pequeño y completamente documentado (semilla, páginas retenidas, log de entrenamiento), encaja en entornos donde se necesita trazabilidad del experimento y del *split* de evaluación, como evaluaciones de impacto o revisión de colecciones digitales.
- Integración en aplicaciones de consulta documental: las transcripciones CTC pueden alimentar índices elasticsearch/vectoriales para búsqueda por nombre o fecha en libros manuscritos, siempre que se prevea revisión humana dada la tasa de error reportada.

## Benchmarks y rendimiento

Los únicos resultados declarados en la información disponible son los de las 3 páginas de dev (108 líneas, contraste estirado, decodificación greedy):

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas) | CER | 0,2592 |
| Dev (3 páginas, 108 líneas) | WER | 0,7117 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precisión completa para 5.329.926 parámetros; muy inferior en cuantización (aunque no se publican archivos GGUF u otras cuantizaciones listas para usar).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU, dado el tamaño reducido.
- Cabe en consumer GPU: sí, en cualquier tarjeta doméstica reciente (por ejemplo, series GTX/RTX de gama media) y en Apple Silicon.
- Opciones de despliegue: el repositorio solo publica `model.safetensors`; no hay pesos GGUF ni scripts de `llama.cpp`, `vLLM`, `Ollama` o `TGI` en la información disponible. Sería necesario cargar los pesos con el código del proyecto `exp42` de `cyttic`. Inferencia en CPU y servidores batch con PyTorch/ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas concretas (no se han encontrado otros modelos en el contexto con métricas equivalentes sobre el *Pinkas Dataset*).

| Modelo | Tarea | Parámetros | CER dev | Licencia |
|---|---|---|---|---|
| `cyttic/exp42-crnn-p3ft-f0k3p-seed43` | OCR línea manuscrita (Pinkas) | 5,3 M | 0,2592 | CC-BY-NC-SA-4.0 |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Métricas relativamente altas (CER 0,2592, WER 0,7117) sobre solo 3 páginas de dev, con contraste estirado y greedy; rendimiento fuera de ese subconjunto no evaluado.
- Sesgo de dominio: afinado con 108 líneas de 3 páginas del Pinkas; puede degradarse sobre otros manuscritos, otras caligrafías o distinta resolución.
- Riesgo de alucinación textual: la decodificación CTC puede producir caracteres plausibles que no aparecen en la imagen, especialmente en zonas borrosas o con manchas.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligación de compartir igual con atribución; cualquier derivado distribuido heredará la misma licencia.
- Repositorio sin cuantizaciones, sin scripts de inferencia y con tamaño 0,0 GB: la integración requiere reconstruir el pipeline del proyecto original.
- Idiomas declarados no disponibles; no debe asumirse cobertura multilingüe o de hebreo moderno.
- Ausencia de métricas de latencia/throughput y de tarjeta de modelo detallada: la eficacia en producción no está cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k3p-seed43
- Checkpoint base de preentrenamiento citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/ (referencia en la model card: *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0)
- Repositorio de `cyttic` en Hugging Face: https://huggingface.co/cyttic
